# Record the Spectrum curriculum as a skill tree

The owner settled the shape of the whole Spectrum curriculum on 30 November 2026 and chose to record it as one skill tree. The tree replaces the competing lists: the website's hidden "coming soon" slots, the assembly ladder's rung tables, and the lineup in docs#324. This branch stacks on docs#323, which owns the post-period coverage.

## Decisions to record

- **Tracks:** a machine briefing, Sinclair BASIC, Z80 assembly, post-period enhancements folded into classic work, and a full Spectrum Next track (NextBASIC games, then Z80N).
- **Machine briefing:** the five published units are the shared starting point, linked from every track. The old 16-unit assembly "Meet the Machine" is mined for experiments and then retired with redirects.
- **BASIC:** closed at Meet BASIC and the 15 published games. The polish pass and Signwriter remain. The ten hidden BASIC slots are retired.
- **Assembly:** every technique the old ladder lists stays; its rung order and genres do not. The suggested rebuilds of BASIC games are withdrawn, so every new game is original. The flooded-complex game in docs#324 is a candidate for the world-data techniques. The ten hidden assembly titles are retired.
- **Skill branches organise the tree.** Nine branches run across every Spectrum track: Moving in real time, Drawing the screen, Reading a world, Where the data lives, Rules and their order, Minds, Sound, Timing, and Beyond the machine. They grow from the website's existing threads; "Reading a board" and "Reading hidden information" merge into "Reading a world". Each technique sits on one branch and names the techniques it builds on.
- **Productions say only what they introduce.** What a production needs, and which productions it follows, is derived from its techniques' prerequisites. A technique no production teaches yet is an open slot on its branch; new games are designed to fill slots, good games first.
- **Games are the spine.** A demo, tool or app sits beside a game whose technique it needs, as an extra finished production. Eight by One (docs#310) is one; it may be built before the games it follows.
- **Networking** is a branch with more than one production; Rachel is one candidate.
- **Apps** get a finished-production standard next to games, demos and tools.

## Tasks

1. **Shared branches.** Write the fourteen family-wide branches to `specifications/skill-branches.toml`. Check: every branch has an id, a name and what it holds; the validator loads them.
2. **Tree data.** Write `platforms/sinclair-zx-spectrum/skill-tree.toml`: techniques with branch, track, prerequisites and evidence flags; productions with kind, track, status and the techniques they introduce. Published entries copy the website catalogue's `suggests` as `after`, with the same threads and reasons. Check: the validator loads it.
3. **Validator and views.** Write `scripts/skill_tree.py` (standard library only; `tomllib`) to validate the tree and render `platforms/sinclair-zx-spectrum/curriculum.md`. Validation fails on unknown or duplicate ids, unknown branches, kinds, tracks or statuses, technique and production cycles, threads that name no branch, and published or agreed work that does not follow what its techniques need. For proposals it derives links from prerequisites and reports gaps. Check: `scripts/test_skill_tree.py` covers each failure with a deliberately broken tree, validates the real tree, and fails when the committed map differs from a fresh render. The Queues unit-test step runs it; it needs no website.
4. **Agreement with the website.** With `--website`, compare published productions with the Spectrum catalogues: the same modules, `suggests` edges, threads and reasons. Check: fixture tests fail on a missing module, a changed edge and a status mismatch. `skill-tree.yml` runs the comparison only when a change touches a skill tree, and daily for drift, so website edits never turn unrelated docs pull requests red.
5. **Ladder.** Rewrite `platforms/sinclair-zx-spectrum/assembly/ladder.md`, renamed `track.md`, as a guide to growing the assembly track from open slots, keeping its directions, post-period coverage and open questions. Check: links resolve.
6. **Charter.** In `PROJECT.md`: record the decisions in Current work, replace the sentences they contradict, add **What makes a finished app**, and say that demos, tools and apps sit beside games. Check: no remaining sentence contradicts the tree.
7. **Specification.** Add the skill-tree rules and the machine/language split section, which the website's `machine.yaml` already cites, to `specifications/curriculum.md`. Check: the anchors exist.
8. **Indexes.** Add the map to `README.md` and `platforms/README.md`.
9. **Website link.** website#1453 adds the missing route from Meteor Storm to Meet Assembly that the tree's check found. Check: the website comparison passes against that branch.

## Website follow-up (separate PRs, after this one is agreed)

1. Remove the 20 hidden "coming soon" Spectrum slots from `basic.yaml` and `assembly.yaml`.
2. Link the machine briefing from the Spectrum system page and both track pages, mark it complete, and give `/systems/sinclair-zx-spectrum/machine/` a page.
3. Mine the old assembly "Meet the Machine" units for experiments worth keeping, then retire the module with redirects.
4. Later: render the tree on the site from published productions only.

## Not in this PR

- docs#324's own fixes (its brief stays a rung 7 proposal; its lineup section is superseded).
- Briefs for any new rung. Each rung is still agreed one at a time.
