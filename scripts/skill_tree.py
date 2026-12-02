"""Validate each system's skill tree and render its curriculum map.

Techniques form the tree: each sits on a family-wide skill branch
(specifications/skill-branches.toml) and names the techniques it builds on.
Productions say which techniques they introduce. What a production needs, and
which productions it follows, comes from those prerequisites.

Every platforms/<system>/skill-tree.toml is a tree; its map is curriculum.md
beside it. With no --system, every tree is checked.

    python scripts/skill_tree.py                  # validate; fail if a map is stale
    python scripts/skill_tree.py --write          # validate and rewrite the maps
    python scripts/skill_tree.py --website DIR    # also check against the website catalogues
    python scripts/skill_tree.py --system nintendo-entertainment-system   # one system only
"""

import argparse
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRANCHES = ROOT / "specifications" / "skill-branches.toml"
PLATFORMS = ROOT / "platforms"


def systems():
    """Every system with a skill tree, by its platforms/ folder name."""
    return sorted(path.parent.name for path in PLATFORMS.glob("*/skill-tree.toml"))


def tree_path(system):
    return PLATFORMS / system / "skill-tree.toml"


def map_path(system):
    return PLATFORMS / system / "curriculum.md"


KINDS = ["briefing", "teaching", "reference", "course", "game", "demo", "tool", "app"]
STATUSES = ["published", "agreed", "proposal", "retiring"]
COMMITTED = {"published", "agreed"}
BESIDE_KINDS = {"demo", "tool", "app"}
PREFERENCE = {"published": 0, "agreed": 1, "proposal": 2}
FIELDS = {
    "system": {"name", "short", "agreed", "acronyms", "models"},
    "branch": {"id", "name", "aliases", "holds"},
    "track": {"id", "name", "owner", "note"},
    "technique": {"id", "branch", "track", "shared_with", "after", "evidence", "note"},
    "production": {"id", "name", "kind", "track", "status", "after", "introduces", "models", "proposal", "note"},
    "after": {"production", "thread", "why"},
}
# Catalogue status -> tree statuses it may correspond to.
CATALOGUE_STATUS = {
    "complete": {"published", "retiring"},
    "in-progress": {"published", "retiring"},
    "coming-soon": {"agreed", "retiring"},
}


def load(path):
    with open(path, "rb") as handle:
        return tomllib.load(handle)


def load_branches(path=BRANCHES):
    return load(path)["branch"]


def load_system(system):
    return load(tree_path(system))


class Analysis:
    """The result of checking a tree: problems, derived links and gaps."""

    def __init__(self):
        self.problems = []
        self.derived = {}  # production -> [(introducer, technique)]
        self.gaps = {}  # production -> [technique]
        self.waiting = []  # demos, tools and apps with no game before them yet
        self.unfed = []  # proposed courses that no production follows yet


def analyse(tree, branches):
    result = Analysis()
    problems = result.problems

    branch_ids, thread_names = set(), set()
    for branch in branches:
        _fields(branch, "branch", problems)
        if branch.get("id") in branch_ids:
            problems.append(f"branch {branch.get('id')}: duplicate id")
        branch_ids.add(branch.get("id"))
        thread_names.add(branch.get("name"))
        thread_names.update(branch.get("aliases", []))

    if "system" in tree:
        _fields(tree["system"], "system", problems, "system")
        if not tree["system"].get("name"):
            problems.append("system: needs a name")
        acronyms = tree["system"].get("acronyms", {})
        if not isinstance(acronyms, dict) or not all(isinstance(k, str) and isinstance(v, str) and v for k, v in acronyms.items()):
            problems.append("system: acronyms must map each word to a label")
    models = tree.get("system", {}).get("models", {})
    if not isinstance(models, dict) or not all(isinstance(k, str) and isinstance(v, str) and v for k, v in models.items()):
        problems.append("system: models must map each model id to a label")
        models = {}

    track_ids = set()
    for track in tree.get("track", []):
        _fields(track, "track", problems)
        if track.get("id") in track_ids:
            problems.append(f"track {track.get('id')}: duplicate id")
        track_ids.add(track.get("id"))

    techniques = {}
    for tech in tree.get("technique", []):
        tid = tech.get("id", "<missing id>")
        _fields(tech, "technique", problems)
        if tid in techniques:
            problems.append(f"technique {tid}: duplicate id")
        techniques[tid] = tech
        if tech.get("branch") not in branch_ids:
            problems.append(f"technique {tid}: unknown branch {tech.get('branch')!r}")
        if tech.get("track") not in track_ids:
            problems.append(f"technique {tid}: unknown track {tech.get('track')!r}")
        for shared in tech.get("shared_with", []):
            if shared not in track_ids:
                problems.append(f"technique {tid}: shared with unknown track {shared!r}")
            elif shared == tech.get("track"):
                problems.append(f"technique {tid}: shared with its own track {shared!r}")
    for tid, tech in techniques.items():
        for prerequisite in tech.get("after", []):
            if prerequisite not in techniques:
                problems.append(f"technique {tid}: builds on unknown technique {prerequisite!r}")
    cycle = _find_cycle({t: tech.get("after", []) for t, tech in techniques.items()})
    if cycle:
        problems.append("technique cycle: " + " -> ".join(cycle))

    productions = {}
    for prod in tree.get("production", []):
        pid = prod.get("id", "<missing id>")
        _fields(prod, "production", problems)
        for field in ("id", "name", "kind", "track", "status"):
            if not prod.get(field):
                problems.append(f"{pid}: missing {field}")
        if pid in productions:
            problems.append(f"{pid}: duplicate id")
        productions[pid] = prod
        if prod.get("kind") not in KINDS:
            problems.append(f"{pid}: unknown kind {prod.get('kind')!r}")
        elif prod["kind"] == "course" and not prod.get("introduces"):
            problems.append(f"{pid}: a course must introduce at least one technique")
        for model in prod.get("models", []):
            if model not in models:
                problems.append(f"{pid}: unknown model {model!r}; the system's models are {', '.join(models) or 'not listed'}")
        if prod.get("status") not in STATUSES:
            problems.append(f"{pid}: unknown status {prod.get('status')!r}")
        if prod.get("track") not in track_ids:
            problems.append(f"{pid}: unknown track {prod.get('track')!r}")
        elif not pid.startswith(prod["track"] + "/"):
            problems.append(f"{pid}: id must start with its track, {prod['track']}/")
        for technique in prod.get("introduces", []):
            if technique not in techniques:
                problems.append(f"{pid}: introduces unknown technique {technique!r}")
            elif prod.get("track") not in _tracks_of(techniques[technique]):
                problems.append(f"{pid}: introduces {technique}, which belongs to the {', '.join(_tracks_of(techniques[technique]))} track")
        for edge in prod.get("after", []):
            _fields(edge, "after", problems, f"{pid} after")
            thread = edge.get("thread")
            if thread is not None and thread not in thread_names:
                problems.append(f"{pid}: thread {thread!r} names no skill branch")

    for pid, prod in productions.items():
        for edge in prod.get("after", []):
            target = edge.get("production")
            if target == pid:
                problems.append(f"{pid}: builds on itself")
            elif target not in productions:
                problems.append(f"{pid}: builds on unknown production {target!r}")
            elif prod.get("status") == "published" and productions[target].get("status") != "published":
                problems.append(f"{pid}: published, but builds on {target}, which is {productions[target].get('status')}")
            elif productions[target].get("status") == "retiring" and prod.get("status") != "retiring":
                problems.append(f"{pid}: builds on {target}, which is retiring")
    if problems:
        return result

    introducers = {}
    for pid, prod in productions.items():
        if prod["status"] == "retiring":
            continue
        for technique in prod.get("introduces", []):
            introducers.setdefault(technique, []).append(pid)
    for technique in introducers:
        # Games assume courses first: among equally settled sources, a course wins.
        introducers[technique].sort(key=lambda p: (PREFERENCE[productions[p]["status"]], productions[p]["kind"] != "course"))

    explicit = {pid: [e["production"] for e in prod.get("after", [])] for pid, prod in productions.items()}
    for pid, prod in productions.items():
        if prod["status"] == "retiring":
            continue
        own = set(prod.get("introduces", []))
        needed = []
        for technique in prod.get("introduces", []):
            for prerequisite in techniques[technique].get("after", []):
                if prerequisite not in own and prerequisite not in needed:
                    needed.append(prerequisite)
        known = _introduced_by(_ancestors(pid, explicit), productions)
        for technique in needed:
            if technique in known:
                continue
            if prod["status"] in COMMITTED:
                problems.append(f"{pid}: needs {technique}, which nothing it builds on introduces")
                continue
            source = next((q for q in introducers.get(technique, []) if q != pid), None)
            if source is None:
                result.gaps.setdefault(pid, []).append(technique)
            else:
                result.derived.setdefault(pid, []).append((source, technique))

    links = {pid: list(targets) for pid, targets in explicit.items()}
    for pid, derived in result.derived.items():
        for source, _ in derived:
            if source not in links[pid]:
                links[pid].append(source)
    cycle = _find_cycle(links)
    if cycle:
        problems.append("production cycle: " + " -> ".join(cycle))
        return result

    followers = {}
    for pid, targets in links.items():
        for target in targets:
            followers.setdefault(target, []).append(pid)
    for pid, prod in productions.items():
        if prod["kind"] != "course" or prod["status"] == "retiring":
            continue
        fed = [f for f in followers.get(pid, []) if productions[f]["status"] != "retiring"]
        if prod["status"] in COMMITTED:
            if not any(productions[f]["status"] in COMMITTED and pid in explicit[f] for f in fed):
                problems.append(f"{pid}: a course feeds a game, demo or tool, so a published or agreed production must follow it")
        elif not fed:
            result.unfed.append(pid)

    for pid, prod in productions.items():
        if prod["kind"] not in BESIDE_KINDS or prod["status"] == "retiring":
            continue
        if not any(productions[a]["kind"] == "game" for a in _ancestors(pid, links)):
            if prod["status"] in COMMITTED:
                problems.append(f"{pid}: a {prod['kind']} sits beside a game, so it must follow one")
            else:
                result.waiting.append(pid)
    return result


def _tracks_of(tech):
    """A technique's own track, then any track that shares it as a foundation."""
    return [tech.get("track")] + list(tech.get("shared_with", []))


def validate(tree, branches=None):
    return analyse(tree, load_branches() if branches is None else branches).problems


def _fields(entry, kind, problems, label=None):
    extra = set(entry) - FIELDS[kind]
    if extra:
        problems.append(f"{label or kind + ' ' + str(entry.get('id'))}: unknown fields {sorted(extra)}")


def _find_cycle(graph):
    state = {}

    def visit(node, path):
        state[node] = "open"
        for target in graph.get(node, []):
            if target not in graph:
                continue
            if state.get(target) == "open":
                return path + [node, target]
            if target not in state:
                found = visit(target, path + [node])
                if found:
                    return found
        state[node] = "done"
        return None

    for node in graph:
        if node not in state:
            found = visit(node, [])
            if found:
                return found[found.index(found[-1]):]
    return None


def _ancestors(pid, links):
    seen, stack = set(), list(links.get(pid, []))
    while stack:
        current = stack.pop()
        if current in seen or current not in links:
            continue
        seen.add(current)
        stack.extend(links[current])
    return seen


def _introduced_by(pids, productions):
    found = set()
    for pid in pids:
        found.update(productions[pid].get("introduces", []))
    return found


# ------------------------------------------------------------- website catalogues

def read_catalogue(text):
    """Read a website module catalogue: slug, status and route edges per module.

    The catalogues are YAML written in one consistent shape. This reader
    understands that shape only, and raises on anything it does not, so a
    format change fails the check instead of silently passing it.
    """
    modules = []
    current = None
    block = None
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
            pid = f"{track}/{module.get('slug')}"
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


def read_website(website, system):
    catalogues = {}
    folder = Path(website) / "src" / "content" / "modules" / system
    for path in sorted(folder.glob("*.yaml")):
        catalogues[path.stem] = read_catalogue(path.read_text(encoding="utf-8"))
    if not catalogues:
        raise FileNotFoundError(f"no {system} catalogues under {folder}")
    return catalogues


# ------------------------------------------------------------- the map

STATUS_LABEL = {"published": "Published", "agreed": "Agreed", "proposal": "Proposal", "retiring": "Retiring"}
# Family-wide labels for technique-id words. A tree adds its own system's
# words in [system.acronyms], and a tree's entry wins on conflict.
ACRONYMS = {
    "dma": "DMA", "basic": "BASIC", "3d": "3D", "rom": "ROM", "cpu": "CPU", "fpu": "FPU", "os": "OS",
    "dos": "DOS", "gui": "GUI", "sd": "SD", "irq": "IRQ", "nmi": "NMI", "bcd": "BCD",
    "pal": "PAL", "ntsc": "NTSC",
}


def acronyms_for(tree):
    """The family-wide labels, overlaid with the tree's own."""
    return {**ACRONYMS, **tree.get("system", {}).get("acronyms", {})}


def render(tree, branches, analysis):
    tracks = tree.get("track", [])
    techniques = tree.get("technique", [])
    productions = [p for p in tree.get("production", [])]
    by_id = {p["id"]: p for p in productions}
    taught = {}
    for prod in productions:
        if prod["status"] != "retiring":
            for technique in prod.get("introduces", []):
                taught.setdefault(technique, []).append(prod["name"])
    track_names = {t["id"]: t["name"] for t in tracks}
    system = tree.get("system", {})
    acr = acronyms_for(tree)
    name = system.get("name", "System")
    short = system.get("short", name)
    if system.get("agreed"):
        status = f"**Status:** The shape of the curriculum below was agreed on {system['agreed']}. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site."
    else:
        status = "**Status:** Draft. The shape of the curriculum below awaits the owner's agreement. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site."

    out = [
        f"# {name} curriculum map",
        "",
        "<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->",
        "",
        status,
        "",
        f"This map is a view of the {short} [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.",
        "",
        "## Skill branches",
        "",
    ]
    for branch in branches:
        members = [t for t in techniques if t["branch"] == branch["id"]]
        if not members:
            continue
        open_count = sum(1 for t in members if t["id"] not in taught)
        out += [f"### {branch['name']}", "", branch.get("holds", ""), "",
                f"{len(members)} techniques, {open_count} open.", "",
                "| Technique | Track | Builds on | Taught in |", "|---|---|---|---|"]
        for tech in _topological(members):
            builds = ", ".join(_label(p, acr) for p in tech.get("after", []))
            where = ", ".join(taught.get(tech["id"], [])) or "*open slot*"
            name = _label(tech["id"], acr)
            if tech.get("evidence"):
                name += f" ({tech['evidence']})"
            out.append(f"| {name} | {', '.join(track_names[t] for t in _tracks_of(tech))} | {builds} | {where} |")
        out.append("")

    out += ["## Tracks", ""]
    for track in tracks:
        members = [p for p in productions if p["track"] == track["id"]]
        live = [p for p in members if p["status"] != "retiring"]
        retiring = [p for p in members if p["status"] == "retiring"]
        out += [f"### {track['name']}", ""]
        if track.get("note"):
            out += [track["note"], ""]
        if track.get("owner"):
            out += [f"Detail: [{track['owner']}]({track['owner']})", ""]
        if live:
            out += _diagram(live, by_id, analysis)
            out += ["| Production | Kind | Status | Branches | Follows | Introduces |", "|---|---|---|---|---|---|"]
            for prod in live:
                out.append(_row(prod, by_id, tree, branches, analysis))
            out.append("")
            notes = [p for p in live if p.get("note") or p.get("proposal") or p.get("models")]
            if notes:
                out += ["Notes:", ""]
                model_names = system.get("models", {})
                for prod in notes:
                    text = prod.get("note", "")
                    if prod.get("models"):
                        text += f" Runs on: {', '.join(model_names[m] for m in prod['models'])}."
                    if prod.get("proposal"):
                        text += f" [Proposal]({prod['proposal']})."
                    out.append(f"- **{prod['name']}**: {text.strip()}")
                out.append("")
        if retiring:
            out += [f"Retiring: {', '.join(p['name'] for p in retiring)}.", ""]

    out += ["## Gaps in proposals", "",
            "Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.", ""]
    if analysis.gaps or analysis.waiting or analysis.unfed:
        for pid, missing in analysis.gaps.items():
            out.append(f"- **{by_id[pid]['name']}** needs {', '.join(_label(t, acr) for t in missing)}.")
        for pid in analysis.waiting:
            out.append(f"- **{by_id[pid]['name']}** waits for a game to sit beside.")
        for pid in analysis.unfed:
            out.append(f"- **{by_id[pid]['name']}** waits for a production to feed.")
    else:
        out.append("None.")
    return "\n".join(out).rstrip() + "\n"


def _row(prod, by_id, tree, branches, analysis):
    techniques = {t["id"]: t for t in tree.get("technique", [])}
    branch_names = {b["id"]: b["name"] for b in branches}
    on = []
    for technique in prod.get("introduces", []):
        name = branch_names[techniques[technique]["branch"]]
        if name not in on:
            on.append(name)
    follows = [by_id[e["production"]]["name"] for e in prod.get("after", [])]
    for source, _ in analysis.derived.get(prod["id"], []):
        name = f"{by_id[source]['name']} (derived)"
        if name not in follows:
            follows.append(name)
    acr = acronyms_for(tree)
    introduces = ", ".join(_label(t, acr) for t in prod.get("introduces", []))
    return f"| {prod['name']} | {prod['kind']} | {STATUS_LABEL[prod['status']]} | {', '.join(on)} | {', '.join(follows)} | {introduces} |"


def _diagram(live, by_id, analysis):
    ids = {p["id"] for p in live}
    lines = ["```mermaid", "flowchart TD"]
    for prod in live:
        shape = ("([", "])") if prod["kind"] in BESIDE_KINDS else ("[[", "]]") if prod["kind"] == "course" else ("[", "]")
        lines.append(f'  {_node(prod["id"])}{shape[0]}"{prod["name"]}"{shape[1]}')
    edges = []
    for prod in live:
        for edge in prod.get("after", []):
            edges.append((edge["production"], prod["id"], "-->"))
        for source, _ in analysis.derived.get(prod["id"], []):
            edges.append((source, prod["id"], "-.->"))
    drawn = set()
    for source, target, arrow in edges:
        if (source, target) in drawn or source not in by_id:
            continue
        drawn.add((source, target))
        if source not in ids:
            lines.append(f'  {_node(source)}["{by_id[source]["name"]}"]')
            ids.add(source)
        lines.append(f"  {_node(source)} {arrow} {_node(target)}")
    return lines + ["```", ""]


def _topological(members):
    ids = {t["id"] for t in members}
    order, placed = [], set()
    remaining = list(members)
    while remaining:
        progressed = False
        for tech in list(remaining):
            if all(p in placed or p not in ids for p in tech.get("after", [])):
                order.append(tech)
                placed.add(tech["id"])
                remaining.remove(tech)
                progressed = True
        if not progressed:
            order.extend(remaining)
            break
    return order


def _node(pid):
    return re.sub(r"[^A-Za-z0-9]", "_", pid)


def _label(technique, acronyms=ACRONYMS):
    words = [acronyms.get(word, word) for word in technique.split("-")]
    text = " ".join(words)
    return text[0].upper() + text[1:]


def check(system, write=False, website=None):
    """Validate one system's tree and its map. Returns an exit status."""
    tree, branches = load_system(system), load_branches()
    analysis = analyse(tree, branches)
    problems = list(analysis.problems)
    if website:
        problems += compare_with_website(tree, read_website(website, system))
    if problems:
        for problem in problems:
            print(f"skill tree ({system}): {problem}", file=sys.stderr)
        return 1

    rendered = render(tree, branches, analysis)
    path = map_path(system)
    if write:
        path.write_text(rendered, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    elif not path.exists() or path.read_text(encoding="utf-8") != rendered:
        print(f"skill tree ({system}): {path.relative_to(ROOT)} is stale; run python scripts/skill_tree.py --write", file=sys.stderr)
        return 1
    open_slots = len({t["id"] for t in tree["technique"]} - {x for p in tree["production"] if p["status"] != "retiring" for x in p.get("introduces", [])})
    print(f"skill tree ({system}): {len(tree['technique'])} techniques ({open_slots} open), {len(tree['production'])} productions; valid")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="rewrite the curriculum maps")
    parser.add_argument("--website", help="website checkout to compare with")
    parser.add_argument("--system", action="append", choices=systems(),
                        help="check only this system (repeatable); default: every system with a tree")
    args = parser.parse_args(argv)
    chosen = args.system or systems()
    if not chosen:
        print("skill tree: no platforms/*/skill-tree.toml found", file=sys.stderr)
        return 1
    return max(check(system, args.write, args.website) for system in chosen)


if __name__ == "__main__":
    sys.exit(main())
