# Course brief: a sprite at any pixel

| | |
|---|---|
| **Status** | Agreed, 9 December 2026. The owner agreed the stages, now six, the last stage's check and the move in the skill tree (see [Decisions](#decisions)). It is the first piece of the Meteor Storm slice in the [layer map](../../games/meteor-storm/layers.md). The 30 stage programs and their native checks are built ([code-samples#498](https://github.com/code198x/code-samples/pull/498)); the pages and the browser checks are not. |
| **Strand** | Machine |
| **Feeds** | [Meteor Storm](../../games/meteor-storm/layers.md), layer 1, and every later Spectrum assembly game that moves a sprite by pixels. |
| **Assumes** | [Meet Assembly](../../assembly/meet-assembly.md), revised: registers, writing bytes to the screen, reading keys and waiting for the frame with `HALT`. It uses the ship's bytes from [A sprite the Spectrum can show](../sprites/brief.md) and recaps what a sprite's bytes are, so that course is not required. |
| **Models** | 48K. |
| **Theme** | None. The ship and stars are Meteor Storm's, so the course ends with something the game starts from. |
| **Capabilities** | `@asm198x/z80` to assemble the learner's program, and `@emu198x/zx-spectrum` to run it and read its memory and screen. The lesson pages use both today. |
| **Replaces** | Units 1 to 5 of the published Meteor Storm, which stay live until the whole slice replaces them. |

## What it teaches

The Spectrum has no hardware sprites. A learner who finishes the course can put a picture at any pixel on its screen and move it without leaving a trail:

- a pixel that moves right leaves one byte and enters the next;
- eight shifted copies, made ahead of time, save the machine from shifting while it draws;
- a pixel's place in memory comes from its row and column, and the rows are not in order;
- a sprite is drawn a row at a time, and a picture shifted by up to seven pixels needs one byte more than its own width;
- flipping pixels draws a sprite, and flipping them again removes it and puts back whatever was underneath.

## Why the starfield is here

Meteor Storm's approved look has a field of stars behind the storm. A star is one pixel, so it is the first real use of finding a pixel's address, in stage 4. In stage 6 the ship flies over the stars and they survive, which shows why flipping pixels works better than clearing them. The starfield costs no stage of its own.

## Stages

Stage ids are stable once published. Each stage starts from a supplied program that runs, so the learner changes one thing. Every stage is level 1 of 5, an estimate, as the [course specification](../../../specifications/course.md#stages) describes.

### 1. `carry-a-pixel`: carry a pixel into the next byte

- **Idea:** a row of pixels is a byte. Shifting it right moves the picture a pixel, and the bit that falls off the end belongs in the byte beside it.
- **Sees early:** one row of the ship, magnified, with its two bytes shown in binary.
- **Challenge:** the supplied program shifts the row one pixel. Make it shift three.
- **Check:** the two bytes on the screen row equal the row shifted three pixels. A failure shows both bytes in binary beside the expected ones.
- **Wrong solutions:** shifting only the first byte, so the carried bits are lost; shifting left.

### 2. `eight-positions`: prepare eight positions

- **Idea:** shifting takes time, and a game draws its sprites every frame. Shift once, ahead of time, into a table of eight copies, and drawing becomes a lookup.
- **Sees early:** the eight copies of the row, stacked, each a pixel further right, drawn by a program that holds them in a table.
- **Challenge:** a question. The table's copy 5 is hidden: "Which pair of bytes is the wing moved right five pixels?"
- **Choices:** the right pair; copy 4 again (the table stopped changing); copy 6 (one pixel too far); the right first byte with an empty second (the carried pixels lost, stage 1's mistake).
- **Fresh versions:** a learner who answers wrongly gets a different picture moved a different distance: `10110011` right three, then `11000111` right six. The page shows neither, so each must be worked out.
- **Why a question:** the skill is understanding the table. Typing four rows of binary by hand is labour, not learning. The owner agreed this on 9 December 2026.

### 3. `screen-address`: find a row in memory

- **Idea:** the screen's rows are not stored in order. From the top-left byte there are four steps: down a third of the screen (2048 bytes), down a line of characters (32), down a row inside a character (256) and along a byte (1). Any byte's address is a sum of those. `pixel_address` works the sum out by sliding groups of the row's bits into place.
- **How it is told:** in those four steps and one worked sum, not as a diagram of lettered bit fields. The owner found the first telling far too complex.
- **Why it is a stage:** the first version handed the learner `pixel_address` as a finished routine. The owner said on 9 December 2026 that the course must teach it: it is essential, and a Pattern Library link is not enough.
- **Opens with a question:** "Row 7 of the screen is at one address. Where is row 8?" The choices are one byte further on, 32 bytes further on, 256 bytes further on, and the right one: back near the start, 32 bytes after row 0. It does not count towards passing.
- **Practice:** three typed questions before the code, so the learner does the sum by hand: one step (row 3), another step (row 16), then all four (row 70, column 16). Each asks how many bytes the row is from the start of the screen, in plain decimal: the owner found adding in hex in their head hard. They do not count towards passing. They were added when the challenge shrank to one line, so the stage still teaches the sum and does not only show it.
- **Sees early:** a sloping line meant to cross the whole screen, broken: its middle part drawn at the bottom and its last part missing.
- **Challenge:** the supplied `pixel_address` is complete, but slides the third's bits two places right where they belong three. Add the missing move: one line. The first version had the learner write the whole part, about seven lines, which the owner found far too complex.
- **Check:** one pixel is lit on each of the 192 rows, at the column with the same number, and nothing else. A failure names the rows that are out of place.
- **Wrong solutions:** two moves added, so the bits go four places; the added move going left, which undoes one already there.

### 4. `find-a-pixel`: light a pixel

- **Idea:** the column's last three bits pick one pixel of the byte's eight. `plot` starts with the leftmost pixel, moves it right that many places, and joins it to the byte with OR so its neighbours stay lit.
- **Sees early:** one pixel in the top corner, where every star has been drawn.
- **Challenge:** the supplied loop steps through the table and calls `plot` for each star, but never loads the star's place. Load its column and row inside the loop. The first version had the learner write the whole loop, which was too much.
- **Check:** every position in the table has its pixel set, and no other pixel on the screen is set. A failure names the first star that is missing or the first stray pixel, by row and column.
- **Wrong solutions:** the column and row swapped; the first star loaded every time round.

### 5. `draw-the-ship`: draw the whole ship

- **Idea:** to draw a sprite, find the address of its top-left pixel, pick the shifted copy that matches the column, and write each row, moving down a row each time. The ship's picture sits in a frame 24 pixels wide, as the game's does, so a shifted row is four bytes.
- **Teaches the routine:** the lesson walks through `draw_ship`'s three jobs (pick the copy, find the first byte, draw sixteen rows) and shows `next_row` line by line.
- **Opens with a question:** "A routine has just drawn row 15, starting at $4720. Where does row 16 start?" It uses what stage 3 taught, and does not count towards passing.
- **Sees early:** three ships along the bottom of the screen, each snapped left to the nearest byte.
- **Challenge:** the supplied program draws ships at columns 77, 116 and 187, but its routine always uses copy 0, so they land at 72, 112 and 184. Make the routine pick the copy that fits each column: the column's last three bits.
- **Check:** the screen holds all three ships at their columns and nothing else but the stars. The three columns need copies 5, 4 and 3, so a routine that picks one fixed copy cannot pass. A failure names the first ship out of place, where it landed and which copy it needed.
- **Wrong solutions:** the whole column used as the copy number, so the copy is read from past the table's end; only two bits kept, so the copy number never passes 3.
- **Why it changed:** the first version asked the learner to change the column from 0 to 116. The owner tried it on the prototype course page on 9 December 2026 and agreed it was too easy.

### 6. `flip-to-move`: flip pixels to move

- **Idea:** write a sprite by flipping pixels, and writing it again in the same place removes it exactly, leaving what was underneath. Flip at the old place, move, flip at the new place.
- **Sees early:** the ship smearing across the screen on O and P, because it is flipped on at each new place and never off.
- **Opens with a question:** "The ship is flipped on over a star, then flipped off again. What is left?" The choices are the star, a gap where the star was, and the ship. It does not count towards passing.
- **Challenge:** the supplied `draw_ship` already flips pixels, and the lesson shows the three lines that do it. Add the flip before the move, in one marked place. The first version also had the learner change `draw_ship` to flip, which meant ten lines in two places.
- **What that costs:** the learner no longer sees the stars wiped by a ship that writes its bytes. The lesson says so and the opening question asks about it, but it is told, not done.
- **Check:** the page presses P for a stated number of frames, then O. Afterwards the ship is at the expected column, every star is still there and no other pixel is set. A failure says which of the three went wrong.
- **Wrong solutions:** the flip off placed after the move, so it lands on the new place and the old ship stays; the flip off always at the starting column.

The course ends there: the ship glides a pixel at a time across a field of stars, and layer 1 gives it something to dodge.

## What it leaves for later

- **A steady pace.** The ship moves once a frame, waiting with `HALT` as Meet Assembly teaches. The course [Your own frame clock](../../games/meteor-storm/layers.md) comes after layer 1.
- **Masks.** Flipping pixels suits a black background. A sprite over a busy background needs a mask, which a later game teaches.
- **Colour.** The ship stays white. Colour bands arrive in layer 2.

## What already exists

Five checked programs cover the published units 1 to 5: `one-row-shift`, `eight-shifts`, `pixel-address`, `draw-ship` and `pixel-motion`. The stages start from them. The changes are the ship's new picture, the stars in stages 3 to 5, a `HALT` in place of stage 5's delay loop, and a starting program and wrong solutions for each stage. Stage 2 was first built as a coded challenge; its program stays as the thing the learner sees, and its wrong solutions become the question's wrong choices.

## Decisions

The owner settled these on 9 December 2026:

- **Six stages.** Five were agreed first; the sixth, `screen-address`, was added so the course teaches the address routine. Stages 1 and 2 stay separate.
- **Stage 2's challenge is a multiple-choice question,** and stages 3, 5 and 6 open with one, under the [course specification](../../../../specifications/course.md#questions).
- **The last stage's check presses the keys** and then reads the result.
- **The editor shows only the part being worked on.** The owner found the coded stages too complex: each opened its whole program, up to 378 lines, for a change of a few lines. Finished routines and data are in companion files the learner can open, and every editor is now 25 to 71 lines. Two challenges were also cut down to a few lines in one marked place. The owner thinks they may still be too complex, and will judge by playing.
- **Every stage has hints,** under the [course specification](../../../../specifications/course.md#stages).
- **The course teaches its routines.** `pixel_address`, `plot` and `draw_ship` are each explained where they are first used, not handed over as finished code. The Pattern Library links are for depth.
- **The sprite stage asks the learner to make the routine pick the right copy.** Changing one column number was too easy.
- **The skill tree moves `pixel-sprites` to this course.** The tree's checks do not let a published game build on a course that is not yet published, so the move is made beside the published game: the tree gains this course and an agreed entry, "Meteor Storm, in layers", that builds on it. The published Meteor Storm keeps its entry, and the technique, until the slice replaces it.
