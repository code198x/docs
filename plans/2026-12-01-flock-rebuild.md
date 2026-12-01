# Rebuild Flock: a herding game with an Amiga-class look

Status: plan agreed 2026-12-01, all ten decisions settled. Next: step 1 rewrites the brief, and step 2 starts the Build198x tooling.

## Why

Flock is the Amiga assembly course's first game. A visual review on 1 December 2026 found two problems:

- **The look is far below the machine.** The playfield is 2 bitplanes (4 colours, `flock.asm:1582`) in flat horizontal bands, with small sprites. It reads as an early console game, not an Amiga game. The assembly bar is to go as far as the machine reasonably allows.
- **It reads as *Frogger*.** Five pens along the top, a stream, a road and a safe verge give *Frogger*'s layout, and the brief names *Frogger* as its ancestor. The core action, timing gaps to cross horizontal lanes, produces that layout however the scene is redrawn. It also repeats Quickstep's action on the Spectrum, against the charter's preference for distinct games.

The [July 2026 design review](../platforms/commodore-amiga/games/flock/design-stress-2026-07-05.md) also found that the river, Arc 2's main mechanic, can be skipped entirely by crossing on the footbridge and walking along the hedge row.

The owner has chosen to move away from the *Frogger* layout and to change the core action. Every lesson will be rewritten.

## Fixed by Flock's place in the course

These come from Flock's role as the first Amiga game and aren't reopened by the rebuild:

- **Teaching role:** hardware sprites (define, position, steer, animate) and hardware collision, before the Blitter, which is the next game's subject.
- **A static background** set up once: no Blitter and no scrolling.
- **OCS on an A500**, joystick control.

## Decisions

1. **Core action.** *Agreed 2026-12-01:* Flock becomes a **herding game**. The player is the sheepdog. Sheep move away from the dog, and the player drives the flock through gates into the fold, around dry-stone walls, past a stream and away from a fox. The view is top-down over an irregular field, not horizontal bands. This changes the action, not only the art, so the game no longer reads as *Frogger* and no longer duplicates Quickstep. Herding has period precedent without one dominant look, for example *One Man and His Droid* (Mastertronic, 1985).
2. **How a level is won and lost.** *Agreed 2026-12-01:* pen at least a set number of the flock, the field's quota, before the clock runs out. A sheep lost to the fox or the stream is gone for that field. Missing the quota or the clock costs one of three tries, and the game ends when they run out. Each sheep penned beyond the quota, and the time left, add to the score. Both kinds of loss can be forced, so scripted runs can prove them.
3. **How the sheep behave.** *Agreed 2026-12-01:* flee and flock. Each sheep moves away from the dog when it's within a radius, faster the closer the dog is. Sheep also drift towards the flock's centre and keep a little apart, so the flock moves as a group, and a careless dog can split it. When nothing disturbs them, sheep graze with a deterministic drift, so scripted runs repeat exactly. The rules arrive a unit at a time, with links to the Craft's Game AI and Maths for Games modules.
4. **What hardware collision does,** and what a map of the field does instead. *Agreed 2026-12-01:* the map moves things and hardware collision reports events. The reason is in the hardware: `CLXDAT` reports collisions per sprite pair (0+1, 2+3, 4+5, 6+7), can't say which sprite in a pair hit, and reports an overlap only after it has happened (*Amiga Hardware Reference Manual*, Appendix A, `CLXCON` and `CLXDAT`). A sheep must stop *before* it walks into a wall, so movement checks a map of the field: cells for wall, gate, stream and fold. Hardware collision catches the events: the fox reaching a pair of sheep, and a pair touching water through `CLXCON`'s bitplane match. A short software check then names which sheep in the pair it was. The water match makes the palette a lesson: every water colour must share a bit pattern.

   *Revised 2026-12-01, with decision 5:* hardware collision is **taught, then outgrown**. It works while each sheep has its own sprite. Once sprites are reused down the screen, a collision report can only say that something on a pair of channels touched something, so a software check would do the real work anyway. From that unit on, collision is software: box tests between the fox and each sheep, and map lookups for water, which the sheep already make for walls. The flocking rules already compute every sheep-to-sheep distance, so the extra cost is small. Learners see what the hardware gives for free and where it stops.
5. **The cast and the sprite budget.** *Agreed 2026-12-01, revised the same day for a bigger flock:* a fox, the dog and **about twelve sheep**, settled by measurement in step 4. All 8 hardware sprites have 3 colours each.
   - **Early units use one sprite per actor:** the fox, the dog and six sheep, laid out as the table shows, so hardware collision is unambiguous.
   - **A later unit reuses sprites down the screen.** A channel shows several sheep at different heights by placing another position word after one sheep's data in its list, with no Copper needed. The hardware needs one blank line between uses of a channel (*Amiga Hardware Reference Manual*, sprite chapter). The limit becomes 8 sprites on any one line, not 8 on screen.
   - **When a tight flock puts too many sheep across the same lines,** the game drops one of them for a frame, rotating which one: flicker, the period answer. Step 4 measures how often that happens with the agreed flocking rules, and the flock size is set so it stays rare.
   - **Penned sheep become background.** Once in the fold, a sheep is drawn into the bitplanes and gives up its sprite, so the load falls as the fold fills.

   The layout for the early units:

   | Sprite | Actor | Collision |
   |---|---|---|
   | 0 | Fox | on its own (`ENSP1` clear) |
   | 1 | Dog | none: the sheep react to its distance, not to contact |
   | 2, 3 | Sheep 1 and 2 | one pair (`ENSP3` set) |
   | 4, 5 | Sheep 3 and 4 | one pair (`ENSP5` set) |
   | 6, 7 | Sheep 5 and 6 | one pair (`ENSP7` set) |

   Each pair shares three colour registers (`COLOR17`–`19` for sprites 0 and 1, and so on), so the dog and the fox share a palette, as does each pair of sheep. The art must work inside that. A black sheep comes from a Copper colour change on the lines it occupies. Once sprites are reused, the scheduler must keep other sheep off that pair's channels on those lines, or they turn black too.
6. **Graphics.** *Agreed 2026-12-01:*
   - **A 16-colour background:** 4 low-res bitplanes, a static picture set up once. It keeps `COLOR00`–`15` to itself, and the sprites keep `COLOR16`–`31`. With 5 planes the background's upper 16 colours would be the sprite palettes, a trade too hard for a first Amiga game. Copper colour changes can stretch the palette further.
   - **The palette carries the collision rule:** every water colour shares one bit pattern, so `CLXCON` can match it (decision 4).
   - **The lessons supply the art,** as for Dash: PNG sources plus converted bitplane, sprite and palette data, so every learner reaches a game that looks finished. The lessons explain how the art was made and converted and how to swap in your own, and one early unit still writes a sprite's bytes by hand.
   - **Conversion uses Build198x `image`.** It already writes Amiga IFF/ILBM screens. Hardware sprites (two bitplanes in the control-word layout, per-pair palettes) need a new target, filed as a Build198x issue before any lesson depends on it.
7. **Fields.** *Agreed 2026-12-01:* six single-screen fields, each adding one idea, then combining them:
   1. an open field and the fold
   2. dry-stone walls to steer the flock round
   3. a narrow gate
   4. the stream, with a ford or a bridge
   5. the fox
   6. everything together

   Quotas and clocks tighten as the fields go on. The course closes with a **design-your-own-field** unit: learners draw a small PNG with one pixel per map cell and one colour per cell type (grass, wall, gate, water, fold). Build198x converts it to field data, and they herd sheep in the field they made.

   This has a consequence for the art. A learner's field has no hand-painted picture, so the game must build each background from its map at the start of the field, copying cell graphics into the bitplanes with the CPU (no Blitter). The supplied fields are built the same way, which also saves memory: six full 16-colour screens would be about 240 KB. Step 3 must show that a cell-built field still looks like a place, not a grid, using cell variants and placed details.
8. **Sound.** *Agreed 2026-12-01:* sampled effects, with music as tones. Short samples give the bark, the baa, the fox and the splash: the Amiga's signature sound, and simple to play, since Paula only needs the data's address, its length and a period. The title and fold-filled jingles stay as synthesised tones. Sampled music instruments remain a later game's subject. Every sample is our own recording or clearly licensed, with its provenance kept beside the source.
9. **Region.** *Agreed 2026-12-01:* detect and adapt. At start-up the game counts the lines in a frame (312 on PAL, 262 on NTSC) and picks speed, clock and sound-period tables to match, so both play the same. Play fits in 200 lines so it works on NTSC; the extra PAL lines hold the status bar and border. A faster check through `VPOSR`'s chip-ID bits counts only if a primary source confirms it on every OCS Agnus. Earlier listings target PAL, and the unit after the clock teaches detection, as in Dash.
10. **Unit addresses.** *Agreed 2026-12-01:* each old address redirects to the new unit that covers the same idea, as the table shows. If the teaching order changes during the build, update this mapping with it.

    | Old unit | Redirects to new unit |
    |---|---|
    | 1 The Farmyard | 1 The field on screen |
    | 2 The Sheep | 2 A sprite by hand |
    | 3 Steering | 3 Steering the dog |
    | 4 The Amble | 5 Running animation |
    | 5 The Tractor | 20 The fox |
    | 6 Squashed | 21 Caught |
    | 7 The Flock in Hand | 15 Quota, clock and tries |
    | 8 Busy Lanes | 8 Six sheep |
    | 9 The Fold | 13 The gate and the fold |
    | 10 Keeping Score | 14 The status bar |
    | 11 A Soft Baa | 17 Bark and baa |
    | 12 The Stream | 18 The stream |
    | 13 The Duck | 19 Which sheep? |
    | 14 The Cow | 12 Walls |
    | 15 The Black Sheep | 28 The black sheep |
    | 16 The Nervous Sheep | 6 A sheep that flees |
    | 17 The Title | 29 Title screen |
    | 18 The Whole Flock Home | 31 Game over and the ending |

## Carried over from the July design review

The [July 2026 design review](../platforms/commodore-amiga/games/flock/design-stress-2026-07-05.md) found problems the rebuild must not reproduce:

- **A mechanic you can skip.** The river could be bypassed by crossing on the footbridge and walking along the hedge row. Every hazard in the new fields must lie on the flock's route, and a fresh design stress test runs on all six fields before units are derived.
- **No loss script.** Flock shipped with scripts that reach its win state only. The rebuild ships scripted runs for winning and for each way of losing: the fox, the stream and the clock.

## Limits every step must keep

- **Sprites:** 8 channels, so at most 8 actors across any one line, with one blank line between uses of a channel. Each pair of channels shares three colours.
- **Colours:** 16 for the background (`COLOR00`–`15`), with water colours sharing one bit pattern, and 3 for each sprite pair.
- **Chip memory:** 512 KB on an A500, shared by the program, one 4-plane screen (40 KB), the cell graphics, the sprite data and the samples. Measure the total at each step.
- **Frame time:** flocking for the whole flock, sorting sheep onto sprite channels, map checks, collision and sound must fit in one frame at both 50 Hz and 60 Hz. Measure the worst case in Emu198x.
- **Screen height:** play fits in 200 lines, so NTSC shows all of it.
- **Taught code only:** every listing contains only code that unit or an earlier unit has taught. Reorder the teaching; never ship code marked "taught later".

## Also in scope

- **Pause,** and an **assist option** on the title screen: a longer clock and an extra try, for families and younger players.
- **Accessibility:**
  - The sheep, the dog and the fox must stand out from the grass by brightness, not by colour alone.
  - Water must read as water by its texture as well as its colour.
  - The field's state must be clear without sound.
- **Debugging with the family's tools:** one early unit uses Emu198x with Debug198x symbols to set breakpoints, watch a sheep's position and step through its flee rule. Later units use them where bugs are likely: flocking, map checks and the collision pairs.
- **Motion in the lessons:** herding can't be seen in a still. The units on steering, fleeing, flocking and the fox use short capture-scripted Emu198x clips beside their stills.
- **Pattern Library and Vault:**
  - Write up these techniques as Amiga patterns: sprite pairs and their shared colours, `CLXCON` bitplane matching, reusing sprites down the screen, a field built from map cells, and PAL or NTSC detection.
  - Write up flee and flock as a cross-platform Game AI pattern.
  - Add *One Man and His Droid* to the Vault candidates.
- **Proof beyond one emulator:** confirm sprite collision and frame timing in a second accurate Amiga emulator, and on real hardware if one is available.

## Proposed teaching order

One concept per unit. The count follows from that and isn't fixed. Each unit's program builds and runs.

1. **The field on screen:** the Copper, four bitplanes and the palette.
2. **A sprite by hand:** sprite data, control words and sprite DMA, written byte by byte for the dog.
3. **Steering the dog:** reading the joystick.
4. **Running and stopping:** fixed-point speed that builds up and runs down.
5. **Running animation:** a frame timer and a run cycle, from supplied, converted art.
6. **A sheep that flees:** distance to the dog and a flee radius.
7. **Watching it work:** Emu198x with Debug198x symbols: breakpoints, watching variables and stepping through the flee rule.
8. **Six sheep:** a table of sheep records, sprite pairs and their shared colours.
9. **Flocking:** drifting towards the flock's centre, and keeping a little apart.
10. **Grazing:** a deterministic drift when nothing disturbs the flock.
11. **A field from a map:** map cells, and building the background from them with the CPU.
12. **Walls:** checking the map before moving.
13. **The gate and the fold:** penning sheep and counting them.
14. **The status bar:** score, penned against quota, and the clock.
15. **Quota, clock and tries:** winning a field, losing a try, and game over.
16. **Same speed everywhere:** detecting PAL or NTSC, and tables for speeds, the clock and sound.
17. **Bark and baa:** playing samples with Paula.
18. **The stream:** `CLXCON` bitplane matching, the water bit pattern, and losing a sheep.
19. **Which sheep?** Collision reports a pair, and a software check names the sheep.
20. **The fox:** a second actor that hunts the flock.
21. **Caught:** sprite-to-sprite collision between the fox and a pair.
22. **A bigger flock:** reusing sprites down the screen, for about twelve sheep.
23. **Collision in software:** why hardware collision can no longer name the sheep, and box tests and map lookups that replace it.
24. **Too many on one line:** sorting sheep by height, sharing out channels, and dropping one for a frame when a line overflows.
25. **Sheep in the fold:** drawing penned sheep into the background to free their sprites.
26. **Seeing off the fox:** the fox retreats from the dog.
27. **Six fields:** a field table, with quotas and clocks that tighten.
28. **The black sheep:** a bonus sheep, coloured by a Copper change on its lines.
29. **Title screen.**
30. **Jingles:** tone music for the title and a full fold.
31. **Game over and the ending.**
32. **Polish:** pause, the assist option and the remaining details.
33. **Design your own field:** drawing a field as a PNG, converting it with Build198x, and herding in it.

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Record the agreed plan** in a rewritten Flock `brief.md` and `per-unit-plan.md`, replacing the crossing design. Add the `work.md` entry.
2. **Graphics tooling:** file and build a Build198x `image` target for Amiga hardware sprites, and a converter from a field PNG to map data. *Verify:* each converts the art board's sources to byte-identical data.
3. **Art board:** a standalone Amiga program showing the target look: a cell-built field in 16 colours, the dog, the fox and a full flock on reused sprites with their pair palettes, and the title screen. Its generator refuses to build anything that breaks a limit. Review it for originality. *Verify:* captures on PAL and NTSC show every field type within the sprite, colour and memory budgets, and the hazards stay readable.
4. **Herding prototype:** field 1 with the dog, the full flock on reused sprites, flee and flock, the fold and the clock, and nothing else. Count how often a line overflows, and set the flock size so flicker stays rare. *Verify:* scripted runs pen the quota and miss it on time, and the overflow count is recorded for each candidate flock size.
5. **Playtest the herding with real people:** a beginner, a child and a teacher. Record how herding feels, where it frustrates, and how long a first field takes. Tune the flock rules from the notes. *Verify:* notes in the Flock folder in `docs`, with the changes they caused.
6. **Finish the whole game** in code-samples: the final unit, playable from title to ending. *Verify:*
   - It builds with Asm198x and masters to a bootable ADF with Build198x.
   - Scripted Emu198x runs on PAL and NTSC clear every field, lose sheep to the fox and the stream, run out of time, use every try and reach game over.
   - Frame time and chip memory are measured against the limits.
   - A second emulator, and real hardware where available, shows the same collision and timing.
7. **Stress-test the six fields** with a fresh design stress pass. *Verify:* no BREAKS. Fix any BLEEDS or record why it stays.
8. **Derive the units backwards** from the finished game, each a working subset with its snippets, capture scripts and proof manifest. *Verify:* CI builds and proves every unit, and each capture script reaches its stated result.
9. **Write the lessons** to the [unit specification](../specifications/unit.md), recapture every image and clip from the scripts, and add the redirects. *Verify:* `npm run check:release` passes in the website, and every old Flock address resolves.
10. **Patterns, Vault and pages:** add the patterns and the Vault candidate, and update the Flock landing page, the Amiga system page and the homepage strip with new captures.

Order of landing: code-samples before the website, because the site builds its listings from code-samples on `main`.

## Risks

- **Herding can frustrate.** Flocking that's too loose scatters; too tight, and it's a single blob. Step 5 playtests the feel before anything else is built on it.
- **Cell-built fields can look like a grid.** Step 3 has to show a field that reads as a place, using cell variants and placed details.
- **Shared sprite colours.** The dog and the fox share three colours, as does each pair of sheep. Step 3 proves the cast reads within them.
- **Flicker.** A tight flock can need more channels on a line than exist. The flocking rules, the flock size and penned sheep leaving the sprites all reduce it. Step 4 measures it, and if it's still visible in play, the flock shrinks.
- **Scope.** The course grows from 18 units to about 33. Keep each unit to one concept, and resist adding features after the playtests.
