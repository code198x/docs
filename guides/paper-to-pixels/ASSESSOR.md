# From paper to pixels · assessor notes

Use the [pilot worksheet](README.md) after a working copy of
[Crates Unit 7](https://github.com/code198x/website/blob/3da1fde4ac47fb310f2f2f8b97df90f1526d492d/src/content/curriculum/sinclair-zx-spectrum/basic/crates/unit-07-read-the-room-from-a-map.mdx). The program and its baseline DATA are the
[pinned Code198x sample](https://github.com/code198x/code-samples/blob/b8013a2e227afac58b256dceeec72a8b09aff053/sinclair-zx-spectrum/basic/crates/teaching/unit-07/steps/step-01.bas). Unit 7 already teaches the three
representations. The pilot adds a small room, a deliberate design change and
a way to check whether a learner can reason across the representations.

## Expected trace

Line 8030 contains the fourth string. In the loader, lines 4080–4100 record
the initial position as `pr=4`, `pc=3` and the cell beneath it as
`g(4,3)=0`. The initial crate cell is 3 and the uncovered target cell is 2.
On the second push the crate occupies the target, so `g(4,6)=4`.

| Action | Player (row, column) | Crate (row, column) | Steps | Goals |
| --- | --- | --- | ---: | --- |
| Load | (4, 3) | (4, 4) | 0 | 0/1 |
| First L | (4, 4) | (4, 5) | 1 | 0/1 |
| Second L | (4, 5) | (4, 6) | 2 | 1/1 |
| R | (4, 3) | (4, 4) | 0 | 0/1 |
| First L with wall at (4, 5) | (4, 3) | (4, 4) | 0 | 0/1 |

For the blocked case, line 420 reads destination value 1 and line 430 rejects
the push before changing the grid or counting a move. Putting the floor back
makes the first L succeed again. The DATA is the starting definition. A move
changes the runtime array and player coordinates. Restart reads the starting
definition again and resets the counters.

## Check whether the extra representation helps

Give learners a choice of paper, a keyboard-editable grid, or the coordinate
description. Before showing an answer, record how they locate one cell in each
representation, why the player is stored separately, and how they explain the
restart. For transfer, ask them to predict the wall control, then explain what
evidence in the program or the observed run supports their answer.

With a small group, offer the original Unit 7 trace first to some learners and
the pilot trace first to others. Ask the same transfer question in both cases.
Record the route and any help given. Look for an explanation that carries over
when the sketch is removed. Time taken or a neat sketch alone cannot establish
understanding. Small sessions give useful observations, with limited basis for
comparing teaching methods.

## Optional connections for structured review

- **Game graphics.** An editor grid and a runtime tile array can describe the
  same room for different jobs. Modern tools can export separate layers for
  terrain and objects. Here, the BASIC loader decodes one character at a time
  and records the player separately. Ask which data a renderer needs and
  which data a movement check needs.
- **Software engineering.** A starting configuration and a running application
  state can evolve separately. This restart reloads its starting definition
  and discards the room’s mutable state. An application that promises to
  resume may instead restore a saved state. Ask which behaviour the user is
  entitled to expect.

These notes include expected outcomes checked against the pinned loader and
movement rules. A Spectrum run and a learner or accessibility review remain
pending. The agreed Spectrum BASIC rewrite will change Crates; recheck this
pilot against the rewritten Unit 7 before using it with learners. Use this guide to record predictions separately from observed runs
and learner feedback. [Issue and pilot proposal](https://github.com/code198x/docs/issues/277#issuecomment-7119813257)
