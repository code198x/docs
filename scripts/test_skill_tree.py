import copy
import os
import unittest
from pathlib import Path

import skill_tree as st

BRANCHES = [
    {"id": "drawing", "name": "Drawing the screen"},
    {"id": "data", "name": "Where the data lives", "aliases": ["Old thread"]},
    {"id": "sound", "name": "Sound"},
]

GOOD = {
    "track": [{"id": "asm", "name": "Assembly"}],
    "technique": [
        {"id": "registers", "branch": "data", "track": "asm"},
        {"id": "sprites", "branch": "drawing", "track": "asm", "after": ["registers"]},
        {"id": "masks", "branch": "drawing", "track": "asm", "after": ["sprites"]},
        {"id": "tunes", "branch": "sound", "track": "asm", "after": ["registers"]},
        {"id": "editor", "branch": "sound", "track": "asm", "after": ["tunes"]},
        {"id": "scrolling", "branch": "drawing", "track": "asm", "after": ["masks"]},
    ],
    "production": [
        {"id": "asm/intro", "name": "Intro", "kind": "teaching", "track": "asm", "status": "published",
         "introduces": ["registers"]},
        {"id": "asm/one", "name": "One", "kind": "game", "track": "asm", "status": "published",
         "introduces": ["sprites"],
         "after": [{"production": "asm/intro", "thread": "Where the data lives", "why": "learn the registers"}]},
        {"id": "asm/two", "name": "Two", "kind": "game", "track": "asm", "status": "proposal",
         "introduces": ["masks", "tunes"]},
        {"id": "asm/tool", "name": "Tool", "kind": "tool", "track": "asm", "status": "proposal",
         "introduces": ["editor"]},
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
        thread: Where the data lives
        why: learn the registers
    status: complete
"""


def tree_with(change):
    tree = copy.deepcopy(GOOD)
    change(tree)
    return tree


def item(tree, kind, ident):
    return next(entry for entry in tree[kind] if entry["id"] == ident)


class AnalyseTests(unittest.TestCase):
    def analyse(self, tree):
        return st.analyse(tree, BRANCHES)

    def assert_problem(self, tree, fragment):
        problems = self.analyse(tree).problems
        self.assertTrue(any(fragment in p for p in problems), problems)

    def test_a_sound_tree_has_no_problems(self):
        self.assertEqual(self.analyse(GOOD).problems, [])

    def test_a_proposal_follows_the_productions_that_teach_its_prerequisites(self):
        analysis = self.analyse(GOOD)
        self.assertEqual(sorted(analysis.derived["asm/two"]), [("asm/intro", "registers"), ("asm/one", "sprites")])
        self.assertEqual(analysis.derived["asm/tool"], [("asm/two", "tunes")])
        self.assertEqual(analysis.gaps, {})

    def test_a_prerequisite_nothing_teaches_is_a_gap(self):
        tree = tree_with(lambda t: item(t, "production", "asm/two").update(introduces=["scrolling"]))
        self.assertEqual(self.analyse(tree).gaps, {"asm/two": ["masks"], "asm/tool": ["tunes"]})

    def test_a_tool_with_no_game_before_it_waits(self):
        def change(t):
            item(t, "production", "asm/one")["kind"] = "teaching"
            item(t, "production", "asm/two")["kind"] = "demo"
        self.assertIn("asm/tool", self.analyse(tree_with(change)).waiting)

    def test_a_tool_that_follows_a_game_through_another_production_does_not_wait(self):
        tree = tree_with(lambda t: item(t, "production", "asm/two").update(kind="demo"))
        self.assertEqual(self.analyse(tree).waiting, [])

    def test_published_work_must_follow_what_it_needs(self):
        tree = tree_with(lambda t: item(t, "production", "asm/one").pop("after"))
        self.assert_problem(tree, "asm/one: needs registers, which nothing it builds on introduces")

    def test_agreed_work_is_held_to_the_same_rule(self):
        tree = tree_with(lambda t: item(t, "production", "asm/two").update(status="agreed"))
        self.assert_problem(tree, "asm/two: needs sprites")

    def test_a_committed_tool_must_follow_a_game(self):
        def change(t):
            item(t, "production", "asm/one")["kind"] = "teaching"
            item(t, "production", "asm/two").update(kind="demo", status="agreed", after=[{"production": "asm/one"}])
            item(t, "production", "asm/tool").update(status="agreed", after=[{"production": "asm/two"}])
        self.assert_problem(tree_with(change), "asm/tool: a tool sits beside a game")

    def test_technique_cycle(self):
        tree = tree_with(lambda t: item(t, "technique", "registers").update(after=["masks"]))
        self.assert_problem(tree, "technique cycle")

    def test_production_cycle_through_derived_links(self):
        def change(t):
            t["technique"].append({"id": "loop-a", "branch": "data", "track": "asm", "after": ["loop-b"]})
            t["technique"].append({"id": "loop-b", "branch": "data", "track": "asm"})
            t["technique"].append({"id": "loop-c", "branch": "data", "track": "asm", "after": ["loop-d"]})
            t["technique"].append({"id": "loop-d", "branch": "data", "track": "asm"})
            t["production"].append({"id": "asm/p", "name": "P", "kind": "game", "track": "asm", "status": "proposal",
                                    "introduces": ["loop-a", "loop-d"]})
            t["production"].append({"id": "asm/q", "name": "Q", "kind": "game", "track": "asm", "status": "proposal",
                                    "introduces": ["loop-b", "loop-c"]})
        self.assert_problem(tree_with(change), "production cycle")

    def test_unknown_references(self):
        def change(t):
            item(t, "technique", "masks")["after"].append("ghost")
            item(t, "technique", "tunes")["branch"] = "colour"
            item(t, "production", "asm/two")["introduces"].append("phantom")
        problems = self.analyse(tree_with(change)).problems
        for fragment in ("unknown technique 'ghost'", "unknown branch 'colour'", "unknown technique 'phantom'"):
            self.assertTrue(any(fragment in p for p in problems), problems)

    def test_a_thread_must_name_a_branch_or_alias(self):
        tree = tree_with(lambda t: item(t, "production", "asm/one")["after"][0].update(thread="Nowhere"))
        self.assert_problem(tree, "thread 'Nowhere' names no skill branch")
        aliased = tree_with(lambda t: item(t, "production", "asm/one")["after"][0].update(thread="Old thread"))
        self.assertEqual(self.analyse(aliased).problems, [])

    def test_a_production_introduces_only_its_own_tracks_techniques(self):
        def change(t):
            t["track"].append({"id": "bas", "name": "BASIC"})
            t["production"].append({"id": "bas/x", "name": "X", "kind": "game", "track": "bas", "status": "proposal",
                                    "introduces": ["registers"]})
        self.assert_problem(tree_with(change), "belongs to the asm track")

    def test_a_shared_technique_can_be_introduced_by_either_track(self):
        def change(t):
            t["track"].append({"id": "next", "name": "Next"})
            item(t, "technique", "registers")["shared_with"] = ["next"]
            t["technique"].append({"id": "copper", "branch": "drawing", "track": "next", "after": ["registers"]})
            t["production"].append({"id": "next/meet", "name": "Meet", "kind": "teaching", "track": "next",
                                    "status": "published", "introduces": ["registers"]})
            t["production"].append({"id": "next/game", "name": "Game", "kind": "game", "track": "next",
                                    "status": "agreed", "introduces": ["copper"],
                                    "after": [{"production": "asm/intro", "thread": "Where the data lives",
                                               "why": "learn the registers"}]})
        shared = tree_with(change)
        self.assertEqual(self.analyse(shared).problems, [])

        def through_the_other_entry(t):
            change(t)
            item(t, "production", "next/game")["after"][0]["production"] = "next/meet"
        self.assertEqual(self.analyse(tree_with(through_the_other_entry)).problems, [])

        def unshared(t):
            change(t)
            del item(t, "technique", "registers")["shared_with"]
        self.assert_problem(tree_with(unshared), "belongs to the asm track")

    def test_a_technique_is_shared_only_with_other_known_tracks(self):
        self.assert_problem(tree_with(lambda t: item(t, "technique", "registers").update(shared_with=["nowhere"])),
                            "shared with unknown track 'nowhere'")
        self.assert_problem(tree_with(lambda t: item(t, "technique", "registers").update(shared_with=["asm"])),
                            "shared with its own track 'asm'")

    def test_duplicates_kinds_statuses_and_ids(self):
        def change(t):
            t["production"].append(dict(item(t, "production", "asm/two")))
            item(t, "production", "asm/tool").update(kind="widget", status="maybe")
            item(t, "production", "asm/one")["id"] = "one"
        problems = self.analyse(tree_with(change)).problems
        for fragment in ("asm/two: duplicate id", "unknown kind 'widget'", "unknown status 'maybe'", "id must start with its track"):
            self.assertTrue(any(fragment in p for p in problems), problems)

    def test_published_work_cannot_build_on_a_proposal(self):
        tree = tree_with(lambda t: item(t, "production", "asm/one")["after"].append({"production": "asm/two"}))
        self.assert_problem(tree, "asm/one: published, but builds on asm/two")

    def test_nothing_new_builds_on_retiring_work(self):
        tree = tree_with(lambda t: item(t, "production", "asm/two").update(after=[{"production": "asm/old"}]))
        tree["production"].append({"id": "asm/old", "name": "Old", "kind": "game", "track": "asm", "status": "retiring"})
        self.assert_problem(tree, "asm/two: builds on asm/old, which is retiring")

    def test_unknown_fields_are_reported(self):
        tree = tree_with(lambda t: item(t, "production", "asm/two").update(uses=["sprites"]))
        self.assert_problem(tree, "unknown fields ['uses']")


class SystemTests(unittest.TestCase):
    def test_an_unknown_system_field_is_reported(self):
        tree = tree_with(lambda t: t.update(system={"name": "Test", "colour": "red"}))
        self.assertTrue(any("system: unknown fields ['colour']" in p for p in st.analyse(tree, BRANCHES).problems))

    def test_a_system_needs_a_name(self):
        tree = tree_with(lambda t: t.update(system={"short": "Test"}))
        self.assertIn("system: needs a name", st.analyse(tree, BRANCHES).problems)

    def render(self, system):
        tree = tree_with(lambda t: t.update(system=system))
        return st.render(tree, BRANCHES, st.analyse(tree, BRANCHES))

    def test_the_map_is_titled_and_introduced_by_the_system(self):
        text = self.render({"name": "Nintendo Entertainment System", "short": "NES"})
        self.assertTrue(text.startswith("# Nintendo Entertainment System curriculum map\n"))
        self.assertIn("This map is a view of the NES [skill tree]", text)

    def test_an_unagreed_tree_renders_as_a_draft(self):
        self.assertIn("**Status:** Draft.", self.render({"name": "Test"}))

    def test_a_tree_labels_its_own_words(self):
        text = self.render({"name": "Test", "acronyms": {"sprites": "SPRITES"}})
        self.assertIn("| SPRITES |", text)

    def test_a_tree_label_wins_over_the_family_list(self):
        tree = tree_with(lambda t: t.update(system={"name": "Test", "acronyms": {"dma": "Dma!"}}))
        self.assertEqual(st._label("dma-transfer", st.acronyms_for(tree)), "Dma! transfer")
        self.assertEqual(st._label("dma-transfer"), "DMA transfer")

    def test_acronyms_must_map_words_to_labels(self):
        tree = tree_with(lambda t: t.update(system={"name": "Test", "acronyms": {"dma": 3}}))
        self.assertIn("system: acronyms must map each word to a label", st.analyse(tree, BRANCHES).problems)

    def test_an_agreed_tree_states_its_date(self):
        text = self.render({"name": "Test", "agreed": "1 December 2026"})
        self.assertIn("was agreed on 1 December 2026.", text)
        self.assertNotIn("Draft.", text)


class CourseTests(unittest.TestCase):
    def analyse(self, tree):
        return st.analyse(tree, BRANCHES)

    def course(self, **fields):
        entry = {"id": "asm/course", "name": "Masks course", "kind": "course", "track": "asm", "status": "proposal"}
        entry.update(fields)
        return entry

    def test_a_course_must_introduce_a_technique(self):
        tree = tree_with(lambda t: t["production"].append(self.course(introduces=[])))
        self.assertIn("asm/course: a course must introduce at least one technique", self.analyse(tree).problems)

    def test_an_agreed_course_that_feeds_nothing_is_a_problem(self):
        def change(t):
            item(t, "production", "asm/two")["introduces"] = ["tunes"]
            t["production"].append(self.course(status="agreed", introduces=["masks"], after=[{"production": "asm/one"}]))
        problems = self.analyse(tree_with(change)).problems
        self.assertTrue(any(p.startswith("asm/course: a course feeds a game") for p in problems), problems)

    def test_an_agreed_course_followed_by_an_agreed_game_is_sound(self):
        def change(t):
            item(t, "production", "asm/two").update(status="agreed", introduces=["scrolling"], after=[{"production": "asm/course"}])
            t["production"].append(self.course(status="agreed", introduces=["masks"], after=[{"production": "asm/one"}]))
        self.assertEqual(self.analyse(tree_with(change)).problems, [])

    def test_a_proposed_course_that_feeds_nothing_waits(self):
        tree = tree_with(lambda t: t["production"].append(self.course(introduces=["scrolling"])))
        analysis = self.analyse(tree)
        self.assertEqual(analysis.problems, [])
        self.assertEqual(analysis.unfed, ["asm/course"])
        self.assertIn("- **Masks course** waits for a production to feed.", st.render(tree, BRANCHES, analysis))

    def test_a_game_assumes_a_course_before_an_equally_settled_game(self):
        def change(t):
            t["production"].append(self.course(introduces=["masks"]))
            t["production"].append({"id": "asm/three", "name": "Three", "kind": "game", "track": "asm",
                                    "status": "proposal", "introduces": ["scrolling"]})
        analysis = self.analyse(tree_with(change))
        self.assertIn(("asm/course", "masks"), analysis.derived["asm/three"])
        self.assertNotIn(("asm/two", "masks"), analysis.derived["asm/three"])
        self.assertEqual(analysis.unfed, [])

    def test_a_course_has_its_own_shape_on_the_map(self):
        tree = tree_with(lambda t: t["production"].append(self.course(introduces=["scrolling"])))
        self.assertIn('asm_course[["Masks course"]]', st.render(tree, BRANCHES, self.analyse(tree)))


class ModelTests(unittest.TestCase):
    def tree(self, models, system_models={"48k": "48K", "pentagon-128": "Pentagon 128"}):
        def change(t):
            t["system"] = {"name": "Test", "models": system_models}
            item(t, "production", "asm/one")["models"] = models
        return tree_with(change)

    def test_a_known_model_is_accepted_and_shown(self):
        tree = self.tree(["48k", "pentagon-128"])
        analysis = st.analyse(tree, BRANCHES)
        self.assertEqual(analysis.problems, [])
        self.assertIn("- **One**: Runs on: 48K, Pentagon 128.", st.render(tree, BRANCHES, analysis))

    def test_an_unknown_model_is_rejected(self):
        problems = st.analyse(self.tree(["128k"]), BRANCHES).problems
        self.assertTrue(any(p.startswith("asm/one: unknown model '128k'") for p in problems), problems)

    def test_a_model_needs_the_system_to_list_its_models(self):
        tree = tree_with(lambda t: item(t, "production", "asm/one").update(models=["48k"]))
        self.assertTrue(any("unknown model '48k'; the system's models are not listed" in p
                            for p in st.analyse(tree, BRANCHES).problems))

    def test_system_models_must_map_ids_to_labels(self):
        problems = st.analyse(self.tree([], system_models=["48k"]), BRANCHES).problems
        self.assertIn("system: models must map each model id to a label", problems)


class WebsiteTests(unittest.TestCase):
    def catalogues(self, text=CATALOGUE):
        return {"asm": st.read_catalogue(text)}

    def test_reader_keeps_slug_status_and_edges(self):
        modules = st.read_catalogue(CATALOGUE)
        self.assertEqual([m["slug"] for m in modules], ["intro", "one"])
        self.assertEqual(modules[1]["tagline"], "A game: with a colon")
        self.assertEqual(modules[1]["suggests"], [{"module": "intro", "thread": "Where the data lives", "why": "learn the registers"}])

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
    def test_every_system_tree_is_found(self):
        self.assertIn("sinclair-zx-spectrum", st.systems())

    def test_every_tree_is_valid_and_names_its_system(self):
        for system in st.systems():
            with self.subTest(system=system):
                tree = st.load_system(system)
                self.assertEqual(st.validate(tree), [])
                self.assertTrue(tree.get("system", {}).get("name"), f"{system}: add a [system] table with a name")

    def test_every_committed_map_matches_its_tree(self):
        branches = st.load_branches()
        for system in st.systems():
            with self.subTest(system=system):
                tree = st.load_system(system)
                self.assertEqual(st.map_path(system).read_text(encoding="utf-8"),
                                 st.render(tree, branches, st.analyse(tree, branches)),
                                 f"{system}/curriculum.md is stale; run python scripts/skill_tree.py --write")

    @unittest.skipUnless(os.environ.get("CODE198X_WEBSITE"), "set CODE198X_WEBSITE to a website checkout")
    def test_every_tree_agrees_with_the_website(self):
        website = Path(os.environ["CODE198X_WEBSITE"])
        for system in st.systems():
            with self.subTest(system=system):
                self.assertEqual(st.compare_with_website(st.load_system(system), st.read_website(website, system)), [])


if __name__ == "__main__":
    unittest.main()
