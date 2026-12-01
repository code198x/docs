# Record the Amiga curriculum as a skill tree, and make room for Flock

Status: tree agreed 1 December 2026. Flock's place is agreed. Next: website#1464 merges the route the tree needs, docs#334 is revised for Flock's new place, and the first new games are designed.

## Why

Rebuilding Flock as a herding game ([docs#334](https://github.com/code198x/docs/pull/334)) kept running into limits that came from its place as the first Amiga assembly game, not from the game itself: no Blitter, no scrolling, tones-only music and a sprites-first opening. The owner chose to build other games that make space for Flock to be the best version of itself. That needs a record of what the Amiga curriculum teaches and where, so Flock can move to where its techniques are already taught.

The Amiga lineup was the old rung ladder: sixteen coming-soon assembly titles after Flock, ten for AMOS and seven for Blitz. Several are framed as "in the X tradition", and one, Signal, is a second lane-crosser. The Spectrum replaced the same kind of ladder with a skill tree on 30 November 2026 ([plan](2026-11-30-spectrum-skill-tree.md)). This plan does the same for the Amiga.

## Decisions agreed

- **One tree for the whole Amiga:** 68000 assembly, AMOS and Blitz Basic, as the Spectrum tree covers every Spectrum track. AMOS keeps its agreed opening game, Bank or Risk, and Blitz keeps its course proposal as a candidate.
- **Keep the techniques, retire the titles.** Every technique the old coming-soon slots named becomes a node in the tree, mostly as an open slot. The slot titles and genres retire, so each new game is original and agreed through its own brief. Exodus keeps its brief as a candidate for the Blitter techniques, because it holds real design work.
- **Flock moves.** The herding rebuild sits where the techniques it uses are already taught. Today's Flock stays published, as the assembly track's opening game, until a new first game replaces it.

- **More techniques.** *Agreed 1 December 2026:* the tree adds the hardware the *Amiga Hardware Reference Manual* covers that no node had, the machine-neutral techniques the Spectrum tree holds, Amiga system programming (OS-friendly start-up, system libraries, Intuition), and AMOS's and Blitz's own game and language techniques. A few more Amiga-defining period techniques join them: interleaved bitplanes, Copper chunky effects, split-screen two-player, narrator speech and recorded-input attract demos. Each is an open slot, flagged where the library has no primary source. Further additions are welcome as they come up.

- **Later chipsets and CPUs.** *Agreed 1 December 2026:* the tree follows the Spectrum's split. Period upgrades (ECS, AGA, the CD32, the 68020 to 68060, RTG cards and AHI) and post-period accelerators such as PiStorm join the 68000 assembly track as techniques that build on the classic ones, marked post-period where they are. Apollo's Vampire, whose 68080 core and SAGA chipset make it close to a new machine, gets its own track, as the Spectrum Next does. Web sources may populate techniques the library lacks; each such node is marked `web sources`.

## Tasks

1. **Tree data.** Write `platforms/commodore-amiga/skill-tree.toml` on the any-system tooling ([docs#335](https://github.com/code198x/docs/pull/335)): three tracks, techniques from the three published introductory modules and Flock, every old slot's skills as techniques, the old titles as `retiring`, and the candidates. *Check:* `python scripts/skill_tree.py --system commodore-amiga` validates it and the committed map matches a fresh render. *Done in this PR.*
2. **Website route.** The tree shows that Flock builds on Meet the Machine, but the website catalogue names no route between them, so the `--website` comparison fails on that one edge. Add the `suggests` edge to Flock in the website's Amiga assembly catalogue, with the tree's thread and reason. [website#1464](https://github.com/code198x/website/pull/1464). *Check:* `--website` passes against that branch.
3. **Owner review of the tree:** techniques, prerequisites, branches and candidates. *Done:* the owner agreed the shape on 1 December 2026, recorded as `agreed` in the tree's `[system]` table.
4. **Place Flock.** *Agreed 1 December 2026:* mid-track, as the sprite showcase. The rebuilt Flock introduces flocking, sprite reuse, attached sprites and colour cycling. Earlier new games teach what else it uses: fixed-point motion and object tables, tile maps and Blitter objects, Copper splits and Paula samples, and tracker music. Next, revise docs#334 to match: its "fixed by Flock's place" section and its limits change, because the Blitter, Copper splits, samples and tracker music are now available to it.
5. **The first new games.** Design original games for the slots Flock's placement needs, about three or four of them: fixed-point motion and object tables; tile maps and Blitter objects; Copper splits and Paula samples; and tracker music. Exodus is a candidate for the Blitter slot. One of them becomes the assembly track's new opening game, replacing today's Flock. Each is agreed through its own brief.
6. **Retire the old titles on the website.** Remove the retiring coming-soon entries from the three Amiga catalogues once the tree is agreed. None was published, so no redirects are needed. *Check:* `--website` passes, and the tree drops its `retiring` entries. *Done 1 December 2026:* website#1467 removed all 32, and this tree dropped its retiring entries.
7. **Charter.** Record the Amiga tree in `PROJECT.md`'s current work, as was done for the Spectrum.

## Not in this PR

- Briefs for new productions, and Flock's placement.
- Website changes (tasks 2 and 6).
- The skill-tree tooling itself, which belongs to docs#335.
