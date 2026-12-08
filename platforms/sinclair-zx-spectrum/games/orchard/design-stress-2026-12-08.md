# Orchard — design stress pass, 8 December 2026

Against the [brief](brief.md) as proposed on 8 December 2026, before any prototype. The pass looks for ways a player can break the design, not for matters of taste. The same author wrote the brief and this pass, so an independent pass is still owed before the brief is agreed.

## Working figures

From the brief: 50 frames a second; the basket is 16 pixels wide, moves 2 pixels a frame, and runs from x 32 (at the cart) to x 240. Fruit fall from the foot of the canopy (y 56) to the ground row (y 160), which is 104 pixels.

| Fall speed | Shake | Fall | Total | Basket can travel |
|---|---|---|---|---|
| 1 pixel a frame | 25 frames | 104 frames | 129 frames | 258 pixels |
| 2 pixels a frame | 25 frames | 52 frames | 77 frames | 154 pixels |
| 3 pixels a frame | 25 frames | 35 frames | 60 frames | 120 pixels |

The orchard is 208 pixels from the cart to the right edge. A bank holds the basket for 25 frames and a rotten catch for 50.

## Findings

### BREAKS

**B1. The reachability check proves the wrong thing.**
- *Scenario:* the player banks a full basket, as the game requires at least twice a round. A fruit starts to shake at the far right while the basket is held at the cart. At 2 pixels a frame it lands 77 frames later; the basket needs up to 25 frames of hold and 104 of travel. The fruit bruises, through no fault of the player. In the later rounds, with drops closer together, this could happen five times and cost a basket in a round nobody could clear.
- *The design's answer:* a build-time check that "every drop can be reached from where the last one landed". That check doesn't model bank trips, the bank hold or a slump.
- *Direction:* the check plays each round. It searches for a schedule of catches and banks that finishes the round within an agreed number of bruises.

**B2. Parking in the cart's own columns.**
- *Scenario:* the basket at the cart (x 32–47) still covers columns 4 and 5. If the tables drop fruit there, the player stands still: each catch banks at once, the hold costs nothing because the next fruit comes to the same place, and a rotten apple is sidestepped by one cell.
- *The design's answer:* none. The brief's parking defence assumes fruit fall away from the cart.
- *Direction:* a table rule that no fruit drops within a set number of columns of the cart, checked at build time.

### BLEEDS

**L1. When to bank is not a decision.**
- *Scenario:* with two fruit falling at most, a rotten apple is avoided by not standing under it. The spoil rule then never fires, so unbanked fruit are never at risk. The round's end banks the basket for free. The best policy is fixed: bank when full, in the next gap.
- *The design's answer:* "risk and reward in banking" is listed as taught, but nothing in the rules creates the risk. The NES game has five things falling, random order, wind and a magpie that takes unbanked fruit.
- *Direction:* give the player a reason to hold a full basket and a danger while holding it; for example, rotten apples authored beside good fruit, and a reward for banking a full basket.

**L2. "Which fruit to let go" contradicts "every drop can be reached".**
- *Scenario:* the brief says the player chooses which falling fruit to chase and which to let go. If every drop is reachable and the tables are fixed, there is never a fruit to let go except a rotten one.
- *The design's answer:* none; the two statements conflict.
- *Direction:* decide whether tables may contain authored dilemmas, two fruit of which only one can be caught, and count them against the bruise limit.

**L3. A full basket looks like broken collision.**
- *Scenario:* the basket holds six. A seventh fruit falls straight through it and bruises. The player has not been told why. In a game that teaches collision, this reads as a bug. The same rule may also make a full basket immune to rotten apples, which the brief doesn't settle.
- *The design's answer:* a "basket full" sprite. No message, and no sound.
- *Direction:* say that a rotten apple spoils a full basket too, and show a message the first time the basket fills.

**L4. Losing a basket leaves things in the air.**
- *Scenario:* the fifth bruise costs a basket and clears the heap. Two fruit are still falling. Both land during the pause and the new heap starts at two. The brief doesn't say whether falling fruit are cleared, whether unbanked fruit are kept, or what happens to a hold or slump in progress.
- *The design's answer:* "play resumes with the next drop after a short pause".
- *Direction:* list what a lost basket clears, as the NES brief does.

**L5. Round 1 is mostly waiting.**
- *Scenario:* at 1 pixel a frame a fruit takes two seconds to fall. With one or two at a time, the player reaches the spot in half a second and stands still for the rest, sixteen times.
- *The design's answer:* later rounds are quicker. Whole-pixel speeds give only three steps, so the curve has few levers.
- *Direction:* give each round one new thing the player can name, such as pears in round 2 and rotten apples in round 3, and start with shorter gaps.

**L6. There is nothing to aim for.**
- *Scenario:* the harvest comes home if the player keeps one basket. Crates are a score with no number, no target and no best. A player who survives has no reason to care how many they filled.
- *The design's answer:* the closing screen shows the crates.
- *Direction:* a target the player can see, such as a line the crates must reach for a good harvest.

**L7. Silence.**
- *Scenario:* a catch changes a small picture at the bottom of the screen and nothing else. A reviewer of the period would call a silent catching game unfinished; nearly every Spectrum game of 1982 and 1983 made some sound.
- *The design's answer:* silence is deliberate, because the beeper course is still a proposal.
- *Direction:* a question for the prototype: does a short note through the ROM, now that Meet Assembly teaches ROM routines, hold the game up too much to use?

### BLEMISHES

**M1. A held key skips the ending.** A player holding O or P when the game ends restarts at once and never sees the result. H held down may pause and resume every frame. Both need the release-to-rearm rule Meet Assembly teaches, and the end screen needs a minimum time.

**M2. Two endings in one frame.** On the last tree, one fruit is caught and one bruises in the same frame. If that is the fifth bruise and the last basket, the brief doesn't say whether the harvest comes home or the game is over.

**M3. Small gaps in the rules.** Whether a pear takes one place in the basket or two; where the basket starts each round; what happens when a hold and a slump overlap.

**M4. Two stages carry two ideas.**
- Stage 3 moves an apple by pixel rows, and a coloured apple must also carry its ink through the sky's attribute cells. The colour could wait until stage 9, when types need telling apart.
- Stage 8 gives one routine either fruit's variables. That needs either indexed addressing or a pointer passed in, and Meet Assembly teaches neither by name.

**M5. Restart must reset everything.** The tallies, the heap, the crates, the baskets, the table position, both fruit, the shake, the hold and slump timers and the pause. The prototype needs a scripted check: lose mid-slump in round 3 with fruit falling, restart, and compare with a fresh start.

## Closed holes

- **Parking away from the cart loses.** Fruit far from the basket bruise, and five bruises cost a basket.
- **Never banking loses.** A basket of six can't hold a round of sixteen.
- **An empty basket can't sweep up rotten apples.** A rotten catch slumps it for a second anyway.
- **Fast fruit can't tunnel through the basket.** No fruit falls more than 3 pixels a frame, and the basket is 8 high.
- **No colour clash at the ground.** A fruit fills its cell, so a basket that shares the cell by even a pixel has caught it.
- **A catch and a bruise in one frame.** Catches are counted first, and one basket at most is lost.
- **Rotten apples don't bruise.** Only good fruit count.

## Open questions for the prototype

- Does a fixed table feel fair on first play, and stale on the third?
- Do crates read as a score?
- Is the shake visible without sound, at the edge of the player's attention?
- How long can a bank hold be before it feels like a fault?
- Does a short ROM note stop the game noticeably?

## What gates the prototype

Answer **B1**, **B2**, **L1**, **L2**, **L3** and **L4** in the brief first. They change the rules or the tables the prototype is built from.

**L5**, **L6**, **L7** and the blemishes can be settled by playing rounds 1 and 2.
