# Orchard — Design stress, 1 December 2026

Attacked: the [brief](brief.md) as first drafted on 1 December 2026. Stage 1: against the brief, before any prototype.

## Findings

### BREAKS

**B1. Fast fruit passes through the basket.**
- **Scenario:** fruit falls a whole number of pixels each frame, and each round falls faster. Once a golden apple falls more pixels per frame than the basket is tall, it can sit above the basket in one frame and below it in the next. The player sees a clean catch, and the game scores a bruise. In later rounds, the fastest fruit become uncatchable by rule rather than by skill.
- **Severity:** BREAKS. This is untraversable by arithmetic, like Dash's spike pit.
- **Current answer:** none. "Rising until play can't be sustained" doesn't bound speed.
- **Direction:** cap every fall speed below the basket's catch height. Testing the whole span fallen is swept collision, a later technique.

**B2. State leaks between turns.**
- **Scenario:** in a two-player game, player 1 loses a basket with fruit falling, a wasp in flight, three bruises on the heap and five unbanked fruit. Player 2's turn begins. The brief doesn't say which of those belong to player 1, which are cleared, and how much of the tree player 2 finds. A falling fruit carried over can land as player 2's bruise. A half-picked tree can be shared, so player 2 harvests what player 1 left.
- **Severity:** BREAKS. This is reset leakage, like Dash's self-collecting coin.
- **Current answer:** "two sets of player variables". It doesn't say what's in them.
- **Direction:** list every piece of state as either per player (score, baskets, round, the tree's remaining fruit, the heap, the round's shuffle bag) or cleared at every lost basket (falling fruit, wasps, the unbanked basket).

**B3. Player 2 can't pause, and maybe can't start.**
- **Scenario:** on a Famicom, the second controller has no Start or Select buttons. During player 2's turn, Start does nothing unless controller 1 is read for it. Any rule that waits for player 2 to press Start soft-locks a Famicom.
- **Severity:** BREAKS on Famicom hardware.
- **Current answer:** none.
- **Direction:** Start and Select are always read from controller 1. Player 2 uses only the D-pad on controller 2.

### BLEEDS

**L1. Parking at the cart is safe enough.**
- **Scenario:** the player stands at the cart and banks every catch the moment it lands. A rotten catch with an empty basket costs nothing, so rotten apples stop mattering. Bruises from fruit falling far away cost a basket only at five in a round. In early rounds that's rarely reached. Parking scores less, but removes the game's central tension.
- **Current answer:** "Fruit falling far from the cart, and bruises costing baskets, should make parking a losing strategy." This holds only in later rounds.
- **Direction:** give banking a cost the player feels, such as a short tip that holds the basket still. Also make a rotten catch cost something even when the basket is empty, such as the slumped basket pausing.

**L2. Simultaneous events have no order.**
- **Scenario:** in the same frame, a wasp stings the basket, a fruit is caught, and the fifth bruise lands. Does the catch count? Does the player lose one basket or two? Does the turn pass with the caught fruit unbanked?
- **Current answer:** "a sting at the same moment as a catch" appears among the checks, without a rule to check against.
- **Direction:** one order per frame, for example: catches, then bruises, then stings. At most one basket is lost per frame.

**L3. Minute ten is minute two, faster.**
- **Scenario:** game A rounds differ only by speed and mix. On the tenth tree, nothing is new. Pop-up gave its rounds breathers and a finale. Orchard's endless rise has no landmark beyond the speed.
- **Current answer:** game B's wasps, and "endless rounds".
- **Direction:** a landmark every few rounds, such as a harvest-festival tree of only golden apples with no rotten fruit, as a breather.

**L4. Rejecting unreachable branches can spin.**
- **Scenario:** the random choice "never picks a branch beyond reach". If it rejects and rolls again, there may be a frame where no branch with fruit left is reachable. That's possible near the end of a round, with the basket at one edge and the remaining fruit at the other. The loop then never ends.
- **Current answer:** none.
- **Direction:** choose among reachable branches only, and drop from any branch when none is reachable. Fairness then comes from the minimum gap.

### BLEMISHES

**M1. Banking is undiscoverable.**
- **Scenario:** a new player never visits the cart. Their first full basket simply stops catching, which reads as a bug.
- **Direction:** a "basket full" cue and a message on the first full basket: "Take it to the cart".

**M2. The same seed every time.**
- **Scenario:** a player who holds Start from switch-on begins on the same frame every time, so every game is identical.
- **Direction:** mix the frame count at each new press during play into the seed.

**M3. Sprite budget during a sting.**
- **Scenario:** the basket (three sprites), a wasp (two) and five falling fruit near the ground could put ten sprites on one row.
- **Direction:** count wasps against the cap of five falling things.

## Pedagogy collisions

- **B1.** The complete fix, testing the span fallen, is swept collision, an open technique for later. Capping fall speed is the answer within Orchard's techniques.
- **L1.** A bank that holds the basket still for a moment is a timer, already taught in Pop-up. An animated tip would need animation cycles, which belong to game 3.
- **L3.** A seasonal palette change between rounds would use palette swaps, which belong to Dash, rebuilt. A different mix of fruit needs only the round table.

## Closed holes

- **Rounds can't soft-lock:** each tree holds a fixed number of fruit, and every fruit either lands or is caught.
- **Rotten apples can always be avoided:** letting fruit fall costs nothing for rotten apples.
- **A full basket can't hide a rule:** a full basket simply catches nothing.
- **Game A is gentler and genuinely different:** it has no wasps.
- **The high score per game** stops game A's scores from beating game B's.
- **Shuffle bags make each round's mix exact,** so a round can't be unlucky in what it drops, only in where.

## Open questions for the prototype

- the basket's speed in whole pixels, and whether it feels good without easing
- the minimum gap between drops at each round's speed
- the bank's length and whether it beats parking
- whether the wobble is long enough to read at speed
- how the browser player maps a second controller

## Gates

**Answer before Stage 2:** B1, B2, B3, L1, L2, L4 and M3.

**Can wait for the playtest:** L3 (landmarks), M1 and M2.

## Landmarks, as chosen

The owner chose a new rule at every fourth round, kept for all later rounds, in answer to L3. Each rule was attacked as it was written, and the brief already carries the answers:
- **Wind could drift fruit into the cart,** which would bank fruit without a catch and reward parking. Drifting fruit stop at the orchard's edges and never enter the cart.
- **Wind could push fruit past the catch cap.** Sideways drift stays well below a pixel a frame, so B1's speed cap still holds.
- **A magpie flying at basket height would be unavoidable.** It crosses high instead, and dives only at a spot its shadow marks first.
- **A magpie could punish banking.** The bank holds the basket still, so a dive at the cart would be unfair. The magpie never targets the cart.
- **Bunches could break the sprite budget.** A bunch counts as three of the five moving things, and the magpie counts as two plus a shadow.
