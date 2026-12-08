# Course brief: One Job, Four Ways

| | |
|---|---|
| **Status** | Proposal, 8 December 2026. Nothing here is agreed or built. The owner asked for the differences between BASIC, machine code, assembly and the other languages we teach to be explained before a track's opening course, with the key ideas of each. |
| **Subject** | Foundations. This is the first course brief for a shared subject. Shared-subject briefs live under `<subject>/courses/`. The course is a production in the shared subjects' skill tree, and each system's opening course follows it. |
| **Versions** | One course for every system. The owner first chose a version for each processor, then on 8 December 2026 chose a single course: it is simpler, and the differences between machines are a point the course can make. |
| **Strand** | Machine |
| **Feeds** | Every track's opening course. Today these are Meet BASIC and Meet Assembly on the Spectrum, both published, and Meet the Machine on the C64, NES and Amiga. |
| **Assumes** | Nothing. |
| **Models** | 48K Spectrum, as the demonstration machine for stages 1 to 4. Stages 5 and 6 run nothing. |
| **Theme** | None. One small job runs through the course: change the border colour. |
| **Capabilities** | `@asm198x/z80` and `@emu198x/zx-spectrum` for stages 1, 2 and 4, both released. Stages 3 and 4 run and check a BASIC program on the page with the website's `BasicStage` and `CourseStage` components, which exist. If a check here needs something they cannot yet read, that stage runs the program and asks the learner to report what they saw, which the owner accepted for the slice on 8 December 2026. |

## What it teaches

A learner who finishes the course can say what each language we teach is, what the machine does with it, and why they might choose one:

- a processor runs machine code, which is bytes, and nothing else;
- assembly gives each of those instructions a name, one for one, and an assembler turns the names back into bytes;
- a BASIC program is read and carried out by an interpreter, which is itself machine code in the ROM;
- that reading costs time on every pass, which is why a fast game notices;
- other languages reach the processor by other routes, and each route trades speed, control and effort differently;
- no language is the grown-up one. The choice depends on the job.

The course is short and practical. [From Source to Silicon](https://code198x.com/foundations/from-source-to-silicon/) already explains these ideas at length, in teaching notation and with an invented three-instruction machine. It stays as it is, and every stage here links to it for depth. This course adds what that module lacks: a real machine, the particular languages we teach, checked practice, and a place at the front of every track.

## The running job

Every stage that runs something does the same job: turn the Spectrum's border red.

| Way | What the learner sees |
|---|---|
| Machine code | `3E 02 D3 FE C9`, five bytes |
| Assembly | `ld a,2` then `out (254),a` then `ret` |
| BASIC | `BORDER 2` |
| BASIC placing machine code | `POKE` the five bytes into memory, then `RANDOMIZE USR` their address |

Keeping the job fixed lets the learner see what changes: who does the translating, and when.

## One course, one demonstration machine

Every learner takes the same course, whichever system they came for. It runs on a 48K Spectrum because that machine has BASIC built in, a small instruction set to show, and the page components the checks need.

The course says plainly that this is one machine among many, and uses the differences to teach:

- **Another processor, the same idea.** Stage 2 shows the same job on a Commodore 64 beside the Spectrum's: `lda #2`, `sta $d020`, `rts`, which is `A9 02 8D 20 D0 60`. The names and bytes differ, and the idea does not. Nothing is checked on the C64.
- **Not every machine has BASIC.** Stage 3 notes that home computers usually came with BASIC built in and consoles usually did not, so a console track starts in assembly.

## Stages

Stage ids are stable once published.

### 1. `bytes-are-the-program`: bytes are the program

- **Idea:** the processor reads bytes and acts on them. A table shows what these five mean.
- **Challenge:** the five bytes turn the border red. Change one byte so it turns blue.
- **Check:** after the bytes run, the border is blue. A failure says which colour it found and points at the byte that holds the colour.
- **Wrong solutions:** the port byte changed instead of the colour byte; the bytes unchanged.

### 2. `names-for-bytes`: assembly names the bytes

- **Idea:** each assembly instruction stands for the bytes beside it. The assembler does the looking up, and the listing shows both.
- **Challenge:** change the assembly so the border turns green, then read the new bytes from the listing and type the one that changed.
- **Check:** after the assembled program runs, the border is green, and the byte typed matches the listing. A failure says which half was wrong.
- **Wrong solutions:** the colour changed but the old byte typed; the instruction order swapped, so the border never changes.

### 3. `something-reads-your-program`: something reads your program

- **Idea:** `BORDER 2` does the same job, but the processor never runs that line. It runs the interpreter in the ROM, and the interpreter reads the line and does the work.
- **Challenge:** write a BASIC loop that changes the border through all eight colours, once each.
- **Check:** the border takes each of the eight colours in turn and the program ends. A failure names the colours it missed.
- **Wrong solutions:** a loop from 1 to 8, which misses black and passes an invalid colour; a loop that never ends.

### 4. `what-the-reading-costs`: what the reading costs

- **Idea:** the interpreter reads the line again on every pass. The assembled version was translated once, before it ran.
- **Challenge:** the page has the same loop in BASIC and in assembly, each changing the border 1,000 times. Predict which finishes first and by roughly how much, then run both and enter how many frames each took.
- **Check:** the frame counts entered match what the page measured, within one frame. The prediction is not marked.
- **Wrong solutions:** the two counts swapped; a count read in seconds, not frames.

### 5. `other-routes`: other routes to the processor

- **Idea:** the other languages we teach or plan take different routes. FORTH builds new words from existing ones. AMOS and Blitz are BASICs for the Amiga with commands for its hardware. C is translated ahead of time by a compiler. The stage says, for each, what is translated, when, and by what.
- **Challenge:** match each of the seven languages to its route, from a set of cards.
- **Check:** every card is in the right place. A failure names the misplaced cards and gives a one-line reason for each.
- **Wrong solutions:** assembly placed as "read while it runs"; BASIC placed as "translated once, before running".

### 6. `choosing`: choosing for the job

- **Idea:** speed, control, effort and what the machine provides pull in different directions.
- **Challenge:** three jobs are described: a text adventure, a fast scrolling shooter, and a first program for someone who has never coded. For each, choose a language and say what you would give up.
- **Check:** several answers are defensible, so the learner compares theirs with a worked answer and its criteria. The stage counts as passed once they have.

## Key ideas handed on

Each stage ends with the handful of ideas that language rests on, and a link to where the track teaches them. These are signposts, not lessons:

| Language | Key ideas named |
|---|---|
| Machine code | Instructions as bytes; addresses; one processor's code will not run on another |
| Assembly | Names for instructions; registers; labels; flags; the assembler |
| BASIC | The interpreter; line numbers; variables; keywords |
| FORTH | The stack; words; building the language up |
| AMOS and Blitz | Structured BASIC; procedures; commands for sprites, sound and the screen |
| C | Types; functions; pointers; the compiler |

## Facts to source before writing

The stage 5 descriptions above are placeholders. Each needs an original, checkable source before the stage is written:

- how Sinclair BASIC stores and runs a program (the ROM disassembly and the manual);
- how a FORTH system for one of our machines compiles and runs words;
- whether AMOS runs its programs through an interpreter, and what its separate compiler changes;
- that Blitz compiles to machine code;
- which C compilers targeted our machines in period.

## Decisions

The owner decided these on 8 December 2026:

- Stages 5 and 6 stay separate.
- One course serves every system, shown on the Spectrum.
- The title is "One Job, Four Ways", with the subtitle "how a program reaches the processor".
- It sits in the shared subjects' skill tree, which this course starts ([work queue](../../../work.md#rename-the-shared-subjects)).
- An opening course shows a prompt to take this course first to a learner who has not passed it. The prompt can be dismissed, so every track can still be entered on its own.

## Before it is agreed

No questions are open. The brief still needs the sources listed above, and the owner's agreement as a whole.
