# Rebuild Dash: late-era art, a larger runner and scrolling levels

Status: proposal for owner review. Nothing in code-samples or the website changes until the decisions below are agreed.

## Why

Dash is the NES course's first game. Its art is one-colour 8×8 tiles on a black screen: the runner is an 8×8 stick figure, the ground a striped band and the sky empty. The homepage now shows lesson captures at their stored size, which makes the gap with the commercial-polish bar obvious. The owner has chosen a full rebuild rather than a recolour: a late-era NES look, a larger runner, more animation, and scrolling levels. Every lesson will be rewritten.

## Agreed

- **Art direction:** the [art board](../platforms/nintendo-entertainment-system/games/dash/art-board/README.md), built and checked on the NES. It has bold outlines, flat colour with small repeating patterns, and repetition you can see. It includes:
  - clouds, hills, bushes, a tree, a fence, a flagpole and daisies
  - one grass band over earth with lit stones
  - steel spikes on a riveted base, a spiked rolling mine, and spinning coins
  - a 16×24 runner
- **Cartridge:** NROM only. It has one 8 KB CHR: 256 background tiles and 256 sprite tiles, and no bank switching. A larger mapper belongs to a later game.
- **Runner size:** 16×24, built from six 8×8 sprites, two per scanline.
- **Five additions, all in:**
  - a palette for each level (midday, afternoon, sunset, dusk, night), with a moon at night
  - a title screen with a logo
  - sprite animation: a six-frame run, the rolling mine, spinning coins, a coin sparkle, a floating "+1", dust and a hurt flash
  - more scenery
  - animated background tiles: the flag flutters and the daisies sway
- **Scrolling levels,** taught as part of the course.

## Decisions needed before building

1. **The goal of a level.** Today you collect three coins on a single screen. Scrolling suits running to the flagpole at the end, with coins adding to the score. *Recommend:* reach the flag; coins score, and five coins give a life.
2. **Scroll direction.** *Recommend:* right only, with the camera never moving back. It's simpler to teach and true to the period. Two-way scrolling can be an optional experiment.
3. **Level length.** *Recommend:* about four screens (1,024 px) per level, five levels.
4. **The fixed status bar.** *Recommend:* a split at the bottom of the bar using sprite 0, the standard NROM technique. The bar becomes 32 px tall so the playfield sits on the 16×16 grid that palettes use. The alternative, drawing the status bar with sprites, uses sprites the runner and hazards need on the same lines.
5. **Background animation while scrolling.** The flag animates only near the goal; it costs one check per frame. *Recommend:* keep the daisies only if the vertical-blank budget still allows it once column streaming is in.
6. **How learners make the graphics.** Build198x's `image` command has no NES target. The options:
   - (a) Hand-write the tile bytes in the listings, as now. That's direct, but laborious at this scale.
   - (b) Add an NES tile-and-palette target to Build198x, then teach drawing in a PNG and converting it.

   *Recommend:* (b), with one unit that hand-writes a single tile first, so the bytes stay explained. The [graphics specification](../specifications/graphics-and-audio.md) makes making assets part of the curriculum. Option (b) needs an issue on build198x and that work done first.
7. **Unit addresses.** Units will be renumbered. *Recommend:* redirect every old address to its nearest new unit, as the Spectrum retirement did. Retire none silently.

## Limits every step must keep

- **Background tiles:** 256, shared by the game, the title screen, the game-over screen, every animation frame and all text. The art board uses 251, so scrolling must rebuild the art as reusable 16×16 blocks. Moving the title clouds onto the game's positions frees about 20.
- **Sprites:** 64 on screen and 8 per scanline. Level design must keep the runner, the mine, coins and effects within 8 on every line, or the course teaches flicker deliberately.
- **Palettes:** one per 16×16 area, four for the background and four for sprites.
- **Vertical blank:** each frame's screen updates must fit in it: a new column (about 30 tiles plus attribute bytes), the background animation and the palette changes.
- **Taught code only:** every listing contains only code that unit or an earlier unit has taught. Reorder the teaching; never ship code marked "taught later".

## Proposed teaching order

One concept per unit. The count follows from that and isn't fixed. Each unit's program builds and runs. ★ marks new material; the rest reworks existing units.

1. **The cartridge and a palette:** the NROM header, the reset routine and loading colours.
2. **A tile with three colours** ★: the two bitplanes, and why the second plane exists.
3. **A character from six sprites** ★: the 16×24 runner, the OAM buffer and DMA.
4. **Controller input:** moving the runner.
5. **Running animation** ★: a frame timer and a six-frame cycle.
6. **Jumping:** velocity and gravity.
7. **Jump sound.**
8. **Background tiles:** the nametable, 16×16 blocks and the attribute table, used to draw one screen.
9. **Standing on the ground:** solid blocks, named size constants, and two-point checks at both feet.
10. **Walls:** blocking sideways movement against solid blocks.
11. **Scrolling** ★: the scroll register, a camera that follows the runner, two nametables.
12. **A long level** ★: drawing new columns off-screen, and level data.
13. **The status bar** ★: the sprite-0 split, with the score and lives drawn in it.
14. **Coins:** objects placed from level data, collection, the sparkle and the "+1".
15. **Collect sound.**
16. **The rolling mine:** an animated hazard, damage and the hurt flash.
17. **Spikes:** blocks that hurt.
18. **Three lives.**
19. **Reaching the flag** ★: ending a level, and animating background tiles.
20. **Five levels** ★: level tables, a palette per level, faster mines.
21. **Title screen:** the logo and PRESS START.
22. **Game over.**
23. **Polish:** dust, daisies and the moon.
24. **The last yard:** music and the ending, carrying over today's unit 17 tune sequencer.

Today's units 1–17 map onto these, and their audio material carries over unchanged where the code still fits. Today's unit 1 splits into the first three. Units 5, 11, 12, 13, 19 and 20 are new. Units 9 and 10 replace the old collision units.

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Agree this plan** and decisions 1–7. Record the result in a Dash `brief.md` covering the graphics approach, NROM, the goal, scrolling and the limits. Add a `work.md` entry.
2. **Graphics tooling,** if decision 6 is (b): add an NES target to Build198x `image`, covering 2bpp tiles, per-area palettes and the tile budget, with a report. *Verify:* it converts the art board's PNGs back to byte-identical tile data.
3. **Rebuild the art as 16×16 blocks** for scrolling, extending the art board's generator. *Verify:* the build fails on any broken limit. Captures show each level, the title screen and the game-over screen, against the tile, sprite and palette budgets.
4. **Finish the whole game first** in code-samples: the final unit, playable from title to ending, with sprite-per-line and vertical-blank timing measured in Emu198x. *Verify:* it builds with Asm198x, and scripted Emu198x runs reach the flag on every level, lose a life on each hazard and show game over.
5. **Derive the units backwards** from the finished game, each a working subset with its snippets, capture scripts and proof manifest. *Verify:* `build-verification` and `executable-proof` pass in CI for every unit, and each capture script reaches its stated result.
6. **Write the lessons** to the [unit specification](../specifications/unit.md), with predict, trace and change questions where they help. Recapture every image from the scripts. Add redirects. *Verify:* `npm run check:release` passes in the website, and every old Dash address resolves.
7. **Update the homepage and catalogues** with new Dash captures, including the homepage strip. Update the Dash landing page and the NES system page.

Order of landing: code-samples before the website, because the site builds its listings from code-samples on `main`.

## Risks

- **The tile budget.** Scrolling, more scenery and the game-over screen all compete for 256 tiles. Step 3 gives the real count before any lesson depends on it.
- **The sprite-0 split** is timing-sensitive. Prove it in step 4 under Emu198x on NTSC and PAL timing, and on real hardware if available.
- **Scope.** The course roughly grows from 17 units to 24. Keep each unit to one concept, and resist adding features after step 4.
