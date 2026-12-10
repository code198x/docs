# Course specification

**Status:** draft for the owner's review, 2 December 2026. It is step 1 of the [course pilot](../plans/2026-12-01-course-pilot.md). Nothing here is built yet.

A course teaches one skill a track's games need, in a few short stages. Each stage explains one idea and ends in a challenge that the learner's browser checks. Courses sit between the games of a track, in three strands ([PROJECT.md](../PROJECT.md#entry-and-progression)):

- **Machine courses** teach techniques the hardware needs, such as paging memory or driving a sound chip.
- **Asset courses** teach making graphics and sound within the machine's limits.
- **Design courses** teach the craft of making a game good, such as tuning difficulty.

Apply [curriculum design](curriculum.md), the [unit specification](unit.md) and [writing voice](writing-voice.md). This page says what is different about a course.

## What a course is for

A course exists because a game, demo or tool the track already has, or has agreed, needs its skill. It never exists to fill the skill tree, and it never replaces a game. A course ends in a skill the learner has shown they have, not in a finished production.

Courses keep games about play. A game that needs supporting machinery, such as paging or a sound driver, names the course it assumes and recaps the skill briefly where it uses it. The learner meets the skill first in the course, uses it in the game, and looks it up later in the [Pattern Library](pattern-library.md):

| Surface | Job |
|---|---|
| Course | Where a learner first learns the skill, with checked practice |
| Game | Where the skill is used for a reason of play, with a short recap |
| Pattern Library | Reference for a reader who has taken no course |

## Shape

- **Four to eight stages.** Fewer means the skill is probably a unit inside a game. More means it is probably two courses.
- **One idea per stage.** Each stage has a short explanation, something to see or hear early, and one challenge.
- **Punchy stages.** A stage takes about five minutes for a learner meeting the idea for the first time, and rarely more than ten. A stage too small to hold a real challenge, one where the learner changes something and sees a result, joins its neighbour.
- **A running theme, if it helps.** A course may have a small setting of its own that gives its challenges a reason, such as a lighthouse keeper's log for a paging course. A theme is a thread, not a game: no scoring, lives or story that a learner must follow to understand the skill. Themes are optional until the pilot review shows whether they earn their place; the owner agrees any theme before the course is written.
- **Any order the tree allows.** A course assumes only what its tree edges say. It recaps anything else it needs, as games do.

## Stages

Each stage has:

1. **What we are doing and why.** One or two sentences tying the stage to the game the course feeds, and to the theme if there is one.
2. **The explanation.** Short, concrete and visual where it can be, in the Usborne-style approach of the [writing voice](writing-voice.md). It links to the Vault or Pattern Library for depth, never for something the challenge needs.
3. **The challenge.** A task with a clear finish: "make the border flash red when bank 3 is paged in", not "experiment with paging". It starts from supplied code or art, so the learner changes one thing rather than building from nothing.
4. **The check.** It runs when the learner asks, and says in plain words what passed, what didn't, and where to look.
5. **Hints.** The owner asked for these on 9 December 2026. A stage offers two to four, given one at a time, each saying a little more than the last and stopping short of the answer. A hint points at the next step: where to look, which instruction, what is still missing. Taking hints costs nothing and is not recorded: the learner still does the work, so a pass after hints is a pass. A question's hints must hold for every version of it.
6. **"Show me".** The last rung of the hints: on a coded stage it appears once the final hint has been taken, not beside the check from the start. The owner agreed this on 9 December 2026; before then it was always on show, which invited a tired learner to skip the thinking. A question has no "Show me", because a wrong answer already explains itself. It reveals a working answer with a short explanation of why it works. Checking that answer unchanged says it works but doesn't pass the stage: it stays shown until the learner changes the answer or writes their own.
7. **Move on.** The learner can always go to the next stage without passing. The stage is then marked as shown or skipped, not passed.

**Show sums on addresses in decimal and hex, side by side.** The owner agreed this on 9 December 2026. A learner works the sum out in decimal and sees the same sum in hex beside it, so hex becomes familiar without anyone having to calculate in it. Where hex makes a pattern plain, such as a step that changes one digit, say so.

**A stage may name one base lesson.** The owner agreed this on 10 December 2026. Foundations, Maths for Games, The Craft and a system's machine briefing, such as Meet the Machine, explain ideas that a stage can only touch, and until now a track pointed at them with one link to the whole of Foundations. A stage may name the one lesson, or stage of a briefing, that explains the idea behind it, at the foot of its explanation, in a sentence that says why to follow it, as the [curriculum specification](curriculum.md) asks of any link.

- **One at most.** A stage with no fitting lesson names none.
- **Never needed.** The stage teaches enough to pass its own challenge. A base lesson is not a tree edge, is not checked and does not appear in a track's list.
- **Both ways.** The base lesson may end by pointing at the stages that use its idea, so a reader of Foundations has a way into a track.

**Each stage has an estimated level, from 1 to 5.** The owner asked for this on 10 December 2026. Level 1 is the easiest. A course's stage list shows the level as five pips beside the stage's time, and says in words that it is an estimate.

- **The brief sets it.** The level is a judgement of how hard the stage's challenge is for a learner who has done what the course assumes.
- **One scale for the whole site.** Level 1 is the minimum anywhere, so a learner can compare a stage in one course with a stage in another. Every stage published by 10 December 2026 is level 1.
- **Evidence corrects it.** The [trial before publishing](#before-a-course-is-published) records where readers used "Show me" and where a check rejected a correct answer. A stage that proves harder or easier than its level is given a new one.

A stage may later gain a short video. The written explanation stays complete without it, and every video has captions and a transcript.

A stage has a stable id, written in the course's brief. The id never changes once the stage is published, even if the stage is rewritten.

### How a stage page is laid out

Every stage is the same kind of page, whichever course it belongs to. The owner agreed this on 9 December 2026, and the site's tests hold each lesson to it.

- **Sections carry fixed names, in a fixed order.** The page opens with why the stage matters. A prediction, if there is one, comes first under "First, a guess". The explanation's sections are named for their subject. Practice by hand sits under "Try it by hand". The stage ends on "Your turn".
- **Reading and doing look different.** "Your turn" sits on a full-width bench of its own. A prediction sits in a quieter panel. Everything else is reading.
- **One action leads each row of controls.** Before a pass it is the check. After a pass it is the way on: "Move on" becomes "Next stage", and a passed stage with nowhere to go on to offers nothing to skip.
- **One of each thing.** Code has one look, whether it is the editor, a file beside it or a worked sum. Results share one panel. Things that open share one disclosure. Labels use the reading face; the code face is for code.
- **A pass is green, on every machine.** It is the one mark that does not take the machine's colour: the Spectrum's is red, and red does not say "right". A pass is told by its words first, then by a tick, a green frame and a tint.
- **A demonstration is a picture.** A machine that only shows something runs on arrival, with no run button and no source to edit.
- **Show the idea, then say it.** A byte is drawn as its eight pixels, with its digits beneath. A layout in memory is drawn as a map, with what each step adds. The words stay: a drawing is hidden from a screen reader unless it carries a description of its own.
- **The editor numbers its lines, and marks one only when asked.** The owner decided on 9 December 2026 that the mark is the first hint, not a standing pointer: finding the line is part of the challenge until the learner asks. The stage names the line by a phrase in it, so the mark follows the line as the learner edits and goes when the line does.
- **Hints are a ladder on the control row.** A coded stage has a "Hint" button beside the check. The first press marks the line in the program, opening its tab and bringing it into view. Each later press adds one written hint under the buttons, and the last brings out "Show me". Written hints start from the mark: each says what to change or why, never where, and the last stops one step short of the answer. The task's own text does not say the line is marked, because it is not until a hint is taken. A question keeps its hints in a box the learner opens.
- **The editor gets the room.** It takes about three fifths of the bench and the screen the rest.
- **A stage keeps the learner's edits without asking.** The owner decided this on 9 December 2026. Edits are saved in the browser and are there on return, with no question to answer first. "Start again" appears once there are edits, puts the starting program back, and can be undone until the learner types. A saved draft that no longer fits, because the starting program or its files changed, is dropped and the stage says so in one line. Lesson pages still ask before restoring; that changes when they are reworked.
- **A passed stage is put away.** The owner decided this on 9 December 2026. A stage passed on an earlier visit does not lay its challenge out again: "Your turn" shows that it was passed, the way on, and "Try it again". Trying again asks first, then forgets that stage's pass and the program written for it, so the stage starts as new. "Show my program" brings the editor and the screen back and forgets nothing; with no saved program in the browser it reads "Show the solution" and brings the stage's answer and its explanation. A stage passed on this visit keeps its bench, because the result is on it.
- **The program and its files are tabs on one editor.** A file the program includes is one press away and reads like the program, with colours and line numbers. An assembler error that names a file opens its tab.
- **A pass shows what changed.** The screen the learner started with is kept and shown beside the result.
- **The contents picture each stage.** Each row shows the screen that stage ends on, captured from the stage's own finished program and looked at before it is used. A site test compares every picture with its program's screen and names the stale ones; `npm run course:pictures` remakes them.
- **A course has an end.** Once every stage is passed, the last stage's page says so: what the learner can now do, and where it leads.
- **Motion is spent once.** A pass arriving is the page's one animation. A reader who asks for less motion sees it arrive still.

## Checks

A check looks at the outcome, never at the learner's code. Any correct answer passes, not only the reference one.

| Strand | What the check reads | Example |
|---|---|---|
| Machine | Memory, registers, named machine state or the screen, after the learner's program runs | After the program runs, bank 3 is paged in and the byte at `$C000` is `$2A` |
| Asset | The learner's image or sound, against the machine's limits | No 8×8 cell uses more than one ink and one paper; the mask covers every sprite pixel |
| Design | The result of scripted play on the learner's version of the game | With the learner's night table, a scripted player reaches night 3 but not night 5 |

Some skills are better checked without running anything ([curriculum.md](curriculum.md#checking-understanding)):

- **Work from the reference:** find a register, a timing or an address and use it.
- **Which pattern fits:** choose between Pattern Library entries for a stated job, and say why.
- **What would you give up:** cut something to fit a budget of memory, time, colours or parts.
- **Analysis:** plan a port or a demake.

Check these by script where an answer is right or wrong. Where several answers are defensible, the learner compares theirs with a worked answer and its criteria, and the stage counts as passed once they have done so.

### Questions

Not every challenge is answered with code. The owner said so on 9 December 2026. For each stage, ask whether doing is the skill or understanding is. Where doing is the skill, the learner changes a program or a picture. Where understanding is, a question is quicker and checks as much.

A stage has one challenge that decides whether it is passed. That challenge may be a question. A stage with a coded challenge may also open with a question that asks the learner to predict what they are about to see; it does not count towards passing.

Two kinds of question are built:

- **Multiple choice.** A prompt and a few choices, one of them right. Each wrong choice is a mistake a learner might plausibly make, as a wrong solution is for a coded check, and each has its own explanation of why it is wrong. A choice that nobody would pick is not a choice. [Curriculum design](curriculum.md#checking-understanding) warns that recognising an answer is not the whole of understanding, so a course is never questions alone.

**A question is passed only by the right answer first time.** The owner decided this on 9 December 2026. With a handful of choices, trying each in turn would otherwise always pass, and the progress file a teacher may be shown would say "passed" either way. This applies to every kind of question below.

- A wrong answer locks the question, says why it is wrong, and offers a fresh version to pass on. One slip does not close the stage.
- So a deciding question has at least two versions, and preferably three. Each asks for the same understanding with different particulars, and a later version must not be answerable from something the page shows.
- The version a learner is due is remembered, so reloading does not bring back one they have seen answered.
- A question has no "Show me". A wrong answer already explains itself and gives a fresh version, so revealing the answer would only mean giving up on that version.
- A question that opens a coded stage records nothing, so it may be answered as often as the learner likes.

- **Typed value.** The learner works a number out and types it, in decimal or in hex with a `$`. The answer has to be produced, not recognised. Ask for a number the learner can work out in decimal: nobody should have to add in hex in their head. Each mistake worth expecting is a wrong number with its own explanation; any other wrong number gets a nudge that does not give the answer away. So far these are practice only: a few sit in a lesson before its challenge, so a sum is done by hand before the code does it. They record nothing and can be tried freely. The owner agreed them on 9 December 2026 for the pixel sprite course's address stage.

These kinds are proposals. Each is built when a course's brief first needs it:

| Kind | The learner | Suits |
|---|---|---|
| Put in order | Arranges the shuffled lines of a short routine | A sequence that matters, such as remove, move, draw. The check runs the result |
| Fill the gap | Types the one instruction or number missing from a program | The step before writing a routine unaided. The check runs the result |
| Find the fault | Picks the line of a short listing that is wrong | Reading code, and the mistakes a technique invites |
| Point at the screen | Clicks a pixel, a byte or a cell on the machine's picture | "Which cells will clash?" "Which byte holds this pixel?" Answers that are places |
| Trace | Fills in the registers after each instruction of a few lines | Following a program by hand. The machine steps the same lines and supplies the true values |
| Match | Pairs items from two lists, such as bytes with the pictures they make | Seeing one thing in two forms |
| Estimate | Gives a figure with a stated margin | Budgets: will this fit in a frame, or in the memory left? |

Every question says, in plain words, why the right answer is right, including when the learner gets it right first time. "Move on" works for a question as it does for any stage.

### Writing a good check

- **Run with limits.** A machine check runs for a stated number of frames, or until the program reaches a stated address. If the program never gets there, say so: "your program was still running after 200 frames; is the loop waiting for something that never happens?"
- **Explain failures.** Say what the check expected, what it found, and the most likely cause. "Bank 7 was paged in, not bank 3: check the low three bits you wrote to `$7FFD`." Never only "wrong".
- **Check the skill, not the theme.** A learner who uses a different colour or message from the example still passes, unless the colour is the point.
- **Check every model the course names.** A paging check runs on each model the course lists, and a check that depends on timing states the timing it assumes.
- **Point at the place.** An asset check names the failing cells by position and shows them, not only by colour.

### Testing checks

Every check is tested in CI with:

- the reference solution, which must pass;
- a different correct solution, which must pass;
- at least one wrong solution that a learner might plausibly write, which must fail with the intended message.

"Show me" answers are run through their own stage's check in CI. A check that passes a wrong solution is fixed before the course is published.

Capabilities the checks need are built where the [lesson capabilities](../../../decisions/lesson-capabilities-ship-as-family-packages.md) decision puts them: machine state comes from Emu198x's published browser packages, and asset limits from a published Build198x package ([build198x#139](https://github.com/build198x/build198x/issues/139)). A small check used by one stage only can live in the website.

## Progress

Progress follows [curriculum.md](curriculum.md#progress-and-checks): it lives in the learner's browser, with no accounts and no server.

- **Keys are skill tree ids.** Each stage's state is stored under the course's tree id and the stage's id, never a page address. A stage is passed, shown, skipped or not started.
- **Techniques follow from stages.** A technique the course introduces counts as learned when the stages that teach it are passed. Shown and skipped stages don't count, but they never block anything.
- **Test out.** A learner who already has the skill can take the course's checks directly, without the explanations. Passing them all marks the course passed.
- **Export and import.** Learners can save their progress to a file and load it on another device, or show it to a teacher. The file has a version number, so later formats can still read it.
- **Passing stays passed.** If a check is later rewritten, a stage passed under the old check stays passed.
- **One progress page.** The owner decided on 9 December 2026 that progress has a page of its own. It lists every course the learner has started, each stage's state, how many are passed and where to carry on. Saving to a file and loading back live there, not on each course's page. A course's own page still marks each stage and links to the progress page.
- **Starting again is the learner's choice.** The progress page can forget one course, or everything. It asks once, in the page, before it forgets anything. Nothing else ever removes a pass.
- **A reset takes the drafts too.** The owner decided this on 9 December 2026. Work left in a course's editors is removed with its progress, so a course started again opens on its starting programs. Forgetting everything removes every draft on the site.
- **The page covers all lessons.** It counts the older lessons' hand-made ticks by game until those lessons are reworked, when they join the same record.

## What a course names

A course's brief lives at `platforms/<system>/courses/<slug>/brief.md` and records:

- **Status:** proposal or agreed, as for a game brief.
- **Strand:** machine, asset or design.
- **Feeds:** the games, demos or tools that assume it. Each must be published or agreed.
- **Assumes:** the tree edges it relies on, if any.
- **Models:** the machine models the checks run on, such as the 128K and +2A for paging.
- **Theme:** a sentence, if the course has one.
- **Stages:** for each, its stable id, the idea, the challenge, the check, the wrong solutions the tests use, its estimated level, and the base lesson it names, if any.
- **Capabilities:** the packages its checks need, and whether each is released.

The course is a production of kind `course` in the system's skill tree. It introduces techniques like any other production, and the games it feeds point their `after` edges at it.

## Where a course lives

The owner decided on 8 December 2026 how courses fit the site's **system → track → module → unit** structure:

- **A course is a module of kind `course`.** It sits in the track's ordered catalogue between the games, as [PROJECT.md](../PROJECT.md#entry-and-progression) describes, not in a separate courses section. An opening module, such as Meet BASIC, is the track's first course.
- **One page per stage.** Each stage, about five minutes of work, has its own page with one live machine. Its explanation is authored MDX, like a unit's; its check, start program and fixtures stay under the website's `src/courses/<system>/<course>/<stage>/`.
- **Stage pages are addressed by stage id,** not by number: `/systems/{system}/{track}/{course}/{stage}/`. The id is the one progress is stored under, so a stage's address survives reordering, and like the id it never changes once published.
- **Arcs group an opening module's stages.** Meet BASIC's four projects are arcs inside one course, not four courses, and their stages live at `/systems/{system}/{track}/{course}/{arc}/{stage}/`. A short course has no arcs.
- **The course index** lists the arcs and stages in order, shows each stage's state from the learner's stored progress (passed, shown, skipped or not started), and links the test-out route, where a learner takes the checks without the explanations.
- **Games keep their units.** A game's units stay `unit-NN` pages, with ungated questions ([unit specification](unit.md#questions-and-feedback)); only courses have checked stages.

The owner tried a prototype of these pages on 9 December 2026, built for the pixel sprite course ([website#1516](https://github.com/code198x/website/pull/1516)), and agreed:

- **A stage page shows every stage of the course across the top,** with where the learner is and what they have passed, then the lesson, the challenge, and links to the stages either side.
- **The course index also says** what the course teaches, what it assumes, where it leads, and each stage's kind of challenge and rough time. Its button starts the course, or carries on from the first stage not yet passed.
- **Something to see on arrival.** A machine on a stage page runs its program as the page opens. A machine that only shows something is small: it is a figure, not a workspace.
- **A stage page stays short.** The owner's first reaction was that pages might still be too long. Cut the explanation before adding to it.

### How a track lists its courses and games

The owner agreed the approach on 9 December 2026, from a prototype of the Spectrum's assembly track ([website#1520](https://github.com/code198x/website/pull/1520)). The look may still change once it is in place.

- **A track is one ordered list.** Its opening course, courses and games are rows in one list, in the recommended order. Courses are not grouped under the game they feed: a course can feed more than one game, and nesting hides the order.
- **Games are the spine.** A game's row is the large one, with a large picture and what the learner comes away able to do. A course's row is compact and names the game it is for.
- **Every row says what it is and how big,** in words: "Game · 36 units", "Course · 6 stages · about 38 minutes", "Opening course · 8 lessons".
- **Every row shows the learner's progress,** from the browser: not started, how far, or finished. One button at the top carries on from the first row not yet finished.
- **Progress is counted two ways for now.** A course counts stages passed. A game or an opening course counts its lessons ticked by hand, until the lessons are reworked into the same record.

The order lives in the track's catalogue on the website, where a course is an entry of kind `course` between the modules it sits between. The course's stages stay in the course's own files. The Spectrum assembly track shows the list; other tracks keep their older pages until they have a course. The progress page is at `/progress/`.

Not yet done: the progress page lists courses only, and should show the same list for every track a learner has started.

The dev-only course-stage preview page proves the parts until the first course's pages exist; its course sections then move to them.

## Courses shared across machines

Some skills exist on every machine, but with different rules on each. Sprites are the first of these. The owner decided on 3 December 2026 that such a skill is taught by a **pattern**, written once here, and a course for each machine that follows it:

- **The same stages and stage ids on every machine.** A learner who takes the sprite course on a second machine meets the same ideas in the same order, and sees what changes.
- **The machine's own facts, challenges and checks.** Each machine's course has its own brief, like any other course, and its own place in that machine's skill tree.
- **One set of tools, driven by machine profiles.** The pixel editor, the lint and the encoder read each machine's palette, sprite sizes, colour rule and byte layout from `mediaspec198x` in Build198x. A new machine needs its profile and rule, not a new editor.
- **Shared technique ids for shared ideas.** An idea that is the same on every machine, such as a sprite sheet, uses the same technique id in every tree. An idea that belongs to one machine, such as the Spectrum's attribute cells, keeps that tree's own id. Existing ids in other trees change only when that machine's course is designed.

### The sprite pattern

The Spectrum's [sprite course](../platforms/sinclair-zx-spectrum/courses/sprites/brief.md) is the first course to follow this pattern.

| Stage id | Idea | What changes by machine |
|---|---|---|
| `pixels-and-bytes` | A sprite is bytes, with a fixed number of bits per pixel. | 1 bit per pixel on the Spectrum and for C64 hi-res sprites; 2 bits for C64 multicolour, NES and Amiga hardware sprites, in different layouts. |
| `the-colour-rule` | Every machine limits which colours can sit together. | One ink and one paper per 8×8 cell on the Spectrum. On the C64, one colour per sprite, or in multicolour one of its own plus two shared by all sprites. On the NES, one of four sub-palettes of three colours per sprite. On the Amiga, three colours per hardware sprite. |
| `drawing-within-the-limit` | Art fits when its detail respects that rule. | Lining detail up with cells on the Spectrum; choosing shared colours on the C64; splitting a character into tiles that share a sub-palette on the NES. |
| `bringing-art-in` | Art from a modern editor needs its colours snapped and its edges made solid. | The machine's palette and pixel shape, such as the C64's double-wide multicolour pixels. |
| `what-shows-through` | The machine needs to know where the background shows. | A mask on the Spectrum and for Amiga blitter objects (BOBs); colour 0 for C64, NES and Amiga hardware sprites. |
| `on-the-machine` | The encoder turns the art into bytes, and a program shows them. | Drawn into screen memory on the Spectrum; pointed to as a hardware sprite on the C64, NES and Amiga. |

A machine with two kinds of sprite, such as the Amiga's hardware sprites and BOBs, chooses one per course.

### The animation pattern

[Animating a sprite](../platforms/sinclair-zx-spectrum/courses/animation/brief.md) follows the sprite pattern on each machine.

| Stage id | Idea | What changes by machine |
|---|---|---|
| `a-sheet-of-frames` | A sheet holds every frame at one size, read in order. | Frame sizes the machine allows. |
| `keeping-frames-aligned` | Frames share an anchor, so the sprite stays put. | Nothing. Combining sprites into a bigger character stays with each machine's games. |
| `timing-frames` | Each drawing stays up for a whole number of display frames. | 50 frames a second on PAL models, 60 on NTSC. |
| `animated-on-the-machine` | A program plays the frames in order, each for its time. | Redrawing on the Spectrum and for BOBs; changing a sprite's data pointer on hardware sprites. |

## Accessibility

- **Keyboard first.** Every challenge, check, "show me" and move-on works from the keyboard.
- **Readable results.** Check results are announced to screen readers and written as text, not only shown as colour or ticks.
- **Colour is never the only signal.** Asset feedback names cells by row and column. An asset course offers tasks a learner with colour-vision differences can complete, such as working from palette numbers.
- **No time pressure.** Checks have frame budgets, not clocks for the learner. No stage is timed.
- **Drawing talent is not the skill.** Asset courses start from supplied art; the learner changes it within the limits.
- **Sound has a visual equivalent.** A check about sound also reports what it heard in text.

## Before a course is published

- The brief is agreed, including any theme.
- Every check passes its three-solution tests in CI, and every "show me" passes its own check.
- Every capability it needs is released, with an exact version pinned by the website.
- The owner has worked through the course, and at least one reader who didn't write it has tried it. Record where they used "show me" and where a check rejected a correct answer.
- The games it feeds link to it, and it links to them.

## Opening modules

A track's opening module, such as Meet BASIC, Meet Assembly or Meet the Machine, is the first course of its track ([PROJECT.md](../PROJECT.md#entry-and-progression)), so it gains checked stages like any other course. The owner decided this on 2 December 2026. Opening modules keep their own length and pace, since they teach a whole first program rather than one skill, but each stage that ends in something the learner does ends in a check.

Assembly modules gain checks once the pilot has proved the challenge component. BASIC has its own checker on the website, built on 2 December 2026 (pilot step 4b). The agreed BASIC rewrite still goes ahead without waiting: it gives each stage a clear finish a check can test, and Meet BASIC gains the checks as those stages are written.

## Additions agreed on 10 December 2026

**Status:** agreed by the owner on 10 December 2026. None of it is built. Practice challenges and opening a file are built first, with Meet Assembly; the others are built when a course needs them. The owner compared courses with Code School, Treehouse, Pluralsight, Upcase and Exercism, and asked for the best of each.

Courses already share those platforms' core: short checked challenges in the browser, an ordered path that ends in a real project, a tree of skills, and a way to test out. Five pieces were missing.

**All five work without accounts.** Progress stays in the learner's browser, as [Progress](#progress) says. The owner said on 10 December 2026 that the project is not ready for accounts and may never be, though he would like to explore them. Nothing here should need one, and nothing here should make one harder to add.

### Practice challenges

*From Exercism, which keeps exercises that teach a concept apart from exercises that practise it.*

Every stage starts from supplied code and changes one thing. Nothing asks a learner to write a small program from an empty editor.

- A course may end with two to four practice challenges. Each uses only what the course and its tree edges have taught.
- The editor starts empty, or with only the lines the check needs, such as where the program starts.
- Each has a check and passes the same [three-solution tests](#testing-checks) as a stage. Hints are offered as on a stage.
- They are not stages. A course is passed without them, and a technique counts as learned without them.

- **An opening module may have them.** The owner said on 10 December 2026 that he does not object.
- **Each has a lamp.** The owner agreed this on 10 December 2026. A practice lamp looks different from a stage's lamp and is named as practice to a screen reader, so a course with every stage passed reads as passed whether or not its practice lamps are lit.

### Other solutions after a pass

*From Exercism, which shows other people's solutions and named approaches once an exercise is solved.*

A learner who passes sees only that they passed. The interesting part of this subject is that two correct programs cost different amounts.

- When a coded stage is passed, the page shows our solution beside the learner's, and up to two alternatives where real ones exist.
- Each carries its cost: bytes, and time where it matters. The costs are measured by the assembler and the emulator when the site is built, never written by hand. The learner's own program is measured the same way.
- Each alternative passes the stage's check in CI, and has a sentence on when it is the better choice.
- Nothing is shown before a pass, except to a learner who has taken "Show me".

- The learner's cost is kept with their progress, so a later visit can show it.

### Review of what was passed

*From Upcase, whose flashcards brought earlier material back at intervals.*

A passed stage is never visited again, and questions already have fresh versions that could be asked again.

- The progress page offers a short review: five questions drawn from courses the learner has passed, each in a fresh version.
- The date of the last review of each course is stored in the browser beside its progress. Courses reviewed longest ago come first.
- A wrong answer explains itself and links to the stage. It never takes a pass away.
- Only questions are reviewed. Coded challenges belong to practice challenges.

- Every course has at least two review questions. A course with no question stage has them written for it.

### Placement for a track

*From Pluralsight, whose assessments tell a learner where to start a path.*

A course can be tested out of, but a learner arriving at a track has to guess which courses to try that on.

- A track may offer one placement: a short run of checks, one or two taken from each course's test-out route, in the track's order.
- It ends by saying where to start, and why: the first course whose check was not passed.
- It marks nothing as passed. A learner who wants the passes takes each course's test-out route, which the result links to. It draws too few checks from each course to count as a pass.

### Working in your own editor

*From Exercism and Upcase, where learners worked in their own tools.*

The check needs only the learner's source. Where it was typed does not matter.

- **Open a file.** Each coded stage offers its starting program as a download, and takes a source file back by a button or by dropping it on the page. The page assembles it and runs the stage's check.
- **Watch a file.** Where the browser allows, the learner picks their file once and the page checks it again each time it is saved. Other browsers keep to opening a file. The page says which it can do.
- **Source, not a built program.** Several checks find places in a program by label, and a built tape has none.
- **Our assembler's syntax.** The page assembles the file itself, so the source must suit the assembler the course names. The setup guide says which other assemblers accept the same source.

*Not agreed:* checking from the command line. It would need the checks packaged to run outside the site, and without accounts a local pass could not reach the progress page. It is a question for Asm198x and Emu198x as much as for the site.

### What is left out, and why

- **Points, badges, streaks and penalties for hints.** Hints cost nothing, by the owner's decision of 9 December 2026, and no stage is timed.
- **Video first.** A stage is complete in text. A video may be added to it.
- **Mentoring and code review by people.** It was the best of Exercism and Upcase, and the project cannot staff it.
