# Meteor Storm art board

A first proposal for the look of the 48K game, drawn on 9 December 2026 for the owner to judge. It answers the visual review of 1 December 2026, which found an empty black playfield, an unframed status area, a plain font and one small meteor shape. It is three still screens, not the game.

**Accepted by play on 9 December 2026.** The look was built into a prototype of the finished layer-4 game ([code-samples#496](https://github.com/code198x/code-samples/pull/496)), with three rock sizes and 10 points for each rock passed. The owner played it and approved it. The teaching checkpoints have not changed yet.

| Today | Proposed |
|---|---|
| ![Today's flight](today-play.png) | ![The proposed flight](play.png) |
| ![Today's title](today-title.png) | ![The proposed title](title.png) |

[boost.png](boost.png) shows the flight while boosting: a flame under the ship and the speed reading in red.

## What changes

- **A starfield** behind the storm, so the playfield is never empty.
- **Meteors in three sizes,** each a lumpy rock with craters and a dithered shadow side.
- **A ship with more shape,** and a flame while boosting.
- **A status panel** on blue: time, score and speed on one line; below them a track with a mark that shows how far through the storm the ship is, and the storm's number.
- **A font of our own:** thin, wide letters with one-pixel strokes. The first version drew each stroke two pixels thick; the owner found that it looked like a Commodore 64's, so it was redrawn.
- **A title** with the name in large letters built from the same font, and a launch bar.
- **No key strip.** The first version kept the keys along the bottom; the owner chose to drop it. The title already gives the keys.

## What stays

- The play area's size and the ship's position, so the accepted play and its checked course are untouched.
- The colour bands: whatever falls takes the ink of the band it is in. A rock crossing two bands shows both colours, as it does today. One rock on the board shows this on purpose.

## What it would cost, and what is not yet known

- **Meteor sizes change play.** Today every meteor has one shape and one hit box. The owner decided on 9 December 2026 that each size gets its own hit box, so the course changes and must be checked again.
- **The starfield and the sprites share pixels.** The game draws by flipping pixels, so a star under a rock flickers as the rock passes. Whether that reads as sparkle or as a fault needs to be seen moving.
- **Drawing time is unmeasured.** Larger rocks take longer to draw, and unit 21 teaches the drawing budget. The board proves nothing about it.
- **The font costs memory and a routine.** About forty letters of eight bytes each, and a print routine that no longer leans on the ROM's letters. That is new teaching, and the layer map would need to say where it goes.
- **The track is a new feature,** not only a new look.
- **Three screens only.** The result screens, the destroyed ship and the loading screen are not drawn. The published loading screen may already meet the bar.

## Rebuild

```sh
python3 generate.py .
```

`generate.py` paints each screen as a Spectrum screen: a bitmap, and one ink, one paper and one brightness for each cell. It cannot write a picture the machine could not show. It writes a PNG and a `.scr` for each screen; the `.scr` files load on a Spectrum or in Emu198x. The output is the same every time. `today-play.png` and `today-title.png` are captures of the published game's final program, taken with Emu198x-Spectrum.
