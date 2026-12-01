# Fresh Coat — Design stress, 1 December 2026

Attacked: the [brief](brief.md) as first drafted on 1 December 2026. Stage 1: against the brief, before any prototype.

## Findings

### BREAKS

**B1. Jumping the same pigeon farms score and lives.**
- **Scenario:** jumping over a pigeon scores, and an extra life comes at a set score. The player finds a pigeon on an open ledge and jumps back and forth over it until the bonus clock nearly runs out. They finish the building with a sliver of time, having scored far more from jumps than painting ever pays. Over the repeating loop, extra lives arrive faster than buildings cost them. The game stops ending.
- **Severity:** BREAKS. This is a dominant strategy in the turret park's family.
- **Current answer:** "Scripted jumps over a pigeon score once each" checks the mechanism, not the economy.
- **Direction:** each pigeon scores only on its first jump in each building. Make the extra life a single award, not one per threshold repeated.

**B2. A pigeon can guard a ledge that can't be jumped.**
- **Scenario:** a pigeon patrols a ledge whose ceiling stops a jump short, and the route to a paint pot or the last tiles runs along that ledge. The painter can't jump the pigeon and can't wait it out, because it covers the whole ledge. A hit is certain, so the building is unfair by layout.
- **Severity:** BREAKS for any building laid out this way.
- **Current answer:** the reference run would hit it, but nothing rules it out in design.
- **Direction:** a layout rule: no pigeon patrols a ledge where its full jump is cut short. The reference run must pass every pigeon without a hit.

**B3. Ladder tops are ambushes.**
- **Scenario:** the painter climbs to a ledge just as a pigeon walks over the ladder's top. The painter can't jump from a ladder, so the hit is unavoidable.
- **Severity:** BREAKS fairness, repeatedly, on every ladder that meets a patrolled ledge.
- **Current answer:** none.
- **Direction:** patrols end short of ladder tops, so the top of every ladder is safe ground.

**B4. A trap can cost a life with no way out.**
- **Scenario:** a committed jump drops the painter into a walled pocket with no ladder out. Falls are safe, so they land unharmed, but they can't leave. The clock running out is the only exit, which takes a life and makes the player wait for it. The reachability check proves every tile can be reached, not that every place can be left.
- **Severity:** BREAKS, in the form of a soft lock.
- **Current answer:** "checking every tile can be reached".
- **Direction:** the check runs both ways: from every place the painter can stand, the start is reachable.

### BLEEDS

**L1. A drip can hit a committed jump.**
- **Scenario:** a drip starts gathering after the painter has left the ground on a committed jump, and falls into the arc. The player can't react, because the jump can't be steered.
- **Direction:** a drip's gathering time is longer than a whole jump.

**L2. The RAM plan is undecided.**
- **Scenario:** "a collision map of 960 bytes, or a bit per tile; two players' painted maps. The lessons compare both and choose." A 960-byte map in RAM for each player doesn't fit alongside everything else in 2 KB. A prototype built on the wrong choice must be rebuilt.
- **Direction:** solidity, ladders and pots come from the building's data in ROM. Only the painted state lives in RAM, as one bit per ledge tile per player.

**L3. Grabbing a ladder in mid-air is undefined.**
- **Scenario:** the painter jumps past a ladder while holding Up. Do they catch it? Either answer changes routes.
- **Direction:** decide once. Recommended: no catching ladders in the air, which matches the committed jump.

### BLEMISHES

**M1. The direction of a jump with no direction pressed.**
- **Direction:** straight up.

**M2. Two pigeons on one ledge can meet.**
- **Direction:** each patrols its own section of the ledge, and the sections don't overlap.

## Pedagogy collisions

- **B4 and stage 24.** A program that checks a building's reachability is a flood fill, which is grid pathfinding, a later technique. The learner shouldn't have to write one. The course's own buildings are checked by scripted reference runs. In stage 24, a learner's building is checked by a supplied build-time checker, explained but not written, and by playing it.
- **L2.** A bit per tile needs the bit operations Meet the Machine taught, which fits.

## Closed holes

- **Falls are safe,** so a missed jump costs time, not a life.
- **Pots are infinite and always reachable,** so an empty bucket never ends a run.
- **Painted tiles survive a lost life,** so progress is never thrown away.
- **The start is safe** from pigeons and drips.
- **Two players' buildings are separate,** with their own painted maps.

## Open questions for the prototype

- the jump's height and length, against the buildings' gaps
- the bucket's size and the pots' placing, which should make routes interesting without making them tedious
- the bonus clock for each building, from human runs
- pigeon speeds across the loop

## Gates

**Answer before Stage 2:** B1–B4, L1, L2 and L3.

**Can wait for the playtest:** M1 and M2.
