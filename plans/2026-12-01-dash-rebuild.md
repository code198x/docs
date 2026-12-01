# Rebuild Dash: late-era art, a larger runner and scrolling levels

Status: reworked on 2026-12-01 for its place mid-track. The [NES skill tree](../platforms/nintendo-entertainment-system/curriculum.md) showed the rebuild introducing 21 techniques, three times the Spectrum's Meteor Storm. The owner moved it mid-track as the movement and scrolling showcase, as with the Amiga's Flock, and agreed four simpler games to come first: [Pop-up](../platforms/nintendo-entertainment-system/games/pop-up/brief.md), [Orchard](../platforms/nintendo-entertainment-system/games/orchard/brief.md), [Rink](../platforms/nintendo-entertainment-system/games/rink/brief.md) and [Fresh Coat](../platforms/nintendo-entertainment-system/games/fresh-coat/brief.md). Dash keeps its race, art, decisions and tooling. It now introduces seven techniques and recaps the rest, and the owner used the room freed to add a rival runner. Today's Dash stays published until the rebuild replaces it at the same address. The owner agreed the rework on 1 December 2026.

Plan agreed 2026-12-01, all ten decisions settled, and reworked the same day; decisions 7, 8 and 10 changed with the move, and an eleventh adds the rival. Step 1 is done: the [brief](../platforms/nintendo-entertainment-system/games/dash/brief.md) records it. Next is step 2, the Build198x NES target.

## Why

Dash was the NES course's first game. Its art is one-colour 8×8 tiles on a black screen: the runner is an 8×8 stick figure, the ground a striped band and the sky empty. The homepage now shows lesson captures at their stored size, which makes the gap with the commercial-polish bar obvious. The owner has chosen a full rebuild rather than a recolour: a late-era NES look, a larger runner, more animation and scrolling levels. Every lesson will be rewritten.

## Agreed

- **Art direction:** the [art board](../platforms/nintendo-entertainment-system/games/dash/art-board/README.md), built and checked on the NES. It has bold outlines, flat colour with small repeating patterns, and repetition you can see. The way it's drawn is agreed. Its subject matter is still open: decision 1 may change the goal, the wall and the scenery.
- **Cartridge:** NROM only. It has one 8 KB CHR: 256 background tiles and 256 sprite tiles, and no bank switching. A larger mapper belongs to a later game.
- **Runner size:** 16×24, built from six 8×8 sprites, two per scanline.
- **Five additions, all in:**
  - a palette for each level, with a night-only sprite such as a moon
  - a title screen with a logo
  - sprite animation: a six-frame run, the rolling mine, spinning coins, a coin sparkle, a floating "+1", dust and a hurt flash
  - more scenery
  - animated background tiles
- **Scrolling levels,** taught as part of the course.

## Decisions

1. **World theme and goal: originality.** *Agreed 2026-12-01:* Dash is a **cross-country race**. Each level is a stage through a different place, for example a meadow, a forest, a village, a coast, and a night run. Each stage ends at a **finish banner with tape**, with bunting and spectators near the end. The reason: a right-scrolling platformer ending at a flagpole, with brick blocks, coins, rounded hills, bushes and white clouds, reads as *Super Mario Bros.*, even though every pixel is original. Coins, bricks, the mine and the spikes are rethemed to fit the race, for example medals or tokens, hay bales or crates, rolling barrels, and hurdles or thorn hedges. Step 3 settles them, with an originality review against well-known games before the art is frozen.
2. **How a level is won.** *Agreed 2026-12-01:* reach the finish tape before the stage clock runs out. Tokens add to the score, and five give a life. Time left at the finish becomes a bonus. Running out of time costs a life. The clock removes July's safe camping (F1).
3. **Scroll direction.** *Agreed 2026-12-01:* right only. The camera follows the runner forwards and never moves back, like a race course, so new columns are only ever drawn on one side. Two-way scrolling can be an optional experiment.
4. **Level length.** *Agreed 2026-12-01, then reopened the same day:* the starting point is stages that grow from three screens to six: 3, 4, 5, 6 and 6 screens of 256 px. The owner wants to consider longer stages, perhaps up to about twelve screens. Settle the lengths after the stage-1 playtests (step 5), using how long a first run takes and where players lose lives. The cartridge doesn't limit length, because level data costs about one byte per 16 px column. Any stage longer than about six screens gets a mid-stage checkpoint, a place to restart after losing a life, and that adds a unit.
5. **The fixed status bar.** *Agreed 2026-12-01:* a split on sprite 0. The bar is background tiles at the top of the screen, showing the score, time, lives and stage. A sprite at its bottom edge triggers the PPU's sprite-0 hit, and the program then sets the playfield's scroll. The bar is 32 px tall, so the playfield sits on the 16×16 grid that palettes use.
6. **Background animation while scrolling.** *Agreed 2026-12-01:* animate everything the budgets allow, using one general system: a list of animated cells, rewritten during vertical blank beside column drawing. In priority order:
   1. the finish banner
   2. flowers and bunting
   3. water on the coast stage
   4. lamps at night

   Each animation frame also costs background tiles, so whatever lies past the vertical-blank time measured in step 4, or past the 256-tile budget measured in step 3, is dropped from the bottom of the list. The finish-line unit teaches the system; the polish unit adds the rest.
7. **How learners get the graphics.** *Agreed 2026-12-01:*
   - **The lessons supply the art.** Each unit provides the PNG sources and the converted tile, palette and screen data it needs, so every learner reaches a game that looks finished.
   - **Learners are welcome to bring their own.** The lessons explain how the supplied art was made and converted, and how to swap in replacements. They suggest alternatives: any pixel editor with Build198x `image`, a dedicated NES tile editor, or tile bytes written by hand.
   - **The bytes stay explained.** Meet the Machine and Pop-up teach tile bytes; Rink teaches converting art; Dash adds converting whole stages.
   - **The conversion tool** is a new NES target for Build198x `image` ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)). It produces the supplied data reproducibly, and it's the tool the lessons teach for making new art. It lands before any lesson depends on it.

   This meets the [graphics specification](../specifications/graphics-and-audio.md): supplied assets support the learner, and the lessons still teach how assets are made and why they work.
8. **Target region.** *Agreed 2026-12-01:* detect and adapt, so both regions play the same. *Reworked the same day:* the owner moved region detection to the first game. Pop-up teaches detecting NTSC, PAL and Dendy-style consoles, and Rink teaches speed constants for each region. Dash recaps them in its clock unit, and every listing carries the tables from unit 1.
9. **How the runner moves.** *Agreed 2026-12-01:* all four late-era movement features, a unit each. Speed builds up and runs down, with a skid. Holding B sprints, for a race's risk and reward. Holding A longer jumps higher. Jumps get a few frames' grace after leaving an edge, and an early press still counts on landing. Speeds use fixed-point sub-pixel values. The units link to the Craft section's Game Feel material.
10. **Unit addresses.** *Agreed 2026-12-01, reworked the same day:* each old address redirects to the unit that now covers the same idea, in whichever game teaches it. The redirects go live when the rebuild replaces today's Dash, by which time the four earlier games are published. If a teaching order changes during the build, update this mapping with it.

    | Old unit | Redirects to |
    |---|---|
    | 1 See Your Character | Pop-up 4, one critter from sprites |
    | 2 Controller Input | Meet the Machine 10, the joypad |
    | 3 Jump | Fresh Coat 8, the fixed-height jump |
    | 4 Obstacle | Dash 15, a rolling hazard |
    | 5 Jump Sound | Dash 8, jump and land sounds |
    | 6 Background Tiles | Pop-up 2, the nametable |
    | 7 Platform Collision | Fresh Coat 4, falling until standing |
    | 8 Wall Collision | Fresh Coat 6, walls |
    | 9 Collectible Items | Dash 14, tokens |
    | 10 Score Display | Pop-up 13, a score from font tiles |
    | 11 Collect Sound | Dash 14, tokens |
    | 12 Hazard Tiles | Dash 16, blocks that hurt |
    | 13 Three Lives | Dash 17, lives |
    | 14 Game Over Screen | Dash 24, game over and continue |
    | 15 Title Screen + Restart | Dash 23, title, assist and pause |
    | 16 Integration + Polish | Dash 25, polish |
    | 17 The Last Yard | Dash 26, the finished game |

11. **A rival runner.** *Agreed 2026-12-01:* with the room the move freed, every stage gets a computer rival. It runs a set route from a table of waypoints, moved smoothly between them with Rink's fixed point, in its own palette. It never touches the runner or the hazards. A progress strip in the status bar shows both runners' places, and finishing ahead earns a bonus. A lost life restarts both. The assist option slows the rival. Each rival route is set from a reference run and checked as beatable with a clear margin in both regions.

## Carried over from the July design review

The [July 2026 design review](../platforms/nintendo-entertainment-system/games/dash/design-stress-2026-07-05.md) found problems the rebuild must fix rather than reproduce:

- **F1, hazards you can sit out.** The player can wait on the ledge until the mine has passed, at no risk. Holding A keeps jumping, because the jump checks whether the button is down rather than whether it has just been pressed. Scrolling towards a goal removes most camping. Also:
  - Trigger the jump on a new press only.
  - Make sure no safe perch covers the whole level, using hazards at ledge height or a gentle time pressure.
- **F2, the score breaks after nine.** The score is a single digit, and from 10 it shows the wrong characters. The new status bar counts in decimal digits, with a test that scores past 99.
- **F4, a coin hidden behind the wall.** Each level's design must make every coin's route readable.

Before the lessons are written, run a fresh design stress test on the five levels. Three queued `work.md` items refer to today's unit 17: R4e (the tune sequencer contracts), C09c (the complete-request companion) and C09e (feedback on collection). Fold each into the matching new unit, or close it with a note, when its unit is rebuilt.

## Limits every step must keep

- **Background tiles:** 256, shared by the game, the title screen, the game-over screen, every animation frame and all text. The art board uses 251, so scrolling must rebuild the art as reusable 16×16 blocks. Moving the title clouds onto the game's positions frees about 20.
- **Sprites:** 64 on screen and 8 per scanline. Level design must keep the runner, the mine, coins and effects within 8 on every line, or the course teaches flicker deliberately.
- **Palettes:** one per 16×16 area, four for the background and four for sprites.
- **Vertical blank:** each frame's screen updates must fit in it: a new column (about 30 tiles plus attribute bytes), the background animation and the palette changes.
- **Taught code only:** every listing contains only code that unit or an earlier unit has taught. Reorder the teaching; never ship code marked "taught later".

## Also in scope

- **Sound for the new events:** landing, hurt, spikes, reaching the goal, an extra life, pause, and a short phrase at the start of each level. This builds on the sound effects and tunes from tables that Pop-up teaches.
- **Pause and continue:** Start pauses the game. Game over offers to continue from the level reached, with the score reset.
- **Accessibility:**
  - Hazards must read clearly in every level palette, not by colour alone. The dusk and night palettes are the risk.
  - Keep the hurt flash within photosensitivity guidance. It's a small area, but today's 7.5 flashes per second deserves a check.
  - The browser player's keyboard and touch controls must suit a long scrolling game.
- **Pattern Library and Vault:**
  - Most of the techniques already have NES patterns and Vault entries, which the [brief](../platforms/nintendo-entertainment-system/games/dash/brief.md#learning-and-connections) lists and the lessons link to. They include the multi-sprite OAM pattern, the sprite-zero split, nametable scrolling, column feeding and the PPU entry.
  - New work: an NROM Vault entry, and patterns for animating background cells in a scrolling view, for converting a stage from a PNG, and for a waypoint-driven rival. Region detection's pattern belongs to Pop-up.
- **An assist option:** a title-screen choice of a longer clock and more lives, for families and younger players.
- **Design your own stage:** a closing unit in which learners draw a small PNG, one pixel per 16×16 block and one colour per block type. Build198x converts it to stage data, and they play the stage they made. The conversion extends [build198x#136](https://github.com/build198x/build198x/issues/136).
- **Motion in the lessons:** movement can't be seen in a still. The units on acceleration, sprinting, jumping, forgiving jumps, scrolling and animation use short capture-scripted Emu198x clips beside their stills.
- **Debugging with the family's tools:** Fresh Coat teaches breakpoints, watching variables and stepping with Debug198x symbols. Dash's units use them where bugs are likely: the camera, column drawing, the sprite-0 split and the rival.
- **Proof beyond one emulator:** confirm the sprite-0 split and frame timing in a second accurate emulator, and on real hardware via a flash cartridge if one is available.

## Teaching order

One concept per unit. The count follows from that and isn't fixed. Each unit's program builds and runs. ★ marks a technique Dash introduces; the rest recap the four earlier games. The [brief](../platforms/nintendo-entertainment-system/games/dash/brief.md#runnable-development-sequence) gives each unit's result and check.

1. **Off the starting line:** the runner and the first screen, recapping Rink's six-sprite character and the 16×16 blocks.
2. **Walking as Fresh Coat did:** tile collision and a fixed jump, and why they feel stiff for a race.
3. **Speeding up and slowing down** ★: running with momentum, and a skid.
4. **Sprint** ★: holding B raises top speed.
5. **Running animation:** the cycle timed by speed, with a skid frame.
6. **A jump that feels right** ★: holding A longer jumps higher.
7. **Forgiving jumps** ★: grace after an edge, and an early press counted on landing.
8. **Jump and land sounds.**
9. **Scrolling** ★: the scroll register, a camera, two nametables.
10. **A long stage** ★: drawing columns off-screen.
11. **A stage from a PNG** ★: stage data converted with Build198x.
12. **The status bar** ★: the sprite-0 split.
13. **The stage clock:** a decimal countdown, seconds for each region, the time bonus.
14. **Tokens:** objects placed from stage data, the sparkle and the "+1".
15. **A rolling hazard:** damage and the hurt flash.
16. **Blocks that hurt.**
17. **Lives:** a life lost to a hazard or the clock, and an extra life for tokens.
18. **The finish line** ★: animating background cells while scrolling.
19. **A rival** ★: a runner driven by waypoints.
20. **The race in the status bar:** a progress strip, and a bonus for beating the rival.
21. **Checkpoints,** only if stages pass about six screens.
22. **Five stages** ★: stage tables and a palette for each.
23. **Title, assist and pause.**
24. **Game over and continue.**
25. **Polish:** dust and more animated scenery.
26. **The finished game:** music and the ending.
27. **Design your own stage:** drawing a stage as a PNG and playing it.

Today's units map onto these as decision 10 records, some of them into the earlier games.

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Record the agreed plan** in a Dash `brief.md` covering the theme, goal, graphics approach, NROM, scrolling, movement, region and limits. Update the `work.md` entry.
2. **Graphics tooling:** add an NES target to Build198x `image` ([#136](https://github.com/build198x/build198x/issues/136)), covering 2bpp tiles, per-area palettes and the tile budget, with a report. *Verify:* it converts the art board's PNGs back to byte-identical tile data.
3. **Rebuild the art as 16×16 blocks** for scrolling and for the agreed theme, extending the art board's generator. Review it for originality. *Verify:*
   - The build fails on any broken limit.
   - Captures show each level, the title screen and the game-over screen within the tile, sprite and palette budgets.
   - Hazards stay readable in every palette.
4. **Build stage 1 completely** before the rest: the final art, movement, scrolling, the status bar and clock, one hazard, tokens, the rival and the finish. *Verify:*
   - It runs within the tile, sprite and vertical-blank budgets, and the sprite-0 split holds.
   - Scripted runs finish the stage, and lose a life to the hazard and to the clock.
   - A reference run beats the rival with a clear margin, in both regions.
5. **Playtest stage 1 with real people:** a beginner, a child and a teacher, plus one beginner working through the first few lessons in draft. Record what each found hard or unclear, how long a first run took, and where lives were lost. Settle decision 4 from this. *Verify:* notes are written up in the Dash folder in `docs`, with the changes they caused.
6. **Finish the whole game** in code-samples: the final unit, playable from title to ending, with sprite-per-line and vertical-blank timing measured in Emu198x. *Verify:*
   - It builds with Asm198x.
   - Scripted Emu198x runs, on both NTSC and PAL timing, reach the finish on every stage, lose a life on each hazard and to the clock, score past 99, pause, and continue after game over.
   - Stage times match between NTSC and PAL within a frame per second.
   - A second emulator, and real hardware where available, shows the same split and timing.
7. **Stress-test the level design** with a fresh design-stress pass on all five levels, before units are derived. *Verify:* no BREAKS. Fix any BLEEDS or record why it stays.
8. **Derive the units backwards** from the finished game, each a working subset with its snippets, capture scripts and proof manifest. *Verify:* `build-verification` and `executable-proof` pass in CI for every unit, and each capture script reaches its stated result.
9. **Write the lessons** to the [unit specification](../specifications/unit.md), with predict, trace and change questions where they help. Link the movement units to Game Feel. Recapture every image from the scripts, with short clips for the units that teach motion. Add redirects. *Verify:* `npm run check:release` passes in the website, and every old Dash address resolves.
10. **Patterns, Vault and pages:**
   - Add the NES patterns and Vault entries listed above.
   - Update the homepage strip, the Dash landing page and the NES system page with new captures.
   - Check the browser player's controls for the new game.

Order of landing: code-samples before the website, because the site builds its listings from code-samples on `main`.

## Risks

- **The tile budget.** Scrolling, a new theme, more scenery and the game-over screen all compete for 256 tiles. Step 3 gives the real count before any lesson depends on it.
- **The sprite-0 split** is timing-sensitive. Steps 4 and 6 prove it in two emulators, and on hardware where possible.
- **Scope.** The course is about 27 units, one fewer if no stage needs checkpoints, against 35 before the move. Keep each unit to one concept, and resist adding features after the stage-1 playtests.
- **The rival.** A route that's too easy makes the bonus free; one that's too hard makes the race feel lost. Each route is tuned from the stage-1 playtests and checked by a reference run in both regions.
