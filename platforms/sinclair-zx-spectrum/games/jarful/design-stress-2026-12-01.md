# Jarful — design stress pass, 1 December 2026

Against the [brief](brief.md) as drafted on 1 December 2026, before any prototype. The pass looks for ways a player can break the design, not for matters of taste.

## Findings

### BREAKS

**B1. Camping at the lantern.**
- **Scenario:** fireflies "drift in from the meadow's edges", and the lantern stands at the left edge. The player parks the jar on the lantern. Fireflies entering from the left drift into the jar. The frame order is "catches first, then banking", so each one is caught and banked in the same frame. Moths ignore an empty jar, and a jar that is never more than one firefly full has no glow worth noticing. That's the Starfield turret park: sit still and never lose.
- **The brief contradicts itself:** its risk section says fireflies "enter from the far edges", but its rules say "the meadow's edges". "Within reach of the jar", which the spawn rule relies on, isn't defined either.
- **Current answer:** none in the rules.
- **Direction:** entry points come only from edges away from the lantern, and "reach" is given in pixels.

**B2. A spill costs almost nothing.**
- **Scenario:** a moth knocks a full jar, and five fireflies scatter from the jar. They can be caught again after half a second, while the moth stays harmless for a full second. The player turns round and catches the five again. A knock now costs about a second, so the greed-and-fear decision about when to bank barely matters.
- **Smaller case:** a jar holding one firefly loses nothing to a knock, because half of one, rounded down, is zero.
- **Current answer:** the half-second grace, which is shorter than the moth's.
- **Direction:** spilled fireflies fly fast to the far side of the field before they settle, or part of a spill is lost for good.

### BLEEDS

**L1. Farming score with lives.**
- **Scenario:** the brief doesn't say whether a night's score is kept when the moon sets. If it is, a player farms night 1, where moths only drift: bank a full jar (1,000), then four more (160), stay under the target of 15, and let the moon set. That trades a life for about 1,160 points, three times over.
- **Current answer:** none.
- **Direction:** the score a night earns is kept only if the night is won, or the rules say plainly that it's kept and the playtest checks the trade.

**L2. Endless nights end on the clock, not on play.**
- **Scenario:** each pass shortens the moon. Eventually it is shorter than the fastest possible run to the target, so every night ends by moonset however well the player plays.
- **Bats too:** each pass makes them faster. With a fixed warning of one second, they eventually can't be dodged. At high speed they could also pass through the jar between frames.
- **Current answer:** "so a run always ends", which is true but ends it unfairly.
- **Direction:** a floor on the moon's length and a ceiling on bat speed, below the jar's size per frame. Later passes add creatures or behaviours rather than only speed.

**L3. A curve the player can't feel.**
- **Scenario:** nights 5 and 7 add only speed. Every night is played on the same field, with the lantern in the same place, so minute ten looks like minute two.
- **The era bar:** the obvious ancestor is Ultimate's Jetpac (1983), where the player collects and carries items back to a rocket. It changed its alien types every level, and reviewers of the period expected that much variety.
- **Current answer:** the night table.
- **Direction:** move the lantern night by night, from data, and give nights 5 and 7 a new behaviour rather than a new speed.

**L4. A bat's fixed line against "never within reach".**
- **Scenario:** bat lines come from the night table, and bats "never start within reach of the jar". If the jar sits where the table's line begins, the two rules conflict, and the brief doesn't say which wins: delay, mirror or skip.
- **Current answer:** none.
- **Direction:** a stated fallback, such as using the mirrored line.

### BLEMISHES

**M1. Colours left behind.** Movers' attributes are written in priority order each frame. The jar touches the lantern, and spills and moths can pass the moon row's edge. A cell a mover leaves must go back to the scenery's colour, not the field's black, or the lantern turns cyan for good. This is Dash's self-collecting coin on the colour layer. *Direction:* a base attribute map that each frame restores from.

**M2. Opposite keys.** The brief doesn't say what Q and A pressed together do. *Direction:* opposite keys cancel on that axis.

**M3. Silent new rules.** There's a message between nights, but its content isn't specified. Nights 2, 3 and 4 change the rules: moths home, bats arrive, fireflies shy away. A first bat strike with no warning confuses rather than teaches. *Direction:* each night's message names what's new.

**M4. Unnamed ancestor.** The brief calls Jarful a collect-and-return game but doesn't compare it with the genre's best-known example. *Direction:* add Jetpac to the nearest games, saying what Jarful does differently: no shooting, a load that draws danger, and banking by choice.

**M5. Arithmetic the tree hasn't taught.** "Squaring by repeated adding" is a multiplication lesson, and multiplying and dividing is an open technique in the tree. A ten-entry table of bank values is simpler and follows the brief's table-first style. The brief also introduces attribute priority and decimal scores, which the tree lists as open techniques (`attribute-clash-handling`, `decimal-scores`). The tree should credit Jarful with them.

**M6. A speed rule worded as a turning rule.** The brief's answer to moths trapping the jar is "moths turn at a slower rate than the jar moves". What matters is speed: no moth is ever as fast as the jar. That includes night 5's faster moths and every endless pass. *Direction:* state it as a speed ceiling.

**M7. What a replay resets.** The brief doesn't list what replaying a night after moonset resets. The list should be explicit: banked count, the jar's load, all three pools, the spawn table's position, the moon, glow attributes, any bat warning, the sound slice in progress, and every grace timer. A new game also resets the endless pass counter. This is the Flock ghost-hearts kind of hole.

## Closed holes

- **Farming within a night.** Every bank counts towards the target, and reaching it ends the night. So a night yields at most about its target in fireflies, and score comes from banking them in big loads. That's the intended greed.
- **A cascade after a lost life.** The jar returns blinking and untouchable for two seconds, with the moon paused. This answers the Dash respawn cascade.
- **Same-frame events.** The order is catch, bank, knock, bat, and target beats moonset. Every simultaneous case the pass tried has an answer.
- **A spill overflowing.** The firefly pool holds the busiest field plus the largest spill.
- **A trap in the blink.** Dark fireflies can be caught, so blinking never punishes.
- **A full jar.** It passes through fireflies, which says "go home" without words.
- **Bats from nowhere.** An edge marker and a squeak warn a second ahead (L4 aside).

## Open questions for the prototype and playtest

- Is banking at three, just under the second glow step, dominant? The moon's length decides this, so it can only be settled by playing.
- Can a player who learns the fixed spawn order wait just outside reach of the next entry point? Is that skill, or a park?
- Do fireflies updated every other frame look smooth?
- Does XOR drawing flicker on night 8's field on the 48K?
- Are dark fireflies readable, or does the blink just hide them?
- Are diagonals comfortable in the browser player?

## Gating

**Before the prototype (Stage 2):** B1, B2, L1, L4, M1, M6 and M7. Each needs a stated rule in the brief, not a playtest.

**Before the brief is agreed, but not blocking the prototype:** L2, L3, M2, M3, M4 and M5.

**Playtest:** the open questions above.

## The brief's answers

The brief was revised the same day, and it now states a rule for every finding:
- **B1:** fireflies enter only on the edges farthest from the lantern, and "within reach" means within 24 pixels of the jar's edge.
- **B2:** spilled fireflies fly to the side of the field away from the jar before they can be caught, and a spill is half the load rounded up.
- **L1:** the owner chose to hold a night's points apart and add them only when the night is won.
- **L2:** moths and bats have speed ceilings, and the moon has a floor that a skilled run can still beat. Later passes add moths.
- **L3:** the owner chose to move the lantern each night, to bring moth pairs on night 5 and to bring will-o'-the-wisp decoys on night 7.
- **L4:** a bat whose line starts within reach of the jar takes the mirrored line.
- **M1:** attributes are restored from a copy of the scenery's attributes.
- **M2:** opposite keys cancel.
- **M3:** each night's message names what's new.
- **M4:** Jetpac is now among the nearest games.
- **M5:** bank values come from a table, and the tree credits Jarful with `attribute-clash-handling` and `decimal-scores`.
- **M6:** no moth is ever as fast as the jar.
- **M7:** the brief lists everything a replay resets.

The new behaviours (moth pairs and wisps) haven't been stressed yet. A second pass against the prototype should attack them first.
