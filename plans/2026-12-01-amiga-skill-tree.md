# Record the Amiga curriculum as a skill tree, and make room for Flock

Status: tree agreed 1 December 2026. Next: website#1464 merges the route the tree needs, then task 4 places Flock.

## Why

Rebuilding Flock as a herding game ([docs#334](https://github.com/code198x/docs/pull/334)) kept running into limits that came from its place as the first Amiga assembly game, not from the game itself: no Blitter, no scrolling, tones-only music and a sprites-first opening. The owner chose to build other games that make space for Flock to be the best version of itself. That needs a record of what the Amiga curriculum teaches and where, so Flock can move to where its techniques are already taught.

The Amiga lineup was the old rung ladder: sixteen coming-soon assembly titles after Flock, ten for AMOS and seven for Blitz. Several are framed as "in the X tradition", and one, Signal, is a second lane-crosser. The Spectrum replaced the same kind of ladder with a skill tree on 30 November 2026 ([plan](2026-11-30-spectrum-skill-tree.md)). This plan does the same for the Amiga.

## Decisions agreed

- **One tree for the whole Amiga:** 68000 assembly, AMOS and Blitz Basic, as the Spectrum tree covers every Spectrum track. AMOS keeps its agreed opening game, Bank or Risk, and Blitz keeps its course proposal as a candidate.
- **Keep the techniques, retire the titles.** Every technique the old coming-soon slots named becomes a node in the tree, mostly as an open slot. The slot titles and genres retire, so each new game is original and agreed through its own brief. Exodus keeps its brief as a candidate for the Blitter techniques, because it holds real design work.
- **Flock moves.** The herding rebuild sits where the techniques it uses are already taught. Today's Flock stays published, as the assembly track's opening game, until a new first game replaces it.

## Tasks

1. **Tree data.** Write `platforms/commodore-amiga/skill-tree.toml` on the any-system tooling ([docs#335](https://github.com/code198x/docs/pull/335)): three tracks, techniques from the three published introductory modules and Flock, every old slot's skills as techniques, the old titles as `retiring`, and the candidates. *Check:* `python scripts/skill_tree.py --system commodore-amiga` validates it and the committed map matches a fresh render. *Done in this PR.*
2. **Website route.** The tree shows that Flock builds on Meet the Machine, but the website catalogue names no route between them, so the `--website` comparison fails on that one edge. Add the `suggests` edge to Flock in the website's Amiga assembly catalogue, with the tree's thread and reason. [website#1464](https://github.com/code198x/website/pull/1464). *Check:* `--website` passes against that branch.
3. **Owner review of the tree:** techniques, prerequisites, branches and candidates. *Done:* the owner agreed the shape on 1 December 2026, recorded as `agreed` in the tree's `[system]` table.
4. **Place Flock.** Decide which techniques the rebuilt Flock introduces and which it takes from earlier games, among them tile maps, Blitter objects, Paula samples, attached sprites, PAL and NTSC detection and tracker music. Then revise docs#334 to match: its "fixed by Flock's place" section and its limits change.
5. **The first new games.** Design original games for the open slots the placement needs first. Today those are fixed-point motion and object tables, which the rebuilt Flock and the Exodus candidate both need. Each is agreed through its own brief.
6. **Retire the old titles on the website.** Remove the retiring coming-soon entries from the three Amiga catalogues once the tree is agreed. None was published, so no redirects are needed. *Check:* `--website` passes, and the tree drops its `retiring` entries.
7. **Charter.** Record the Amiga tree in `PROJECT.md`'s current work, as was done for the Spectrum.

## Not in this PR

- Briefs for new productions, and Flock's placement.
- Website changes (tasks 2 and 6).
- The skill-tree tooling itself, which belongs to docs#335.
