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

1. **Tree data.** Write `platforms/sinclair-zx-spectrum/skill-tree.toml`: techniques, and productions with kind, track, status, the techniques each introduces and uses, the earlier productions it suggests (with the catalogue's threads), and the rung a demo, tool or app sits beside. Published entries copy the website catalogue's skills and `suggests`. Check: the validator below loads it.
2. **Validator and views.** Write `scripts/skill_tree.py` (standard library only; `tomllib`) to validate the tree and render `platforms/sinclair-zx-spectrum/curriculum.md`. Validation fails on duplicate or unknown ids, unknown kinds, tracks or statuses, cycles, a `beside` that is not a game, and a technique a production uses that nothing it can follow introduces. Check: `scripts/test_skill_tree.py` covers each failure with a deliberately broken tree, validates the real tree, and fails when the committed map differs from a fresh render. The existing `queues.yml` unit-test step runs it.
3. **Agreement with the website.** When a website checkout is available (`--website`), compare published productions with the Spectrum catalogues: same set of published modules, same `suggests` edges and threads. Check: a test against a small fixture catalogue fails on a missing module and on a changed edge.
4. **Ladder.** Replace the rung tables in `platforms/sinclair-zx-spectrum/assembly/ladder.md` with a link to the generated map, keep its prose, withdraw the BASIC-rebuild section, generalise the networking branch, and point the Next bullet at the Next track. Check: links resolve.
5. **Charter.** In `PROJECT.md`: record the decisions in Current work, replace "The lineup after Meteor Storm is open" and "Further BASIC choices … remain proposals", add **What makes a finished app**, and say that demos, tools and apps sit beside the games. Check: the charter has no remaining sentence that contradicts the tree.
6. **Machine briefing.** Write the "machine briefing" section of `specifications/curriculum.md` that the website's `machine.yaml` already cites. Check: the anchor exists.
7. **Indexes.** Add the map to `README.md` and `platforms/README.md`.

## Website follow-up (separate PRs, after this one is agreed)

1. Remove the 20 hidden "coming soon" Spectrum slots from `basic.yaml` and `assembly.yaml`.
2. Link the machine briefing from the Spectrum system page and both track pages, mark it complete, and give `/systems/sinclair-zx-spectrum/machine/` a page.
3. Mine the old assembly "Meet the Machine" units for experiments worth keeping, then retire the module with redirects.
4. Later: render the tree on the site from published productions only.

## Not in this PR

- docs#324's own fixes (its brief stays a rung 7 proposal; its lineup section is superseded).
- Briefs for any new rung. Each rung is still agreed one at a time.
