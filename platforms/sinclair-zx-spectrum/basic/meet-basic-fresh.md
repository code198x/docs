# Meet BASIC: a fresh design

**Status: proposal, 7 December 2026, revised the same day after the user's first answers (see [Decisions so far](#decisions-so-far)). Not agreed. Its first game, Jam Jar, has since replaced Hoard in the [lineup plan](../../../plans/2026-12-04-spectrum-lineup-replacement.md) (decision 5), so this proposal is the candidate for that plan's step 6, the Meet BASIC rewrite. It sits beside the [agreed module direction](meet-basic.md), whose fifteen lessons remain published; nothing here changes them until the user chooses between the two.**

The user asked for the Spectrum BASIC route to be reconsidered from scratch, with earlier work recovered only where it earns its place. This proposal designs Meet BASIC first, because it decides what the first game may assume. Apply the [curriculum specification](../../../specifications/curriculum.md) and [unit guidance](../../../specifications/unit.md).

## What carries over

The agreed direction's teaching practice is sound, and most of it is binding through the specifications anyway. This proposal keeps:

- a guided introduction through short projects, each with runnable stages and a clear endpoint, and no fixed lesson count;
- the same target: a stock 48K Spectrum, Sinclair BASIC, its keyboard editor, screen and beeper, with no expansion or machine-code helper;
- precise entry instructions for the documented emulator's keyboard and keyword modes;
- saving and reopening a program early, with a saved program distinguished from an emulator snapshot;
- cross-development named as such when host-edited `.bas` sources are used, as an alternative and not a first requirement;
- debugging throughout: change a value, predict, inspect, narrow down;
- questions with answers and reasoning, and no score, passing mark, account or completion gate;
- independent entry: readers with experience can begin at any arc, or at the first game, with local explanations and links;
- Steven Vickers, edited by Robin Bradbeer, *ZX Spectrum BASIC Programming* for source checking, by chapter, as the agreed direction lists.

## What changes, and why

The agreed direction's projects are Story Builder, Lucky Number, Oracle Stone and a movement experiment. Looked at fresh:

- **Three of the four are text toys.** A story, a guessing game and an oracle could run on almost any machine of the period. The Spectrum's own character (attribute colour, block graphics, `BORDER`, `BEEP`, the keyword keyboard) arrives late or in passing.
- **The update loop arrives last, as an experiment.** The moment a program keeps running without waiting for the reader is the most game-like idea in BASIC. Placing it at the very end makes the step into the first game steep.
- **Lucky Number and Oracle Stone are period type-in staples.** They teach well, but they do not earn a place by being distinctive.

This proposal keeps the teaching and changes the projects, so that every arc shows something that makes the Spectrum look and sound like a Spectrum, and the loop is met early enough for the first game to build on it.

## Endpoint

Meet BASIC ends when a reader can make, run, change, save and debug a small program that **draws a scene, takes a choice, makes a sound and keeps running**. That is what the first game may assume, and no more.

## Project sequence

Project arcs, not lesson counts. Each contains short runnable stages and ends in something the reader keeps.

| Arc | Experience and endpoint | Programming introduced locally | Design, assets and machine understanding |
|---|---|---|---|
| **1. Hello, Spectrum** | Change the border, paper and ink straight from the keyboard; then a stored program that shows the reader's name as a colour title card. Save it to tape, reset, load it back. | Keyword entry and cursor modes, immediate commands and stored lines, line numbers, `PRINT`, `RUN`, `LIST`, editing a line, `CLS`, `SAVE` and `LOAD`. | The first thing typed changes the whole machine. Colour as a deliberate choice: readable ink on paper. What tape saving is, and the difference from a snapshot. |
| **2. Postcard** | A scene drawn in characters, such as a harbour at night, with a lit window that flashes and a row of waves drawn by a loop. | `PRINT AT` and row/column coordinates, `LET` and numeric variables, `FOR…NEXT` to repeat a row of waves. | The screen as 32×24 character cells, each with one ink and one paper colour; block graphics in graphics mode; `BRIGHT` and `FLASH`. Composition: what the eye reads first. |
| **3. Bust** | Two players take turns at one keyboard. Roll a die as often as you dare to build a turn total, then bank it; roll a one and the turn's total is lost. First to 50 wins. | `INPUT` and strings (names, and "roll or bank?"), `RND` and `RANDOMIZE`, `IF…THEN`, comparisons, `GO TO` for repetition, counters and two scores, `GO SUB` and `RETURN` to draw the die each roll. | The die face in block graphics, a `BEEP` rattle, two players sharing the keyboard. Push-your-luck: the expected value of one more roll, as a first use of probability (Maths for Games). Feedback in text as well as sound. |
| **4. Keep Moving** | A character walks a bounded field, and the program keeps going whether or not a key is pressed. | `INKEY$`, the update loop, position changes, boundary decisions, erase and redraw. | Waiting for input compared with polling it. How fast BASIC really is: flicker, pace, and why fewer things moving is a design choice. |

Arc 4 stops one step short of a game on purpose: the character moves, but nothing is at stake. The first game adds one idea to that loop, a risk that grows while the player acts.

### Recovered material

- Story Builder's personalisation moves into Bust, where asking for the players' names has a purpose.
- Lucky Number is not carried over. Its `RND`, `IF` and repetition move to Bust, a stronger game that teaches the same things.
- Oracle Stone is not carried over; its `GO SUB` lesson moves to Bust, where drawing the die each roll gives the subroutine a purpose.
- The movement experiment becomes Keep Moving, earlier in weight though still last in order.
- Dice Roller can become an optional experiment beside Bust: roll many times and compare the counts with the prediction that each face turns up a sixth of the time.

Bust honours a traditional dice game, also known as Pig, which is in the public domain. Code198x's subject scope admits physical games where they illuminate rules, probability and interaction.

## The first game

The first game is **Jam Jar**, whose [brief](../games/jam-jar/brief.md) the owner agreed on 8 December 2026. It's a hot summer night and the player's little sister can't sleep: the player fills a jam jar with firefly light before dark, over a ten-night holiday that needs seven good nights. Fireflies glow green, then yellow, then flash before they go out, and brighter ones are worth more, so every moment is a choice between the nearest, the brightest and the one about to go out. They shy away from the jar, the sky darkens as the clock, and a moon waxes across the holiday.

It follows Meet BASIC directly and builds on Keep Moving's loop. Its main new idea is **many of the same thing**: five fireflies, each with its own position and glow, need arrays (`DIM`), served one per pass because BASIC can't update them all each time. The garden is dark paper and each glow is its cell's colour, so colour is game state from the first night.

Its decision is prioritisation (which one next), not push-your-luck, so it does not repeat Bust's decision. Its catalogue entry records the candidates considered (Lantern, Kite and Jam Jar) and the checks behind the choice.

The [course brief](../courses/meet-basic/brief.md) turns this design into checked stages and proposes two moves from Jam Jar into Keep Moving: a comparison worth 1 or 0, and waiting for a key properly.

## Decisions so far

Answers from the user on 7 December 2026:

1. **Hot and Cold and Sonar.** Both may be retired; as designed they are only average games. Arc 3 is therefore Bust rather than Hot and Cold.
2. **Arc 2's teaching load.** A split is acceptable if needed. Instead, `INPUT` and strings move from Postcard to Bust, where they have a purpose, leaving Postcard as a drawing project.
3. **Bright Spark and the published opening.** Bright Spark may also be retired, so the first game follows Meet BASIC directly and nothing here depends on the current opening.
4. **The first game's decision.** Open to change, so a candidate built on a different decision from Bust's push-your-luck was added.
5. **Which first game.** After the catalogue's uniqueness and inspiration checks: Lantern was too close to two modern games, Kite was distinct but repeated Bust's decision, and Jam Jar was distinct with a different decision. The user chose **Jam Jar**, accepting arrays as its one new idea.

## Replacement and redirects

All fifteen current Meet BASIC lessons are published. If this proposal is chosen:

1. Map the published lessons and samples onto the new arcs; mark what is retained, reshaped or retired.
2. Build the new sample sequence in the sample repository first, then write lessons around its runnable states.
3. Redirect retired lesson URLs by topic, as earlier replacements did, and update the module catalogue, descriptions and links in the same change.
4. Keep the agreed direction's verification steps: one documented path from opening the emulator to running, editing, saving and reopening the first program; input, boundary and held-key checks; screens inspected and audio heard; a reader new to the environment following the opening without verbal rescue.
5. Publish only when the revised route and its artefacts have been checked.

Nothing is built or executed for this proposal yet.
