# Rebuild Starfield: constellations, with a late-era C64 look

Status: in discussion. Decisions 1 to 7 are agreed; the rest are open and are settled one at a time with the owner.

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

- **Starfield introduces** sprite multiplexing, multicolour sprites with animation states, and formations.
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
8. **Sound:** music and effects. Open.
9. **Region:** PAL only, or detect and adapt. Open.
10. **Unit addresses:** where each of today's 17 units redirects. Open.
