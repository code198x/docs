# Course brief: Find the fault

| | |
|---|---|
| **Status** | Agreed by the owner on 10 December 2026. Nothing here is built yet. |
| **Strand** | Machine |
| **Feeds** | Every later course and game on the track. Any of them can send a learner back here. |
| **Assumes** | [Meet Assembly](../meet-assembly/brief.md): the character that moves on <kbd>O</kbd> and <kbd>P</kbd>, paced by `HALT`. |
| **Models** | 48K. |
| **Theme** | None. Both programs are faulty copies of the one Meet Assembly ends on. |
| **Capabilities** | `@asm198x/z80` to assemble the learner's program, and `@emu198x/zx-spectrum` to run it, press its keys, stop it at a label, step it and read its memory and registers. The published debugging lesson uses all of these; the course page does not use stopping or stepping yet. |
| **Replaces** | Lesson 8 of the published [Meet Assembly lessons](../../assembly/meet-assembly.md), "Find the first wrong step", which stays live until this course is published. |

## What it teaches

A learner who finishes can find the first wrong step in a program that misbehaves:

- reproduce the fault, and note what still works;
- choose an explanation that can be tested;
- stop the program before the work in question, predict what it will do, and compare that with what it did;
- make the smallest repair, then test the ordinary case and the edges again.

## Stages

Two stages in one arc, `find-the-fault`. Stage ids are stable once published. Each stage runs longer than the five minutes of a stage elsewhere, by my estimate about fifteen, and the contents page says so. Their levels, from 1 to 5, are estimated when they are built.

1. **`the-wrong-branch`: the wrong branch.**
   - **Idea:** the method above, one step at a time.
   - **Guided:** the page walks the method, as case 1 of the lesson does now. Each debugger reading is introduced when it is first useful.
   - **Challenge:** right movement works and left does not. Repair it with the smallest change.
   - **Check:** both keys move the character, and it stops at both edges.
2. **`the-old-picture`: the old picture.**
   - **Idea:** a correct position does not show that the old picture was cleared. Test each claim on its own evidence.
   - **Unguided:** the method is listed once; the steps are the learner's.
   - **Challenge:** the character leaves a trail although the program does clear the old cell. Find why, and repair it.
   - **Check:** after three moves each way, only one cell holds the character, and it stops at both edges.

## Base lesson the stages name

Stage 1 names the Foundations lesson When It's Wrong, in the module Structure, which teaches finding out why a program misbehaves by looking at what it did. It is matched on the lesson's published description and is read in full before the stage is built. The stage does not depend on it.

## Where it sits in the track

Straight after Meet Assembly and before [A sprite at any pixel](../pixel-sprites/brief.md). Neither the sprite course nor [Meteor Storm](../../games/meteor-storm/layers.md) requires it, so the track suggests it and does not gate on it.

## How it could grow

Two stages make a thin course. Each game could add a stage with a fault of its own kind, for example a sprite drawn a byte out or a collision that never registers. None is planned.

## What already exists and what must be built

**Exists:** the two faulty programs, `debug-branch` and `debug-trail`, each one instruction away from Meet Assembly's `clocked-character`; and the lesson's debugger, with its guided steps for the first case.

**To build:**

- the debugger on a course page. The course page has no debugger today;
- a check on the repaired program for each stage;
- a note on the contents page that these stages run long.

## Decisions

The owner agreed these on 10 December 2026.

- **A stage checks the repair only.** It does not mark the learner's stated first wrong step. A list of steps to choose from would give the answer away, and free text cannot be marked.
- **Lesson 8's address redirects here** when the course is published.
