# Rebuild Starfield: constellations, with a late-era C64 look

Status: plan agreed 2026-12-01, all ten decisions settled. Next: step 1 rewrites the brief, and step 2 files the Build198x C64 sprite and character-set target. The finished game waits for the earlier games it builds on.

## Why

Starfield is today's first C64 assembly game. A visual review on 1 December 2026 found it far below the machine:
- single-colour hi-res sprites on black
- `*` characters for stars
- a plain-digit status line
- a title that is the word STARFIELD over PRESS FIRE

Commercial C64 shooters of 1983 to 1985 already had multicolour sprites, custom character sets, a drawn logo and explosions.

The owner chose a late-era look, and the [C64 skill tree](2026-12-01-c64-skill-tree.md) moves the rebuild out of the first-game slot so its limits come from the game.

The July 2026 design review's two ways to play forever were fixed in unit 17: enemies spread across the field and home in on the ship. The rebuild keeps that hunt.

## Starfield's place

*Agreed 2026-12-01:* mid-track, as a single-screen shooter, so later scrolling shooters stay distinct.

- **Starfield introduces** sprite multiplexing, multicolour sprites with animation states, formations, and sharing SID voices between music and effects (added with decision 8).
- **Earlier new games teach** what else it uses: custom charsets, raster splits and a status panel, fixed-point motion and object tables, sorting, and a SID music player. Their briefs are agreed separately.
- **Today's Starfield stays published** as the track's opening game until a new first game replaces it. The rebuilt Starfield then takes its address.

## Decisions

1. **What makes it its own.** *Agreed 2026-12-01:* **constellations**.
   - Enemies arrive as constellations: star patterns that hold their shape, then break apart and come for the player's column.
   - Clearing every star of one completes it on a sky chart that fills across the game.
   - The name, the formations and the multiplexing all serve one idea.
   - The silhouette is star shapes, not *Galaga*'s rows. With formations and big waves, the rebuild risked reading as *Galaga*, as Dash risked reading as *Super Mario Bros.* and Flock as *Frogger*.
2. **How a game is won and lost.** *Agreed 2026-12-01:* complete the whole sky chart to win; lose every life and the game ends.
   - Three lives, with an extra one at score milestones.
   - A star that gets past the ship rejoins its constellation for another pass, faster each time. Every constellation can still be completed, so the chart can't be spoiled by one early miss, and the pressure builds instead.
   - Jeopardy comes from lives: anything that reaches the ship costs one (decision 3 says what can). Scripted runs must prove both losing a life and losing the game.
3. **How constellations behave.** *Agreed 2026-12-01:* hold, then peel off.
   - A constellation drifts in and holds its shape, twinkling, long enough to recognise.
   - Stars peel off a few at a time to dive and home on the player's column, as today's hunters do. The rest hold, so the player chooses between picking off the pattern and dealing with the divers.
   - Later constellations add stars that shoot back.
   - A diving star or an enemy shot reaching the ship costs a life.
4. **The ship and its weapon.** *Agreed 2026-12-01:* one shot, no power-ups. The ship slides left and right. Holding fire shoots, with one shot on screen at a time, so a miss costs time and aiming matters. Weapon systems stay an open slot for another game, which keeps Starfield's course on its own techniques.
5. **The sprite budget.** *Agreed 2026-12-01:* hold in characters, dive as sprites. The C64 shows at most 8 sprites on any one line, even with multiplexing.
   - A holding constellation is drawn in custom characters, so its pattern can have any number of stars on a line. It appears by fading in, star by star.
   - A star that peels off becomes a multiplexed sprite.
   - The ship, its shot, the divers, enemy shots and explosions share the 8 channels. If a line overflows, explosions drop a frame first; the ship and its shot never do.
6. **Graphics.** *Agreed 2026-12-01:* a moving starfield in characters.
   - **Backdrop:** star layers in custom characters, animated pixel by pixel within their cells so the field streams past at two or three speeds. That gives parallax without scrolling. Stars twinkle by colour.
   - **Status panel:** a raster split gives it its own font and colours.
   - **Colour:** a colour theme per constellation.
   - **Sprites:** multicolour sprites with animation states for the ship, the divers and explosions.
   - **Title:** a bitmap screen with a logo.
   - **The lessons supply the art,** as for Dash and Flock: PNG sources plus converted data, so every learner reaches a game that looks finished. The lessons explain how the art was made and how to swap in your own.
   - **Conversion uses Build198x `image`.** It already writes C64 Koala and Art Studio bitmaps, which covers the title. Multicolour sprites and character sets need a new target, filed as a Build198x issue before any lesson depends on it.
7. **Waves and the sky chart.** *Agreed 2026-12-01:* one real sky, about eight constellations.
   - Real constellations from one season's sky, for example a northern winter sky with Orion, Taurus, Gemini and Auriga, simplified to the character grid. The art step chooses the eight.
   - They read instantly, and the finished chart is a real sky.
   - Each constellation adds pressure: faster dives, more stars peeling off at once, and stars that shoot back from about the third.
8. **Sound.** *Agreed 2026-12-01:* music during play.
   - In-game music on two SID voices, with effects on the third. Big moments take a voice briefly.
   - A title tune, and a jingle as each constellation completes.
   - Starfield teaches sharing voices between music and effects; an earlier game teaches the music player itself.
   - Every tune is our own or clearly licensed, with its provenance kept beside the source.
9. **Region.** *Agreed 2026-12-01:* detect and adapt, as Dash and Flock do.
   - At start-up the game counts the lines in a frame: 312 on PAL, 262 or 263 on NTSC.
   - It then picks tables for speeds, the music tempo and the raster positions of the split and the multiplexer.
   - PAL and NTSC C64s also differ in cycles per line (63 against 64 or 65), so raster-timed code is checked on both.
10. **Unit addresses.** *Agreed 2026-12-01:* each old address redirects to the new unit covering the same idea, when the rebuilt Starfield is published. If the teaching order changes during the build, update this mapping with it.

    | Old unit | Redirects to new unit |
    |---|---|
    | 1 Ship on Screen | 2 The ship |
    | 2 Joystick Movement | 3 Sliding and firing |
    | 3 Screen Edges | 3 Sliding and firing |
    | 4 Fire Button Shoots | 3 Sliding and firing |
    | 5 Laser Sound | 20 Effects and jingles |
    | 6 Enemy Appears | 4 A constellation appears |
    | 7 Direct Hit | 5 Hitting a star |
    | 8 Explosion | 11 Explosions |
    | 9 Scoring Points | 14 The status panel |
    | 10 Enemy Waves | 16 Eight constellations |
    | 11 Player Death | 12 Lives |
    | 12 Game Over | 22 Winning and game over |
    | 13 Three Lives | 12 Lives |
    | 14 Life Lost Flash | 12 Lives |
    | 15 Starfield | 1 The sky |
    | 16 Title Screen | 21 The title screen |
    | 17 The Curve | 16 Eight constellations |

## Carried over from the July design review

The [July 2026 design review](../platforms/commodore-64/games/starfield/design-stress-2026-07-05.md) found two ways to play forever, both fixed in unit 17: parking under the spawn column, and enemies that never reached a moving ship. The rebuild must not reintroduce either. Divers home on the player's column and constellations spread across the field, and a fresh design stress test runs on all eight constellations before units are derived. Scripted runs prove losing a life and losing the game, not only winning.

## Limits every step must keep

- **Sprites:** at most 8 on any one line, even with multiplexing. The ship and its shot never drop a frame.
- **Characters:** 256 per character set, shared by the backdrop's animated star layers, every constellation pattern, the status panel's font and the sky chart. Count them at each step.
- **Colour:** in multicolour character mode, three colours are shared across the screen and one is chosen per cell.
- **Raster time:** the multiplexer, the status split, the star animation, the music player and game logic must fit in one frame on PAL and on NTSC. Measure the worst case in Emu198x.
- **Memory:** the VIC-II sees one 16 KB bank at a time, which must hold the screen, the character set and the sprite data in use.
- **Taught code only:** every listing contains only code that unit, an earlier unit or an earlier game has taught.

## Also in scope

- **Pause,** and an **assist option** on the title screen: slower dives and an extra life, for families and younger players.
- **Accessibility:**
  - Divers and enemy shots must stand out from the twinkling backdrop by brightness and shape, not colour alone.
  - Twinkling and explosions stay within photosensitivity guidance.
  - The game's state must be clear without sound.
- **Debugging with the family's tools:** one early unit uses Emu198x with Debug198x symbols. Later units use them for the multiplexer, the raster split and the hunt.
- **Motion in the lessons:** the units on the streaming sky, peeling, the hunt and multiplexing use short capture-scripted clips beside their stills.
- **Design your own constellation:** a closing unit in which learners draw a constellation as a small PNG, convert it with Build198x, and play it in the game.
- **Pattern Library and Vault:** write up sprite multiplexing, characters animated within their cells, and sharing SID voices as C64 patterns.
- **Proof beyond one emulator:** confirm the multiplexer and raster timing in a second accurate C64 emulator, on PAL and NTSC, and on real hardware if one is available.

## Proposed teaching order

One concept per unit. The count follows from that and isn't fixed. Units build on the earlier games' code and say which game taught each technique they use.

1. **The sky:** a custom character set and star layers animated within their cells.
2. **The ship:** a multicolour sprite with animation states.
3. **Sliding and firing:** one shot on screen at a time.
4. **A constellation appears:** a pattern drawn in characters, fading in star by star.
5. **Hitting a star:** the shot against characters in the pattern.
6. **A star peels off:** from characters to a sprite.
7. **The hunt:** homing on the player's column.
8. **Watching it work:** Emu198x with Debug198x symbols.
9. **More divers than sprites:** multiplexing on raster interrupts, sorted by height.
10. **Too many on one line:** priorities, and dropping a frame.
11. **Explosions:** animation states.
12. **Lives:** losing one, three of them, and extras at milestones.
13. **Escapees return:** a missed star rejoins for a faster pass.
14. **The status panel:** the raster split, score, lives and chart progress.
15. **The sky chart:** completing a constellation.
16. **Eight constellations:** a pattern table, colour themes and the ramp.
17. **Stars that shoot back.**
18. **Same speed everywhere:** detecting PAL or NTSC, and the tables.
19. **Music during play:** sharing SID voices between music and effects.
20. **Effects and jingles.**
21. **The title screen:** a bitmap logo.
22. **Winning and game over.**
23. **Polish:** pause, the assist option and the remaining details.
24. **Design your own constellation.**

## Work, in order

Each step lands as its own pull request, and each says how it was verified.

1. **Record the agreed plan** in a rewritten Starfield `brief.md`, replacing today's design. Update the `work.md` entry.
2. **Graphics tooling:** file and build a Build198x `image` target for C64 multicolour sprites and character sets. *Verify:* it converts the art board's sources to byte-identical data.
3. **Art board:** a standalone C64 program showing the target look: the streaming sky, a constellation in characters, multiplexed divers, the status panel and the title. Its generator refuses to build anything that breaks a limit. Review the eight constellations for readability on the grid. *Verify:* captures on PAL and NTSC within the sprite, character, colour and raster budgets.
4. **Prototype:** one constellation with holding, peeling, the hunt and multiplexing, and nothing else. Measure how often a line overflows. *Verify:* scripted runs complete the constellation and lose a life.
5. **Playtest with real people:** a beginner, a child and a teacher. Record how the hunt feels, where it frustrates, and how long a constellation takes. *Verify:* notes in the Starfield folder in `docs`, with the changes they caused.
6. **Finish the whole game** once the earlier games it builds on exist. *Verify:* it builds with Asm198x, scripted Emu198x runs on PAL and NTSC complete the chart, lose a life to a diver and to a shot, and reach game over, raster time is measured against the limits, and a second emulator shows the same timing.
7. **Stress-test the eight constellations.** *Verify:* no BREAKS. Fix any BLEEDS or record why it stays.
8. **Derive the units backwards** from the finished game. *Verify:* CI builds and proves every unit, and each capture script reaches its stated result.
9. **Write the lessons** to the [unit specification](../specifications/unit.md), recapture every image and clip, and add the redirects. *Verify:* `npm run check:release` passes in the website, and every old Starfield address resolves.
10. **Patterns, Vault and pages.**

Steps 2 to 5 stand alone, so they can run before the earlier games exist. Order of landing: code-samples before the website.

## Risks

- **The multiplexer** is the hardest code in the course. Step 4 proves it on one constellation, on PAL and NTSC, before anything else depends on it.
- **Raster time.** Multiplexing, the split, the star animation and music all compete for each frame. Step 3 measures the budget.
- **Character budget.** Star layers, eight patterns, the font and the chart share 256 characters.
- **Readability.** Real constellations must read on a 40 by 25 grid. Step 3 checks each one.
- **Waiting on other games.** The finished Starfield depends on several earlier games; its standalone steps keep moving meanwhile.
- **Scope.** The course is about 24 units, up from 17. Keep each unit to one concept.
