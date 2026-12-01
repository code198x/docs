# Dash art board

A prototype for the [Dash rebuild](../../../../../plans/2026-12-01-dash-rebuild.md). It's a standalone NES program that shows the target look: the title screen, the game screen in five level palettes, and the sprite and background animation. It's not the game. Collision, movement and level logic are untouched, and the screen doesn't scroll.

![The current unit 17 capture beside the art board's first level](before-after.png)

![The five level palettes and the title screen](levels.png)

The animations are in [game.gif](game.gif) and [title.gif](title.gif).

## What it proves

Everything runs on NROM, within these limits:

| Limit | Used | Available |
|---|---|---|
| Background tiles (both screens, every animation frame, all text) | 251 | 256 |
| Sprite tiles | 66 | 256 |
| Sprites on any scanline | at most 8 | 8 |
| Palettes per 16×16 area | 1 | 1 |
| Screen cells rewritten each frame for background animation | 9 | well within vertical blank |

`generate.py` paints each screen as colour indices, cuts it into 8×8 tiles and writes a ca65 program. It refuses to write one that breaks a limit: too many tiles, two palettes in one 16×16 area, more than 8 sprites on a line, or more than 64 sprites.

## Rebuild

```sh
python3 generate.py board.asm
asm198x --dialect ca65 board.asm -o board.nes
emu198x-nes --rom board.nes
```

The program shows the title for 240 frames, then cycles the five levels at 150 frames each. The output is deterministic: the same generator gives a byte-identical ROM.

## Known limits of the prototype

- **No scrolling.** It's a single fixed screen, so the scenery is drawn freehand rather than from reusable 16×16 blocks. Step 3 of the plan rebuilds it as blocks.
- **The runner's frames are a first pass.** The arm in the passing pose needs work.
- **Text tiles are white on black,** so the title and game-over screens put their text on black panels.
