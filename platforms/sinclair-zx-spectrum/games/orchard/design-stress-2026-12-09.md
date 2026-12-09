# Orchard (ZX Spectrum) — third design stress pass, 9 December 2026

Brief attacked: `platforms/sinclair-zx-spectrum/games/orchard/brief.md` on `origin/docs/orchard-first` (third draft, the magpie restored).
Previous pass reused for numbers: `design-stress-2026-12-08-independent.md`. I rechecked each number against this draft's speeds and geometry.

**Result: 1 BREAK, 8 BLEEDS, 7 BLEMISHES.**

The break is the draft's central claim. The magpie does not make "when to bank" a decision: a side-step of 5 to 8 frames beats every dive, banking at four strictly beats banking at three, and the table check puts the only guaranteed lulls where a six-holder needs them. Nothing I found makes the game unwinnable or soft-locks it. The rotten-pair geometry holds.

Where the brief gives no number I say so and state my assumption. The main one is the gap between landings, which the brief never gives.

## Numbers used throughout

Rechecked for this draft.

- **Basket.** Left edge `b` runs 32 to 240 in steps of 2 and is always even. Box y 160–167. Full traverse 104 frames.
- **Fruit box.** Six pixels wide. I take it as centred in its cell, pixels 8c+1 to 8c+6, because the shake needs a spare pixel each side. The basket catches it for b from 8c−14 to 8c+6: **eleven positions**, as the brief says. A box set to the left or right of its cell gives ten, so "eleven" depends on centring, which the brief does not state.
- **Catch frames.** Fruit hang at y = 48. The brief's "four frames at 2, three at 3, two at 4" matches a catchable range of y = 153 to 160: at 2 px the fruit visits 154, 156, 158, 160; at 3 px 153, 156, 159; at 4 px 156, 160. The counts are right.
- **Shake to first catch frame** (25 frames of shake plus the fall): apple in rounds 1–4, 25 + 53 = **78**; pear in rounds 3–4 and apple in rounds 5–6, 25 + 35 = **60**; pear in rounds 5–6, 25 + 27 = **52**.
- **Stated player's travel budget** (minus 15 to react, minus 10 of slack): 53 frames = **106 px**; 35 frames = **70 px**; 27 frames = **54 px**.
- **Bank trip.** (b−32)/2 frames in, 25 held, the same out. From the middle and back: 52 + 25 + 52 = **129 frames**. From the right edge and back: 233.
- **Magpie.** Hops 8 px every 3 frames (2.67 px a frame against the basket's 2). Shadow under magpie column m covers pixels 8m to 8m+15. The basket is hit if b is in 8m−14 to 8m+14 on the landing frame: **15 positions**. The shadow drops with b in 8m to 8m+6.
- **Dive cycle.** 40 frames of warning, a quarter second on the ground (12.5 frames, see M4), a second's rest (50), then 3 frames for each column back to the basket. Landings are at least **102 frames apart**.
- **Assumed pace.** Four minutes is 12,000 frames, about 2,000 a round. After round screens and two trips that leaves roughly 100 frames between landings on average. I use g = 100 for round 2 and g = 50 for round 6. Both are my assumptions.

## BREAKS

### B1. Holding for six is still the dominant strategy. The magpie can be side-stepped for nothing, and the table check builds the lulls a six-holder needs and no others.

Four separate legs. Each can be tested on its own.

**(a) A dive costs a practised player 5 to 7 frames and no fruit.** The shadow marks where the basket *was*, and only one frame counts. Wait for a fruit in column c at the left lip of its catch range, b = 8c−14, 8c−12 or 8c−10. The basket's left edge is then in column c−2, so the shadow covers columns c−2 and c−1 and the hit zone ends at b = 8c−2. Shift right to b = 8c (14, 12 or 10 px: 7, 6 or 5 frames). The basket now stands clear of the shadow and still under the fruit, with four catch positions to spare (8c to 8c+6). No timing is needed: the player shifts once when the earth darkens and waits. It fails only in columns 8, 9 and 31 (see L5).

**(b) A moving basket is never hit.** The magpie drops its shadow where the basket is when it catches up. Forty frames later a basket that kept moving is 80 px away. Every trip to the cart is immune, and so is every run to the next fruit. Stage 19's own check says so: "a basket that keeps moving away is not hit".

**(c) Banking at three is strictly worse than banking at four.** The magpie wakes at the fourth catch, and the player who then walks to the cart is moving, so by (b) is never hit. Banking at four is as safe as banking at three and takes three trips in a round of sixteen (after 4, 8, 12; the last four bank at the round's end) where three takes five. The brief's stated alternative ("banking at three means five trips") is never the right early-banking play. The real choice is four against six.

**(d) Four against six is not close.**
- *Hold for six:* two trips, two bonuses, 18 fruit, less what the magpie takes.
- *Bank at four:* three trips, no bonus, 16 fruit, less what the extra trip costs.
- The table check's player banks at six, so a passing table must leave a lull after the sixth and twelfth catch. Nothing makes it leave one after the fourth or eighth. A bank-at-four player makes two trips with no lull. From the middle each is 129 frames: about 129/g fruit missed. At g = 100 that is about one fruit and one bruise a trip; at g = 50 two to three fruit a trip, so four to six bruises a round, which is a basket.
- The magpie's ceiling: the basket sits at four or five for about 2g frames in each fill. With landings at least 102 frames apart that is at most two dives a fill at g = 100 and one at g = 50.

| | Round 2 pace (g = 100) | Round 6 pace (g = 50) |
|---|---|---|
| Hold six, side-step (a) | 18, no bruises | 18, no bruises |
| Hold six, never dodge, hit by every dive | about 12 (four stolen, both bonuses gone), no bruises | about 14, no bruises |
| Bank at four | about 14, two bruises | about 10–12, four to six bruises |

Holding with the side-step wins by about four fruit in round 2 and six or more plus a basket in round 6. Early banking is only competitive against a player who is hit by *every* dive, and only in the slow rounds. A hit needs the basket within 14 px of where it stood 40 frames earlier, so even a player who ignores the magpie is hit only while waiting more than 40 frames in one spot.

**Do the brief's three levers fix it?** No.
- *Two fruit a dive* doubles a cost that is near zero.
- *A shorter warning* does not touch (a) or (b): the lip shift takes 5–7 frames and moving players are immune. Below about 22 frames it only makes a hit on a stationary basket unavoidable by reaction (15 to react plus up to 8 to step), which reads as unfair, not as a decision.
- *A shorter rest* gives more dives, each side-stepped the same way.
- *Waking at five* (the brief's fix if early banking always loses) shrinks the magpie's exposure further.

**Current answer:** "The magpie may be too easy to dodge" and "Banking early may cost too much" are listed risks, with the levers above.

**Direction:** make the dive aim at where the basket is late in the warning (the shadow follows the basket and locks only for the last few frames), so that dodging takes a committed move at a set time and can collide with a catch. Then have the table check also play a bank-at-four player, so that both plans have lulls.

**Caveat on severity.** The game still plays as a catching game with an ending. I rate this a break because "dominant strategy" is the definition given, and because the brief rests the design on this one choice. The previous pass rated the same class of problem a bleed.

## BLEEDS

### L1. The stated player is not defined well enough to implement.

Two programmers would write two different players. Missing:

- **Where it waits.** Does it stay where it last caught, or return anywhere? ("Stays put" suggests the former. After a bank it then waits at the cart, so the first fruit after every bank must be within the budget of b = 32: column 19 or less for a slow apple, 14 or less for a round 5–6 apple, 12 or less for a round 5–6 pear.)
- **Where it stands to catch.** The nearest catch position, or the middle of the range? The 10 frames of slack are measured to which?
- **"Lands".** The first catch frame or the last?
- **The second fruit.** When it is already going for one fruit and another shakes, does the 15-frame reaction apply again? A rotten pair lands in one frame: which is "the fruit that will land first"?
- **"Steps out of every shadow".** Which way, how far, when (after 15 frames?), and does it come back?
- **Priority.** A fruit lands in the shadow near the magpie's landing frame. Does the player take the hit (not a bruise, so the bruise limit doesn't see it) or step out and bruise? Does a hit fail the check?
- **"Never catches a rotten apple".** Is that a constraint (the table fails) or a behaviour (it skips the pair and takes the bruise)?
- **A full basket.** Does the trip to the cart outrank a shaking fruit? When does it leave the cart?
- **As literally written the player conflicts with itself.** It stands still, so it is hit unless it steps. It steps by frame 23 at the latest. If the fruit's landing L is before T+32 (T is the shadow's frame) it catches, then steps. If L is after about T+58 it steps, returns and has its slack. Between the two, a band 26 frames wide, it must bruise or be hit. The lip shift in B1(a) avoids this; the stated policy does not know it.

**Current answer:** five bullet points.
**Direction:** write the player as a short decision list in priority order with every number fixed, and add it to the brief before the checker is started.

### L2. Passing the check proves one magpie timeline, not the player's.

- The magpie's phase follows from the basket's exact frames and positions: which of the four catch frames took the fourth fruit, where the basket stood, how far the magpie had to hop. A human who arrives two frames later, or stands 8 px to one side, gets shadows at different times and places. The check proves the round for the one trajectory it played. This is the old L2 ("an oracle's path") moved from the fruit to the magpie.
- The hit test is one frame. The checker is "a second, small implementation of the rules". If it differs from the game by one frame anywhere in the magpie's chain (wake frame, first hop, the 12.5-frame stand), its verdict on any near conflict is wrong, in either direction.
- The lulls sit where the *check's* player filled up. That player is allowed two bruises. If it bruised fruit 3, it fills at fruit 7, and the lull follows fruit 7. A human who catches all of the first six is full with no lull, and the seventh bounces and bruises. The better player does worse.
- A human who loses one fruit to the magpie holds five at the lull. Nothing on screen marks a lull. The right play, "bank at the lull whatever you hold", is learned from the fixed tables, not chosen.

**Current answer:** none. "Memorising" is accepted as a risk.
**Direction:** require the stated player to finish with no bruises before the fifth catch of each fill, and check the checker itself against a scripted emulator run of the same inputs.

### L3. The two-bruise allowance brings back unannounced forced losses, and leaves a human two mistakes a round at speed.

- The draft removed authored dilemmas (old L5). But a table passes if the stated player bruises twice. Nothing stops those two being fruit that no player could reach: a silent dilemma under another name. The brief even says the allowance may grow.
- Five bruises cost a basket. If two are built in, a human has two spare mistakes in a round of sixteen at rounds 5 and 6.
- Fifteen frames is 300 ms. That is fair for one stimulus. With two fruit shaking, three types, and a pear that overtakes an apple (the round 5–6 pear falls in 27 frames against the apple's 35, so a pear that shakes up to 8 frames later lands first), a person needs nearer 20–25 frames. The 10 frames of slack go on that, and none is left for the move.
- Three baskets over six rounds mean a human can lose a basket in each of rounds 5 and 6 and still finish, so this is a fairness leak and not a wall.

**Current answer:** "the pace eases before the allowance of two bruises grows".
**Direction:** make the allowance zero for fruit the stated player could not reach, and keep two only for its own magpie conflicts.

### L4. Taking the hit beats dodging, and the magpie launders a bruise.

- "A stolen fruit is not a bruise." In any real conflict (a fruit landing in the shadow on the landing frame) the choices are: step out and bruise the fruit (−1 fruit, +1 bruise), or stay, catch it and lose one (basket unchanged, no bruise). Staying is always better. The magpie never costs a life, so it cannot end a game.
- A full basket under a falling fruit bruises it by bounce. If the magpie lands a frame or more before the fruit's last catch frame, it takes one (6 to 5), and the fruit is caught (5 to 6). Same basket, same bonus, no bruise. A player holding six with no time to bank should *stand in the shadow*. Whether this works in the same frame depends on an unstated order (M4).
- This is the old M6 (a rotten catch laundered a bruise) in a new place.

**Current answer:** none.
**Direction:** decide whether a stolen fruit should count as a bruise. That one change also gives the magpie teeth in B1.

### L5. The magpie's edges: columns 8 and 9 are either a refuge or its only hunting ground, and the right wall takes 11 frames, not 8.

- **Left edge, undefined.** A basket at b = 34 to 62 has its left edge in columns 4–7. The magpie "hops towards the column that holds the basket's left edge" and never goes left of column 8. Does it "get there"?
  - *If it stops at column 8 and dives:* the shadow covers pixels 64–79 and hits b = 50 to 78. Every catch position for a fruit in column 8 (b = 50 to 70) and column 9 (58 to 78) is inside the hit zone, wherever the basket waited. The lip shift fails here. These two columns are where the magpie really bites.
  - *If it never arrives and so never dives:* b = 50 to 62 is a strip where a heavy basket catches column 8 (seven of its eleven positions) and column 9 (three) with no risk at all.
  - Either way b = 34 to 48 is immune and catches nothing, eight frames from the cart. That is harmless, since nothing falls there.
- **Right wall.** A basket at b = 238 has its left edge in column 29. The hit zone is b = 218 to 246. The only way out is left, to 216: 22 px, **11 frames**. The brief says "at most eight". It still fits in forty.
- **Column 31.** Catch positions are b = 234 to 240. Any of them puts the shadow over all of them. The lip shift needs b = 248. A column-31 fruit timed against a dive is a true conflict. Column 30 leaves exactly one safe catching position, b = 240, against the wall.
- Stage 18 checks "never passes column 8". No check covers a basket at b = 50 to 62 with the magpie awake.

**Current answer:** "It never falls left of column 8, so the cart is safe."
**Direction:** state what the magpie does when the basket's left edge is in columns 4–7, and add that case to the scripted runs.

### L6. The magpie and a rotten pair together leave one safe position, flush against the spoil.

- Good fruit in column c, rotten apple in c+2. Clear positions are b = 8c−14 to 8c. Shadow baited at the left lip (b = 8c−14 to 8c−10) ends its hit zone at 8c−2. The only position that is clear of the shadow, clear of the rotten apple and under the good fruit is **b = 8c**. One frame further right, b = 8c+2, takes both: the whole basket is spoiled and the good fruit bruises.
- If the shadow dropped anywhere else in the clear range (b = 8c−8 to 8c), no such position exists. The player must separate the two in time, take the hit, or skip the pair for a bruise.
- With the rotten apple on the left (c−2) there are four such positions (8c to 8c+6), but only if the shadow was baited from inside the rotten apple's own catch zone.
- The stated player "steps out of every shadow" and "never catches a rotten apple". If its step is to the right here, the two rules collide. L1's priority gap decides whether such a table passes.
- Rounds 4–6 hold pairs and a magpie. The first prototype (rounds 2 and 6) will meet this in round 6 only.

**Current answer:** none.
**Direction:** have the table check reject a pair whose landing falls within a few frames of a dive the stated player provoked, or accept it as the game's one hard moment and say so.

### L7. The rest after a pair covers the slump but not what follows it.

- The slump lasts 50 frames from the catch. The rest says nothing *lands* for 50 frames after the pair. A rotten apple caught on the pair's last catch frame (three frames after the first at 2 px) slumps the basket until L+53. A fruit whose catch frames are L+50 and L+51 (a round 5–6 pear has two) is missed even if it falls onto the basket.
- The basket cannot move for the slump. The next fruit only has to be reachable by the stated player, who is not slumped and may be 80 px away by L+50. For the slumped player it is gone.
- So one rotten catch in round 6 still costs the basket's fruit, the paired fruit as a bruise, and probably the next fruit as a second bruise: two of five. That is better than the cascade the old L8 found. It is not "misses nothing".

**Current answer:** "Nothing lands for a second after a pair, so a spoiled basket misses nothing while it is slumped."
**Direction:** have the check also play each pair as spoiled, and require the next fruit to be reachable from the slump.

### L8. The stage sequence: one stage is out of order, two need a loop not yet taught, and four still carry more than one idea.

For a learner with only cell-aligned drawing, DJNZ, CALL/RET, O and P, HALT and ROM printing:

- **Stage 15 needs stages 16 and 17.** "A scripted rotten catch empties the basket" and "losing what isn't banked" need a basket count (stage 16) and the idea of banking (stage 17). Until stage 16 a caught fruit just disappears. Stage 15 also carries the slump, which is "a hold", named as stage 17's new idea; plus pairs in the table and the order of two catches. That is four ideas and two unmet needs.
- **Stages 1 and 2 need a loop inside a loop, which stage 7 introduces.** The sky is rows 7–19 by columns 4–31: 364 cells, more than one DJNZ counter holds. The tree is six rows by 28 columns of eight-byte characters. Both need nested loops, or a 16-bit count, or LDIR, none of them taught.
- **Stage 2** has two ideas by its own wording: the screen address of any cell (the display's three-thirds layout) and copying a character's eight bytes. Drawing a whole tree from art also needs a map of which character goes where.
- **Stage 16** hides an array. The tallies show the basket's fruit "each drawn as its own type", and stage 17 needs the types to give pears two rows. A count is not enough; the basket is a list with a length.
- **Stage 17** carries the hold, the crate arithmetic (divide by eight, a remainder, a pear that straddles two crates) and the bonus.
- **Stage 19** carries the shadow as an attribute change, a 40-frame countdown, the one-frame hit test, the steal, the stand, the return, the rest and the cancel below four.
- **Stage 22** names two ideas itself: "settings that change with the round; an ending that waits for the keys". "Any key" and waiting for release are new key reading.
- **Stage 23** names three itself: "a title screen, a pause and a tape build".
- **Stage 8** shows a fruit that passes through the basket, but at the speed the brief gives it is caught (M1). Its check on column 31 brings in byte overflow as a second idea.
- **Stage 3** still rests on a Meet Assembly lesson that is not written. The brief says so.

**Current answer:** "One idea per unit; the count follows from that and isn't fixed."
**Direction:** move the basket count and banking ahead of rotten apples, and teach the nested loop at stage 1 where it is first needed.

## BLEMISHES

**M1. The catch rules contradict each other, and the pass-through demonstration does not pass through.**
- "A fruit is caught when its box overlaps the basket's box" allows fruit y from 153 to 167: seven frames at 2 px a frame. The next sentence gives four, which means y from 153 to 160 only. A programmer needs both tests, and stage 8 teaches the first alone.
- The answer to old M1 says a fruit passes through "only at 16 pixels a frame". From y = 48 a fruit at 16 px a frame visits 144 and then **160**, which is caught under either rule. Under the four-frame rule the catchable range is eight values, so a fruit can skip it from 9 px a frame, depending on phase. From y = 48 the first speed that skips is 13 (it visits 152, then 165).
- Current answer: the two sentences and the stage-8 note. Direction: state the catch test as one rule with its y range, and pick the demonstration speed from it.

**M2. Read literally, the magpie never hits.** "If the basket's box overlaps the shadow": the basket's box is row 20 (y 160–167) and the shadow is in row 21 (y 168–175). They never overlap. Stage 8 has just taught overlap on both axes. Current answer: none. Direction: say "overlaps the shadow's columns".

**M3. A listed check cannot happen.** "The magpie landing on an empty basket": below four, the shadow clears and the magpie sleeps, so it never lands on fewer than four. This is the old M2 (a dead rule with a test) again. Direction: delete it or replace it with "a basket that reaches three as the magpie lands".

**M4. Rules a scripted check or the table check still needs.**
- Whether the steal happens before or after catches in a frame. "Move the magpie" comes before "catches", which suggests before, and that makes L4's bounce laundering work in a single frame.
- Which fruit the magpie takes. A pear is worth two crate rows. The "largest harvest" depends on it.
- A quarter of a second is 12.5 frames. Twelve or thirteen?
- The frame the magpie wakes (the catch frame or the next) and when its first hop comes. Whether the shadow drops at once if it wakes, or finishes its rest, already over the basket.
- When in the 25-frame hold the count drops to zero, and whether the bonus is fixed on arrival.
- Whether the sixteen fruit include rotten apples. The brief says both "sixteen fruit" and "a round of sixteen good fruit".
- The bonus fruit's worth in crate rows.
- Whether fruit are visible on the tree before they shake. If all sixteen hang from the start, each needs its own column of 24 on the one row, and the player can read the round in advance.
- On a lost basket: whether a shaking fruit is cleared with the falling ones, whether a pair's partner goes with it, and whether the table's countdown runs during the pause.
- The tie rule covers the last tree only. In rounds 1–5 the commonest case is the sixteenth fruit bruising as the fifth bruise: the round ends and a basket is lost in one frame. Is the basket's fruit banked or lost? Does the second's pause run?
- The tie rule says "bare". A tree is bare when the last fruit drops, 27 to 53 frames before the round ends. It should say "the round ends".
- Where in the frame the bank, the table's next drop and the round's end are tested.
- Whether "any key starts" includes H, O and P held from the last game.

**M5. A rotten apple caught one frame after its partner launders the bruise, and a moving basket has five clear places, not eight.**
- Good and rotten in the same frame: spoiled, and the good fruit is a bruise. Good on frame 1 and rotten on frame 2: the good fruit is lost with the basket and nothing says it bruises.
- A basket sweeping towards the rotten side that takes the good fruit at b = 8c−4, 8c−2 or 8c on the first catch frame reaches 8c+2 within the three frames the rotten apple remains (at 2 px a frame) and spoils. For a basket that hasn't stopped, the clear places are five.
- Current answer: the same-frame rule only. Direction: count a good fruit spoiled at any point in the pair's catch frames as a bruise.

**M6. "Stepping out of a shadow takes at most eight frames" is wrong at the right wall.** It is 11 (see L5). Direction: correct the figure.

**M7. The dive cannot be seen.** "Fruit fall through [the sky], and nothing else is drawn there", so the magpie goes from treetop to ground with nothing between. The warning is the shadow in row 21, one row below where the player's eyes are, shown by colour alone. A steal shows only as one fruit fewer in row 22. Current answer: three magpie pictures (asleep, awake, landed). Direction: let the art board decide how the last frames of a dive are shown.

## Which of the previous pass's findings this draft closes

**Closed:**
- **L3** (rotten window). Two columns apart gives eight clear of eleven and three shared, with a centred six-pixel box. At the clear edge, b = 8c, the basket ends at 8c+15 and the rotten apple starts at 8c+17, so no spoil happens without a visible touch. The right-wall rule is right: a good fruit in column 31 with the rotten apple in 29 leaves one reachable clear place, column 30 leaves five, column 29 leaves eight.
- **L7** (the basket outran everything). An apple now gives 78 frames; the full traverse is 104 and a trip from the middle 129. Trips cost fruit from round 1.
- **L10** (prototype rounds). Rounds 2 and 6.
- **M2, M3, M4, M8.** The dead rule is gone, the shake stays in its cell, the column-31 catch is a named check, and a crate has a size. At about 18–20 rows a round the harvest is 14 to 16 crates, which fits row 23.
- **L4** (ground line and pair timing), apart from the wording clash in M1.

**Partly closed:**
- **L2.** Foreknowledge and margin are answered for fruit. Bank points and the magpie's phase are still one authored path (L1, L2 here).
- **L6.** The bonus and five bruise places are shown. Bruise and bounce pictures wait, and the dive adds a new thing that can't be seen (M7).
- **L8.** One or two bruises after a spoil instead of a cascade (L7 here).
- **L9.** Printing has moved up and the stages are smaller. One is out of order and several still carry more than one idea (L8 here).
- **M5, M6.** The seven named rules are stated. The magpie adds a new list (M4), and the laundering has two new forms (L4, M5).

**Only appear closed:**
- **L1.** The magpie can't be declined, but it can be side-stepped at no cost, and the lulls favour six (B1).
- **L5.** Dilemmas are gone by name. The two-bruise allowance lets a table hold two silent ones (L3 here).
- **M1.** The replacement claim, 16 px a frame, is wrong under both readings of the catch rule.

**Unchanged by choice:** M7 (accidental banking), M9 (the era bar).

## Closed holes

Attacked in this pass, and the design held.

- **Hovering where the magpie can't aim.** The only immune ground while heavy is b = 34 to 48, where nothing falls. The strip at b = 50 to 62 turns on L5's undefined case.
- **Holding exactly three.** The magpie never wakes, but banking at four is just as safe and cheaper (B1c), and both lose to six. Not an exploit.
- **Never stopping.** A basket in motion is immune, but it must stop to wait for fruit. Wiggling in place with a period that divides forty puts the basket back where it started on the landing frame.
- **The cart.** The shadow's leftmost hit position is b = 50. A basket held at 32 is safe, and a basket walking in is moving.
- **A slumped basket.** It is empty, so the magpie sleeps. A magpie and a slump cannot coincide.
- **A lost basket.** The magpie sleeps and the basket returns empty to 136. Every fruit is reachable from there in 52 frames, which is just inside the fastest fruit's 52 frames from first shake, as long as the table does not drop a round 5–6 pear at the far edge as its next entry. The stated-player check does not cover this restart position.
- **Round end.** The last four to six fruit bank from anywhere with no trip. The best split is 6, 6, 4 or 4, 6, 6, both worth 18. No third bonus is possible from sixteen fruit.
- **Parking and doing nothing.** As in the previous pass. Faster apples make both worse.
- **Soft-locks.** The table is time-driven, a lost basket resumes from the next drop, and the closing screen waits for keys to be released. I found none.
- **Rotten-pair geometry.** See L3 above.
- **Catch-frame counts.** Four, three and two are right for a fruit hung at y = 48.

## What should gate the prototype

**Gate as an owner's decision:**
- **B1.** The magpie as specified does not make banking a decision, and the brief's levers do not reach the cause. Decide the mechanism (where the dive aims, whether a steal is a bruise) before tables are written around it. L4 belongs to the same decision.

**Gate on paper, because the checker and the scripted runs are built on them:**
- **L1.** The stated player as a full decision list.
- **L2.** What the check proves about the magpie, and how the checker is itself checked.
- **L3.** Whether the two-bruise allowance may hide unreachable fruit.
- **L5.** The magpie when the basket's left edge is in columns 4–7.
- **M1, M2, M3, M4.** One catch rule, the shadow test's wording, the dead check and the unstated rules.

**Can wait for the playtest:** L6 (magpie with a pair), L7 (after a spoil), M5, M6, M7. Round 6 in the first prototype will show L6 and L7.

**Can wait for lesson planning:** L8, though the stage 15 ordering is a one-line fix worth making now.
