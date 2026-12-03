# Course brief: animating a sprite

| | |
|---|---|
| **Status** | Proposal, 3 December 2026. The owner chose to cover sprite sheets and animation as a second course, after the [sprite course](../sprites/brief.md), and chose its four stages. Its checks and wrong solutions below are a draft for review. |
| **Strand** | Asset |
| **Pattern** | The [animation pattern](../../../../specifications/course.md#the-animation-pattern), shared by every machine's animation course. |
| **Follows** | [A sprite the Spectrum can show](../sprites/brief.md). It reuses that course's editor, rules and display program. |
| **Feeds** | Spectrum assembly games with animated sprites. No agreed game names it yet. As with the sprite course, it is designed around its techniques, not one game. |
| **Models** | 48K. Stage 4 runs on the page's 48K Spectrum; the other stages check the art itself. |
| **Theme** | None, like the sprite course. |
| **Capabilities** | The sprite encoder in `@build198x/web` with frames (see the [build plan](../../../../plans/2026-12-03-sprite-course.md)); `@asm198x/z80` and `@emu198x/zx-spectrum` for stage 4. |

## What it teaches

A learner who finishes the course can turn a set of drawings into an animation the Spectrum plays:

- a sprite sheet is frames of one size laid out on a grid, read left to right and top to bottom;
- every frame follows the cell rule and has its own mask;
- frames line up on a shared anchor, so the sprite doesn't jump between them;
- the Spectrum draws 50 frames a second, so how long each drawing stays up sets the animation's speed;
- the encoder turns the sheet into frames of bytes, in order, that a program plays.

Moving a sprite a pixel at a time needs pre-shifted copies. That is drawing code, not art, so the games teach it.

## Stages

Stage ids are stable once published. The learner changes art and timings, never code.

### 1. `a-sheet-of-frames`: a sheet of frames

- **Idea:** a sheet holds every frame of an animation at one size on a grid, and the encoder reads them in order.
- **Challenge:** arrange four supplied 16×16 drawings of a walk cycle into a sheet, in the order they play, each with its mask.
- **Check:** the sheet divides into 16×16 frames; it has four frames; each frame passes the lint, mask included; and frame *n* holds the *n*th drawing.
- **Wrong solutions:** two frames swapped; a frame placed 4 pixels off the grid, so it straddles two frames; a frame with no mask.

### 2. `keeping-frames-aligned`: keeping frames aligned

- **Idea:** frames share an anchor, such as where the feet touch the ground, so the sprite stays put while its drawing changes.
- **Challenge:** one frame of a supplied walk cycle is drawn a pixel too high, so the sprite bobs. Fix it.
- **Check:** in every frame, the lowest row of the shape is the sheet's ground line, and every frame still passes the lint.
- **Wrong solutions:** the sheet unchanged; the wrong frame moved two pixels, so it now sits too low.

### 3. `timing-frames`: timing frames

- **Idea:** the Spectrum draws 50 frames a second, and each drawing stays up for a whole number of them, so a drawing held for 6 frames gives a little over 8 drawings a second.
- **Challenge:** set how long each drawing of the walk cycle stays up so it plays at about 8 drawings a second, with one held pose twice as long.
- **Check:** the durations, in 50ths of a second, give between 7 and 9 drawings a second across the cycle, and the held pose stays up for twice as long as the others.
- **Wrong solutions:** every drawing held for 1 frame (too fast to read); durations entered in milliseconds; the held pose the same as the rest.

### 4. `animated-on-the-machine`: animated on the machine

- **Idea:** a program plays the frames in order, each for its duration, waiting for the frame interrupt between draws.
- **Challenge:** play the learner's walk cycle, from stage 3 or a supplied one, over the striped backdrop on the page's Spectrum.
- **Check:** the screen read at two points in the cycle shows the matching frame's ink each time, and the backdrop's stripes survive around the shape.
- **Wrong solutions:** a frame with an all-black mask (a box flickers in once a cycle); frames out of order.

The display program extends the sprite course's: it adds a frame table and a wait for the frame interrupt.

## Open for review

- **Where durations live.** A PNG holds frames but not timings. I recommend the page keep a small table of durations beside the sheet, and the display program read it. The encoder handles only image data, and the CLI gains a timing option only if a game needs one.
- **Its first game.** A game with animated sprites should point its `after` edge here before the course is agreed, or the course can stay a proposal until one does.
