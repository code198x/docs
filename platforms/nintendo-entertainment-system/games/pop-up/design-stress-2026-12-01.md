# Pop-up — Design stress, 1 December 2026

Attacked: the [brief](brief.md) as revised on 1 December 2026 (critter types, score, chain, tune rounds, finale, overtime). Stage 1: against the brief, before any prototype.

## Findings

### BREAKS

**B1. A one-frame chord clears every critter.**
- **Scenario:** the brief processes each new press as a swing, and a whiff costs only a short pause. In rounds 1–6 there are no friendly critters. Whenever anything is up, a player presses every button in the same frame. A real controller allows Up or Down, Left or Right, plus B and A: four holes. A keyboard in the browser player allows all six. Every critter that is up is bonked. The whiffs cost one pause and the chain, but survival never needs the chain. The player never has to look at which hole is which.
- **Severity:** BREAKS for survival through round 6. This is the turret park in another form: a lazy input that never loses.
- **Current answer:** the whiff pause, chain reset and friendly critter. None of them stops a single chord, and friendly critters don't arrive until round 7.
- **Direction:** decide what a frame holding several new presses means. For example, any whiff in the frame cancels the frame's bonks.

**B2. A round can run out of critters.**
- **Scenario:** each round's pops come from its own table. A round ends on the tenth bonk, and the game ends on the fifth miss. Friendly critters count towards neither. A player bonks 9 and misses 4 while the table also pops friendlies. The table ends, nothing more pops, and nothing ends the round. The game soft-locks.
- **Severity:** BREAKS.
- **Current answer:** none. The brief doesn't say what happens at the end of a table.
- **Direction:** make every table loop, or guarantee enough countable pops to reach ten bonks or five misses.

**B3. The finale may be unreachable, and may never end.**
- **Scenario:** each bonk speeds the finale critter up. After two bonks, it may burrow from the cross's left hole to A faster than a thumb can move. That's an untraversable case like the spike pit. The brief also doesn't say whether the finale critter escaping counts as a miss. If it doesn't, a player who bonks every decoy but can't catch the finale critter plays on forever.
- **Severity:** BREAKS if either holds.
- **Current answer:** "hard but reachable" is a playtest goal, not a bound.
- **Direction:** fix the critter's fastest up-time as a number, checked against the farthest pair of holes. Also decide what the critter's escape costs.

### BLEEDS

**L1. Leftover critters at a boundary.**
- **Scenario:** at the end of a round, a tune round or the finale, other critters are still up. If they then duck untouched, they count as misses: in the next round, or during the win, which could end in game over after a win. Mid-states also collide: the tenth bonk and a fifth miss in the same frame.
- **Current answer:** none.
- **Direction:** every transition clears the holes without scoring them, and one rule decides same-frame ties.

**L2. Overtime has no curve and no ceiling.**
- **Scenario:** overtime repeats the round tables at top speed, mirrored on each pass. On the third pass, it's identical to the first. A player who has learnt the tables never misses, so the high score measures patience, not skill. The score is fixed-width, so a long run eventually overflows it. The brief tests rollover to 9,999 but names no width or cap.
- **Current answer:** "random overtime is a natural exercise" later. That doesn't close it in this game.
- **Direction:** speed up each pass until misses are certain, and cap the score at its top value.

**L3. Peek and dizzy rules are undefined.**
- **Scenario:** can a peeking critter be bonked? If it can, the best play is to strike at the peek, which removes the telegraph. A friendly critter would also be indistinguishable from a plain one there unless its peek shows its type. Separately, pressing again on a critter that is already dizzy is undefined. If it counts as a whiff, quick double-tappers lose their chain for no reason.
- **Current answer:** none.
- **Direction:** decide whether a peek can be struck, make types readable at the peek, and ignore presses on a dizzy critter.

**L4. Early misses doom a run.**
- **Scenario:** misses never come back. A player with four misses in round 2 faces six more rounds with one life, and the best move is to reset. The tension collapses into restarting, not recovering.
- **Current answer:** none. Five misses is a whole-game budget.
- **Direction:** a perfect tune round gives back one miss.

**L5. The game starts before the player is ready.**
- **Scenario:** Pop-up starts the instant it's switched on, with no title screen. The first critter pops while the player's hands are still leaving the power switch. The first miss of every session happens before play begins.
- **Current answer:** none. The brief excludes a title screen.
- **Direction:** wait for a first press, or count in on the hole notes before the first pop.

### BLEMISHES

**M1. The friendly critter punishes before it teaches.**
- **Scenario:** in round 7, the player meets a new critter and bonks it, as everything has taught them to. It costs a miss and the chain, with no warning.
- **Current answer:** "read apart by shape".
- **Direction:** a short message before round 7. Text from tiles is taught by then.

**M2. The whiff pause is invisible.**
- **Scenario:** there's no mallet on screen. After a whiff, the next press does nothing, and the player reads that as a dropped input.
- **Current answer:** a dull sound.
- **Direction:** show the pause, for example by dimming the hole labels through the update queue.

**M3. Reset forgets the high score.**
- **Scenario:** the brief says the high score lasts until the console is switched off. Pressing Reset runs the reset code, and if it clears RAM the high score is gone.
- **Current answer:** none.
- **Direction:** state that Reset clears it. Keeping it safely needs validation that isn't taught yet.

**M4. The era bar.**
- **Scenario:** early Famicom arcade-style releases commonly offered a two-player alternating mode and a game A/B choice on a title screen.
- **Current answer:** deliberately excluded. Game states arrive in the next game.
- **Direction:** keep the exclusion, and make sure the second game takes up both.

## Pedagogy collisions

- **Finale critter (B3, stage 21).** A 32-pixel critter drawn from an offset table at changing positions is a metasprite in all but name, and metasprites are the third game's technique. Either draw it from the same per-hole table as the other critters, at a larger fixed size, and say plainly that the third game generalises it, or move the finale's big critter to game 3.
- **M2.** Showing the pause through palette changes would use palette swaps, which belong to Dash, rebuilt. Changing tiles through the stage-12 update queue avoids the collision.
- **M3.** Keeping the high score across Reset safely needs a validation check, which is outside Pop-up's techniques. Documenting that Reset clears it costs nothing.
- **M4.** A two-player mode needs game states and duplicated variables, which are curriculum-negative here. The exclusion is right.

## Closed holes

These are the brief's strengths, and the prototype must not regress them:
- **A held button never bonks twice.** Button edges handle it from stage 7.
- **Pressing early on an empty hole is a whiff,** so pre-pressing doesn't pay.
- **Mashing one button** costs the whiff pause, the chain and, from round 7, a friendly miss.
- **Ignoring a friendly critter is free,** so restraint is never a trap.
- **A tune round can't end the game,** so there's no unfair loss to an unfamiliar rhythm.
- **The high score survives Start.**
- **The sprite budget for normal play** is capped at three critters up at once.
- **Fixed patterns are deliberate:** learnable rounds, stated as a choice, not an oversight.
- **The curve through rounds 1–8 is felt:** a new critter type at rounds 3, 5 and 7, and tune rounds between as breathers.

## Open questions for the prototype

These go to the prototype's discovery log:
- the whiff pause's length, and whether it alone makes aimed play beat mashing once B1 is closed
- the peek's length, and whether types read at the peek at round 8 speed
- the finale critter's fastest reachable up-time on a real controller and in the browser player
- whether six buttons are comfortable in the browser player's keyboard and touch layouts
- whether each tune can be played perfectly on first hearing, or needs to be heard once first
- how the game feels on PAL, a sixth slower

## Gates

**Must be answered in the brief before Stage 2 (prototype):**
- B1: what several new presses in one frame mean
- B2: what happens at the end of a round table
- B3: the finale's speed bound, and what its escape costs
- L1: clearing holes at transitions, and same-frame ties
- L3: whether a peek can be struck, and presses on a dizzy critter
- the finale's pedagogy collision with metasprites

**Can wait for the playtest:** L2 (overtime curve and cap), L4 (miss recovery), L5 (start delay), M1–M4, and the open questions.
