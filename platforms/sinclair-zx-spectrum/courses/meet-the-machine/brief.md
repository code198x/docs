# Course brief: Meet the Machine

| | |
|---|---|
| **Status** | Proposed, 10 December 2026. Nothing here is built. The owner asked on 10 December for the machine briefing to be connected to the tracks, and agreed to a brief for a course of questions. |
| **Strand** | Machine |
| **Feeds** | Both Spectrum tracks: [Meet Assembly](../meet-assembly/brief.md) and Meet BASIC. Neither requires it. |
| **Assumes** | Nothing. |
| **Models** | 48K. |
| **Theme** | None. |
| **Capabilities** | None. Every stage is a question, and the page marks it without assembling or running anything. |
| **Replaces** | The five published Meet the Machine lessons, which stay live until this course replaces them. |

## Why change it

The briefing is five lessons and no code: what the Spectrum was, what the Z80 can do in a frame, colour, sound and memory. The writing is sound and stays. Two things are missing.

- **Nothing is checked.** A reader ticks each lesson by hand. The [course specification](../../../specifications/course.md#opening-modules) says an opening module gains checked stages.
- **Nothing points at it.** It is a track of its own, so a learner on the BASIC or assembly track may never see it, and no lesson there names the part of it that explains what they are doing.

It is not folded into Meet Assembly, because the BASIC track needs it just as much.

## What it teaches

A learner who finishes can say:

- what the machine was, and what its one custom chip did;
- how much work fits between two frames, and why some memory is slower than the rest;
- why any eight-by-eight square shows only two colours, and what follows from that;
- why sound stops everything else;
- where the 48K goes, and where a machine-code program can safely live.

## Stages

Five stages, one for each lesson, with no arcs. Stage ids are stable once published. Each stage is the lesson as it stands, with its pictures, and ends in one question. A question has fresh versions, as the [course specification](../../../specifications/course.md#questions) describes, and each wrong answer says why it is wrong and where the lesson covers it.

The questions ask what follows from a limit, not for a figure to be remembered. Where a version needs a figure, the question supplies it.

1. **`a-machine-from-1982`: a machine from 1982.**
   - **Idea:** a cheap machine sold in great numbers, built around one custom chip, and small enough to understand completely.
   - **Question:** "Which jobs did the Spectrum's one custom chip, the ULA, do?" The answer is the screen, the keyboard and the sound.
   - **Fresh versions:** which of two machines was the £125 model; why the first machines were late.
2. **`between-two-frames`: between two frames.**
   - **Idea:** a frame is 69,888 T-states, and the first 16K of RAM is shared with the chip that draws the screen, so it runs slower.
   - **Question:** "Clearing the screen's pixels takes about 161,000 T-states. A frame is 69,888. Can it be done between two frames?" The answer is no: it takes more than two.
   - **Fresh versions:** where code that cares about speed should sit; which of three instructions costs least, given their costs.
3. **`two-colours-per-square`: two colours per square.**
   - **Idea:** colour is stored once for each eight-by-eight square, as one ink and one paper.
   - **Question:** "A red figure walks in front of a blue wall and a yellow door. What happens to the colours as it crosses from one square to the next?" The answer is that each part takes the colours of the square it is in.
   - **Fresh versions:** how many colours one square can show; whether bright ink can sit on ordinary paper; why changing every colour on the screen is cheaper than changing every pixel.
4. **`one-bit-of-sound`: one bit of sound.**
   - **Idea:** the speaker has two positions, and the processor makes a note by moving it at the right moments.
   - **Question:** "Why does a BASIC program stop while `BEEP` plays a note?" The answer is that the processor has to make every movement of the speaker itself.
   - **Fresh versions:** what the program changes to play a higher note; why the ROM's routine switches interrupts off first.
5. **`where-48k-goes`: where 48K goes.**
   - **Idea:** the ROM, the screen and the system's own notes are placed before a program gets any memory, and the lowest 16K of RAM is the slow part.
   - **Sees early:** the memory map.
   - **Question:** "You want machine code to survive while a BASIC program runs. Where does it go?" The answer is above `RAMTOP`, after `CLEAR` has moved it down.
   - **Fresh versions:** what sits at the start of RAM; which part of the address space is not RAM at all.

## Where it appears

- **At the top of both track lists.** I propose it is shown as the first row of the Spectrum's BASIC and assembly lists, marked as optional and as shared between them. A pass shows in both.
- **Named by stages.** A stage on either track may name one of these lessons as its base lesson, as the [course specification](../../../specifications/course.md#stages) allows. Meet Assembly names two: `two-colours-per-square` from its stage on ink and paper, and `between-two-frames` from its stage on the clock.
- **Pointing forward.** Each stage here may end by naming the stages on either track that use its idea.

## What already exists and what must be built

**Exists:** the five lessons, their pictures and their cited sources.

**To build:**

- the questions, their fresh versions and the explanation for each wrong answer;
- a course with no coded stage. The one published course has a question stage, so the parts exist;
- a row in a track's list for a course that lives on another track. The list reads one track's catalogue today.

## For the owner to decide

- **Where it appears.** The first row of both track lists, optional and shared, as proposed above; or its own track only, as now.
- **What happens to lessons already ticked.** As for Meet Assembly, I propose the old ticks are not carried over.
- **The old addresses.** Each of the five lesson addresses would redirect to its stage.
