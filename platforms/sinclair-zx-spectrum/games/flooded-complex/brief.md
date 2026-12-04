# Flooded complex (working title)

**Status:** Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Before that: proposal, open for a second opinion. The game and its prototypes are candidates for review; nothing is built until the brief is agreed.
**System / track:** ZX Spectrum 48K / Z80 assembly. The [skill tree](../../curriculum.md) holds its place.
**Assumes:** Meet Assembly.

## The game

Take a small workboat into a flooded complex, recover equipment and bring it back to the dock. On foot, you reach controls, high walkways and exposed passages. In the boat, you transport equipment and reach landings that are otherwise cut off. Lowering the water exposes routes underneath you and closes routes that rely on the water. A job has two routes to plan: how you get to the equipment and how you get it home. Where you leave the boat can change what makes sense to do next.

**A representative job.** Drain a workshop basin and walk down to a stranded winch. To load it at the lower landing, bring the boat into the basin and tie it up before draining. Once the winch is aboard, raise the water to float the boat out. Alternatively, use a workshop trolley to take the winch across an overhead walkway and lower it into the boat on the other side. That takes more work on foot but leaves the boat closer to the next recovery. The map should let the player see how those routes connect before they need to commit.

## The full game

- **The dock.** One short recovery teaches what happens to a pontoon and a submerged passage when the water changes. The dock gives later trips a recognisable starting point, with new ways back as the map opens up.
- **The workshops.** Choose between jobs and decide where to leave the boat. One recovery opens a link between places the player already knows. Finishing one job should change a useful option for the next.
- **The outer basin.** Two water levels interact. Changing one alters where the boat can dock in the other. Several orders of work should be viable, with consequences the player can read from the geography.
- **The last trip.** Recover the final piece of equipment and bring it home through familiar places. Which links are open and where the player has left the boat determine the return route. Reaching the dock with the equipment ends the game.

The player should be able to finish a first run by understanding the spaces and replay it with a different plan. Use reversible controls and give the player a way to recover the boat after a poor choice. Prototype without a timer. Make reachable landings, water levels and the boat's position legible through shapes and landmarks. Use sound to mark changes such as a pump starting or a sluice settling. Keep the layout, graphics and sound original.

The nearest published comparison is *The Caverns*. Both involve exploring linked rooms and bringing things back to an entrance. In *The Caverns*, the links are fixed and a moving threat affects when a route is safe. Here, players change the links and position their transport for a later trip. *Crates* shares deliberate spatial planning within a room. *Night Patrol* shares the outward and return journey. If play reduces to collecting objects along a prescribed route, the case for this game weakens. [The Caverns](../the-caverns/brief.md), [Crates](../crates/brief.md), [Night Patrol](../night-patrol/brief.md)

## What to prototype

| Stage | Playable result | What the review should establish |
|---|---|---|
| Three-screen opening | Visit a dock, gatehouse and pump room. At high water a pontoon reaches the upper landing. Lowering the water exposes a passage to the gatehouse floor. Open the gate and return to dry ground. | Can we see what changed and work out a route from the room itself? Does the return make an earlier landmark useful? Can we recover from using the pump too soon? |
| Two recoveries | Add one shared boat and two jobs that can be completed in either order. Give at least one job two workable return routes. | Does the first job leave the boat or waterways in a state that changes the next decision? Can we explain the trade-off between the routes? Does the second run invite a different plan? |
| Connected game | Extend the proven rules through the workshops, outer basin and final recovery. | Does each area introduce a different use of the same rules? Does the finale reward knowledge of the map? |

Use a stock **48K PAL ZX Spectrum** with Z80 assembly, keyboard controls and a self-starting tape. Follow the Asm198x build and native emulator approach used for *Meteor Storm*. Record the actual assembler, emulator and ROM configuration used. Test from a fresh load through normal inputs. Check both job orders, room re-entry, a moored boat through a water change, cargo delivery exactly once, recovery from an unhelpful move and a clean restart. We can play the game for design review ourselves and use a Codex walkthrough for any eventual teaching sequence. [Meteor Storm build and execution record](../meteor-storm/checkpoints.md)

The teaching opportunity is to build a world larger than the screen. A room definition describes terrain and possible links. Water levels, gates, boat position and cargo records describe what the player has changed. On re-entry, the program uses both to decide which routes are open and what to draw. Teach the complete game in working stages after the prototype earns that scope. The [skill tree](../../curriculum.md) lists the techniques it would introduce.

## Questions for a second opinion

1. Do the boat and changing water create a distinct game, given how much of the initial promise it shares with *The Caverns*?
2. What could make the second recovery genuinely change because of the first? Is there a better example of that choice than the winch job?
3. Which risk should the prototype settle first: reading the altered geography, managing the boat across trips, or keeping travel enjoyable?
