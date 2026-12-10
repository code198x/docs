# Course brief: Meet Assembly

| | |
|---|---|
| **Status** | Agreed by the owner on 10 December 2026. The first two arcs and their practice challenges are built as a draft, on the site's development server only. Nothing is published. |
| **Strand** | Machine |
| **Feeds** | [Find the fault](../find-the-fault/brief.md), [A sprite at any pixel](../pixel-sprites/brief.md) and [Meteor Storm](../../games/meteor-storm/layers.md). It is the opening course of the Spectrum assembly track. |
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
- read two keys, move a character without leaving a trail and keep it on the screen;
- pace movement by the frame with `HALT`.

These are what the sprite course and Meteor Storm assume: registers, screen and colour bytes, keys, and the ROM's frame clock.

## Arcs and stages

Thirteen stages in three arcs. Stage ids are stable once published. Each stage has two to four hints.

**Levels are estimated as each stage is built.** Each stage and practice challenge is given a level from 1 to 5, as the [course specification](../../../specifications/course.md#stages) describes. In the first arc, stages 1 to 3 are level 1: each changes one number, or answers a question. Stage 4 and the practice challenge are level 2, because the learner writes instructions of their own. In the second arc, stages 5 and 6 are level 1, stages 7 and 8 are level 2, and the practice challenge is level 3.

**An opening question has no fresh versions.** The site's opening question is one question, so stage 7's version about B starting at zero is not built.

**Each arc is a finish.** It ends on something the learner can see: a coloured cell, their own character drawn twice, a character they can steer. Wherever the course's progress is shown as lamps, on the progress page and in the track's list, the lamps stand in three groups, one for each arc, so a finished arc reads as finished. The contents page lists the stages under their arcs, as the [course specification](../../../specifications/course.md#where-a-course-lives) requires, and each stage's address carries its arc.

**Every stage adds or changes; none asks the learner to find a fault.** Every coded stage starts from a supplied program that runs and is correct as far as it goes, and the challenge names what is missing. Finding a fault is its own skill, and the course [Find the fault](../find-the-fault/brief.md) teaches it next.

### Arc 1, `first-instructions`: first instructions

From lessons 1 and 2.

1. **`change-the-border`: change the border.**
   - **Idea:** an instruction puts a number in the register A, and another sends A to the port that colours the border.
   - **Also names:** the label, the `org` line and the loop that holds the program still, each in a sentence. The learner reads them here and writes them later.
   - **Challenge:** the program turns the border red. Make it green.
   - **Check:** the border is green when the program reaches its hold loop.
   - **Wrong solutions:** changing the port number; changing nothing.
2. **`source-becomes-bytes`: source becomes bytes.**
   - **Idea:** the assembler turns each instruction into bytes, and the processor only ever sees the bytes.
   - **Also says:** there are three routes to the same processor. An assembler encodes the instructions we choose. A compiler chooses the instructions for us. BASIC is read, as it runs, by an interpreter in the ROM, and the interpreter is itself machine code.
   - **Challenge:** a question. "Which bytes does `ld a,4` become?" Fresh versions use other values and `out ($fe),a`, and one asks: "When you `RUN` a BASIC program, what does the processor execute?" The answer is the interpreter's machine code, not the program.
   - **Why a question:** the skill is reading the pairing, not typing it.
3. **`a-byte-becomes-pixels`: a byte becomes pixels.**
   - **Idea:** one byte in screen memory is eight pixels, a bit for each. The byte lives in memory at an address; A only carried it there.
   - **Sees early:** the byte in binary above its eight magnified pixels.
   - **Challenge:** the program lights the left four pixels at the top-left of the screen. Light the two at each end instead.
   - **Check:** the byte at 16384 (`$4000`) is `%11000011`. A failure shows the byte found beside the byte wanted.
4. **`ink-and-paper`: ink and paper.**
   - **Idea:** a second byte, elsewhere in memory, colours the cell: its pixels use ink where a bit is 1 and paper where it is 0.
   - **Challenge:** the program writes the pixel byte. Add the two instructions that make the cell yellow on blue.
   - **Check:** the colour byte at 22528 (`$5800`) has yellow ink and blue paper, and the pixel byte is unchanged.

### Arc 2, `draw-a-character`: draw a character

From lessons 3, 4 and 5.

5. **`eight-rows`: build an eight-row shape.**
   - **Idea:** the row below a byte in the same cell is 256 (`$100`) further on.
   - **Challenge:** the program writes seven rows of a character, one instruction pair each. Write the eighth.
   - **Check:** the eight bytes of the cell match the character. A failure draws the cell found beside the cell wanted.
   - **Wrong solutions:** the eighth row one byte further on instead of 256; the eighth row written over the seventh.
6. **`make-it-yours`: make it yours.**
   - **Idea:** the picture is data, kept apart from the instructions that draw it.
   - **Challenge:** change the eight data bytes to draw a character of the learner's own.
   - **Check:** the cell matches the learner's data, the data differs from the supplied character, and at least eight pixels are lit. Blank rows are allowed.
7. **`counted-loop`: draw with a counted loop.**
   - **Idea:** B counts the turns, HL points at the data and DE at the screen; `DJNZ` goes round until B is zero.
   - **Opens with:** a question on what HL, DE and B hold after one turn. Fresh versions ask how many turns the loop takes when B starts at zero.
   - **Challenge:** the loop copies one row and counts, but never moves on, so all eight rows land in the same place. Add the two steps that move HL and DE.
   - **Check:** the cell matches, and the loop wrote nothing below the eighth row.
   - **Wrong solutions:** moving DE on by one; moving only HL.
8. **`call-a-routine`: call a drawing routine.**
   - **Idea:** `CALL` runs a routine and `RET` comes back, by way of an address kept on the stack; the routine says what it needs and what it changes.
   - **Opens with:** a question beside a figure of the stack while the routine runs: "Which address is waiting on it?"
   - **Challenge:** the program draws the character once. Call the routine again to draw a second, four cells to the right.
   - **Check:** both cells hold the character.
   - **Wrong solutions:** calling twice with the same address; `JP` in place of `CALL`.

### Arc 3, `make-it-move`: make it move

From lessons 6 and 7.

9. **`read-a-key`: read a key.**
   - **Idea:** a key reads as a bit that is 0 while it is held, and a mask picks that bit out.
   - **Challenge:** the character sits still for this stage. Holding <kbd>P</kbd> already turns the border green. Make <kbd>O</kbd> turn it red.
   - **Check:** the check holds each key, then neither, and reads the border each time.
   - **Wrong solutions:** testing the same bit twice; treating 1 as held.
10. **`one-press-one-move`: one press, one move.**
    - **Idea:** the loop reads the keys thousands of times a second, so a held key is many readings. A byte in memory remembers whether the keys have been released since the last move.
    - **Sees early:** one tap of <kbd>P</kbd> smears the character across the screen. The page says the pictures left behind are the next stage's business.
    - **Challenge:** the program already sets the byte when both keys are released. Add the test that takes a move only when the byte is set, and clears it.
    - **Check:** the check holds <kbd>P</kbd> for ten frames and expects one move, releases, and repeats for <kbd>O</kbd>.
    - **Wrong solutions:** clearing the byte without testing it; testing it for one key only.
11. **`erase-then-draw`: erase, then draw.**
    - **Idea:** moving is three steps: clear the old cell, store the new position, draw.
    - **Sees early:** each move still leaves the old picture behind, because the program stores and draws only.
    - **Challenge:** add the call that clears the old cell before the position changes.
    - **Check:** after three moves each way, only one cell holds the character.
    - **Wrong solutions:** clearing after the position changes, which wipes the new cell; clearing the whole row.
12. **`stay-on-the-screen`: stay on the screen.**
    - **Idea:** compare before changing: a position that would leave the row is not stored. The comparison sets a flag, and the jump reads it.
    - **Challenge:** the left edge is already guarded. Guard the right edge the same way.
    - **Check:** the check presses <kbd>P</kbd> forty times, then <kbd>O</kbd> forty times, and reads the position at each end.
    - **Wrong solutions:** stopping one cell short; a guard that also blocks the move back.
13. **`a-clock-for-movement`: give movement a clock.**
    - **Idea:** `HALT` waits for the next frame, fifty times a second, and only returns because the ROM's interrupt is switched on. Counting frames sets the pace.
    - **Opens with:** a question on why a counting loop is a poor clock.
    - **Challenge:** the character now moves while a key is held, once every frame, too fast to control. Make it move once every six frames. Fresh versions ask for three or twelve, so a learner who tries again feels the difference.
    - **Check:** the check holds <kbd>P</kbd> for sixty frames and accepts one move either side of the count wanted, since a correct program may count from either end of the interval.
    - **Wrong solutions:** a move every frame; a counting loop with no `HALT`; switching interrupts off.

## Practice challenges

Three, one at the end of each arc, as the [course specification](../../../specifications/course.md#practice-challenges) describes. Each lamp stands at the end of its arc's group and looks different from a stage's. The course is passed without them.

1. **`a-cell-of-your-own`, after arc 1.**
   - **Starts from:** an empty editor, with the line that says where the program begins.
   - **Challenge:** make the border cyan, and put a striped byte, `%10101010`, at the top-left of the screen in white ink on red paper.
   - **Check:** the border, the pixel byte at 16384 (`$4000`) and the colour byte at 22528 (`$5800`).
   - **Wrong solutions:** ink and paper the wrong way round; the colour byte written to the pixel address.
2. **`a-row-of-five`, after arc 2.**
   - **Starts from:** an empty editor, with the line that says where the program begins.
   - **Challenge:** draw a character of your own in five cells side by side.
   - **Check:** five neighbouring cells hold the same eight rows, at least eight pixels are lit, and the cells either side are empty.
   - **Wrong solutions:** five drawings on top of each other; rows one byte apart instead of 256.
3. **`up-and-down`, after arc 3.**
   - **Starts from:** the drawing routine and character from arc 2, and nothing else. This is the course's hardest challenge, and the page says so.
   - **Challenge:** move the character a row at a time with <kbd>Q</kbd> and <kbd>A</kbd>, within the top eight rows, with no trail, paced by the frame.
   - **Check:** the check holds each key, reads the position, and counts the cells that hold the character at each end.
   - **Wrong solutions:** a move of one cell sideways instead of one row; no guard at the top row; a trail.

## Base lessons the stages name

A stage may name one base lesson, as the [course specification](../../../specifications/course.md#stages) allows. None is needed to pass. Each was matched on the lesson's published title and description, and is read in full before the stage is built.

| Stage | Module | Lesson | Why follow it |
|---|---|---|---|
| 2, source becomes bytes | From Source to Silicon | The Program Is Not What Runs | It follows assembly, compilation and interpretation from source to what the processor executes. |
| 3, a byte becomes pixels | Counting in Twos | Ten Fingers, Two Wires | It shows how a row of eight switches spells a number. |
| 4, ink and paper | [Meet the Machine](../meet-the-machine/brief.md) | Two Colours Per Square | It shows what follows from one ink and one paper for each square. |
| 5, eight rows | Counting in Twos | Four Bits at a Time | It explains hex, which makes the step of 256 (`$100`) plain. |
| 7, counted loop | Repeating | Doing It Again | It covers a loop that runs a set number of times with a counter. |
| 8, call a routine | Structure | A Job With a Name | It covers naming a piece of work once and calling it when needed. |
| 9, read a key | Working the Bits | Switch by Switch | It covers keeping some bits of a byte and ignoring the rest. |
| 12, stay on the screen | Decisions | Making a Choice | It covers testing a value and acting only if the test passes. |
| 13, a clock for movement | [Meet the Machine](../meet-the-machine/brief.md) | Between two frames | It shows how much work fits between two frames. |

Stages 1, 6, 10 and 11 name none. The other lessons are in Foundations.

## What the lessons taught and where it goes

| Lesson | Stages | Anything not carried over |
|---|---|---|
| 1. Change the border | 1, 2 | Host and target computers: the setup guide covers them. The passage on compilers and the BASIC interpreter is kept, in stage 2. |
| 2. A byte becomes pixels | 3, 4 | Nothing. |
| 3. Build an eight-row shape | 5, 6 | The misplaced row to investigate. Faults wait for [Find the fault](../find-the-fault/brief.md). |
| 4. Draw with a counted loop | 7 | The replay of each write, unless the page's figure carries over. |
| 5. Call a drawing routine | 8 | Nothing. The stack is a figure and a question, not a debugger inspection. |
| 6. Move your character | 9, 10, 11, 12 | Nothing. |
| 7. Give movement a clock | 13 | `IM 1` and `IY` by name. They go to the course Your own frame clock, planned after [Meteor Storm](../../games/meteor-storm/layers.md)'s first layer, where the learner sets up an interrupt of their own. |
| 8. Find the first wrong step | None | All of it moves to [Find the fault](../find-the-fault/brief.md), the next course in the track. |

## What it leaves for later

- **Finding a fault.** [Find the fault](../find-the-fault/brief.md) follows, with the debugger and the lesson's two faulty programs.
- **A private interrupt routine, and `IM 1` and `IY` by name.** The clock borrows the ROM's, as the lessons do now. Your own frame clock teaches the rest.
- **Pixel movement.** The character moves a cell at a time. [A sprite at any pixel](../pixel-sprites/brief.md) follows.
- **Building a tape on your own computer.** The setup guide covers it; no stage depends on it.

## What already exists and what must be built

**Exists:** seven checked programs from the published lessons: `first-program`, `one-byte`, `eight-rows`, `row-loop`, `draw-routine`, `move-character` and `clocked-character`. The lessons' byte-and-pixel figure, movement figure carry over as the thing a stage shows early.

**To build:**

- a starting program, a finished one and the wrong solutions for each coded stage;
- a figure of the stack for stage 8;
- the three practice challenges, each with a check, a finished program and its wrong solutions;
- arcs in the track's list. The course page, its addresses and the progress page have them; the track's list shows a bar for each course, with no groups;
- a picture of each stage for the contents list;

## Decisions

The owner agreed these on 10 December 2026.

- **No stage is folded into a neighbour.** Stage 2 is the course's one pure question, and stage 6 is where the character becomes the learner's own.
- **Nothing the lessons taught is dropped without a home.** The owner asked on 10 December for the four pieces the first revision left out to be put back: a stage for one move per press, a stack question on stage 8, the three intervals as fresh versions of stage 13, and the interrupt names in Your own frame clock.
- **The debugging lesson becomes a course of its own**, [Find the fault](../find-the-fault/brief.md), next in the track. The owner agreed this on 10 December 2026. Its stages run long and need the debugger on a course page, which would hold up the other thirteen; and a later game can point back to a course more easily than to another course's last arc.
- **One course, not three.** The owner asked on 10 December 2026 whether the arcs should be separate courses. They stay together: the arcs only run in order, nobody would start at the second or third, and the whole is about an hour. The lamps are grouped by arc to give each one its own finish.
- **Old ticks are not carried over.** A tick was never a check. The course starts as new, the progress page says so once, and a learner who knows the material can skip a stage.
- **The old addresses redirect.** The module's address goes to the course's contents page, and each lesson to the first stage that covers it: lesson 1 to stage 1, 2 to 3, 3 to 5, 4 to 7, 5 to 8, 6 to 9 and 7 to 13. Lesson 8 stays live at its own address until Find the fault is published, then redirects to that course.
