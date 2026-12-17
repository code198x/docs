# Course brief: Meet BASIC

| | |
|---|---|
| **Status** | Published on 17 December 2026, replacing the fifteen original lessons. Proposed on 8 December 2026, with the owner's answers to its open questions recorded the same day (see [Decisions](#decisions)). It turns the [fresh Meet BASIC design](../../basic/meet-basic-fresh.md) into checked stages, as the [course specification](../../../../specifications/course.md#opening-modules) asks of an opening module, and is step 6 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md#work-in-order). |
| **Kind** | The BASIC track's opening module: its first course. It keeps an opening module's own length and pace, so it has four short projects rather than four to eight stages, and each stage that ends in something the learner does ends in a check. |
| **Feeds** | [Jam Jar](../../games/jam-jar/brief.md), agreed on 8 December 2026. Meet BASIC sets up exactly what Jam Jar assumes, and no more. |
| **Assumes** | Nothing. A learner can start here with no programming. |
| **Models** | 48K. Every check runs on the page's 48K Spectrum. |
| **Theme** | None across the course. Each arc is a small project of its own: a title card, a postcard, a dice game and a walker. |
| **Capabilities** | The BASIC checker on the website (course pilot step 4b): typed `INPUT` answers, screen text, attributes, border, variables and the stop report. Three more are needed; see [Capabilities](#capabilities). |

## What it teaches

A learner who finishes Meet BASIC can make, run, change, save and debug a small program that **draws a scene, takes a choice, makes a sound and keeps running**. In detail, it is everything Jam Jar's brief assumes:

- keyword entry and the cursor modes, stored lines, `RUN`, `LIST`, editing a line, `SAVE` and `LOAD`;
- `PRINT AT`, `INK`, `PAPER`, `BRIGHT`, `FLASH` and `CLS`, and the screen as 32 × 24 cells of one ink and one paper each;
- block graphics, typed in graphics mode and printed by code with `CHR$`;
- `LET`, numeric and string variables, `INPUT`, `IF…THEN` with `AND` and `OR`, `GO TO`, `FOR…NEXT`, `GO SUB` and `RETURN`;
- `RND`, `RANDOMIZE` and `BEEP`;
- `INKEY$` and the update loop: polling rather than waiting, erasing and redrawing, and keeping inside the screen;
- **a comparison is worth 1 or 0,** so `BRIGHT (x=0)` lights a cell only at the edge. This moves here from Jam Jar's stage 2, where the [agreed brief](../../games/jam-jar/brief.md#learning-and-connections) introduced it, because Keep Moving's walker is the first place it earns its keep;
- **waiting for a key properly:** wait for any held key to be let go, then for a press, with `INKEY$`. `PAUSE 0` returns at once if a key is already down, which the Jam Jar prototype found the hard way.

Debugging runs through every arc: change a value, predict, look, narrow down. Alongside the checks, units use ungated `Question` blocks for prediction and tracing, as the [unit specification](../../../../specifications/unit.md#questions-and-feedback) describes.

## How a stage works

Each stage follows the [course specification](../../../../specifications/course.md#stages): what we are doing and why, a short explanation, a challenge that starts from supplied code, a check that reads the outcome (never the code), "Show me", and Move on. The listing sits beside an inline Spectrum, as the BASIC checker shows it.

Checks run the learner's program for a stated number of frames and read what it left behind. Any correct program passes: a learner who writes four `IF` lines where the stage shows one expression still passes, because the outcome is the same. A wrong fixture names its expected words in its first line, `   1 REM expect: <words>`.

Stage ids are stable once published.

## Arc 1: Hello, Spectrum (`hello-spectrum`)

The first thing typed changes the whole machine. The arc ends with a stored program that shows the learner's name as a colour title card, saved and loaded back.

### 1. `colours-everywhere`: border, paper and ink

- **Idea:** `BORDER`, `PAPER` and `INK` set colours by number, and `CLS` fills the screen with the paper colour. Typed straight in, they act at once.
- **Challenge:** after trying them as commands, write a one-line program that makes the border blue and the whole screen yellow.
- **Check:** after the program, the border is blue (1) and every cell's paper is yellow (6).
- **Wrong solutions:** `PAPER 6` without `CLS` (only new text is yellow); border and paper swapped.

### 2. `stored-lines`: lines, `RUN` and `LIST`

- **Idea:** a line with a number is stored, not done; `RUN` does the lines in number order, which is why programs count in tens: there's room to put a line between two others. On the Spectrum itself a line is changed by typing it again with the same number, and the explanation has the learner try that on the stage's own Spectrum, through its typing line, without a check.
- **Challenge:** a supplied two-line verse is missing its middle line and has a spelling mistake. Add the line between the other two and fix the spelling.
- **Check:** the screen's first three lines read the verse in order, spelled right. Adding line 15 and renumbering 10, 20, 30 both pass.
- **Wrong solutions:** the middle line added after the last (line 25); the line added but the mistake left; the mistake fixed but the line not added.
- **Why not "type the line again" as the challenge:** the stage's editor is a text box holding the whole listing. It edits a line in place, refuses a repeated line number ("line 10 appears twice; edit its existing line"), and listings stay in `LIST` order, so replacing a line by its number can't be practised there. The owner found this in the first version of the stage on 8 December 2026.

### 3. `title-card`: a title card

- **Idea:** `PRINT` can carry its own `INK`, `PAPER` and `BRIGHT` for just that text, and a string goes in quotes.
- **Challenge:** print your name on a coloured band across the top of the screen, with a different ink and paper from the rest of the screen.
- **Check:** some text in rows 0 to 3, every cell of it with an ink and paper different from each other and from the screen's own paper. The name itself is the learner's, so the check doesn't read it.
- **Wrong solutions:** the name in the screen's normal colours; ink the same as paper (invisible text).

### 4. `keep-it`: saving and loading

- **Idea:** `SAVE "card"` records the program on tape; `LOAD ""` brings it back into memory after the Spectrum has been switched off, and `RUN` shows it. A saved program is not an emulator snapshot.
- **Challenge:** save the title card, get it back and run it. The editor holds commands instead of a program, and the page types them at the Spectrum's prompt. It works the tape recorder, and switches the Spectrum off and on as soon as something has been saved.
- **Check:** the card was saved, the program in memory after the switch is the one that was saved, and it has been run. The check loads the tape into a fresh machine, so only a real recording passes.
- **Wrong solutions:** loading with nothing saved; running without loading; loading without running; a name without quotation marks; loading a name that isn't on the tape.
- **Keeping it:** the learner can download the tape they made. Every other stage's listing can be downloaded as a tape as well, so the postcard and Bust can be kept.

## Arc 2: Postcard (`postcard`)

A harbour at night in characters: a moon, boats, a lit window that flashes, and a row of waves drawn by a loop. The arc ends with a postcard the learner keeps and changes.

### 5. `print-at`: a place on the screen

- **Idea:** the screen is 32 columns by 24 rows of cells; `PRINT AT row,column` puts text in one. Rows count down from the top.
- **Challenge:** put a moon (`O`) at row 2, column 25 and a boat (`<=>`) starting at row 15, column 10.
- **Check:** the cells hold those characters at those places.
- **Wrong solutions:** row and column swapped; the boat one column out.

### 6. `variables`: a number with a name

- **Idea:** `LET h=12` keeps a number under a name, and a program that uses `h` changes all at once when `h` does.
- **Challenge:** a supplied scene draws its horizon and boats at fixed rows. Make the horizon row a variable `h` and put the boats on row `h-1`, then move the whole sea by changing one number.
- **Check:** the variable `h` exists and is not the starting row, the horizon is drawn on row `h` and the boats on row `h-1`.
- **Wrong solutions:** `h` changed but the boats still on their old row; the horizon moved by editing its line, with no `h`.

### 7. `waves`: a loop

- **Idea:** `FOR c=0 TO 31` … `NEXT c` repeats a job, with `c` counting.
- **Challenge:** draw a wave character in every column of row `h+1`.
- **Check:** all 32 cells of that row hold the wave.
- **Wrong solutions:** `FOR c=1 TO 31` (column 0 empty); `TO 32` (the program stops with an error report at column 32).

### 8. `block-graphics`: building pictures from blocks

- **Idea:** graphics mode types sixteen block characters made of quarter-squares; in code they are `CHR$ 128` to `CHR$ 143`, and the number says which quarters are filled.
- **Challenge:** build a lighthouse two cells wide from block characters, using `CHR$` in at least one place.
- **Check:** at least four cells hold block characters (128 to 143) in a column two wide, one above another.
- **Wrong solutions:** the lighthouse made of letters; block characters scattered, not stacked.

### 9. `light-and-flash`: one ink and one paper per cell

- **Idea:** each cell has one ink, one paper, and `BRIGHT` and `FLASH` for the whole cell. That's why colours clash when two things share a cell.
- **Challenge:** give the harbour a lit window: one cell that flashes, bright yellow on blue.
- **Check:** a cell with `FLASH` on, ink yellow, paper blue and `BRIGHT` on.
- **Wrong solutions:** `FLASH` on but not bright; yellow paper on blue ink (swapped).

### 10. `whole-postcard`: the last thing drawn wins

- **Idea:** when two lines print in the same place, the one that ran last is seen, so the background goes first and small details last. `CLS` comes before everything.
- **Challenge:** a supplied program draws the whole harbour in daylight, with the tower printed over its own window. Make it night, light the window and print a greeting.
- **Check:** most of the screen and the border are black or blue, a lit cell flashes, nothing is drawn in its own paper colour, there is a greeting, and the waves, a boat and the lighthouse are all still there. Where each part goes is the learner's choice.
- **Wrong solutions:** the window's line still before the tower's; `CLS` at the end; the border left white; ink the same as paper; no greeting.
- **Why it is here:** stages 5 to 9 are separate small programs, so without it the learner never has the postcard the arc promises. Added on 16 December 2026.

## Arc 3: Bust (`bust`)

Two players take turns at one keyboard. Roll a die as often as you dare to build a turn total, then bank it; roll a one and the turn's total is lost. First to 50 wins. It honours the traditional dice game also known as Pig, which is in the public domain.

### 11. `names`: asking and keeping an answer

- **Idea:** `INPUT` waits for the player to type; text goes in a string variable such as `n$`.
- **Challenge:** ask for both players' names and greet them together.
- **Check:** typed answers `Ada` and `Alan`; both names on the screen afterwards.
- **Wrong solutions:** one name asked twice into the same variable; a numeric variable for a name (report 2, which the check explains).

### 12. `rolling`: a random roll

- **Idea:** `RND` gives a number from 0 up to but not including 1, so `INT (RND*6)+1` is a die. `RANDOMIZE` starts the sequence somewhere new.
- **Challenge:** print sixty rolls.
- **Check:** sixty numbers on the screen, every one from 1 to 6, with at least one 1 and one 6.
- **Wrong solutions:** `INT (RND*6)` (a 0 appears); `RND*6+1` (fractions).

### 13. `bust-or-bank`: a decision

- **Idea:** `IF…THEN` does the rest of the line only when the condition is true; `AND` and `OR` combine conditions.
- **Challenge:** after each roll, add it to the turn total, or lose the total on a 1.
- **Check:** the program prints each roll and its running total; the check types "roll" answers and confirms every total follows the rule from the rolls printed.
- **Wrong solutions:** a 1 added to the total instead of losing it; the total lost but the 1 then added.

### 14. `roll-again`: going back

- **Idea:** `GO TO` carries on from another line, so a turn can last as long as the player wants. After `THEN` it goes only when the condition is true.
- **Challenge:** a supplied turn rolls once and asks once. Make `ENTER` roll again and `b` end the turn.
- **Check:** it rolls three more times, then banks. The points kept are the sum of the rolls on the screen.
- **Wrong solutions:** going back whatever the answer; going back far enough to lose the total; going back only to the line that prints the roll.
- **Why it is here:** `turns` first asked for repeating, two scores, swapping players and winning together. Split on 16 December 2026, so that each stage has one idea.

### 15. `turns`: two players and a winner

- **Idea:** a number says whose turn it is, and `LET p=3-p` swaps it. `OR` ends the game when either score reaches 50.
- **Challenge:** in a supplied game the first player has every turn and nobody wins. Swap the players, and go to the lines that name the winner.
- **Check:** it plays a whole game, banking every roll. Turns alternate, each bank adds one roll, and the game stops at 50 and names the right player.
- **Wrong solutions:** the turn total not reset after banking; the game going on past 50; the players swapped before the winner is named; two `IF` lines that swap and swap back.

### 16. `draw-the-die`: a job written once

- **Idea:** `GO SUB` runs a group of lines and `RETURN` comes back, so a job written once can be used from anywhere.
- **Challenge:** a supplied subroutine draws a die, but nothing uses it and it lacks two groups of pips. Call it after each roll, and add them.
- **Check:** the pips match the number printed beside them for every roll, with all six faces seen.
- **Wrong solutions:** pips that don't match the roll; the program stopping with report 7 (`RETURN` without `GO SUB`), because the subroutine is fallen into or reached with `GO TO`.

### 17. `rattle`: a sound

- **Idea:** `BEEP length,pitch` plays a note, and the program waits while it sounds.
- **Challenge:** the whole game is supplied. Give every roll a short rattle, and a bust a low note.
- **Check:** it plays and listens. Every roll makes a sound, and a bust has a note lower than any a good roll makes.
- **Wrong solutions:** silent rolls; the low note on every roll; a bust with a high note.

`RANDOMIZE` comes after the first `INPUT` in every Bust program. It works from how long the machine has been on, so without a person's timing before it, a fresh Spectrum gives the same rolls every time. Pressing ENTER within about three seconds of switching on always gives a first roll of 1, for the same reason.

## Arc 4: Keep Moving (`keep-moving`)

A walker crosses a bounded field, and the program keeps going whether or not a key is pressed. It stops one step short of a game on purpose: Jam Jar adds what's at stake.

### 18. `polling`: not waiting

- **Idea:** `INKEY$` is the key held right now, or `""` if none; unlike `INPUT`, it doesn't wait.
- **Challenge:** a supplied program counts, but stops to ask a question each time round. Make it look for a key without waiting.
- **Check:** the count rises with no key held, and goes on rising; while P is held the screen shows `p`, and after it's let go it doesn't.
- **Wrong solutions:** `INPUT` in the loop (the counter stops); `PAUSE 0` in the loop; the key read once before the loop; the last key left on the screen.

### 19. `walker`: erase and redraw

- **Idea:** the update loop: read the key, work out the new place, erase the old, draw the new, go round again.
- **Challenge:** a supplied walker goes right with P and leaves a copy at every step. Rub out the old one, and make O walk left.
- **Check:** holding P moves the walker right by several cells and O brings it back, with no copy left behind either way.
- **Wrong solutions:** no erase, or erasing too late (a trail); only P working; the keys the wrong way round; the walker moved by `INPUT` (it waits).
- **An empty loop slows it down.** Without one, the loop takes about a frame and a half and the walker crosses the screen in under a second.

### 20. `edges`: staying on the screen

- **Idea:** check a position before using it. At the right, `PRINT AT` column 32 stops the program. At the left, the ROM takes no notice of the minus sign, so column -1 is drawn at column 1 and the walker turns round. (This brief first said both edges stop with a report. Run on the 48K ROM, the left one doesn't.)
- **Challenge:** keep the walker inside columns 0 to 31, whatever the player holds.
- **Check:** holding P for longer than the screen is wide leaves the walker at column 31 with the program still running; the same for O and column 0.
- **Wrong solutions:** no check at the right, or at the left; stopping at 30; checking after drawing.
- **A key still held after the program stops is typed,** which wipes the report away at once. The lesson says so, and the check doesn't rely on the report.

### 21. `true-is-one`: a comparison is a number

- **Idea:** `(x=31)` is 1 when true and 0 when false, so it can go anywhere a number can: `BRIGHT (x=31)`, or `LET n=x+(k$="p")-(k$="o")`.
- **Challenge:** a supplied lamp is bright all the time. Make it bright only while the walker is at either edge.
- **Check:** with the walker at an edge, the lamp's cell is bright; away from both edges, it isn't.
- **Wrong solutions:** the lamp bright at one edge only; never turned off; never lit; the wrong way round.

### 22. `ready-steady`: waiting for a key properly

- **Idea:** to wait for a fresh press, first wait until no key is held, then until one is. `PAUSE 0` returns at once if a key is already down, so a held key skips the wait.
- **Challenge:** the walk starts with a message and goes back to it at the far side, where P is still held and the message is skipped. Make it wait.
- **Check:** the walker crosses with P held, and the message stays while P is down and after it's let go; the next press starts the walk.
- **Wrong solutions:** a loop that waits only for a press; `PAUSE 0`; waiting only for the key to be let go; the two waits in the wrong order.

## Capabilities

| Capability | Needed by | State |
|---|---|---|
| Typed `INPUT` answers, screen text, attributes, border, variables, report | Stages 1–3, 5–17 | Built (course pilot step 4b). `run.reply`, added on 16 December 2026, answers for as long as a program asks, for a game whose length the dice decide. |
| **Held keys during a check's run:** a check's `run` lists keys to hold and release at given frames, so polling programs can be driven | Stages 18–22 | Built on 8 December 2026 in the website's course runner (`run.keys`). `run.looks`, added on 17 December 2026, reads the screen on given frames during the run, because these programs never end. The stage's page has buttons for the same keys, for phones. |
| **The beeper heard by a check:** whether, and roughly at what pitch, the program sounded | Stage 17 | Built on 8 December 2026 in the same place (`run.listen` and `machine.sound()`, giving each note's start, length and pitch), from the browser package's audio. The owner asked for it because later courses will need it too. |
| **Tape saving on the page's Spectrum** | Stage 4 | Built on 16 December 2026. Emu198x 0.61.0 hands back what `SAVE` wrote as a `.tap` (`savedTape()`, [emu198x#2814](https://github.com/emu198x/emu198x/pull/2814)), and a check with `run.prompt` types commands instead of running a listing. |

## The published Meet BASIC

The fifteen published units map onto the new stages as follows (by their titles; each is checked against its content when its replacement is written):

| Published unit | Becomes |
|---|---|
| 1. Make the Spectrum answer | Hello, Spectrum, stages 1–2 |
| 2. Remember a name; keep the program | `keep-it` and `names` |
| 3. Ask, then use the answer | `names` |
| 4. A story worth sharing | Retired; its personalisation moves into Bust |
| 5–8. Give a useful clue; Keep guessing; Choose a new secret; Feedback and another round | Retired with Lucky Number; `RND`, `IF` and repetition move to Bust, stages 12–15 |
| 9–10. Choose an answer; Give the answer a rhythm | Retired with Oracle Stone; sound moves to `rattle` |
| 11. Write the repeated job once | `draw-the-die` |
| 12. Put it somewhere | Postcard, `print-at` |
| 13–15. Make it move; Let the player steer; One press, one step | Keep Moving |

Each retired address redirects to the stage nearest its idea, in the same change that publishes the replacement.

## Before it is published

As the [course specification](../../../../specifications/course.md#before-a-course-is-published) requires: the brief agreed, every check passing its three-solution tests in CI, the capabilities it relies on released and pinned, the owner and at least one new reader through it, and Jam Jar linking to it. Opening-module checks from the agreed BASIC rewrite also apply: one documented path from opening the emulator to running, editing, saving and reopening the first program; held-key checks; screens inspected and audio heard.

On 17 December 2026 the owner, satisfied with the course, decided to publish it without waiting for Jam Jar, which has no lessons yet. Two of the conditions above are therefore still owed:

- **Jam Jar links to the course, and the course to Jam Jar,** when Jam Jar's lessons are published. Until then the course leads to Bright Spark, the first game that names it.
- **A new reader works through it.** Record where they use "show me" and where a check rejects a correct answer.

The original lessons' addresses redirect to the nearest stage. Ticks from those lessons are kept on the progress page but are not passes. Keeping a tape as a file, and typing on the Spectrum's keyboard, moved to the Spectrum setup guide, which the games link to.

## Decisions

The owner answered the open questions on 8 December 2026:

1. **Twenty stages** are about right for an opening module. A twenty-first, `whole-postcard`, was agreed on 16 December 2026. `roll-again` was split from `turns` the same day, which makes twenty-two.
2. **The two ideas move from Jam Jar:** "a comparison is worth 1 or 0" and "waiting for a key properly" are taught here, in stages 21 and 22, and [Jam Jar's brief](../../games/jam-jar/brief.md#learning-and-connections) assumes them.
3. **The checker gains all three capabilities:** held keys, the beeper and tape saving, because later courses will need them too.
