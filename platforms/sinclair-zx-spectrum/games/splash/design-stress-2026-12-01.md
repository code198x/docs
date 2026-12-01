# Splash! — design stress pass, 1 December 2026

Against the [brief](brief.md) as drafted on 1 December 2026, before any prototype. The pass looks for ways a player can break the design, not for matters of taste.

## Findings

### BREAKS

**B1. The shove has no answer.**
- **Scenario:** the move table gives blocks for high and low strikes, but nothing against a shove. A shove drains balance and pushes the target back, and a shove past the log's end sends them in "whatever their balance". So the player shoves, shoves and shoves again, and every bout ends at the log's end in a few seconds. This is the period's one move the computer can't answer, which the brief names as a risk.
- **Current answer:** none.
- **Direction:** a shove is short-range, a braced low block stops it, and a shove that misses or is braced against costs the shover balance.

**B2. Nothing blocks the middle strike.**
- **Scenario:** the brief has a high block for high strikes and a low block for low sweeps, but none for the middle strike. A player who only strikes to the middle can't be blocked.
- **Current answer:** none.
- **Direction:** a middle strike is stopped by either block at a higher balance cost to the blocker, or by a standing guard.

### BLEEDS

**L1. The wobble is a formality up close.**
- **Scenario:** a wobbling fighter needs three timed pushes, but "a blow during the wobble" sends them in. If the opponent is within reach, one strike finishes the bout. The rhythm test only matters when the opponent happens to be far away, so the comeback the brief promises rarely happens.
- **Current answer:** none.
- **Direction:** the owner's call. Either the wobbling fighter can still block, or a wobble pushes the two fighters apart for a moment.

**L2. Stalling for the timer.**
- **Scenario:** a bout that times out goes to the fighter with more balance. The player lands one strike, then steps back and holds a block until the time runs out. Equal balance replays the bout, so two cautious players can stall indefinitely.
- **Current answer:** none.
- **Direction:** a fighter who retreats or holds a block for long stops recovering balance, and the crowd jeers. Ties are decided by bouts won earlier, then by hits landed.

**L3. How the rivals recover from the wobble.** The brief doesn't say how often a computer rival recovers from the wobble. If they always do, the wobble is hopeless for the player; if they never do, it's an automatic win. *Direction:* each rival's style table sets their odds of recovering, rising up the ladder.

### BLEMISHES

**M1. Crossing over.** Can fighters step through or hop over each other? The brief doesn't say. *Direction:* fighters stop at contact distance and can't pass.

**M2. Score after a retry, and in two-player bouts.**
- A player could win two bouts, lose the match 2–1 on purpose, and repeat against rival 1 to farm score.
- The brief also doesn't say whether two-player scores count for the high score.

*Direction:* a retry puts the score back to what it was at the start of the match, and two-player bouts don't score.

**M3. What resets between bouts and matches.** The brief doesn't list it.
- *Between bouts:* positions, balance, wobble state, timer and effects.
- *Between matches:* the rival's bank is paged in and the rival's state machine starts from the beginning.
- The random generator carries on rather than restarting, or every match plays the same.

**M4. The champion "reads the player's habits."** That's undefined, and it could grow into a technique of its own. *Direction:* the champion counts the player's last few strikes and blocks the most frequent more often.

**M5. Nowhere to practise.** Fighting games of the period often had a practice mode. Stage 7 already builds a practice dummy. *Direction:* keep it as a menu option.

## Closed holes

- **Mashing:** strikes have a recovery time in which the striker can't block.
- **A predictable computer:** rivals choose with a fair random generator, within their style.
- **Mashing the wobble:** only one mistimed push counts in each lean.
- **Same-frame events:** two strikes both land, a block beats a strike, and a double splash replays the bout.
- **The paging bug:** the brief names the interrupt-and-paging hazard, and the lessons show the fault before the fix.
- **Two players on one keyboard:** the key sets are chosen so every needed combination reads, and this is checked.

## Open questions for the prototype and playtest

- What animation rate can two 32 × 48 masked fighters sustain through the back buffer on the +2A?
- Is the wobble's rhythm readable at a glance?
- Does each rival feel different within a minute?
- Is about 30 minutes right for a first run?

## Gating

**Before the prototype (Stage 2):** B1, B2, L1, M1 and M3.

**Before the brief is agreed, but not blocking the prototype:** L2, L3, M2, M4 and M5.

**Playtest:** the open questions above.

## The brief's answers

The brief was revised the same day, and it now states a rule for every finding:
- **B1:** a shove is short-range and stopped by a braced low block. A shove that misses or is braced against costs the shover.
- **B2:** a middle strike is stopped by either block or the standing guard, and costs the blocker more.
- **L1:** the owner chose this answer. A wobbling fighter can still block, and a blocked blow undoes one good push.
- **L2:** retreating or blocking for long stops balance recovery. Tied timeouts go to bouts won, then strikes landed.
- **L3:** each rival's style table sets their odds of recovering from the wobble.
- **M1:** fighters stop at contact distance.
- **M2:** a retry restores the score from the match's start, and two-player bouts don't score.
- **M3:** the brief lists what resets between bouts and matches.
- **M4:** the champion counts the player's last eight strikes.
- **M5:** the practice dummy is a menu option.

The new rules haven't been stressed yet. A second pass against the prototype should attack the blocking wobble and the stalling rule first.
