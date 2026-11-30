import copy
import os
import unittest
from pathlib import Path

import skill_tree as st

GOOD = {
    "track": [{"id": "asm", "name": "Assembly"}],
    "production": [
        {"id": "asm/intro", "name": "Intro", "kind": "teaching", "track": "asm", "status": "published",
         "introduces": ["registers"]},
        {"id": "asm/one", "name": "One", "kind": "game", "track": "asm", "status": "published",
         "introduces": ["sprites"], "uses": ["registers"],
         "after": [{"production": "asm/intro", "thread": "First steps", "why": "learn the registers"}]},
        {"id": "asm/two", "name": "Two", "kind": "game", "track": "asm", "status": "proposal",
         "uses": ["sprites"], "after": [{"production": "asm/one"}]},
        {"id": "asm/editor", "name": "Editor", "kind": "tool", "track": "asm", "status": "proposal",
         "uses": ["sprites"], "after": [{"production": "asm/one"}]},
    ],
}

CATALOGUE = """\
platform: test
modules:
  - number: 0
    slug: intro
    skills:
      - Registers
    status: complete
  - number: 1
    slug: one
    tagline: "A game: with a colon"
    suggests:
      - module: intro
        thread: First steps
        why: learn the registers
    status: complete
"""


def tree_with(change):
    tree = copy.deepcopy(GOOD)
    change(tree)
    return tree


def production(tree, pid):
    return next(p for p in tree["production"] if p["id"] == pid)


class ValidateTests(unittest.TestCase):
    def test_a_sound_tree_has_no_problems(self):
        self.assertEqual(st.validate(GOOD), [])

    def assert_problem(self, tree, fragment):
        problems = st.validate(tree)
        self.assertTrue(any(fragment in p for p in problems), problems)

    def test_a_technique_nothing_earlier_introduces(self):
        tree = tree_with(lambda t: production(t, "asm/two")["uses"].append("scrolling"))
        self.assert_problem(tree, "asm/two: uses scrolling")

    def test_a_technique_introduced_only_by_a_later_production(self):
        def change(t):
            production(t, "asm/one")["uses"].append("parser")
            production(t, "asm/two")["introduces"] = ["parser"]
        self.assert_problem(tree_with(change), "asm/one: uses parser")

    def test_a_production_cannot_rely_on_what_it_introduces(self):
        tree = tree_with(lambda t: production(t, "asm/one")["uses"].append("sprites"))
        self.assert_problem(tree, "asm/one: uses sprites")

    def test_unknown_production_in_after(self):
        tree = tree_with(lambda t: production(t, "asm/two")["after"].append({"production": "asm/ghost"}))
        self.assert_problem(tree, "unknown production 'asm/ghost'")

    def test_cycle(self):
        tree = tree_with(lambda t: production(t, "asm/intro").setdefault("after", []).append({"production": "asm/two"}))
        self.assert_problem(tree, "cycle:")

    def test_duplicate_id(self):
        tree = tree_with(lambda t: t["production"].append(dict(production(t, "asm/two"))))
        self.assert_problem(tree, "asm/two: duplicate id")

    def test_unknown_kind_status_and_track(self):
        def change(t):
            production(t, "asm/two").update(kind="widget", status="maybe")
            production(t, "asm/editor")["track"] = "basic"
        problems = st.validate(tree_with(change))
        for fragment in ("unknown kind 'widget'", "unknown status 'maybe'", "unknown track 'basic'"):
            self.assertTrue(any(fragment in p for p in problems), problems)

    def test_id_must_carry_its_track(self):
        tree = tree_with(lambda t: production(t, "asm/two").update(id="two"))
        self.assert_problem(tree, "id must start with its track")

    def test_a_tool_must_sit_beside_a_game(self):
        tree = tree_with(lambda t: production(t, "asm/editor").update(after=[{"production": "asm/intro"}], uses=[]))
        self.assert_problem(tree, "sits beside a game")

    def test_published_work_cannot_build_on_a_proposal(self):
        tree = tree_with(lambda t: production(t, "asm/two").update(status="published"))
        tree["production"].append({"id": "asm/three", "name": "Three", "kind": "game", "track": "asm",
                                   "status": "published", "after": [{"production": "asm/editor"}]})
        self.assert_problem(tree, "asm/three: published, but builds on asm/editor")

    def test_nothing_new_builds_on_retiring_work(self):
        tree = tree_with(lambda t: production(t, "asm/one").update(status="retiring"))
        self.assert_problem(tree, "asm/two: builds on asm/one, which is retiring")

    def test_unknown_field_is_reported(self):
        tree = tree_with(lambda t: production(t, "asm/two").update(requires=["asm/one"]))
        self.assert_problem(tree, "unknown fields ['requires']")


class WebsiteTests(unittest.TestCase):
    def catalogues(self, text=CATALOGUE):
        return {"asm": st.read_catalogue(text)}

    def test_reader_keeps_slug_status_and_edges(self):
        modules = st.read_catalogue(CATALOGUE)
        self.assertEqual([m["slug"] for m in modules], ["intro", "one"])
        self.assertEqual(modules[1]["tagline"], "A game: with a colon")
        self.assertEqual(modules[1]["suggests"], [{"module": "intro", "thread": "First steps", "why": "learn the registers"}])

    def test_reader_rejects_an_unknown_edge_field(self):
        text = CATALOGUE.replace("        why: learn", "        weight: 2\n        why: learn")
        with self.assertRaises(ValueError):
            st.read_catalogue(text)

    def test_matching_tree_and_catalogue_agree(self):
        self.assertEqual(st.compare_with_website(GOOD, self.catalogues()), [])

    def test_a_changed_edge_is_reported_both_ways(self):
        text = CATALOGUE.replace("why: learn the registers", "why: something else")
        problems = st.compare_with_website(GOOD, self.catalogues(text))
        self.assertTrue(any("website builds on asm/intro" in p for p in problems), problems)
        self.assertTrue(any("tree builds on asm/intro" in p for p in problems), problems)

    def test_a_catalogue_module_missing_from_the_tree(self):
        text = CATALOGUE + "  - number: 2\n    slug: extra\n    status: coming-soon\n"
        problems = st.compare_with_website(GOOD, self.catalogues(text))
        self.assertTrue(any("asm/extra: in the website catalogue" in p for p in problems), problems)

    def test_published_work_missing_from_the_catalogue(self):
        text = CATALOGUE.split("  - number: 1")[0]
        problems = st.compare_with_website(GOOD, self.catalogues(text))
        self.assertTrue(any("asm/one: published in the tree but missing" in p for p in problems), problems)

    def test_status_disagreement(self):
        text = CATALOGUE.replace("    status: complete\n  - number: 1", "    status: coming-soon\n  - number: 1")
        problems = st.compare_with_website(GOOD, self.catalogues(text))
        self.assertTrue(any("asm/intro: catalogue says coming-soon" in p for p in problems), problems)

    def test_a_retired_slot_gone_from_the_website_must_leave_the_tree(self):
        tree = copy.deepcopy(GOOD)
        tree["production"].append({"id": "asm/old", "name": "Old", "kind": "game", "track": "asm", "status": "retiring"})
        problems = st.compare_with_website(tree, self.catalogues())
        self.assertTrue(any("asm/old: retired from the website" in p for p in problems), problems)


class RealTreeTests(unittest.TestCase):
    def test_the_spectrum_tree_is_valid(self):
        self.assertEqual(st.validate(st.load()), [])

    def test_the_committed_map_matches_the_tree(self):
        self.assertEqual(st.MAP.read_text(encoding="utf-8"), st.render(st.load()),
                         "curriculum.md is stale; run python scripts/skill_tree.py --write")

    @unittest.skipUnless(os.environ.get("CODE198X_WEBSITE"), "set CODE198X_WEBSITE to a website checkout")
    def test_the_spectrum_tree_agrees_with_the_website(self):
        website = Path(os.environ["CODE198X_WEBSITE"])
        self.assertEqual(st.compare_with_website(st.load(), st.read_website(website)), [])


if __name__ == "__main__":
    unittest.main()
