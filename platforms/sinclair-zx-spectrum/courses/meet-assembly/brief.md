# Course brief: Meet Assembly

| | |
|---|---|
| **Status** | Proposed, 9 December 2026. Nothing here is agreed or built. The owner asked for Meet Assembly to be gone back over once the first course, [A sprite at any pixel](../pixel-sprites/brief.md), was public. |
| **Strand** | Machine |
| **Feeds** | [A sprite at any pixel](../pixel-sprites/brief.md) and [Meteor Storm](../../games/meteor-storm/layers.md). It is the opening course of the Spectrum assembly track. |
| **Assumes** | Nothing. Neither BASIC nor Foundations is required. |
| **Models** | 48K. |
| **Theme** | None. The learner's own eight-row character runs through the second and third arcs. |
| **Capabilities** | `@asm198x/z80` to assemble the learner's program, and `@emu198x/zx-spectrum` to run it, press its keys and read its memory, border and screen. The sprite course uses all of these today. |
| **Replaces** | The eight published [Meet Assembly lessons](../../assembly/meet-assembly.md), which stay live until this course replaces them. |

## Why change it

The eight lessons are sound and stay the source for the teaching. Three things about their shape no longer fit:

- **Nothing is checked.** A learner ticks a lesson by hand. The [course specification](../../../specifications/course.md#opening-modules) says an opening module gains checked stages, and the sprite course has now proved the check on assembly.
- **The lessons are long.** Each runs to about a thousand words and several ideas. A stage holds one idea and about five minutes.
- **The track counts progress two ways.** The track's list shows lessons ticked for Meet Assembly and stages passed for the course below it. One record is simpler to read and to keep.

## What it teaches

A learner who finishes can:

- write an instruction, assemble it and say which bytes it became;
- tell a register from a byte of memory, and a pixel byte from a colour byte;
- draw an eight-row character with a counted loop, and call the routine that draws it;
- read two keys, keep a position within bounds and move a character without leaving a trail;
- pace movement by the frame with `HALT`;
- find the first wrong step in a program that misbehaves.

## Arcs and stages

Twelve stages in three arcs of four. Stage ids are stable once published. Every coded stage starts from a supplied program that runs, so the learner changes one thing. Each stage has two to four hints.

### Arc 1, `first-instructions`: first instructions

From lessons 1 and 2.

1. **`change-the-border`: change the border.**
   - **Idea:** an instruction puts a number in the register A, and another sends A to the port that colours the border.
   - **Challenge:** the program turns the border red. Make it green.
   - **Check:** the border is green when the program reaches its hold loop.
   - **Wrong solutions:** changing the port number; changing nothing.
2. **`source-becomes-bytes`: source becomes bytes.**
   - **Idea:** the assembler turns each instruction into bytes, and the processor only ever sees the bytes.
   - **Challenge:** a question. "Which bytes does `ld a,4` become?" Fresh versions use other values and `out ($fe),a`.
   - **Why a question:** the skill is reading the pairing, not typing it.
3. **`a-byte-becomes-pixels`: a byte becomes pixels.**
   - **Idea:** one byte in screen memory is eight pixels, a bit for each.
   - **Sees early:** the byte in binary above its eight magnified pixels.
   - **Challenge:** the program lights the left four pixels at the top-left of the screen. Light the two at each end instead.
   - **Check:** the byte at 16384 (`$4000`) is `%11000011`. A failure shows the byte found beside the byte wanted.
4. **`ink-and-paper`: ink and paper.**
   - **Idea:** a second byte, elsewhere in memory, colours the cell: its pixels use ink where a bit is 1 and paper where it is 0.
   - **Challenge:** make the cell yellow on blue.
   - **Check:** the colour byte at 22528 (`$5800`) has yellow ink and blue paper, and the pixel byte is unchanged.

### Arc 2, `draw-a-character`: draw a character

From lessons 3, 4 and 5.

5. **`eight-rows`: build an eight-row shape.**
   - **Idea:** the row below a byte in the same cell is 256 (`$100`) further on.
   - **Challenge:** the program draws a character, but one row lands in the wrong place. Put it right.
   - **Check:** the eight bytes of the cell match the character. A failure draws the cell found beside the cell wanted.
6. **`make-it-yours`: make it yours.**
   - **Idea:** the picture is data, kept apart from the instructions that draw it.
   - **Challenge:** change the eight data bytes to draw a character of the learner's own.
   - **Check:** the cell matches the learner's data, the data differs from the supplied character, and no row is empty.
7. **`counted-loop`: draw with a counted loop.**
   - **Idea:** B counts the turns, HL points at the data and DE at the screen; `DJNZ` goes round until B is zero.
   - **Opens with:** a question on what HL, DE and B hold after one turn.
   - **Challenge:** the loop stops after four rows. Make it draw all eight.
   - **Check:** the cell matches, and the loop wrote nothing below the eighth row.
8. **`call-a-routine`: call a drawing routine.**
   - **Idea:** `CALL` runs a routine and `RET` comes back; the routine says what it needs and what it changes.
   - **Challenge:** the program draws the character once. Call the routine again to draw a second, four cells to the right.
   - **Check:** both cells hold the character.
   - **Wrong solutions:** calling twice with the same address; `JP` in place of `CALL`.

### Arc 3, `make-it-move`: make it move

From lessons 6, 7 and 8.

9. **`read-a-key`: read a key.**
   - **Idea:** a key reads as a bit that is 0 while it is held.
   - **Challenge:** <kbd>P</kbd> already moves the character right. Make <kbd>O</kbd> move it left.
   - **Check:** the check presses each key and reads the position after each.
10. **`stay-on-the-screen`: stay on the screen.**
    - **Idea:** compare before changing: a position that would leave the row is not stored.
    - **Challenge:** the character runs off the right edge. Stop it at the last cell.
    - **Check:** the check holds <kbd>P</kbd> for forty presses, then <kbd>O</kbd> for forty, and reads the position at each end.
11. **`erase-then-draw`: erase, then draw.**
    - **Idea:** moving is three steps: clear the old cell, store the new position, draw.
    - **Challenge:** the character leaves a trail. Clear the cell it left.
    - **Check:** after three moves, only one cell holds the character.
12. **`a-clock-for-movement`: give movement a clock.**
    - **Idea:** `HALT` waits for the next frame, fifty times a second. Counting frames sets the pace.
    - **Opens with:** a question on why a counting loop is a poor clock.
    - **Challenge:** the character moves every frame while a key is held, too fast to control. Make it move once every six frames.
    - **Check:** the check holds <kbd>P</kbd> for sixty frames and expects ten moves.

## The debugging lesson

Lesson 8, "Find the first wrong step", teaches a method with the page's debugger and two faulty programs. I propose it stays as the course's closing page, after stage 12, with one checked challenge: repair the second faulty program, checked at both edges of the screen. It would be a thirteenth stage, `find-the-wrong-step`, longer than the rest. The alternative is to move it out as a short course of its own, "Find the fault", which later games could also lead to.

## What it leaves for later

- **A private interrupt routine.** The clock borrows the ROM's, as the lessons do now.
- **Pixel movement.** The character moves a cell at a time. [A sprite at any pixel](../pixel-sprites/brief.md) follows.
- **Building a tape on your own computer.** The setup guide covers it; no stage depends on it.

## What already exists

Seven checked programs and two faulty ones, from the published lessons: `first-program`, `one-byte`, `eight-rows`, `row-loop`, `draw-routine`, `move-character`, `clocked-character`, `debug-branch` and `debug-trail`. The stages start from them. Each stage needs a starting program, a finished one and its wrong solutions. The lessons' byte-and-pixel figure, movement figure and debugger carry over as the thing a stage shows early.

## For the owner to decide

- **Twelve stages in three arcs, or fewer.** Stages 2 and 6 could fold into their neighbours, which gives ten.
- **Where the debugging lesson goes:** a thirteenth stage, or a course of its own.
- **What happens to lessons already ticked.** A tick is not a pass, so I propose the old ticks are not carried over: the course starts as new, and the progress page says so once.
- **The old addresses.** Each of the eight lesson addresses would redirect to the first stage that covers it.
