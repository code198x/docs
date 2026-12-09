# Orchard prototype record

**Status: dropped.** A prototype of round 2 was built on 9 December 2026, after three drafts of the [brief](brief.md) and three design stress passes had failed to make "when to bank" a real choice on paper. The owner played it that day: "I think the bigger problem here is that the game just isn't very interesting!" Under decision 7 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), Orchard leaves the Spectrum assembly track and Meteor Storm returns as its first game. The NES track's [Orchard](../../../nintendo-entertainment-system/games/orchard/brief.md) is a different, fuller design and is not affected.

## The game as built

Round 2 of the brief's third draft: sixteen apples dropping from a fixed table at 2 pixels a frame, a basket that holds six, a cart to bank them at with a bonus apple for a full basket, five bruises to a basket and three baskets. A magpie wakes when the basket holds four or more, hops to the basket's column, darkens two cells of earth and lands 40 frames later, taking an apple from a basket still under the shadow.

Not built: pears, rotten apples, faster fruit, the other five rounds and any agreed art. Every picture was a placeholder.

## Versions

| Version | Change | Found by |
|---|---|---|
| 1 | Round 2 as above. The magpie jumped from the treetop to the ground for 12 frames. | — |
| 2 | The magpie drops a row a frame through the last 20 frames of its warning and stands for 30 frames. Tallies coloured; crates drawn as boxes that fill; the title says the round has apples only. | The owner's native play of version 1: the dive couldn't be seen, the apples' kinds were unclear, and the tallies looked like corruption. |

## Evidence

Built with Asm198x for the 48K Spectrum. Scripted runs used a headless release build of `emu198x-spectrum` through its MCP interface, with keyboard input and whole frames, reading the game's state and never writing it. The source, the harness and its results are in [code-samples#495](https://github.com/code198x/code-samples/pull/495).

- **Scripted players, version 2.** Each follows a fixed rule with no reaction time, so each score is an upper bound.

  | Player | Banked | Bruised | Stolen |
  |---|---|---|---|
  | Holds for six, side-steps shadows | 18 | 0 | 0 |
  | Holds for six, ignores the magpie | 14 | 1 | 3 |
  | Holds for six, runs from shadows | 14 | 3 | 1 |
  | Banks at five | 14 | 2 | 0 |
  | Banks at four | 13 | 3 | 0 |
  | Banks at three | 12 | 4 | 0 |
  | Plays to four, then sits still | 1 | 5 | 5 |

- **What they show.** Holding for six with a side-step is the best play and is never hit, as the [third stress pass](design-stress-2026-12-09.md) predicted. The round's most is 18.
- **Timing decides the rest.** On version 1 the player who ignored the magpie also banked 18 with nothing stolen; the longer landing in version 2 moved the dives and cost that player three apples.
- **Native play.** The owner played both versions on 9 December 2026 and judged the game uninteresting.

Not established: anything about rounds 3 to 6, agreed art, or play by readers new to the game.

## What it taught

- **Play before paper.** An hour's play settled what three briefs and three stress passes could not.
- **The cuts removed the game.** The NES design has five things falling, a random order, wasps, wind and bunches. Cut down to one basket and two apples for a first lesson, what was left had one verb, no pressure and a best play that never changes.
- **A rule added to force a choice is a warning.** The bonus, the paired rotten apples, the dilemmas and the magpie were each added to make banking matter, and each could be side-stepped.
