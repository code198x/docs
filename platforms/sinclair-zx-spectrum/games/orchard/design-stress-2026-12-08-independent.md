# Orchard (ZX Spectrum) — independent design stress pass, 8 December 2026

Brief attacked: `platforms/sinclair-zx-spectrum/games/orchard/brief.md` on `origin/docs/orchard-first`.
I did not read the earlier pass (`design-stress-2026-12-08.md`). I did read the brief's "Answers to the stress pass" section and attacked it with the rest.

**Result:** 0 BREAKS, 10 BLEEDS, 9 BLEMISHES. Nothing makes the game unwinnable or hands the player a never-lose strategy. The serious findings are that two of the three "largest" answers (when to bank, and the clearance check) do not close what they claim to close, and that the rotten-apple window is half as wide as it reads.

## Numbers used throughout

Derived from the brief's sizes. Everything below rests on these.

- Orchard is columns 4–31, pixels 32–255. Basket left edge `b` runs 32 (cart) to 240 (right edge) in steps of 2: 105 positions. The start, 136, is even, so `b` is always even. Full traverse: 208 pixels, **104 frames**.
- Fruit in column `c` occupies pixels 8c to 8c+7. The basket (b to b+15) catches it for b from 8c−14 to 8c+6: **11 positions**.
- Basket box is y 160–167. A fruit's box first overlaps it at fruit y = 153. From the canopy's bottom row (y = 48) that is 105 pixels; from the top row (y = 8), 145. Sky alone is 104 pixels.
- Warning plus fall, from the bottom row: apple at 1 pixel a frame 25 + 105 = **130 frames**; apple at 2, or pear in rounds 2–4, 25 + 53 = **78**; pear at 3 (rounds 5–6) 25 + 35 = **60**.
- Bank trip: (b−32)/2 frames in, 25 hold, (b'−32)/2 out. From the middle and back: 52 + 25 + 52 = **129 frames**. From the right edge and back: 104 + 25 + 104 = **233**. Shortest possible (column 8 both ways, b = 50): 9 + 25 + 9 = **43**.
- Sixteen fruit against a basket of six: a round with 13–16 catchable good fruit needs two trips, 7–12 needs one. The round's end banks the rest.

## Findings

### BLEEDS

**L1. When to bank is still not a decision. The answer to the earlier L1 does not close it.**

- *Rounds 1 and 2 have no rotten apples.* Nothing can spoil a held basket. Sixteen fruit force two trips whatever the player does, and the fewest-trip schedule is 6, 6, then 4 at the round's end. Holding for six is free and compulsory. The bonus pays for what capacity already forces. That is a third of the game.
- *Rounds 3–6, slow tables.* Take round 3 with three rotten pairs and 13 good fruit. Let p be the chance the player fumbles a pair.
  - Hold to six and take every pair: 13 + 2 bonus − about 12p (three pairs, about three fruit held plus the paired one).
  - Bank before every pair: 13 − about 4.5p, no bonus, about two extra trips.
  - Hold to six and let every paired good fruit fall: 11, no risk, three bruises.
  - Holding wins whenever p is below about 0.27 if trips are free, about 0.5 if each extra trip costs a fruit, and beats skipping below 0.33. The table is fixed and the rotten apple is visible and announced, so p falls towards zero within a couple of games. One answer, the same every time.
- *The risk is voluntary.* A rotten apple only ever threatens a player who goes for its partner. Letting the partner fall costs one fruit and one bruise and is always available. So the live choice is "take this pair or skip it" (take when p < 1/(n+1) with n in the basket, or p < 2/7 when it is the sixth). Banking early is never the best safe option, because skipping is cheaper than a trip.
- *Rounds 5–6, tight tables.* Trips fit only in the lulls the table provides (see L2). The safe rule is "bank at every lull, whatever you hold". A player holding five at the lull who waits for a sixth then fills with no lull: the seventh bounces (one fruit and a bruise for a one-fruit bonus, net nothing) or a trip from the right costs 233 frames, about five landings at round-6 pace. The bonus goes to whoever made no mistake since the last bank. It is a perfect-basket prize, and it sets no risk against a reward.
- *Size.* At most two bonuses a round, about 12 fruit in a game of roughly 100–120 crate-units: about one and a half crates in fourteen.
- **Current answer:** the paired rotten apples and the bonus; "Banking may still be automatic" is listed as a risk with "the bonus grows or the pairs come more often". Neither lever changes the arithmetic above, because the risk stays voluntary and skill drives it to zero.
- **Direction:** make the threat to a held basket something the player cannot decline, or accept that Orchard's decision is take-or-skip at each pair and say so.

**L2. "Every round can be cleared" proves an oracle's path. The answer to B1 closes the letter, not the hole.**

The check "must find a way through". It finds one, with the table known in advance, frame-perfect movement and no margin. Three scenarios it passes and a player fails:

- *Foreknowledge.* Round 5, a pear at 3 pixels a frame: 60 frames from first shake to catch, about 45 after a 15-frame reaction, which is 90 pixels of basket travel. The checker can start moving before the shake. A table that passes can put that pear 160 pixels from where a first-time player is standing. That is a forced bruise the brief does not count.
- *No margin.* Two apples whose catch positions are 164 pixels apart and land 82 frames apart pass. Arriving one frame late bruises. To the player it is a third dilemma.
- *Authored bank points.* The path banks where it likes. A player who banks one fruit earlier or later than the path finds no gap. In round 6 at one landing every 40 frames or so, a 129-frame trip from the middle misses about three fruit; with the two dilemmas that is five bruises and a basket, from one mistimed trip.
- **Current answer:** the check plays each round with trips and holds. It says nothing of margin, foreknowledge or which bank points a player could find.
- **Direction:** have the check prove the round for a stated player (moves only after a shake starts, some frames of slack at every catch, banks by a rule a person could follow).

**L3. The rotten-apple window is four basket positions, and its edge is unfair to the eye.**

- Good fruit in column c, rotten in c+1. Safe b is 8c−15 to 8c−8: eight pixel values, so "8-pixel span" is right as a count. The basket moves in twos, so that is **four positions** (8c−14, −12, −10, −8), six pixels end to end. Of the 11 positions that catch the good fruit, 4 are safe and 7 take both. A further 8 positions catch the rotten apple alone, which spoils the basket and bruises the good fruit.
- Sliding in from the safe side, the player must stop within four frames (80 ms) of first overlap. A keyboard tap of four frames moves 8 pixels, more than the window's six.
- The natural placement, the basket's two cells sitting on columns c−1 and c, is b = 8c−8: the last safe position, flush against the rotten column. One frame further overlaps the rotten apple's box by 2 pixels. If the art leaves a pixel of margin, that is a spoil on one pixel of visible touch, or none. "Every catch that looks like a catch counts" has no partner rule for catches that do not look like one.
- At the right wall the window vanishes: good fruit in column 31 with the rotten apple in column 30 needs b of 248 or more, and the basket stops at 240. The listed check "every rotten apple has a good fruit beside it" passes such a table; only the clearance search would reject it.
- **Current answer:** the 8-pixel span, and a stage-10 check that a basket in it catches the good fruit alone.
- **Direction:** give the rotten apple a narrower box than its picture, which widens the window without moving anything.

**L4. "Landing within a few frames" and an undefined ground line decide whether a pair is a pair.**

- The brief never says where a fruit "hits the ground". The basket sits in the ground row, so a fruit must enter row 20 to be caught at all. If it bruises on entry, each fruit is catchable for one frame. If it falls to the bottom of the row, it is catchable for up to 8 frames at 1 pixel a frame (4 at 2, 3 at 3), and the basket can travel 16 pixels in that time.
- *Catch and step away.* With the good fruit landing first, a basket sitting square under both columns (b = 8c) catches it, then needs only 4 frames to reach b = 8c−8. If the rotten apple arrives 4 or more frames later, the careless catch does not take both. "A few frames" allows that.
- *Side-swipe.* With the long reading, a player who caught the good fruit cleanly and sets off towards the rotten side sweeps into a rotten apple that has already passed the basket's top. For up to 8 frames it is a wall.
- *Different speeds.* The rotten apple's speed is not stated. A pear beside a rotten apple must drop at a different moment to land together, so the two do not shake together and the pair does not read as one event.
- **Current answer:** none.
- **Direction:** state the bruise line and fix the pair's landing offset as a number, then give both to the checker.

**L5. Dilemmas charge a forced loss to the lives, unannounced, and the choice is usually empty.**

- Two dilemmas take two of the five bruises. From round 4 the player's own allowance drops from four mistakes to two, in the same round that nothing on screen explains. Round 5 then doubles the speed.
- A dilemma is silent and unlabelled. Two fruit too far apart look exactly like the player being slow. Dithering between them costs two bruises, so two dilemmas can cost four.
- Between two apples there is nothing to choose. Between an apple and a pear the pear always wins (two crate places for one basket place). The brief does not require the halves to differ in any way that makes the choice interesting.
- Both slots are full during a dilemma and during a rotten pair, so the two never combine.
- **Current answer:** "each costs a bruise, whichever the player chooses".
- **Direction:** decide whether the fruit a dilemma forces down should count towards the five.

**L6. The bonus, the dilemma and the limit of five are invisible in a silent game without numbers.**

- A full basket banks seven and a basket of five banks five. In crates of eight, drawn while the player's eyes are on the tree, the extra fruit cannot be seen. Nothing tells the player that the bonus exists, so the incentive L1's answer depends on never reaches them.
- The asset list has no tipping basket, no bruised fruit and no bounce. The bruise is confirmed only by a mark at the far right of row 21, up to 200 pixels from where it happened.
- The brief does not say the heap shows five places. If it does not, the fifth bruise is a surprise.
- "Each round brings one new thing the player can name", but only the tree's number is announced.
- **Current answer:** silence is left to the prototype; "crates may not feel like a score" is a listed risk.
- **Direction:** show the bonus fruit as its own picture at the moment of banking.

**L7. For four rounds of six the basket outruns everything.**

- An apple at 1 pixel a frame takes 130–170 frames from first shake. The basket crosses the whole orchard in 104. No single apple in rounds 1–4 is ever out of reach, from anywhere, even ignoring the warning. After arriving, the player waits up to two seconds, sixteen times a round.
- A bank trip from the middle is 129 frames: one apple's warning and fall, almost to the frame. In the slow rounds a trip costs nothing. "Every trip to the cart is time not spent catching" is false until round 5.
- Pressure in rounds 1–3 can come only from two overlapping fruit, and the clearance rule forbids making either uncatchable. A competent player bruises nothing for three rounds.
- "About five minutes" holds only at this slack: roughly 45 s a round one at a time at 1 pixel, 20–28 s at 2. Tighter tables give a game nearer three and a half minutes.
- **Current answer:** "if round 1 feels like waiting, its gaps shorten or its apples start at 2 pixels a frame". It covers round 1 only.
- **Direction:** try 2 pixels a frame from round 1 in the prototype and judge the curve from there.

**L8. One rotten catch in round 6 can cost a basket by cascade.**

A rotten catch slumps the basket for 50 frames. At round-6 pace that is one or two landings missed, more if the next is far away. Add the two dilemmas: one fumble gives 2 + 1 or 2 bruises, two fumbles give five. The clearance path never catches a rotten apple, so the check does not see it. The brief also does not say whether a slumped basket still catches.
- **Current answer:** none.
- **Direction:** have the table leave a gap after each rotten pair at least as long as the slump.

**L9. Several stages carry more than one new idea, and three need printing before it is taught.**

For a learner with Meet Assembly's eight lessons (cell-aligned drawing at an explicit address, DJNZ loops, CALL/RET, O and P, HALT timing) and a sprite course whose only program is supplied and never edited:

- *Stage 1* is labelled a recap, but it draws a tree across six rows and 28 columns, a cart and a ground in all three screen thirds, with attributes. Meet Assembly drew one character at a written-out address. Placing a cell at any row and column, filling attributes and copying converted art are all new.
- *Stage 4* needs splitting x into a byte and a bit, rotating through carry across three bytes, and a nested loop with one DJNZ register. Two ideas at least.
- *Stage 7* is a table of events, a countdown, and a fruit with states (hanging, shaking, falling), plus removing the fruit from the tree.
- *Stage 9* pairs a type lookup with attribute addressing from a pixel row. The answer to M4 says colour has "its own stage"; it still shares one.
- *Stage 11* lists four things itself: a limit, a hold, a tally in crates and a bonus. The crate tally needs dividing by eight and pears counting double.
- *Stage 13* is a table of tables, per-round speed, round-end detection with the automatic bank, the ending with its key rules, and 96 authored drops with their checker.
- *Printing.* Stage 11 needs "Take it to the cart", stage 12 "game over", stage 13 the tree's number and the closing message. Printing arrives at stage 14 as a recap of a Meet Assembly lesson that the Meet Assembly document on this branch does not yet contain (the skill tree records it as agreed revision work).
- *The checker* is a second implementation of the rules that does not exist yet. The brief does not name the tool, list it as authoring work, or say how "A new round" in Make it yours keeps the promise without it.
- **Current answer:** "one idea per unit; the count follows from that and isn't fixed".
- **Direction:** split stages 1, 4, 7, 9, 11 and 13 when the lessons are planned, and move printing ahead of stage 11.

**L10. The first prototype cannot test what the answers changed.**

The plan is to play rounds 1 and 2 first, "checking that parking loses to roaming, that rotten apples feel fair". Rounds 1 and 2 hold no rotten apples, no dilemmas and no fast fruit. The bonus is free in them (L1). Nothing in L1–L5 can be seen there.
- **Current answer:** none.
- **Direction:** prototype rounds 3 and 6 first.

### BLEMISHES

**M1. The speed rule's arithmetic is wrong, and the game never approaches it.** A fruit 8 tall cannot skip a basket 8 tall until it moves 16 pixels in a frame: overlap holds for 15 consecutive values of y (153–167), and catches run before bruises. The limit is fruit height plus basket height minus one, 15, where the brief gives the basket's height, 8. The fastest fruit moves 3. The stage-5 check "a fruit at top speed is caught at the basket's top edge" cannot fail, so the lesson has no limitation to experience. Current answer: none. Direction: show a fruit falling fast enough to pass through, in the lesson only.

**M2. "One hold at a time" can never happen.** A slumped basket cannot move, so it cannot reach the cart. A basket holding at the cart covers columns 4–5, where nothing falls. The rule (part of the answer to M3) and any test for it are dead. Direction: delete it, or say which future change it guards.

**M3. The shake and the tree collide with the pairing rule.** A rotten apple hangs in the column beside its partner. A character "redrawn a pixel left, then right" enters that neighbour's cell: it takes the neighbour's ink and its erase clips the neighbour. A fruit hanging above the canopy's bottom row must fall through leaves and any fruit below, which needs background restore that nothing has taught. The colour-clash claim holds for the sky and the basket (I checked: sharing a cell with the basket always means the boxes overlap) but not inside the canopy. Direction: hang all fruit on the bottom row with art six pixels wide, so the shake stays inside its cell.

**M4. The right edge overflows a byte.** Basket at 240: left edge plus 16 is 256. Fruit in column 31: 248 plus 8 is 256. A natural 8-bit overlap test wraps, and fruit in columns 30–31 are never caught. The scripted catches cover the basket's edges but not the screen's. Direction: add a catch in column 31 with the basket at 240 to the checks.

**M5. Unstated rules a scripted check or the checker will need.**
- O and P held together.
- Whether a slumped basket catches (a second rotten apple, or a good fruit after the spoil).
- Which is processed first when a good and a rotten fruit overlap the basket in one frame.
- The rotten apple's fall speed.
- Whether a basket holding six at the round's end earns the bonus.
- In the tie frame (last tree bare, last basket lost), whether the basket's fruit is banked or lost.
- Whether pause freezes the shake, hold, slump and table timers.

**M6. A rotten catch launders a bruise.** A good fruit caught with its rotten partner is "lost", not bruised. With an empty basket just after a bank, taking both costs a second's slump and no bruise; letting the good one fall costs a bruise. In rounds 4–6, where spare bruises are two, the sloppy catch is the better play. Rotten apples never cost a life. Direction: decide whether a spoiled fruit counts as a bruise.

**M7. Banking is involuntary.** A basket chasing fruit in columns 8–9 (b of 50 or so) that overshoots by 9 frames reaches the cart, tips whatever it holds and stands still for 25 frames. Direction: none needed if the playtest finds it rare; otherwise a deliberate key.

**M8. The tallies have no stated capacity.** A game may bank 100–120 crate-units, 13–15 crates, beside three baskets and six basket places in two rows of 32 cells. A pear takes one basket place but two crate places, so "what's at risk" needs the type of each fruit in the basket, which a count does not hold. Direction: have the table check report the largest possible harvest and fix the crate's size from it.

**M9. The era bar.** A reviewer of 1983 would note six fixed rounds, no sound, no score in digits and no best score. Each is a recorded, deliberate cut, and the mark for a good harvest is the only reason to play twice. Once it is beaten, the fixed tables leave nothing. Current answer: "Memorising" is accepted as a risk. No direction; this is the owner's call.

## Closed holes

Checked, and they held. The prototype must not regress them.

- **Parking at the cart.** Basket at 32 covers columns 4–5; nothing falls in 4–7. The nearest useful spot (b = 62, columns 8–9, 15 frames from the cart) catches one or two of sixteen and loses two baskets in round 1.
- **Doing nothing.** An idle basket covers two columns. Two baskets go in round 1 and the third early in round 2, about a minute in.
- **Never banking.** Six caught, five bounce, the basket and its six are lost. A basket a round.
- **Respawn fairness.** After a lost basket the basket returns to 136. The furthest catch position is 104 pixels away, 52 frames. The fastest fruit gives 60 frames from first shake. Always reachable.
- **Two rotten apples at once** cannot happen: each needs its partner in the air, and only two fall at once.
- **The table rules are mutually satisfiable.** Sixteen fruit, 24 legal columns, pairs and dilemmas each using both slots, timing free. With four pairs and two dilemmas, twelve fruit are in set pieces and four are plain.
- **Parity.** Cart (32), start (136) and right edge (240) are all even, so the four safe positions are always reachable.
- **Colour clash on the ground and in the sky** holds as claimed.
- **Flicker.** Erasing and redrawing a shifted 16×8 basket and two fruit with their attributes is roughly 6,000–7,000 T-states; the first screen line is 14,336 T-states after the interrupt. About twice the room needed, on paper, if the fruit are drawn before the basket.
- **A careless player does lose; a competent one can.** Four bruises a round are free. Finishing is certain at 12 of 16 caught in rounds 1–3 and 9 of about 11 catchable in rounds 4–6. Three misses beyond the dilemmas in each of the last three rounds ends the game on the last tree.
- **Restart, the closing screen's key rules and the tie** are specified and checked.

## Open questions for the prototype

- What is a player's real fumble rate on a rotten pair in a four-position window, first game and fifth? L1's arithmetic turns on it.
- Can a player tell a dilemma from their own mistake without sound or a label?
- Does a first-time player, moving only after a shake, clear rounds 5 and 6 on the checker's tables with only the dilemmas bruised?
- Does anyone notice the bonus?
- Do rounds 1–4 at 1 pixel a frame hold attention for three minutes?
- Does the two-pixel box overlap at the window's edge read as a touch on the art board's fruit?
- Does the ROM's print routine leave rows 22–23 and the tallies alone on the 48K and the 128K? (The brief already lists the routine as unconfirmed.)

## What should gate the prototype

**Gate (settle on paper first, because the prototype's tables and checker are built on them):**
- **L2** — what the clearance check proves, and for which player.
- **L3** — the window's true size and the rotten apple's box.
- **L4** — the bruise line and the pair's landing offset.
- **L5** — whether a dilemma's forced loss counts towards the five.
- **L10** — which rounds the first prototype plays.
- **M5** — the unstated rules, since the checker and the scripted runs need every one.

**Gate as a decision for the owner, then test:**
- **L1** — the bonus and the pairs do not make banking a decision. Either change the mechanism or accept take-or-skip as the game's choice before tables are written around it.

**Can wait for the playtest:** L6, L7, L8, M6, M7, M9.

**Can wait for lesson planning:** L9, M1, M2, M3, M4, M8.
