# Build the Spectrum sprite course

Status: agreed 2026-12-03, with the three choices below. It builds step 7 of the [course pilot](2026-12-01-course-pilot.md), from the agreed [brief](../platforms/sinclair-zx-spectrum/courses/sprites/brief.md).

## What has to exist first

The brief says the page converts art with `@build198x/web`, so the page and the command line give the same bytes. That converter doesn't exist yet:

- `build198x image` writes whole screens only (`scr`, Koala, Art Studio, IFF ILBM).
- `@build198x/web` exposes only the lint.

So the first piece of work is a **new sprite encoder** in Build198x. Sprites are taught by a [pattern shared across machines](../specifications/course.md#courses-shared-across-machines), so the encoder, lint and editor take their rules from a machine's sprite profile in `mediaspec198x`, not from Spectrum code. This plan builds the Spectrum's profile only. Each other machine adds its own, plus the NES, which `mediaspec198x` doesn't describe yet. It handles sheets of frames from the start, because the follow-on [animation course](../platforms/sinclair-zx-spectrum/courses/animation/brief.md) needs them. A single sprite is a sheet of one frame, so the encoder's API won't change when that course is built. It goes in the shared `build198x-image-lint` crate, next to the rules it depends on, and both the CLI and `@build198x/web` call it. Everything on the website waits for its release.

## Decided

The owner agreed these on 3 December 2026.


- **Byte layout.** Three separate blocks, because each is easiest to explain on its own:
  - bitmap rows top to bottom, each row's bytes left to right, with the leftmost pixel in bit 7 and ink as 1;
  - mask bytes in the same order, with black (cover) as 0 and white (show) as 1;
  - one attribute byte per cell, cells left to right, then top to bottom.
  
  A sheet repeats the three blocks for each frame, in reading order. Interleaved mask-and-bitmap pairs are faster to draw, so a game may want them later. They'd be an option, not the default.
- **CLI output.** A binary file per block (`<name>.bin`, `<name>.mask.bin`, `<name>.attr.bin`), which an assembler can `INCBIN`. An assembler listing of `DEFB` lines could follow if the curriculum needs one.

- **Sprite profile shape.** `mediaspec198x` gains a sprite profile per machine. It holds:
  - the sizes allowed;
  - bits per pixel;
  - the colour rule, reusing the existing `ConstraintRule` where one fits;
  - how the background shows through: a mask, or a see-through colour;
  - the byte layout.
  
  The Spectrum's profile is a software sprite: 1 bit per pixel, the attribute rule, a mask, and widths in whole bytes.

## Progress

Tasks 1–11 are done. The owner reviewed the editor's screenshots before the stages were built on it, and chose to keep stage 4 preloaded.

- **Tasks 1–5:** in Build198x, released as `@build198x/web` 0.4.3.
- **Tasks 6 and 7:** website [#1477](https://github.com/code198x/website/pull/1477). The pin came with the editor, its first user. The editor is a new `PixelEditor` component, not grown from `SpriteEditor`: that diagram is a one-colour grid that a C64 lesson uses as it is.
- **Task 8:** website [#1478](https://github.com/code198x/website/pull/1478). The tests are in `src/lib/course-art.test.ts`, beside the module they test, because they load the package's WebAssembly.
- **Task 9:** website [#1482](https://github.com/code198x/website/pull/1482). The fixtures are text grids (`src/lib/sprite-grid.ts`), not PNGs, so they read in a diff and the tests need no PNG reader. Stage 4 opens with its PNG loaded, as the brief now says.
- **Task 10:** website [#1483](https://github.com/code198x/website/pull/1483). The display program draws pixels only, by the owner's choice: with the colours written, the mushroom's red cap turned its whole cell red and even a right mask looked boxed. The page explains this colour clash. The reference mask has a one-pixel black edge, so the white sprite stands clear of the white stripes. The brief now describes the stage as built.
- **Task 11:** the stages joined the course-stage preview page as each was built, so there was no separate PR. Each stage was screenshotted at desktop and phone widths and compared by eye. The full screen makes the 16×16 sprite small in stage 6, and a magnified view is a possible follow-up.

## Tasks

Each task is one PR, verified before the next starts.

### Build198x

1. **Spectrum sprite profile.** `crates/mediaspec198x/src/lib.rs` gains the sprite profile type, and `sinclair_zx_spectrum.rs` its profile, with each fact citing a published source, such as Chris Smith, *The ZX Spectrum ULA: How to Design a Microcomputer* (ZX Design and Media, 2010).
   - *Verified by* `tests/source_facts.rs` and `tests/consistency.rs` covering the new profile.
2. **Sprite encoder.** `crates/build198x-image-lint/src/lib.rs` (or a `sprite.rs` module beside it) gains `encode_sprite(machine, pixels, mask, options)`, which reads the machine's sprite profile and returns the three blocks for each frame. The options carry the frame size, which defaults to the whole image. It refuses art with any lint finding and returns the findings, so it never encodes art the Spectrum can't show. The width must be a multiple of 8, and so must the height when the sprite has attributes.
   - *Verified by* unit tests with hand-worked bytes: an 8×8 shape, a 16×16 two-ink sprite with its attributes, a mask, a mirrored shape whose bytes reverse bit order, a two-frame sheet whose frames come out in order, a sheet that doesn't divide into its frame size and is refused, and art with a `cell-colours` finding that is refused. Clippy clean.
3. **CLI.** `build198x image sprite --machine <id> <png> [--mask <png>] [--frame <w>x<h>] -o <name>` in `crates/build198x`, writing the blocks as decided above.
   - *Verified by* a CLI test that encodes a fixture PNG and compares the files with the bytes from task 2, plus a refused-art test that exits non-zero with the lint's findings.
4. **Browser.** `crates/build198x-web/src/lib.rs` gains `encodeSprite`, returning the same blocks or the findings, and `spriteProfile(machine)`, returning what the editor needs: the palette with its numbers, the cell grid, the pixel shape, and how the background shows through.
   - *Verified by* `crates/build198x-web/scripts/test-npm.mjs`, extended to encode the same fixture and match task 3's bytes, so the two sides can't drift, and to read the Spectrum's profile.
5. **Release.** Merge the release PR; `@build198x/web` publishes at the release version.
   - *Verified by* `npm view @build198x/web version` matching the release, and `encodeSprite` present in the published package.

### Website

6. **Depend on `@build198x/web`.** Pin the release exactly in `package.json`, as the other family packages are.
   - *Verified by* `npm ci` and the unit tests passing.
7. **Pixel editor.** A new component grown from `src/components/diagrams/SpriteEditor.astro`, which takes its palette, cell grid and pixel shape from the machine's profile through `@build198x/web`, so other machines' courses reuse it. It is a front end only. Under the [lesson capabilities](../../../decisions/lesson-capabilities-ship-as-family-packages.md) decision, every rule, check and conversion lives in `@build198x/web`, so Studio198x can put its own editor over the same package later. For the Spectrum: cell grid lines, the colours with palette numbers 0–15, keyboard movement and drawing, a mask layer, and PNG export and import.
   - *Verified by* a Playwright test that draws a shape with the keyboard, exports it and imports it again with identical pixels, and an accessibility check of the controls.
8. **Art checks.** Checks today read a machine after a program runs (`src/lib/course-check.ts`). Art stages need a check that reads the art and the lint's findings instead. Add that input beside `StageMachine`, with the same `pass` and `fail` results and learner-worded messages.
   - *Verified by* unit tests in `src/lib/course-check.test.ts`.
9. **Stages 1–5.** Under `src/courses/sinclair-zx-spectrum/sprites/<stage>/`, each stage gets a `check.ts`, a start PNG, a reference, an alternative, and the wrong solutions the brief lists. A stage component shows the editor, "Check my sprite", "Show me" and "Move on", and records progress as code stages do.
   - *Verified by* `src/lib/course-checks.test.ts`: every reference and alternative passes, and every wrong solution fails with its expected message.
10. **Stage 6.** A short display program, assembled by `@asm198x/z80`, clears the backdrop where the mask is black and then draws the ink, over a striped backdrop. The learner's encoded bytes go into it, and it runs on `@emu198x/zx-spectrum` through `src/lib/course-run.ts`. The check reads the screen.
   - *Verified by* the three-solution tests, run against the real emulator in CI, and a screenshot of the reference result compared with the brief's description.
11. **Preview pages.** The six stages appear at the catalogue's course-stage preview route, as the existing border and BASIC stages do.
    - *Verified by* `npm run check:release`, and screenshots of each stage at desktop and phone widths, compared by eye.

## Not in this plan

- The pilot review (step 8 of the pilot plan).
- The [animation course](../platforms/sinclair-zx-spectrum/courses/animation/brief.md), a proposal that follows this one. Only the encoder's frame support is built now. Its stages, editor frame strip and timings wait until its brief is agreed.
- Other machines' sprite profiles and courses. Each is designed with its machine's skill tree.
- Any game's use of the encoder. A game that needs sprites can adopt `build198x image sprite` when it's built.
