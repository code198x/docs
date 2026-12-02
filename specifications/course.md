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

- **Four to six stages.** Fewer means the skill is probably a unit inside a game. More means it is probably two courses.
- **One idea per stage.** Each stage has a short explanation, something to see or hear early, and one challenge.
- **Short stages.** A stage takes about five to fifteen minutes for a learner meeting the idea for the first time.
- **A light running theme.** A course has a small setting of its own that gives its challenges a reason, such as a lighthouse keeper's log for a paging course. The theme is a thread, not a game: no scoring, lives or story that a learner must follow to understand the skill. The owner agrees each course's theme before it is written.
- **Any order the tree allows.** A course assumes only what its tree edges say. It recaps anything else it needs, as games do.

## Stages

Each stage has:

1. **What we are doing and why.** One or two sentences tying the stage to the theme and to the game the course feeds.
2. **The explanation.** Short, concrete and visual where it can be, in the Usborne-style approach of the [writing voice](writing-voice.md). It links to the Vault or Pattern Library for depth, never for something the challenge needs.
3. **The challenge.** A task with a clear finish: "make the border flash red when bank 3 is paged in", not "experiment with paging". It starts from supplied code or art, so the learner changes one thing rather than building from nothing.
4. **The check.** It runs when the learner asks, and says in plain words what passed, what didn't, and where to look.
5. **"Show me".** Always available. It reveals a working answer with a short explanation of why it works.
6. **Move on.** The learner can always go to the next stage without passing. The stage is then marked as shown or skipped, not passed.

A stage has a stable id, written in the course's brief. The id never changes once the stage is published, even if the stage is rewritten.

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

## What a course names

A course's brief lives at `platforms/<system>/courses/<slug>/brief.md` and records:

- **Status:** proposal or agreed, as for a game brief.
- **Strand:** machine, asset or design.
- **Feeds:** the games, demos or tools that assume it. Each must be published or agreed.
- **Assumes:** the tree edges it relies on, if any.
- **Models:** the machine models the checks run on, such as the 128K and +2A for paging.
- **Theme:** a sentence, once agreed.
- **Stages:** for each, its stable id, the idea, the challenge, the check and the wrong solutions the tests use.
- **Capabilities:** the packages its checks need, and whether each is released.

The course is a production of kind `course` in the system's skill tree. It introduces techniques like any other production, and the games it feeds point their `after` edges at it.

## Accessibility

- **Keyboard first.** Every challenge, check, "show me" and move-on works from the keyboard.
- **Readable results.** Check results are announced to screen readers and written as text, not only shown as colour or ticks.
- **Colour is never the only signal.** Asset feedback names cells by row and column. An asset course offers tasks a learner with colour-vision differences can complete, such as working from palette numbers.
- **No time pressure.** Checks have frame budgets, not clocks for the learner. No stage is timed.
- **Drawing talent is not the skill.** Asset courses start from supplied art; the learner changes it within the limits.
- **Sound has a visual equivalent.** A check about sound also reports what it heard in text.

## Before a course is published

- The brief is agreed, including its theme.
- Every check passes its three-solution tests in CI, and every "show me" passes its own check.
- Every capability it needs is released, with an exact version pinned by the website.
- The owner has worked through the course, and at least one reader who didn't write it has tried it. Record where they used "show me" and where a check rejected a correct answer.
- The games it feeds link to it, and it links to them.

## Open questions for the owner's review

1. **Opening modules.** [PROJECT.md](../PROJECT.md#entry-and-progression) calls Meet BASIC and Meet Assembly the first course of their tracks, but they have no checked stages. Should they gain checks when they are next revised, or stay as they are, as teaching modules that count as courses?
2. **Stage length.** Is five to fifteen minutes the right size, or should stages be shorter still, closer to the Treehouse and Rails for Zombies model the pilot aims for?
3. **Theme approval.** Agree each theme with its brief, or agree a handful of themes up front for the pilot courses?
