# Rebuild Flock: a herding game with a late-era Amiga look

Status: plan agreed 2026-12-01, and revised the same day for Flock's new place mid-track in the [Amiga skill tree](2026-12-01-amiga-skill-tree.md) (docs#336). The build waits for the earlier games that teach what Flock uses. Step 1 rewrites the brief now.

## Why

Flock was the Amiga assembly course's first game. A visual review on 1 December 2026 found two problems:

- **The look is far below the machine.** The playfield is 2 bitplanes (4 colours, `flock.asm:1582`) in flat horizontal bands, with small sprites. It reads as an early console game, not an Amiga game. The assembly bar is to go as far as the machine reasonably allows.
- **It reads as *Frogger*.** Five pens along the top, a stream, a road and a safe verge give *Frogger*'s layout, and the brief names *Frogger* as its ancestor. The core action, timing gaps to cross horizontal lanes, produces that layout however the scene is redrawn. It also repeats Quickstep's action on the Spectrum, against the charter's preference for distinct games.

The [July 2026 design review](../platforms/commodore-amiga/games/flock/design-stress-2026-07-05.md) also found that the river, Arc 2's main mechanic, can be skipped entirely by crossing on the footbridge and walking along the hedge row.

The owner chose to change the core action, then to move Flock out of the first-game slot, so its limits come from the game rather than from being first. Every lesson will be rewritten.

## Flock's place

*Agreed 2026-12-01:* mid-track, as the Amiga assembly track's **sprite showcase**.

- **Flock introduces** flocking (flee and flock), sprite reuse, attached sprites and colour cycling.
- **Earlier new games teach** what else it uses: fixed-point motion and object tables; tile maps and Blitter objects; Copper splits and Paula samples; tracker music; and hardware collision. Their briefs are agreed separately ([Amiga skill tree plan](2026-12-01-amiga-skill-tree.md), task 5).
- **Today's Flock stays published** as the track's opening game until a new first game replaces it. The rebuilt Flock then takes its address.
- **Fixed:** OCS on an A500, joystick control, six single-screen fields (*agreed 2026-12-01:* no scrolling, so the whole flock and the fold stay in view).

## Decisions

1. **Core action.** *Agreed 2026-12-01:* Flock becomes a **herding game**. The player is the sheepdog. Sheep move away from the dog, and the player drives the flock through gates into the fold, around dry-stone walls, past a stream and away from a fox. The view is top-down over an irregular field, not horizontal bands. This changes the action, not only the art, so the game no longer reads as *Frogger* and no longer duplicates Quickstep. Herding has period precedent without one dominant look, for example *One Man and His Droid* (Mastertronic, 1985).
2. **How a level is won and lost.** *Agreed 2026-12-01:* pen at least a set number of the flock, the field's quota, before the clock runs out. A sheep lost to the fox or the stream is gone for that field. Missing the quota or the clock costs one of three tries, and the game ends when they run out. Each sheep penned beyond the quota, and the time left, add to the score. Both kinds of loss can be forced, so scripted runs can prove them.
3. **How the sheep behave.** *Agreed 2026-12-01:* flee and flock. Each sheep moves away from the dog when it's within a radius, faster the closer the dog is. Sheep also drift towards the flock's centre and keep a little apart, so the flock moves as a group, and a careless dog can split it. When nothing disturbs them, sheep graze with a deterministic drift, so scripted runs repeat exactly. The rules arrive a unit at a time, with links to the Craft's Game AI and Maths for Games modules.
4. **Collision.** *Agreed 2026-12-01, revised twice the same day:* software throughout. A map of the field moves things: cells for wall, gate, stream and fold, checked *before* a sheep moves. Box tests catch the fox reaching a sheep, and map lookups catch a sheep entering water. Hardware collision is taught by an earlier game. Flock explains why it doesn't fit a big flock: `CLXDAT` reports per sprite pair (0+1, 2+3, 4+5, 6+7), can't say which sprite in a pair hit, and reports an overlap only after it has happened (*Amiga Hardware Reference Manual*, Appendix A, `CLXCON` and `CLXDAT`). Once sprites are reused, it can't even narrow a report to one sheep. The flocking rules already compute every sheep-to-sheep distance, so software checks cost little.
5. **The cast and the sprite budget.** *Agreed 2026-12-01, revised the same day:* a fox, the dog and **about twelve sheep**, settled by measurement in step 4.
   - **The dog is an attached sprite** with 15 colours, using two channels on its lines. An attached pair indexes all sixteen sprite colour registers (*Amiga Hardware Reference Manual*, sprite chapter), the same registers every other sprite's three-colour group uses. So the dog's palette must contain the fox's and the sheep's colours, and the art board must prove the whole cast reads within one shared sprite palette.
   - **The fox and the sheep are 3-colour sprites.** Each pair of channels shares three colour registers.
   - **Sprites are reused down the screen.** A channel shows several sheep at different heights by placing another position word after one sheep's data in its list, with no Copper needed. The hardware needs one blank line between uses of a channel. The limit becomes 8 channels on any one line, of which the dog takes two and the fox one.
   - **When a tight flock puts too many sheep across the same lines,** the game drops one of them for a frame, rotating which one: flicker, the period answer. Step 4 measures how often that happens, and the flock size is set so it stays rare.
   - **Penned sheep become background.** Once in the fold, a sheep is drawn into the bitplanes with the Blitter and gives up its sprite, so the load falls as the fold fills.
   - **A black sheep** comes from a Copper colour change on the lines it occupies. The scheduler keeps other sheep off its channel pair on those lines, or they turn black too.
6. **Graphics.** *Agreed 2026-12-01, revised for the new place:*
   - **A 16-colour field:** 4 low-res bitplanes. It keeps `COLOR00`–`15` to itself, and the sprites keep `COLOR16`–`31`. With 5 planes the field's upper 16 colours would be the sprite palette.
   - **Late-era additions, all in:**
     - *Living background:* colour-cycled water and swaying flowers, a palette per field for season or time of day, and Copper colour splits so the status bar and other bands get their own colours.
     - *Richer characters:* the attached dog, eight-direction run cycles, grazing, startled and bleating sheep frames, a skulking fox, and effect sprites for dust, splashes and a "+1", all under the per-line limit.
     - *Presentation:* a title picture with a logo on its own screen, a loading picture, and a status bar with its own font and palette.
   - **The lessons supply the art,** as for Dash: PNG sources plus converted bitplane, sprite and palette data, so every learner reaches a game that looks finished. The lessons explain how the art was made and converted, and how to swap in your own.
   - **Conversion uses Build198x `image`.** It already writes Amiga IFF/ILBM screens. Hardware sprites (two bitplanes in the control-word layout, attached pairs, per-pair palettes) need a new target, filed as a Build198x issue before any lesson depends on it.
7. **Fields.** *Agreed 2026-12-01:* six single-screen fields, each adding one idea, then combining them:
   1. an open field and the fold
   2. dry-stone walls to steer the flock round
   3. a narrow gate
   4. the stream, with a ford or a bridge
   5. the fox
   6. everything together

   Quotas and clocks tighten as the fields go on. The course closes with a **design-your-own-field** unit: learners draw a small PNG with one pixel per map cell and one colour per cell type (grass, wall, gate, water, fold). Build198x converts it to field data, and they herd sheep in the field they made.

   A learner's field has no hand-painted picture, so the game builds each field from its map at the start, blitting cell graphics into the bitplanes with the tile-map technique taught earlier. The supplied fields are built the same way, which also saves memory: six full 16-colour screens would be about 240 KB. Step 3 must show that a cell-built field still looks like a place, not a grid, using cell variants and placed details.
8. **Sound.** *Agreed 2026-12-01, revised for the new place:* sampled effects for the bark, the baa, the fox and the splash, and a **tracker title tune** using the replay taught earlier. A short jingle marks a full fold. Every sample and tune is our own or clearly licensed, with its provenance kept beside the source.
9. **Region.** *Agreed 2026-12-01:* detect and adapt. At start-up the game counts the lines in a frame (312 on PAL, 262 on NTSC) and picks speed, clock and sound tables to match, so both play the same. Play fits in 200 lines so it works on NTSC; the extra PAL lines hold the status bar and border. A faster check through `VPOSR`'s chip-ID bits counts only if a primary source confirms it on every OCS Agnus. If an earlier game teaches detection first, Flock uses it instead of teaching it.
10. **Unit addresses.** *Agreed 2026-12-01, remapped for the new teaching order:* each old address redirects to the new unit that covers the same idea, when the rebuilt Flock is published. If the teaching order changes during the build, update this mapping with it.

    | Old unit | Redirects to new unit |
    |---|---|
    | 1 The Farmyard | 1 A field from a map |
    | 2 The Sheep | 2 The dog |
    | 3 Steering | 3 Steering the dog |
    | 4 The Amble | 4 Running animation |
    | 5 The Tractor | 20 The fox |
    | 6 Squashed | 21 Caught |
    | 7 The Flock in Hand | 16 Quota, clock and tries |
    | 8 Busy Lanes | 7 Six sheep |
    | 9 The Fold | 11 The gate and the fold |
    | 10 Keeping Score | 15 The status bar |
    | 11 A Soft Baa | 18 Bark and baa |
    | 12 The Stream | 19 The stream |
    | 13 The Duck | 19 The stream |
    | 14 The Cow | 10 Walls |
    | 15 The Black Sheep | 24 The black sheep |
    | 16 The Nervous Sheep | 5 A sheep that flees |
    | 17 The Title | 26 The title picture |
    | 18 The Whole Flock Home | 28 Game over and the ending |

## Carried over from the July design review

The [July 2026 design review](../platforms/commodore-amiga/games/flock/design-stress-2026-07-05.md) found problems the rebuild must not reproduce:

- **A mechanic you can skip.** The river could be bypassed by crossing on the footbridge and walking along the hedge row. Every hazard in the new fields must lie on the flock's route, and a fresh design stress test runs on all six fields before units are derived.
- **No loss script.** Flock shipped with scripts that reach its win state only. The rebuild ships scripted runs for winning and for each way of losing: the fox, the stream and the clock.

## Limits every step must keep

- **Sprites:** 8 channels, so at most 8 sprites across any one line, the dog taking two. One blank line between uses of a channel.
- **Colours:** 16 for the field (`COLOR00`–`15`), stretched by Copper splits, and one shared sprite palette (`COLOR16`–`31`) that the attached dog uses whole.
- **Chip memory:** 512 KB on an A500, shared by the program, one 4-plane screen (40 KB), the title picture, the cell graphics, the sprite data, the samples and the tune. Measure the total at each step.
- **Frame time:** flocking for the whole flock, sorting sheep onto sprite channels, map checks, box tests, blits, colour cycling, the tracker replay and sound effects must fit in one frame at both 50 Hz and 60 Hz. Measure the worst case in Emu198x.
- **Screen height:** play fits in 200 lines, so NTSC shows all of it.
- **Taught code only:** every listing contains only code that unit, an earlier unit or an earlier game has taught. Reorder the teaching; never ship code marked "taught later".

## Also in scope

- **Pause,** and an **assist option** on the title screen: a longer clock and an extra try, for families and younger players.
- **Accessibility:**
  - The sheep, the dog and the fox must stand out from the grass by brightness, not by colour alone.
  - Water must read as water by its texture and motion as well as its colour.
  - The field's state must be clear without sound.
  - Colour cycling and effect sprites stay within photosensitivity guidance.
- **Debugging with the family's tools:** one early unit uses Emu198x with Debug198x symbols to set breakpoints, watch a sheep's position and step through its flee rule. Later units use them where bugs are likely: flocking, map checks and the channel scheduler.
- **Motion in the lessons:** herding can't be seen in a still. The units on steering, fleeing, flocking, the fox and colour cycling use short capture-scripted Emu198x clips beside their stills.
- **Pattern Library and Vault:**
  - Write up these techniques as Amiga patterns: attached sprites and the shared sprite palette, reusing sprites down the screen, colour cycling, and a field built from map cells.
  - Write up flee and flock as a cross-platform Game AI pattern.
  - Add *One Man and His Droid* to the Vault candidates.
- **Proof beyond one emulator:** confirm sprite reuse, attached sprites and frame timing in a second accurate Amiga emulator, and on real hardware if one is available.

## Proposed teaching order

One concept per unit. The count follows from that and isn't fixed. Each unit's program builds and runs. Units build on the earlier games' code and say which game taught each technique they use.

1. **A field from a map:** the 16-colour field built from map cells with the Blitter.
2. **The dog:** an attached sprite with 15 colours, and the shared sprite palette.
3. **Steering the dog:** fixed-point movement that builds up and runs down.
4. **Running animation:** eight-direction run cycles from supplied, converted art.
5. **A sheep that flees:** distance to the dog and a flee radius.
6. **Watching it work:** Emu198x with Debug198x symbols: breakpoints, watching variables and stepping through the flee rule.
7. **Six sheep:** a table of sheep records, one sprite each.
8. **Flocking:** drifting towards the flock's centre, and keeping a little apart.
9. **Grazing:** a deterministic drift, and the grazing and startled frames.
10. **Walls:** checking the map before moving.
11. **The gate and the fold:** penning sheep and counting them.
12. **A bigger flock:** reusing sprites down the screen, for about twelve sheep.
13. **Too many on one line:** sorting sheep by height, sharing out channels, and dropping one for a frame when a line overflows.
14. **Sheep in the fold:** blitting penned sheep into the field to free their sprites.
15. **The status bar:** a Copper split for its own palette; score, penned against quota, and the clock.
16. **Quota, clock and tries:** winning a field, losing a try, and game over.
17. **Same speed everywhere:** PAL or NTSC tables, using detection if an earlier game taught it.
18. **Bark and baa:** the sampled effects.
19. **The stream:** colour-cycled water, and losing a sheep that enters it.
20. **The fox:** a second actor that hunts the flock.
21. **Caught:** box tests between the fox and each sheep, and why hardware collision doesn't fit a big flock.
22. **Seeing off the fox:** the fox retreats from the dog.
23. **Six fields:** a field table, a palette per field, and quotas and clocks that tighten.
24. **The black sheep:** a bonus sheep, coloured by a Copper change on its lines.
25. **Effects:** dust, splashes and a "+1" within the per-line limit.
26. **The title picture:** a full-colour picture and logo on its own screen, and the loading picture.
27. **The title tune:** tracker replay from the earlier game, and the full-fold jingle.
28. **Game over and the ending.**
29. **Polish:** pause, the assist option and the remaining details.
30. **Design your own field:** drawing a field as a PNG, converting it with Build198x, and herding in it.

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Record the agreed plan** in a rewritten Flock `brief.md` and `per-unit-plan.md`, replacing the crossing design. Add the `work.md` entry.
2. **Graphics tooling:** file and build a Build198x `image` target for Amiga hardware sprites, including attached pairs, and a converter from a field PNG to map data. *Verify:* each converts the art board's sources to byte-identical data.
3. **Art board:** a standalone Amiga program showing the target look: a cell-built field in 16 colours with Copper splits and colour cycling, the attached dog, the fox and a full flock on reused sprites within one shared sprite palette, the effects and the title picture. Its generator refuses to build anything that breaks a limit. Review it for originality. *Verify:* captures on PAL and NTSC show every field type and season within the sprite, colour and memory budgets, and the hazards stay readable.
4. **Herding prototype:** field 1 with the dog, the full flock on reused sprites, flee and flock, the fold and the clock, and nothing else. Count how often a line overflows, and set the flock size so flicker stays rare. *Verify:* scripted runs pen the quota and miss it on time, and the overflow count is recorded for each candidate flock size.
5. **Playtest the herding with real people:** a beginner, a child and a teacher. Record how herding feels, where it frustrates, and how long a first field takes. Tune the flock rules from the notes. *Verify:* notes in the Flock folder in `docs`, with the changes they caused.
6. **Finish the whole game** in code-samples, once the earlier games it builds on exist: the final unit, playable from title to ending. *Verify:*
   - It builds with Asm198x and masters to a bootable ADF with Build198x.
   - Scripted Emu198x runs on PAL and NTSC clear every field, lose sheep to the fox and the stream, run out of time, use every try and reach game over.
   - Frame time and chip memory are measured against the limits.
   - A second emulator, and real hardware where available, shows the same timing.
7. **Stress-test the six fields** with a fresh design stress pass. *Verify:* no BREAKS. Fix any BLEEDS or record why it stays.
8. **Derive the units backwards** from the finished game, each a working subset with its snippets, capture scripts and proof manifest. *Verify:* CI builds and proves every unit, and each capture script reaches its stated result.
9. **Write the lessons** to the [unit specification](../specifications/unit.md), recapture every image and clip from the scripts, and add the redirects. *Verify:* `npm run check:release` passes in the website, and every old Flock address resolves.
10. **Patterns, Vault and pages:** add the patterns and the Vault candidate, and update the Flock landing page, the Amiga system page and the homepage strip with new captures.

Steps 2 to 5 can run before the earlier games exist, because the art board and the herding prototype stand alone. Order of landing: code-samples before the website, because the site builds its listings from code-samples on `main`.

## Risks

- **Herding can frustrate.** Flocking that's too loose scatters; too tight, and it's a single blob. Step 5 playtests the feel before anything else is built on it.
- **Cell-built fields can look like a grid.** Step 3 has to show a field that reads as a place, using cell variants and placed details.
- **One shared sprite palette.** The attached dog uses all sixteen sprite colour registers, which the fox and the sheep also use. Step 3 proves the cast reads within them.
- **Flicker.** A tight flock can need more channels on a line than exist, and the dog takes two. The flocking rules, the flock size and penned sheep leaving the sprites all reduce it. Step 4 measures it, and if it's still visible in play, the flock shrinks.
- **Waiting on other games.** The finished Flock depends on three or four earlier games. Their briefs are task 5 of the skill-tree plan; Flock's standalone steps keep moving meanwhile.
- **Scope.** The course is about 30 units. Keep each unit to one concept, and resist adding features after the playtests.
