# Pilot courses on the Spectrum

Status: agreed 2026-12-01. Next: step 1 writes the course specification for the owner to review.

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

   Any correct solution passes, not only the reference one.
3. **No one is blocked.** Every stage has "show me", which reveals a working answer, and a way to move on without passing. Skipped stages are marked as such.
4. **Progress lives in the browser.** It's stored locally, with no accounts, and losing it costs nothing but the ticks.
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
   - The session that maintains `scripts/` makes this change.
   - *Verified by* the validator accepting a course entry, and rejecting a course that introduces nothing.
3. **Machine state for the page.**
   - Emu198x's browser player reports memory, registers and the screen to the page after a run. That's an emulator change, filed as an emu198x issue for the Emu198x session.
   - *Verified by* a browser test that reads a known byte after a known program.
4. **Checked challenges on the website.**
   - A challenge component extends today's "Assemble and run" editor:
     - it runs the learner's program
     - it applies the stage's check
     - it shows what passed and what didn't, in plain words
     - it opens the next stage
   - *Verified by* Playwright tests for every check, with:
     - the reference solution
     - a different correct solution
     - at least one wrong solution

     The check must fail on the wrong one.
5. **Asset checks.**
   - Decide where the sprite's limits are checked: Build198x's image converter built for the browser, or a small check written for the page.
   - The check covers:
     - the sprite's size
     - one ink and one paper per 8 × 8 cell
     - a mask that covers the sprite
   - The decision is recorded in the course specification. Build198x work is filed as a build198x issue.
   - *Verified by* the same three-solution tests as step 4.
6. **Pilot course: 128K paging.**
   - Four to six stages:
     - what the banks are
     - writing the paging port and keeping a copy
     - reading data from a bank
     - paging safely around the frame interrupt
     - telling a 128K from a 48K
   - Its running theme is agreed with the owner before writing.
   - *Verified by* every stage passing in the 128K and +2A models, and the "paging inside an interrupt" stage catching the classic fault.
7. **Pilot course: a sprite the Spectrum can show.**
   - Four to six stages:
     - pixels and bytes
     - one ink and one paper per cell
     - drawing within that limit
     - making a mask
     - converting and seeing it on the machine
   - It starts from supplied art, so drawing talent isn't the skill tested.
   - *Verified by* every stage's check, and the learner's sprite appearing in a Jarful build in place of the supplied one.
8. **Review the pilot.**
   - The owner and a few readers try both courses.
   - Record:
     - where checks rejected a correct answer
     - where learners used "show me"
     - how long each stage took
   - Then decide whether courses spread to other tracks, and in what order.
   - *Verified by* a written pilot review in this plan's folder.

## Follow-ups that wait for the pilot

- **Splash! as a 48K game with 128K extras:** AY music and more animation when a 128K is found, with paging and AY taught by courses. The rebuilt Meteor Storm then moves later in the track. The owner raised this on 1 December 2026; it needs its own decision once the paging course exists.
- **Moving machinery out of agreed briefs:**
  - Lamplight's profiling and fixed-point numbers
  - Splash!'s paging, AY player, tape loader and random generator
- **The design strand:** checks by scripted play, starting with a course on tuning Jarful's night table.
- **Courses on other systems,** in the order the pilot review recommends.
