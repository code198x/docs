# Pilot courses on the Spectrum

Status: agreed 2026-12-01; amended 2026-12-02 for the [curriculum synthesis](2026-12-02-curriculum-synthesis.md), on 2026-12-03 when the sprite course was agreed, and on 2026-12-04 when the [lineup plan](2026-12-04-spectrum-lineup-replacement.md) replaced the Spectrum's games. Jarful, Lamplight, Splash! and the Meteor Storm rebuild that this plan names are superseded; the courses stand, and the [skill tree](../platforms/sinclair-zx-spectrum/curriculum.md) records what each now feeds. Step 1, the [course specification](../specifications/course.md), is drafted for the owner to review. Step 5 is done. Step 7 has an agreed [brief](../platforms/sinclair-zx-spectrum/courses/sprites/brief.md) and a [build plan](2026-12-03-sprite-course.md).

## Why

Until now, every technique had to arrive inside a game, and the skill tree's dependencies had started to design the games. On 1 December 2026:
- masked sprites had to move to an earlier game because the back buffer builds on them
- AY sound moved from one game to another
- Lamplight's brief says it exists to teach "the drawing the rebuilt Meteor Storm needs"

The owner pointed to Team Treehouse and Rails for Zombies as the teaching to aim for, and chose four of their traits:
- short stages with checked challenges
- a light running theme
- courses taken in any order
- tracks that interleave courses with projects

The owner then added design and asset creation to the same flow. [PROJECT.md](../PROJECT.md#entry-and-progression) now says games are the spine and courses sit between them, in three strands: machine, asset and design.

The pilot tests the two harder parts before courses spread to other tracks:
- challenges checked in the browser
- keeping courses in step with the games they feed

## Decisions

1. **Two pilot courses, both on the Spectrum.**
   - A machine course on 128K paging, which feeds Splash! and answers the owner's question about whether 128K arrives too soon.
   - An asset course on drawing a sprite the Spectrum can show, which feeds Jarful.

   Design courses follow once checks by scripted play exist.
2. **Checks look at outcomes, not code.**
   - A machine challenge is checked against memory, registers or the screen after the learner's program runs.
   - An asset challenge is checked against the machine's limits.

   Any correct solution passes, not only the reference one. The synthesis also allows checks that aren't programs: looking something up in the reference, choosing a pattern, a trade-off under a budget, or an analysis ([curriculum.md](../specifications/curriculum.md#checking-understanding)).
3. **No one is blocked.** Every stage has "show me", which reveals a working answer, and a way to move on without passing. Skipped stages are marked as such.
4. **Progress lives in the browser.** It's stored locally, with no accounts, and losing it costs nothing but the ticks. The synthesis added two rules ([curriculum.md](../specifications/curriculum.md#progress-and-checks)):
   - progress is keyed by the skill tree's technique ids, not page addresses, so it survives lessons moving
   - learners can export their progress to a file and import it elsewhere
5. **Courses are productions in the skill tree,** of a new kind, `course`. They introduce techniques like any other production, and a game's `after` edges can point to them.
6. **The three surfaces stay distinct.**
   - A course is where a learner first learns a skill.
   - The Pattern Library is reference.
   - A game's units apply the skill with a short recap.

## Steps

Each step is one reviewable change.

1. **Course specification.**
   - Write `specifications/course.md`, covering:
     - the stage format
     - the three kinds of check
     - "show me" and moving on
     - the running theme
     - progress storage
     - how a course names what it feeds
     - accessibility
   - *Verified by* the owner's review.
2. **Courses in the skill tree.**
   - `scripts/skill_tree.py` accepts `kind = "course"`, renders courses on the map, and lets `after` edges point to them.
   - The session that maintains `scripts/` makes this change, together with the `models` field from [#371](https://github.com/code198x/docs/issues/371), which the paging course needs.
   - *Verified by* the validator accepting a course entry, and rejecting a course that introduces nothing.
3. **Machine state for the page.**
   - Mostly done: `@emu198x/zx-spectrum` 0.7.0, which the website already pins, reports memory (`readMemory`), registers (`debugState`), named state (`query`) and the screen (`frameRgba`).
   - Still missing: it only runs a 48K. The paging course needs a 128K or +2A, filed as [emu198x#2427](https://github.com/emu198x/emu198x/issues/2427) for the Emu198x session. Only the paging course waits for it.
   - *Verified by* a browser test that reads a known byte after a known program, and for #2427, a known byte from a named bank.
4. **Checked challenges on the website.**
   - A challenge component extends today's "Assemble and run" editor:
     - it runs the learner's program
     - it applies the stage's check
     - it shows what passed and what didn't, in plain words
     - it opens the next stage
   - Built and tested first with a 48K machine check, so it doesn't wait for #2427.
   - *Verified by* Playwright tests for every check, with:
     - the reference solution
     - a different correct solution
     - at least one wrong solution

     The check must fail on the wrong one.

4b. **Checked challenges for BASIC.**
   - The same challenge component, on today's "BASIC and run" editor (`BasicAndRun.astro`). A BASIC check reads the same machine state as an assembly one, after the learner's program runs.
   - Runs in parallel with step 4 and the BASIC rewrite; neither waits for it.
   - Built on 2 December 2026: the website's `BasicStage` component runs a BASIC listing on an inline Spectrum inside `CourseStage`, with a preview stage and its three-solution tests. The website's own plan, `docs/plans/2026-12-02-basic-course-checks.md`, records what changed from the design. Meet BASIC's lessons do not use it yet.
   - *Verified by* the same three-solution tests as step 4.
5. **Asset checks.**
   - Decided by the synthesis's D5 ([lesson capabilities](../../../decisions/lesson-capabilities-ship-as-family-packages.md)): many lessons will use this check, so it ships as a published Build198x package built from the same Rust as the converter. Filed as [build198x#139](https://github.com/build198x/build198x/issues/139).
   - Done on 3 December 2026: `build198x image lint` and `@build198x/web` (build198x#141, #143), published with each Build198x release from 0.4.2.
   - The check covers:
     - the sprite's size
     - one ink and one paper per 8 × 8 cell
     - a mask that covers the sprite
   - *Verified by* the same three-solution tests as step 4.
6. **Pilot course: 128K paging.**
   - Four to eight short stages:
     - what the banks are
     - writing the paging port and keeping a copy
     - reading data from a bank
     - paging safely around the frame interrupt
     - telling a 128K from a 48K
   - Whether it has a running theme is agreed with the owner before writing. Themes are optional; trying one pilot course with a theme and one without would let the review compare them.
   - *Verified by* every stage passing in the 128K and +2A models, and the "paging inside an interrupt" stage catching the classic fault.
7. **Pilot course: a sprite the Spectrum can show.**
   - Agreed on 3 December 2026 in its [brief](../platforms/sinclair-zx-spectrum/courses/sprites/brief.md): six stages, from pixels and bytes through the cell rule, imported art and masks to a masked sprite on the page's Spectrum. There is no theme, so the review can compare it with the paging course.
   - It is the first course to follow the [sprite pattern](../specifications/course.md#the-sprite-pattern), which every machine's sprite course shares. Its tools take their rules from machine profiles, so the review can judge how well the pattern would carry to a second machine.
   - It is designed around its techniques, not one game. It feeds the assembly games that draw sprites, which are Jarful and Lamplight today; the owner noted that the track's games may still change.
   - It starts from supplied art, so drawing talent isn't the skill tested. Learners edit in a pixel editor on the page, with PNG export and import.
   - *Verified by* every stage's three-solution tests, and stage 6 drawing a learner's masked sprite over a backdrop on the page's Spectrum. This replaces the earlier test of the sprite appearing in a Jarful build, which can't run until Jarful exists.
8. **Review the pilot.**
   - The owner and a few readers try both courses.
   - Record:
     - where checks rejected a correct answer
     - where learners used "show me"
     - how long each stage took, against the five-minute aim
     - whether a running theme helped or got in the way
   - Then decide whether courses spread to other tracks, and in what order.
   - *Verified by* a written pilot review in this plan's folder.

## Order

Steps 1, 2, 3, 4b and 5 can run in parallel: the specification here, the tree in `scripts/`, the emulator and Build198x in their own sessions. Step 4 follows the specification. The sprite course (step 7) is likely ready before the paging course (step 6), since it needs only a 48K and build198x#139; write it first if so.

## Follow-ups that wait for the pilot

- **Checked stages in opening modules.** Meet Assembly, Meet the Machine and the other opening modules gain checks once the challenge component is proved. The BASIC checker (step 4b) is built, so Meet BASIC gains them when its stages are written; the BASIC rewrite doesn't wait for that ([course specification](../specifications/course.md#opening-modules)).
- **Splash! as a 48K game with 128K extras:** AY music and more animation when a 128K is found, with paging and AY taught by courses. The rebuilt Meteor Storm then moves later in the track. The owner raised this on 1 December 2026; it needs its own decision once the paging course exists.
- **Moving machinery out of agreed briefs:**
  - Lamplight's profiling and fixed-point numbers
  - Splash!'s paging, AY player, tape loader and random generator
- **The design strand:** checks by scripted play, starting with a course on tuning Jarful's night table.
- **Courses on other systems,** in the order the pilot review recommends.
