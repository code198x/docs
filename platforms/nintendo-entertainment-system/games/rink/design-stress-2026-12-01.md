# Rink — Design stress, 1 December 2026

Attacked: the [brief](brief.md) as first drafted on 1 December 2026. Stage 1: against the brief, before any prototype.

## Findings

### BREAKS

**B1. Diagonal gates need arithmetic Rink doesn't teach.**
- **Scenario:** a course designer sets a gate at an angle. Telling which side of a sloping line the skater is on needs a cross product, which is two multiplications. Rink doesn't teach multiplying, so the gate test is either wrong or depends on code no lesson has explained.
- **Severity:** BREAKS the teaching route. The gate rule can't be built from taught code.
- **Current answer:** "crossing the line between its posts". This holds only for straight gates.
- **Direction:** gates are horizontal or vertical. A crossing is then a sign change on one axis, plus a range check on the other.

**B2. Tumbling can cascade.**
- **Scenario:** a snowball tumbles the skater towards the bank. They get up and are hit again by the next throw as they start to move, or slide into the bank at speed. Three tumbles on one course cost a championship retry. That can happen in seconds, without a mistake the player could have avoided. This is Dash's respawn cascade on ice.
- **Severity:** BREAKS fairness in the championship.
- **Current answer:** "no hit lands during a tumble". Nothing protects the moment after getting up.
- **Direction:** a short grace period after getting up, with no hits and no bank tumble.

**B3. A race can have no ending.**
- **Scenario:** in a race, both skaters miss a gate and keep circling, or both run out of time. The brief says only that "the first through every gate wins".
- **Severity:** BREAKS the race as a mode if the clock doesn't end it.
- **Current answer:** none.
- **Direction:** the course clock ends a race too. When it runs out, the skater through more gates wins, and equal gates is a draw.

### BLEEDS

**L1. A random goose makes medal times luck.**
- **Scenario:** the goose wanders at random. On one attempt it sits across the best line, and on the next it doesn't. Gold times then reward the attempt with the kindest goose, not the best skating.
- **Current answer:** "wandering at random away from gates".
- **Direction:** seed the goose's random sequence from the course number, so each course's goose takes the same path every attempt. This also reinforces seeding from Orchard.

**L2. The sprite-tile budget is tight.**
- **Scenario:** five facings × six frames × six sprites is 180 tiles before the tumble, getting up, the twirl, the goose and the throwers. A learner's own skater, drawn without sharing tiles, would overflow 256 tiles.
- **Current answer:** "about", and the converter checks the total.
- **Direction:** only stroking, coasting and braking have facings. The tumble, getting up and the twirl are drawn once, facing the viewer. The lessons show where frames can share tiles.

**L3. A corner has two speeds into the bank.**
- **Scenario:** the skater meets a corner diagonally. The brief tests "the speed straight into the bank", but at a corner there are two banks.
- **Current answer:** none.
- **Direction:** test each axis against its own bank. A tumble on either axis is a tumble.

**L4. A snowball can pass through a skater.**
- **Scenario:** the same skip as Orchard's fast fruit. A snowball faster than the skater is wide can pass through between frames.
- **Direction:** cap snowball speed below the skater's width.

### BLEMISHES

**M1. Braking is undiscoverable.**
- **Scenario:** a new player never presses B and finds the ice unsteerable.
- **Direction:** course 1's opening message names B as the brake.

**M2. A race could start with the skaters overlapping.**
- **Direction:** fixed start positions, apart.

**M3. PAL medal times.**
- **Scenario:** on PAL, every medal is a sixth harder.
- **Direction:** keep it as a deliberate exclusion, and say so on the medal screen's lesson.

## Pedagogy collisions

- **B1.** Gates at any angle need multiplication, an open technique. Straight gates keep the rule within signed numbers.
- **L1.** Seeding per course needs only Orchard's random routine.
- **L2.** 8×16 sprite mode would halve the OAM entries, but not the tiles, and it's a later technique. Sharing frames is the answer within Rink.

## Closed holes

- **Gate tunnelling:** crossing is tested on a line, not by overlap, so speed can't skip a gate.
- **Gliding round the edge:** the throwers stand on the bank, and gates sit away from it.
- **Brake spam:** braking is always safe, but slow skating misses the clock and the medals.
- **The race's bumps:** skaters bounce apart, never tumble each other, so bumping isn't a weapon.

## Open questions for the prototype

- acceleration, friction and braking constants, which must feel like ice and not soap
- the tumble threshold, and whether it reads before it happens
- the grace period's length after getting up
- each course's medal times, from human runs

## Gates

**Answer before Stage 2:** B1, B2, B3, L1, L2, L3 and L4.

**Can wait for the playtest:** M1–M3.
