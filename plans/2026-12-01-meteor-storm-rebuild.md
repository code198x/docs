# Rebuild Meteor Storm: a scrolling voyage on the 128K

Status: superseded 2026-12-04 by the [lineup plan](2026-12-04-spectrum-lineup-replacement.md), which replaces Meteor Storm. Agreed 2026-12-01, all ten decisions settled. Meteor Storm stays published until the new assembly games replace it, and may return later on its merits.

## Why

Meteor Storm is today's first Spectrum assembly game: a timed, boosted dodge through a meteor field, accepted after native play, with 36 published lessons. A visual review on 1 December 2026 found it closest of the first games to the bar. It still had an empty black playfield, an unframed status area, a plain font and one small meteor shape. The owner chose a late-era look, as for Dash, Flock and Starfield.

The [Spectrum skill tree](../platforms/sinclair-zx-spectrum/curriculum.md) places the rebuild mid-track as a 128K showcase. It introduces double buffering with the shadow screen and software scrolling (added with decision 2). (Changed 1 December 2026: AY music and effects on interrupts moved to [Splash!](../platforms/sinclair-zx-spectrum/games/splash/brief.md), the 128K paging game, and the rebuild reuses them.) Earlier new games teach what else it uses: pixel sprites, object pools, collision and the frame clock; then masked sprites, dirty rectangles, the back buffer and profiling, which [Lamplight](../platforms/sinclair-zx-spectrum/games/lamplight/brief.md) teaches; and 128K paging and AY sound, which Splash! teaches. (Corrected 1 December 2026: masked sprites come from the earlier back-buffer game, because dirty rectangles and the back buffer build on them.) Today's course stays published as the assembly opener until a new first game, [Jarful](../platforms/sinclair-zx-spectrum/games/jarful/brief.md), replaces it, and the rebuild then takes its address.

## Decisions

1. **The design, reopened.** *Agreed 2026-12-01:* the owner chose to rethink the game rather than keep the accepted play exactly. The new core is a **scrolling voyage**.
   - Dodge-and-collect stays, but the game becomes a journey: the storm scrolls as the ship travels a hand-built route through distinct places, such as a belt, a ring planet's shadow and a nebula.
   - The route has forks where the player chooses a safer or a richer path.
   - Boost, lives and checkpoints replace the timed, one-life run.
   - It stays distinct from its neighbours: Starfield (C64) is now the shooter, and the Spectrum BASIC games already have a lander (Touchdown) and a docking game (Drift). It does not add shooting.
2. **Scrolling.** *Agreed 2026-12-01:* Meteor Storm teaches it, and the voyage scrolls vertically.
   - Software scrolling becomes the rebuild's fourth signature technique. It builds on a back buffer from an earlier new game and tile maps from Allotment, so Meteor Storm stays mid-track.
   - The ship flies up the screen and the storm streams down, as today's meteors and stars do. Forks read as left or right branches.
3. **Colour and attribute clash.** *Agreed 2026-12-01:* a single-colour play area, coloured by place. The play area uses one ink and paper at a time, so masked sprites never clash and read cleanly over a detailed backdrop at speed. The colours change by place along the voyage, for example a blue belt or an amber nebula. The status panel and title are in full colour.
4. **The ship.** *Agreed 2026-12-01:* light inertia and free boost.
   - Sideways speed builds up and runs down over a few frames, so dodges feel weighted without being sluggish. This uses fixed-point motion from an earlier game.
   - Boost stays unlimited and doubles the scroll, trading reaction time for distance and points.
   - Keys, and a Kempston or Sinclair joystick, using Allotment's joystick interfaces.
5. **Places and hazards.** *Agreed 2026-12-01:* five places, one new idea each, each with its own colour and backdrop:
   1. an open belt, with meteors in sizes: big ones slow, small ones fast
   2. a dense belt, where the route forks
   3. a ring planet's shadow, where meteors show only as a light sweeps past
   4. a nebula that slows boost and drifts the ship
   5. the storm's heart, combining them before clear space

   Stars to collect appear throughout.
6. **Lives, checkpoints and scoring.** *Agreed 2026-12-01:*
   - Three lives, with an extra one at score milestones. Losing a life restarts the ship at the start of the current place.
   - Score comes from stars, doubled while boosting, and a bonus for taking each place's richer fork. A best score is kept for the session, as today.
   - Game over returns to the title, where an assist option continues from the last place reached.
7. **Layout and graphics.** *Agreed 2026-12-01:* a side panel.
   - The play area is about 24 characters wide, with an 8-character full-colour panel beside it: score, lives, the current place and a voyage map showing the forks taken.
   - Less to redraw each frame than a full-width play area. The target is smooth scrolling at 25 frames a second or better, to be measured by the art board and prototype, not assumed.
   - Masked sprites over a detailed tile backdrop drawn for each place, with meteors in several sizes.
   - **The lessons supply the art,** as for the other rebuilds, and explain how to swap in your own.
   - **Conversion uses Build198x `image`.** It already writes Spectrum `.scr` screens for the title and loading screen. Tiles and masked sprites need a new target, filed before any lesson depends on it.
8. **Sound.** *Agreed 2026-12-01:* a theme for each place.
   - In-play music on two AY channels, with effects on the third.
   - A different theme for each of the five places, changing as the ship crosses into it, so the music marks the journey's progress.
   - A title tune and a game-over phrase.
   - Every tune is our own or clearly licensed, with its provenance kept beside the source.
9. **Machines.** *Agreed 2026-12-01:* every 128K model and the Pentagon: the 128, +2, +2A and +3, and the Pentagon 128.
   - Timing comes from the frame interrupt rather than cycle counting, so the game plays the same on each.
   - The course notes where the models differ: memory contention and paging details.
   - Every model gets test runs. Emu198x has machine crates for the 128K, the Amstrad +2A and +3 class, and the Pentagon 128.
   - No 48K version.
10. **Unit addresses.** *Agreed 2026-12-01:* each old address redirects to the nearest rebuilt unit when the rebuild is published. Several of today's units teach first-game fundamentals (pixel addressing, the frame interrupt, object pools) that move to the new opening game. When that game's units exist, point those redirects at them instead, and update this table with any change to the teaching order.

    | Old unit | Redirects to new unit |
    |---|---|
    | 01 Carry a pixel into the next byte | 6 The ship |
    | 02 Prepare eight horizontal positions | 6 The ship |
    | 03 Find a pixel in Spectrum memory | 6 The ship |
    | 04 Draw the whole ship | 6 The ship |
    | 05 Erase before moving | 2 Double buffering |
    | 06 Give the interrupt a small job | 21 AY music on interrupts |
    | 07 Count frames, choose updates | 25 Measuring the frame |
    | 08 Put steering on the frame clock | 7 Light inertia |
    | 09 Let a meteor move independently | 9 Meteors in sizes |
    | 10 Distinguish a hit from a near miss | 11 Hits and near misses |
    | 11 Give the game clear phases | 13 Lives and checkpoints |
    | 12 Give each object a record | 9 Meteors in sizes |
    | 13 Walk the pool and reuse a slot | 9 Meteors in sizes |
    | 14 Make a storm with an end | 20 The storm's heart |
    | 15 Give meteors a gentle drift | 19 The nebula |
    | 16 Collect something worth the risk | 12 Stars and scoring |
    | 17 Turn a score into readable digits | 5 The side panel |
    | 18 Measure time without counting distance | 25 Measuring the frame |
    | 19 Show seconds and hundredths | 5 The side panel |
    | 20 Hold Space to boost | 8 Boost |
    | 21 Draw once, check twice | 2 Double buffering |
    | 22 Keep the best time and score | 26 Title, loading screen and best score |
    | 23 Make the instructions fit | 26 Title, loading screen and best score |
    | 24 Turn a click into a tone | 23 Effects on the third channel |
    | 25 Give every event a sound | 23 Effects on the third channel |
    | 26 Pay for sound in the frame | 25 Measuring the frame |
    | 27 Break the ship apart | 11 Hits and near misses |
    | 28 Colour the storm by place | 16 Places |
    | 29 Chain storms into a voyage | 14 The route |
    | 30 Let the score outgrow a byte | 12 Stars and scoring |
    | 31 Reward each storm cleared | 15 Forks |
    | 32 Make each storm harder | 17 The dense belt |
    | 33 Remember the furthest storm | 27 Game over and continuing |
    | 34 Let the title play itself | 26 Title, loading screen and best score |
    | 35 Draw a loading screen | 26 Title, loading screen and best score |
    | 36 Keep and share the game | 29 Releasing the game |

## Carried over from today's game

- **The feel the owner accepted after native play:** scattered meteors at independent speeds, stars worth the risk, unlimited boost, and screen motion as travel, not gravity. The rebuild keeps these where its new design allows.
- **C05,** the queued profiling companion for today's unit 20, folds into the rebuild's "Measuring the frame" unit or closes with a note.

## Limits every step must keep

- **Frame time:** scrolling, masked sprites, the AY player and game logic must fit the frame budget on every supported model. Measure the worst case in Emu198x for each one.
- **Memory:** the 128K's pages hold the two screens, the backdrop tiles for five places, the sprites, the route data and five themes. Map the pages before the art is final.
- **Colour:** the play area uses one ink and paper at a time; only the panel and title use full colour.
- **Sound:** three AY channels, two for music and one for effects.
- **Taught code only:** every listing contains only code that unit, an earlier unit or an earlier game has taught.

## Also in scope

- **Pause,** and the **assist option** of decision 6.
- **Accessibility:** meteors must read by shape and brightness against each place's backdrop, the ring shadow's sweep must stay fair and within photosensitivity guidance, and the game's state must be clear without sound.
- **Debugging with the family's tools:** one early unit uses Emu198x with Debug198x symbols; later units use them for the scroll, the double buffer and the route data.
- **Motion in the lessons:** the units on scrolling, inertia, boost and each place use short capture-scripted clips beside their stills.
- **Design your own place:** a closing unit in which learners draw a place as a small PNG, convert it to tiles and route data with Build198x, and fly through it.
- **Pattern Library and Vault:** write up shadow-screen double buffering, vertical software scrolling and AY music on interrupts as Spectrum patterns; add or extend a Vault entry for the Pentagon.
- **Proof beyond one emulator:** confirm timing on each model in a second accurate emulator, and on real hardware where available.

## Proposed teaching order

One concept per unit. The count follows from that and isn't fixed. Units build on the earlier games' code and say which game taught each technique they use.

1. **Two screens:** the 128K's pages and the shadow screen.
2. **Double buffering:** draw on the hidden screen before showing it. On the original 128K, port `$7FFD` bit 3 selects the display source: clear for RAM page 5, set for page 7. Bits 0–2 independently select the page the CPU sees at `$C000–$FFFF`; page 5 is also mapped at `$4000`. See the [Sinclair 128 service manual, §§4.3–4.4](https://www.rwapsoftware.co.uk/DOC/spectrum128servicemanual.pdf#page=6) and the [Vault explanation of bank switching](https://code198x.com/vault/techniques/bank-switching/). First try two visibly different pictures. Change only the display bit to switch pictures, then change only the CPU window and check that the displayed picture stays put. The manual establishes the mechanism, not the rebuild's timing or behaviour on other models.
3. **A backdrop from tiles:** one place's tile map.
4. **Scrolling the backdrop.**
5. **The side panel:** the play area and the full-colour panel.
6. **The ship:** a masked sprite, as the earlier back-buffer game taught.
7. **Light inertia:** sideways speed in fixed point.
8. **Boost:** doubling the scroll.
9. **Meteors in sizes:** masked sprites of several sizes from an object pool.
10. **Watching it work:** Emu198x with Debug198x symbols.
11. **Hits and near misses.**
12. **Stars and scoring.**
13. **Lives and checkpoints.**
14. **The route:** level data for a hand-built course.
15. **Forks:** choosing a path, and the richer-fork bonus.
16. **Places:** colour and backdrop by place.
17. **The dense belt.**
18. **The ring planet's shadow:** a sweeping light.
19. **The nebula:** drag and drift.
20. **The storm's heart:** and clear space.
21. **AY music on interrupts:** recapped from Splash!, with a player for the rebuild's own themes.
22. **A theme per place.**
23. **Effects on the third channel.**
24. **The voyage map** in the panel.
25. **Measuring the frame:** keeping the scroll smooth on every model.
26. **Title, loading screen and best score.**
27. **Game over and continuing.**
28. **Polish:** pause and the remaining details.
29. **Releasing the game:** tape and disk images.
30. **Design your own place.**

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Record the agreed plan** in a rewritten Meteor Storm `brief.md`, keeping the accepted prototype's record as history. Update the `work.md` entry.
2. **Graphics tooling:** file and build a Build198x `image` target for Spectrum tiles and masked sprites. *Verify:* it converts the art board's sources to byte-identical data.
3. **Art board:** a standalone 128K program showing the target look: a scrolling place with the side panel, masked meteors in sizes, the ship and the title. Its generator refuses to build anything that breaks a limit. *Verify:* captures on every supported model, with the frame time measured.
4. **Prototype:** one place with scrolling, the ship, meteors, stars and a checkpoint. *Verify:* scripted runs cross the place and lose a life, on every model.
5. **Playtest with real people:** a beginner, a child and a teacher. Record how the voyage feels, where it frustrates, and how forks are chosen. *Verify:* notes in the Meteor Storm folder in `docs`, with the changes they caused.
6. **Finish the whole game** once the earlier games it builds on exist. *Verify:* it builds with Asm198x; scripted Emu198x runs on every model complete the voyage by each fork, lose lives, continue and reach game over; frame time and memory are measured.
7. **Stress-test the five places.** *Verify:* no BREAKS. Fix any BLEEDS or record why it stays.
8. **Derive the units backwards** from the finished game. *Verify:* CI builds and proves every unit.
9. **Write the lessons,** recapture every image and clip, and add the redirects. *Verify:* `npm run check:release` passes in the website, and every old Meteor Storm address resolves.
10. **Patterns, Vault and pages.**

Steps 2 to 5 stand alone, so they can run before the earlier games exist.

## Risks

- **Frame time.** Scrolling plus masked sprites is the costliest drawing on the Spectrum. Step 3 measures it on every model before the design depends on a frame rate.
- **Model differences.** Contended memory differs between the Sinclair and Amstrad 128Ks, and the Pentagon has none. Timing from the frame interrupt keeps play the same; the art board proves it.
- **The ring shadow.** A hazard you can only see in a sweeping light must stay fair. The playtest checks it.
- **Memory.** Five places of tiles and five themes must fit the pages alongside two screens.
- **Waiting on other games.** The finished game depends on several earlier games; its standalone steps keep moving meanwhile.
- **Scope.** About 30 units. Keep each to one concept.
