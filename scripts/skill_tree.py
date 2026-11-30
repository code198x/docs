"""Validate a system's skill tree and render its curriculum map.

The tree (platforms/<system>/skill-tree.toml) is the single record of a
system's curriculum: every production, published or proposed, with the
techniques it introduces and uses and the productions it builds on.

    python scripts/skill_tree.py                  # validate; fail if the map is stale
    python scripts/skill_tree.py --write          # validate and rewrite the map
    python scripts/skill_tree.py --website DIR    # also check against the website catalogues
"""

import argparse
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = "sinclair-zx-spectrum"
TREE = ROOT / "platforms" / SYSTEM / "skill-tree.toml"
MAP = ROOT / "platforms" / SYSTEM / "curriculum.md"

KINDS = ["briefing", "teaching", "reference", "game", "demo", "tool", "app"]
STATUSES = ["published", "agreed", "proposal", "retiring"]
BESIDE_KINDS = {"demo", "tool", "app"}
PRODUCTION_FIELDS = {
    "id", "name", "kind", "track", "status", "after", "introduces", "uses",
    "rung", "genre", "evidence", "skills", "proposal", "note",
}
AFTER_FIELDS = {"production", "thread", "why"}
TRACK_FIELDS = {"id", "name", "owner", "note"}
# Catalogue status -> tree statuses it may correspond to.
CATALOGUE_STATUS = {
    "complete": {"published", "retiring"},
    "in-progress": {"published", "retiring"},
    "coming-soon": {"agreed", "retiring"},
}


def load(path=TREE):
    with open(path, "rb") as handle:
        return tomllib.load(handle)


def validate(tree):
    """Return a list of problems; an empty list means the tree is sound."""
    problems = []
    tracks = tree.get("track", [])
    productions = tree.get("production", [])

    track_ids = set()
    for track in tracks:
        extra = set(track) - TRACK_FIELDS
        if extra:
            problems.append(f"track {track.get('id')}: unknown fields {sorted(extra)}")
        if track.get("id") in track_ids:
            problems.append(f"track {track.get('id')}: duplicate id")
        track_ids.add(track.get("id"))

    by_id = {}
    for prod in productions:
        pid = prod.get("id", "<missing id>")
        extra = set(prod) - PRODUCTION_FIELDS
        if extra:
            problems.append(f"{pid}: unknown fields {sorted(extra)}")
        for field in ("id", "name", "kind", "track", "status"):
            if not prod.get(field):
                problems.append(f"{pid}: missing {field}")
        if pid in by_id:
            problems.append(f"{pid}: duplicate id")
        by_id[pid] = prod
        if prod.get("kind") not in KINDS:
            problems.append(f"{pid}: unknown kind {prod.get('kind')!r}")
        if prod.get("status") not in STATUSES:
            problems.append(f"{pid}: unknown status {prod.get('status')!r}")
        if prod.get("track") not in track_ids:
            problems.append(f"{pid}: unknown track {prod.get('track')!r}")
        elif not pid.startswith(prod["track"] + "/"):
            problems.append(f"{pid}: id must start with its track, {prod['track']}/")
        for edge in prod.get("after", []):
            extra = set(edge) - AFTER_FIELDS
            if extra:
                problems.append(f"{pid}: unknown after fields {sorted(extra)}")

    for pid, prod in by_id.items():
        for edge in prod.get("after", []):
            target = edge.get("production")
            if target == pid:
                problems.append(f"{pid}: builds on itself")
            elif target not in by_id:
                problems.append(f"{pid}: builds on unknown production {target!r}")
            elif prod.get("status") == "published" and by_id[target].get("status") != "published":
                problems.append(f"{pid}: published, but builds on {target}, which is {by_id[target].get('status')}")
            elif by_id[target].get("status") == "retiring" and prod.get("status") != "retiring":
                problems.append(f"{pid}: builds on {target}, which is retiring")
        if prod.get("kind") in BESIDE_KINDS and prod.get("status") != "retiring":
            if not any(by_id.get(e.get("production"), {}).get("kind") == "game" for e in prod.get("after", [])):
                problems.append(f"{pid}: a {prod['kind']} sits beside a game, so it must build on one")

    cycle = _find_cycle(by_id)
    if cycle:
        problems.append("cycle: " + " -> ".join(cycle))
        return problems

    for pid, prod in by_id.items():
        available = set()
        for ancestor in _ancestors(pid, by_id):
            available.update(by_id[ancestor].get("introduces", []))
        for technique in prod.get("uses", []):
            if technique not in available:
                problems.append(f"{pid}: uses {technique}, which nothing it builds on introduces")
    return problems


def _find_cycle(by_id):
    state = {}

    def visit(pid, path):
        state[pid] = "open"
        for edge in by_id[pid].get("after", []):
            target = edge.get("production")
            if target not in by_id:
                continue
            if state.get(target) == "open":
                return path + [pid, target]
            if target not in state:
                found = visit(target, path + [pid])
                if found:
                    return found
        state[pid] = "done"
        return None

    for pid in by_id:
        if pid not in state:
            found = visit(pid, [])
            if found:
                return found[found.index(found[-1]):]
    return None


def _ancestors(pid, by_id):
    seen = set()
    stack = [e.get("production") for e in by_id[pid].get("after", [])]
    while stack:
        current = stack.pop()
        if current in seen or current not in by_id:
            continue
        seen.add(current)
        stack.extend(e.get("production") for e in by_id[current].get("after", []))
    return seen


# ------------------------------------------------------------- website catalogues

def read_catalogue(text):
    """Read a website module catalogue: slug, status and route edges per module.

    The catalogues are YAML written in one consistent shape. This reader
    understands that shape only, and raises on anything it does not, so a
    format change fails the check instead of silently passing it.
    """
    modules = []
    current = None
    block = None  # "suggests", "requires" or another list we skip
    edge = None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        body = line.strip()
        if indent == 2 and body.startswith("- "):
            current = {"suggests": [], "requires": []}
            modules.append(current)
            block = edge = None
            body = body[2:]
            indent = 4
        if current is None:
            continue
        if indent == 4:
            key, value = _key_value(body, number)
            block = edge = None
            if key in ("suggests", "requires"):
                if value not in ("", "[]"):
                    raise ValueError(f"line {number}: inline {key} lists are not supported")
                block = key
            elif value == "":
                block = "other"
            else:
                current[key] = value
            continue
        if block in ("suggests", "requires"):
            if indent == 6 and body.startswith("- "):
                item = body[2:]
                if ":" in item and not item.startswith(("'", '"')):
                    key, value = _key_value(item, number)
                    if key != "module":
                        raise ValueError(f"line {number}: expected `module:` to start a route edge")
                    edge = {"module": value}
                else:
                    edge = {"module": _unquote(item)}
                current[block].append(edge)
            elif indent == 8 and edge is not None:
                key, value = _key_value(body, number)
                if key not in ("thread", "why"):
                    raise ValueError(f"line {number}: unknown route edge field {key!r}")
                edge[key] = value
            else:
                raise ValueError(f"line {number}: unexpected line in {block}: {body!r}")
    return modules


def _key_value(body, number):
    match = re.match(r"([A-Za-z_][\w-]*):(?:\s+(.*))?$", body)
    if not match:
        raise ValueError(f"line {number}: expected `key: value`, got {body!r}")
    return match.group(1), _unquote(match.group(2) or "")


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        inner = value[1:-1]
        return inner.replace("''", "'") if value[0] == "'" else inner.replace('\\"', '"')
    return value


def compare_with_website(tree, catalogues):
    """Compare the tree with {track: modules} read from the website catalogues."""
    problems = []
    by_id = {p["id"]: p for p in tree.get("production", [])}
    seen = set()
    for track, modules in catalogues.items():
        for module in modules:
            slug = module.get("slug")
            pid = f"{track}/{slug}"
            seen.add(pid)
            prod = by_id.get(pid)
            status = module.get("status")
            if prod is None:
                problems.append(f"{pid}: in the website catalogue ({status}) but not in the tree")
                continue
            allowed = CATALOGUE_STATUS.get(status)
            if allowed is None:
                problems.append(f"{pid}: unknown catalogue status {status!r}")
            elif prod["status"] not in allowed:
                problems.append(f"{pid}: catalogue says {status}, tree says {prod['status']}")
            if prod["status"] == "published":
                site = {_edge_key(e, track) for e in module["suggests"] + module["requires"]}
                ours = {_edge_key(e, track, tree_edge=True) for e in prod.get("after", [])}
                for missing in sorted(site - ours):
                    problems.append(f"{pid}: website builds on {missing[0]} ({missing[1]}), the tree does not")
                for extra in sorted(ours - site):
                    problems.append(f"{pid}: tree builds on {extra[0]} ({extra[1]}), the website does not")
    for pid, prod in by_id.items():
        if pid in seen or prod["track"] not in catalogues:
            continue
        if prod["status"] == "published":
            problems.append(f"{pid}: published in the tree but missing from the website catalogue")
        elif prod["status"] == "retiring":
            problems.append(f"{pid}: retired from the website; remove it from the tree")
    return problems


def _edge_key(edge, track, tree_edge=False):
    target = edge["production"] if tree_edge else edge["module"]
    if "/" not in target:
        target = f"{track}/{target}"
    return target, edge.get("thread", ""), edge.get("why", "")


def read_website(website):
    catalogues = {}
    folder = Path(website) / "src" / "content" / "modules" / SYSTEM
    for path in sorted(folder.glob("*.yaml")):
        catalogues[path.stem] = read_catalogue(path.read_text(encoding="utf-8"))
    if not catalogues:
        raise FileNotFoundError(f"no Spectrum catalogues under {folder}")
    return catalogues


# ------------------------------------------------------------- the map

STATUS_LABEL = {"published": "Published", "agreed": "Agreed", "proposal": "Proposal", "retiring": "Retiring"}


def render(tree):
    tracks = tree.get("track", [])
    productions = tree.get("production", [])
    by_id = {p["id"]: p for p in productions}
    out = [
        "# ZX Spectrum curriculum map",
        "",
        "<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->",
        "",
        "**Status:** The shape of the curriculum below was agreed on 30 November 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.",
        "",
        "This map is a view of the [skill tree](skill-tree.toml), the single record of every Spectrum track. Games are the spine of each track. A demo, tool or app sits beside the game whose technique it needs. *Builds on* names the earlier productions that help; it never locks anything, because every track can be entered on its own.",
        "",
    ]
    for track in tracks:
        members = [p for p in productions if p["track"] == track["id"]]
        live = [p for p in members if p["status"] != "retiring"]
        retiring = [p for p in members if p["status"] == "retiring"]
        out += [f"## {track['name']}", ""]
        if track.get("note"):
            out += [track["note"], ""]
        if track.get("owner"):
            out += [f"Detail: [{track['owner']}]({track['owner']})", ""]
        if live:
            out += _diagram(live, by_id)
            out += ["| Rung | Production | Kind | Status | Builds on | Introduces |", "|---|---|---|---|---|---|"]
            for prod in live:
                out.append(_row(prod, by_id))
            out.append("")
            notes = [p for p in live if p.get("note") or p.get("genre") or p.get("proposal")]
            if notes:
                out += ["Notes:", ""]
                for prod in notes:
                    out.append(f"- **{prod['name']}**: {_details(prod)}")
                out.append("")
        if retiring:
            names = ", ".join(p["name"] for p in retiring)
            out += [f"Retiring: {names}.", ""]
    out += _technique_index(productions)
    return "\n".join(out).rstrip() + "\n"


def _row(prod, by_id):
    after = ", ".join(by_id[e["production"]]["name"] for e in prod.get("after", []) if e["production"] in by_id)
    introduces = ", ".join(_label(t) for t in prod.get("introduces", []))
    if not introduces and prod.get("skills"):
        introduces = "; ".join(prod["skills"])
    return f"| {prod.get('rung', '')} | {prod['name']} | {prod['kind']} | {STATUS_LABEL[prod['status']]} | {after} | {introduces} |"


def _details(prod):
    parts = []
    if prod.get("genre"):
        parts.append(f"genre: {prod['genre']}")
    if prod.get("evidence"):
        parts.append(f"evidence: {prod['evidence']}")
    text = "; ".join(parts)
    if prod.get("note"):
        text = f"{text}. {prod['note']}" if text else prod["note"]
    if prod.get("proposal"):
        text += f" [Proposal]({prod['proposal']})."
    return text


def _diagram(live, by_id):
    ids = {p["id"] for p in live}
    lines = ["```mermaid", "flowchart TD"]
    for prod in live:
        shape = ("([", "])") if prod["kind"] in BESIDE_KINDS else ("[", "]")
        lines.append(f'  {_node(prod["id"])}{shape[0]}"{prod["name"]}"{shape[1]}')
    for prod in live:
        for edge in prod.get("after", []):
            source = edge["production"]
            if source not in by_id:
                continue
            if source not in ids:
                lines.append(f'  {_node(source)}["{by_id[source]["name"]}"]')
                ids.add(source)
            lines.append(f"  {_node(source)} --> {_node(prod['id'])}")
    lines += ["```", ""]
    return lines


def _node(pid):
    return re.sub(r"[^A-Za-z0-9]", "_", pid)


ACRONYMS = {"z80": "Z80", "z80n": "Z80N", "ay": "AY", "dma": "DMA", "128k": "128K", "mmu": "MMU", "nex": "NEX", "nextbasic": "NextBASIC", "basic": "BASIC", "3d": "3D"}


def _label(technique):
    words = [ACRONYMS.get(word, word) for word in technique.split("-")]
    text = " ".join(words)
    return text[0].upper() + text[1:]


def _technique_index(productions):
    introduced, used = {}, {}
    for prod in productions:
        if prod["status"] == "retiring":
            continue
        for technique in prod.get("introduces", []):
            introduced.setdefault(technique, []).append(prod["name"])
        for technique in prod.get("uses", []):
            used.setdefault(technique, []).append(prod["name"])
    out = ["## Techniques", "", "Where each technique is introduced and which later productions use it.", "",
           "| Technique | Introduced by | Used by |", "|---|---|---|"]
    for technique in sorted(introduced):
        out.append(f"| {_label(technique)} | {', '.join(introduced[technique])} | {', '.join(used.get(technique, []))} |")
    return out + [""]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="rewrite the curriculum map")
    parser.add_argument("--website", help="website checkout to compare with")
    args = parser.parse_args(argv)

    tree = load()
    problems = validate(tree)
    if args.website:
        problems += compare_with_website(tree, read_website(args.website))
    if problems:
        for problem in problems:
            print(f"skill tree: {problem}", file=sys.stderr)
        return 1

    rendered = render(tree)
    if args.write:
        MAP.write_text(rendered, encoding="utf-8")
        print(f"wrote {MAP.relative_to(ROOT)}")
    elif not MAP.exists() or MAP.read_text(encoding="utf-8") != rendered:
        print(f"skill tree: {MAP.relative_to(ROOT)} is stale; run python scripts/skill_tree.py --write", file=sys.stderr)
        return 1
    productions = tree["production"]
    print(f"skill tree: {len(productions)} productions across {len(tree['track'])} tracks; valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
