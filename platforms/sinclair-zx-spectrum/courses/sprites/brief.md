# Course brief: a sprite the Spectrum can show

| | |
|---|---|
| **Status** | Agreed, 3 December 2026. The owner chose its scope, editor, conversion, theme and stages one decision at a time (see [Decisions](#decisions)). |
| **Strand** | Asset |
| **Pattern** | The [sprite pattern](../../../../specifications/course.md#the-sprite-pattern), shared by every machine's sprite course. This is its first course; the stage ids are the pattern's. |
| **Feeds** | Spectrum assembly games that draw sprites. Today these are [Orchard](../../curriculum.md) (pixel sprites), agreed as the first game on 8 December 2026, Garage Door, agreed, and Outer Hull (masked sprites), a proposal, in the [new lineup](../../../../plans/2026-12-04-spectrum-lineup-replacement.md). The course is designed around its techniques, not either game, so it stands if the track's games change. |
| **Assumes** | Nothing. A learner can take it before any assembly game. |
| **Models** | 48K. Stage 6 runs on the page's 48K Spectrum; the other stages check the art itself, which is the same on every model. |
| **Theme** | None. The pilot review compares this course with the themed paging course. |
| **Capabilities** | `@build198x/web` 0.4.3 for the lint, the sprite encoder and the Spectrum's sprite profile; `@asm198x/z80` and `@emu198x/zx-spectrum` for stage 6. All released. |

## What it teaches

A learner who finishes the course can draw a sprite the Spectrum can show and get it onto the screen:

- a sprite is bytes, one bit per pixel;
- each 8×8 cell shows one ink and one paper, and BRIGHT belongs to the whole cell;
- drawing within that limit means lining detail up with the cells;
- art from a modern tool needs its colours snapped to the Spectrum's and its see-through pixels made solid;
- a mask is black where the sprite covers the background and white where it shows through, and it must cover every pixel of the shape;
- the encoder turns lint-clean art into the bytes a program draws.

Drawing talent is not the skill. Every stage starts from supplied art, and the learner changes it within the limits.

## Rules the checks apply

The checks use `@build198x/web`, the same lint `build198x image lint` runs, so the page and the command line can't disagree. Its Spectrum rules were chosen by the owner on 3 December 2026:

- **No see-through pixels.** The Spectrum has no transparency. A pixel with alpha below 255 is a `see-through` finding.
- **Masks are black and white,** like the bits they become: black (0) covers, white (1) shows. Any other colour is a `mask-colours` finding.
- **The shape is every pixel that isn't the sprite's paper,** black unless the stage names another. Each needs black under it in the mask, or it's a `mask-gap` finding. Mask beyond the shape, such as an outline, is allowed.

Findings name the cell by column and row, never by colour alone.

## Editor

Each stage has a pixel editor on the page. It takes its palette, cells and mask colours from the machine's sprite profile in `@build198x/web`, so other machines' sprite courses can reuse it. It is a new component: the site's `SpriteEditor` diagram is a one-colour grid that a C64 lesson uses as it is. The editor has:

- 8×8 cell grid lines, so the cells are always visible;
- the Spectrum's colours with their palette numbers (0–7 and BRIGHT 8–15), so a learner can work from numbers rather than colour;
- keyboard use for moving, drawing and choosing colours;
- PNG export and import, so a learner can move to Aseprite or another tool and bring the art back to be checked;
- a mask layer, which draws in black or white with the sprite outlined on top.

"Check my sprite" lints what's in the editor. "Show me" and "Move on" work as the [course specification](../../../../specifications/course.md#stages) says.

## Stages

Stage ids are stable once published.

### 1. `pixels-and-bytes`: pixels and bytes

- **Idea:** each row of an 8-pixel-wide sprite is one byte, and each bit is a pixel: 1 for ink, 0 for paper.
- **Challenge:** draw the 8×8 shape that eight given bytes describe.
- **Check:** the encoder's bytes for the learner's drawing equal the given ones. A failure names the first row that differs, with both bytes in binary.
- **Wrong solutions:** the shape mirrored left to right (bit order reversed); the right shape shifted down a row.

### 2. `the-colour-rule`: one ink, one paper

- **Idea:** every 8×8 cell shows two colours, one ink and one paper, and BRIGHT applies to both.
- **Challenge:** colour a supplied one-colour 16×16 sprite using at least two inks.
- **Check:** no `cell-colours` findings, and more than one ink across the sprite.
- **Wrong solutions:** a third colour in one cell; bright yellow beside normal red in the same cell; the sprite left in one colour.

### 3. `drawing-within-the-limit`: drawing within the limit

- **Idea:** a picture fits when its detail lines up with the cells, so moving a colour boundary to a cell edge is often the fix.
- **Challenge:** a supplied 16×16 picture clashes in named cells. Rework it until it fits.
- **Check:** the lint passes, and at least four fifths of the original shape's pixels are still shape, so erasing the picture doesn't count.
- **Wrong solutions:** the picture unchanged; the clashing cells cleared to paper.

### 4. `bringing-art-in`: bringing art in

- **Idea:** art from a modern editor uses colours the Spectrum doesn't have, and soft edges with see-through pixels.
- **Challenge:** fix a supplied PNG so the Spectrum can show it. The PNG opens in the editor, so the learner sees the problem pixels straight away. It is also offered as a download, for a learner who wants to work on it in another editor and import it back.
- **Check:** no `off-palette` or `see-through` findings, and no `cell-colours` findings once the colours are snapped. The failure for an off-palette colour names its nearest Spectrum colour. At least four fifths of the PNG's solid pixels are still shape, so clearing the art doesn't count.
- **Wrong solutions:** the PNG unchanged; colours snapped but the see-through edge left; the edge fixed but the colours left.

### 5. `what-shows-through`: making a mask

- **Idea:** a mask says where the sprite covers the background (black) and where the background shows through (white).
- **Challenge:** draw the mask for a supplied sprite.
- **Check:** no `mask-gap` or `mask-colours` findings, and at least some white, so the background shows around the shape. An all-black mask is a box, not a mask.
- **Wrong solutions:** an all-black mask; a mask with a one-pixel gap at the shape's edge; a mask drawn in grey.

### 6. `on-the-machine`: on the machine

- **Idea:** the encoder turns the art into bytes, and a short program draws them: it clears the background where the mask is black, then draws the ink.
- **Challenge:** put a supplied white mushroom over a striped backdrop on the page's Spectrum with no box around it. Its mask starts all black, so the first run shows the mushroom in a black box.
- **Check:** after the display program runs, every pixel on the screen matches what the sprite and its mask should leave: the sprite's ink is there, and the stripes survive wherever the mask is white. Some stripes must show beside the sprite.
- **Reference:** a mask black under the mushroom and one pixel around it. The black edge keeps the white mushroom apart from the white stripes. A mask that fits the mushroom exactly also passes.
- **Wrong solutions:** an all-black mask (the stripes vanish around the shape); a mask with a gap (a stripe shows through the sprite).

The display program is supplied and stays the same whatever the art. The learner changes art, never code. It writes pixels only and leaves the colours alone, so the sprite takes the backdrop's white. A coloured sprite would turn its whole 8×8 cells its colour, stripes included, and look boxed even with a right mask. The page names this colour clash and says why games of the time often kept sprites one colour.

## Decisions

The owner decided these on 3 December 2026:

- **Scope follows the techniques, not one game.** The course teaches drawing a sprite the Spectrum can show, masks included. Whichever assembly games end up needing it point their `after` edge at it. Its "it works" test is stage 6 on the page, not a build of an unbuilt game.
- **A built-in editor with PNG export and import.**
- **The browser uses `@build198x/web` for conversion as well as checks,** so the page shows exactly the bytes the command line would build.
- **No theme.**
- **Six stages,** as above.
- **Sprites are taught the same way on every machine.** This course is the Spectrum's instance of a shared pattern in the course specification. Other machines' sprite courses use the same stage ids, and the editor, lint and encoder take their rules from machine profiles.
- **Sprite sheets and animation are a second course,** [Animating a sprite](../animation/brief.md), which follows this one. This keeps both within the course specification's eight-stage limit.
