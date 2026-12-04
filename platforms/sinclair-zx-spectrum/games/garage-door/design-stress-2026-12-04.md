# Garage Door — design stress pass, 4 December 2026

Against the [brief](brief.md) as drafted on 4 December 2026, before any prototype. The pass looks for ways a player can break the design, not for matters of taste.

## Working geometry

The brief leaves some sizes open (see M1). The arithmetic below uses these figures. Where the real numbers differ, the sums need redoing, but the shape of each finding holds.

- Rows from the brief's layout table: gutter row 1 (y 8–15), brickwork and windows rows 2–7 (y 16–63), door frame row 8 (y 64–71), door rows 9–16 (y 72–135), drive rows 17–21, kerb row 22.
- The kid stands on the kerb in rows 20–21, with the racket head's top at about y 160. A ball leaves the racket with its top at about y 156.
- The ball is 4×4. It moves 2 pixels a frame up or down, and 1 (steep) or 2 (shallow) pixels sideways. There are 50 frames a second.

Flight times from the racket, at 2 pixels a frame:

| To | Distance | Frames |
|---|---|---|
| The door's lowest ring row (y 135) | 21 px | 11 |
| The top of the door (y 72) | 84 px | 42 |
| The bottom of the window band (y 63) | 93 px | 47 |
| The gutter (y 16) | 140 px | 70 |

A full trip to the gutter and back takes about 140 frames, or 2.8 seconds.

## Findings

### BREAKS

**B1. No shot is safe, and height doesn't set the risk.**
- **Scenario:** the checks list the fences, gutter, racket, cat, rings and windows. Nothing between the door and the window band stops the ball. So every return that misses every ring flies on into the band, whatever ring it was aimed at.
- **Monday:** the six rings sit on the door's two lowest rows. A ball that misses them crosses 72 pixels of empty door and enters the band. As rings are crossed out, the field thins. With one ring left, its hit window is about 20 pixels of a 256-pixel screen, so about nine returns in ten reach the band. The day's last ring, a 10-pointer on Monday, is the most dangerous shot of the day.
- **Low rings are the hardest to aim at.** A bottom-row ring is 11 frames from the racket. So the four lines out of any contact point all land within 22 pixels of it, and the player can hit a low ring only when the ball happens to come down nearly beneath it. A top-row ring is 42 frames away, and the four lines fan out 42 and 84 pixels either side.
- **What this does to the design:** the experience section says "the low targets are easy" and that a shot missing the high ones "carries on into the windows". Every miss carries on into the windows. The risk on a shot depends on how many uncrossed rings remain to catch it, not on the target's height. "Risk and reward by height" is a listed game-design outcome, and the game doesn't teach it.
- **Wants test:** once a ball is visibly going to miss, the player watches it for 30 to 40 frames with no verb that helps.
- **Current answer:** none. The design risk "Windows that can't be avoided" covers steep shots through the band (see B2), not misses at low rings.
- **Direction:** give shots a range. For example, the outer zones play a soft shot that turns down after a set number of frames, below the door frame, and only the inner zones' hard shots can reach the band. A count of frames per shot is within the technique budget.

**B2. The window band can't be crossed as the brief describes.**
- **Scenario:** the brief says the steep zones "keep a ball within one gap while it crosses the band". But a ball that rises through the band must come back down through it after the gutter. The gutter reverses only the up-or-down step, so the drift on the way down adds to the drift on the way up.
- **The sum:** while any part of the ball is level with the windows, its 4-pixel box sweeps sideways by about (the windows' lowest pixel row − 16) × sideways speed + 4.

  | Windows reach down to | Steep (1 px a frame) | Shallow (2 px a frame) |
  |---|---|---|
  | y 63, filling the band | 52 px | 100 px |
  | y 55 | 44 px | 84 px |
  | y 47 | 36 px | 68 px |
  | y 31, short windows at the top | 20 px | 36 px |

- **What it means:** that sweep is the width of brickwork a perfectly placed ball needs, with no slack. To leave a ring's width (16 pixels) for aiming, a gap must be 52 to 68 pixels wide, seven to nine cells, for a steep shot. A shallow shot needs 84 to 100 pixels. With windows of any likely height, a shallow shot smashes a window wherever it enters the band, unless a fence folds its path.
- **The brief's own words:** "the brickwork gaps lie above the door's columns" reads as gaps one ring wide, 16 pixels. At 16 pixels no shot at any angle crosses the band.
- **The fallback:** "if the windows feel unfair, the brickwork gaps widen". The sweep grows with the windows' depth below the gutter, not with the gaps. Two inner gaps of 60 pixels already use 120 of the screen's 256. Shorter windows set high in the band shrink the sweep far more.
- **Current answer:** the claim in the design risks, and the playtest.
- **Direction:** draw the windows short and high in the band, and put the window rectangles, gap widths and this sum in the brief.

**B3. Serve, drop, serve.**
- **Scenario:** the ball waits on the racket until Space. The brief doesn't stop the kid walking with it, so a serve chooses its position, to 3 pixels, and its direction. That's perfect aim. The serve hits its ring, the ball comes back, and the player lets it fall past the kerb. A miss "costs time and nothing else". Then the player serves again at the next ring.
- **The cost:** each ring costs the flight up, the flight down, about 8 frames to pass the kerb, and the 100-frame fetch.

  | Ring | Frames | Seconds |
  |---|---|---|
  | Door, lowest row | 11 + 11 + 8 + 100 = 130 | 2.6 |
  | Door, top row | 42 + 42 + 8 + 100 = 192 | 3.8 |
  | Brickwork, around row 5 | 55 + 55 + 8 + 100 = 218 | 4.4 |

  Sunday's ten rings, say four on the brickwork and six on the door, take about 39 seconds plus walking. Sunday's day is 70 seconds.
- **Why it wins:** rallying a ring's return saves about 2 seconds, 10 bonus points, and risks the whole day's points on a smash (B1, B2). So the best play is to drop every return that doesn't already line up with a ring, and to serve from below each ring in turn. That's the Starfield turret park: stand, fire, wait. The bat-and-ball game disappears.
- **Current answer:** the day's clock. At these figures it doesn't bind.
- **Direction:** the serve leaves from a fixed place, such as the middle of the drive, in a direction the day's table sets, so a drop gives up aim rather than buying it. The table must keep each serve's line off the windows once the rings on it are crossed out.
- **Pedagogy:** period Breakout games served at random. A random serve is out of the technique budget, because random numbers come later. A table is the in-budget equivalent.

### BLEEDS

**BL1. Hold the serve until sunset.**
- **Scenario:** nothing forces a serve. Late in a day, with some rings scored and the rest high or on the brickwork, every attempt risks the day's points. The player keeps the ball on the racket and waits up to a minute for sunset, and the points are kept. This is the brief's "safe play" at its purest, and it's dead air: nothing changes on screen but the sun.
- **Current answer:** the design risk prices safe play lower, which doesn't stop the dead air.
- **Direction:** the ball serves itself after a few seconds on the racket.

**BL2. Ring hits that keep the ball rising.**
- **Scenario:** by the axis rule, a ring met during the sideways step turns the ball sideways. The ring is crossed out at once, so the up-or-down step that follows passes through it. The ball keeps rising, now heading the other way, into the band (B1, B2).
- **How often:** for a 16×8 ring and a 4×4 ball, the share of hits from below that land on a side is about 11 × sideways speed ÷ (11 × sideways speed + 19 × 2). That's about one steep hit in five and one shallow hit in three.
- **From above:** a ball coming down from the gutter onto an uncrossed ring turns back up, for a second pass through the band.
- **On the brickwork:** from Friday, a side touch on a ring between the windows turns the ball back toward the window it has just passed.
- **Why it bleeds:** to the player, "I hit the ring" means "the ball comes back". About a quarter of hits break that promise, and the difference between a side touch and a bottom touch is a pixel or two that can't be read at speed.
- **Current answer:** none. Stage 9 tests side hits as correct.
- **Direction:** any ring contact sends the ball down.
- **Pedagogy:** this takes the axis rule off the rings, which is where stage 9 teaches it. The fences, gutter and cat still use the rule, so stage 9 could teach it there. The designer should weigh that.

**BL3. A bounce that leaves the ball inside a window.**
- **Scenario:** the brief turns the ball on contact but doesn't say it moves back. Take a sideways step that overlaps a brickwork ring and the window beside it. The ring decides: it scores, crosses out and turns the ball, and the window survives. But the ball still overlaps the window. On the up-or-down step in the same frame, the crossed-out ring no longer stops the ball, so the window check finds the overlap and smashes it.
- **The brief's rules:** "a ball that touches a ring and a window in the same step scores the ring… and the window survives" holds for one step, not for one frame. "Clearing the last ring and a smash can't coincide" fails the same way. Stage 12's test checks one step, so it would pass.
- **Current answer:** "the ball turns once per step at most".
- **Direction:** a contact moves the ball back to where it was before the step, then turns it. The scripted test checks the frame after.

**BL4. The bonus outweighs the rings.**
- **Scenario:** Monday's six rings are worth 60 points. Clearing them by 30 seconds earns a bonus of 300. Tuesday's seven rings, up to the door's fourth row, are worth about 100, against a similar bonus. Only from Friday, with 100-point brickwork rings, do the rings match the bonus.
- **Where the tension goes:** the bonus is all or nothing, on the last ring. So Monday's last 10-point ring is worth about 300. The day's tension sits on the last ring whatever its height, and by B1 that's also the shot most likely to smash.
- **Why it bleeds:** that's a strong greed moment, and the game may want it. But it isn't risk and reward by height, which is what the brief says the game teaches. "The high rings are worth five to ten times the low ones" barely matters before Friday.
- **Current answer:** the bonus is offered as the answer to safe play.
- **Direction:** price the bonus against each day's rings, for example 1 point a second, and show the sum for each day in the brief.

**BL5. A week whose curve dips.**
- **Wednesday:** the new thing helps. The cat walks above the door, so it can't block door rings, and there are no brickwork rings until Friday. On Wednesday and Thursday it blocks nothing the player wants. It catches balls heading for the windows and swats them back, fast but reachable (M4). That makes Wednesday easier than Tuesday.
- **Sunday:** adds nothing new: ten rings and a shorter day. "A week of authored days that each add one thing" isn't true of Sunday.
- **Saturday:** "the cat's in a hurry" has no speed attached.
- **Current answer:** the day table.
- **Direction:** bring the cat in no earlier than the brickwork rings, where it has something to block, and give Wednesday and Sunday each a new thing.

**BL6. The same week every time.**
- **Scenario:** the rings, the cat's walks and, under B3, the serves are all fixed. Every week is the same seven screens in the same order, so the high score rewards a memorised route. A week lasts ten minutes and then it's over.
- **The era bar:** the single-screen games of 1982 and 1983 usually looped, harder each time, until the player lost. The Spectrum already had a free Breakout game, Psion's Thro' the Wall, on the Horizons tape that came with the machine in 1982. A reviewer would ask what Garage Door offers on the second play.
- **Current answer:** leaving out random numbers is deliberate and right for the tree. But the brief doesn't name the replay cost, and its "replayable score-attack game" claim leans on it.
- **Direction:** after Sunday, a second week from the same tables, mirrored left to right. Each mirrored position is one subtraction, so it stays in budget.

### BLEMISHES

**M1. Geometry the sums need.** The brief doesn't give the kid's row or the racket's height, the door's width or what lies beside it on rows 9 to 16, the window rectangles, the gap widths, the brickwork rings' rows, the cat's speeds in pixels a frame and its walk timetable, or the serve's angle. B1, B2, B3, BL3 and M4 can't be settled without them. The day table's "Highest row" counts door rows from the bottom, and the brief should say so. *Direction:* a geometry table in the brief.

**M2. The racket's ends.** A 4-pixel ball can overlap the 16-pixel racket by a single pixel at either end. Then the ball's x minus the racket's x runs from −3 to 18, outside a table indexed 0 to 15. The brief doesn't say which pixel of the ball picks the zone. The same case arises when the kid walks into a falling ball from the side. Stage 8 tests "each edge of the racket" but not the overhang. *Direction:* the zone comes from the ball's centre, clamped to the racket.

**M3. The serve.** The brief doesn't say:
- whether the serve is steep or shallow
- whether the waiting ball overlaps the racket. If it does, the first up step touches the racket again, and a rule that "turns back" sends the ball straight into a miss.
- whether the kid can move while the ball waits, or during the two-second fetch
- where the kid stands when the next serve is ready

Serving left needs O held, which also walks the kid 3 pixels left that frame. *Direction:* the racket acts only on a falling ball.

**M4. The cat's contacts and the swat.**
- **From the side:** by the axis rule the ball turns sideways and keeps rising toward the windows. The cat rule says it swats. Which wins?
- **From above:** a ball coming down from the gutter onto the cat's back. The axis rule sends it up into the band again, and the swat sends it down at 3.
- **The cat walking into the ball:** the cat moves before the ball, and "slow" and "fast" aren't numbers. If the cat overtakes a ball, they overlap before the ball's step.
- **Speeds:** the brief doesn't give the swatted ball's sideways speed. On Wednesday a swatted ball falls through rings on rows 13 to 16. Does it rise at 3 pixels a frame after hitting one from above?
- **The cat leaving:** does the cat stop touching the ball on the frame it's hit, or while it runs off?
- **Reach:** the brief's check is that "a kid standing anywhere under the door can reach it". That fails. A swatted ball falls from y 72 to y 156: 84 pixels, 28 frames at 3 pixels a frame. The kid covers 84 pixels in that time. The ball rose 42 frames from the racket to the cat and drifts 28 more on the way down. So a kid who stayed where they struck a shallow shot is 140 pixels from where the swat lands, which is out of reach. The fallback of 2 pixels a frame leaves that case out of reach too: 168 pixels needed, 126 covered. A kid under the ball when the cat yowls needs 28 pixels (steep) or 56 (shallow) against 84 of reach. That's fair.
- *Direction:* restate the check as "a kid under the ball when the cat yowls", and set the swat's sideways speed to 1, which gives a 56-pixel margin.

**M5. What a new day resets, on the XOR plane.** The reset list covers the rings, windows, cat, sun, colours, serve and day's points. XOR drawing adds a hidden plane: whether each sprite is on screen now. If the day ends with the ball "disappearing", the cat running off or a smash, and the next day's first erase XORs a sprite that isn't there, it draws a ghost into the scenery. That's Flock's ghost hearts on the bitmap. The list should also name:
- the swat's 3-pixel speed
- the fetch timer
- any sound in progress
- the kid's position
- the cat's place in its timetable and its ran-off flag
- the pause state

*Direction:* the brief lists each of these.

**M6. Pause.** A clock "read from the frame counter" keeps running while paused, because the interrupt keeps counting. Unpausing would jump the sun, and the fetch timer would expire during the pause. If H is held for more than a frame, pause toggles every frame. *Direction:* the day's clock counts only frames played, and H acts when pressed, not while held.

**M7. Sound against the frame budget.** The budget says every effect "is short enough to fit in a frame's spare time". A beeper tone holds the processor while it plays, and a frame's spare time after drawing and logic is a few milliseconds. A yowl, a chalk note and a two-note warning that short are clicks. *Direction:* longer effects play a slice each frame, and the brief says whether Beeper Sounds teaches that.

**M8. The brickwork's tock.** The ball passes through the brickwork, yet "the brickwork and fences [make] a dull tock". Either the brickwork stops the ball or the tock belongs to the gutter.

**M9. Readability where aim matters.** The brief checks the ball at dusk. It doesn't check the ball over the brick pattern or over a chalk ring, where XOR inverts the pattern's pixels. Those are the places where the player most needs to see the ball. The obvious fix, a masked sprite, is out of budget, because Outer Hull teaches masks. That fix helps play but breaks the curriculum. *Direction:* an art answer, with plain cells around the windows and in the gaps.

**M10. The status line's digits.** Five fields share 32 characters: the score in six digits, today's points, the day, the rings left and the high score in six digits. Today's points can pass 999 on Sunday (four brickwork rings, six top-row rings and a bonus). *Direction:* the brief gives each field's digit count.

## Closed holes

- **Tunnelling.** The ball moves 2 or 3 pixels a step up or down. The racket and ball overlap across 7 positions, a ring and the ball across 11, and the cat and the ball across 11. Sideways the ball moves 2 pixels a step, and the kid moves 3 a frame. Against the racket's and rings' 19 positions, nothing skips through. Moving each axis separately gives an L-shaped path, so the ball can't cut a corner either.
- **A ball bouncing in place.** The zone table never gives a sideways speed of 0, and nothing else sets one.
- **The kid falling behind.** The kid's 3 pixels a frame beats the ball's widest drift of 2.
- **Soft-locks.** There are no lives, sunset ends every day, and crossed-out rings never block. Every game reaches Sunday. The last ring is always reachable, because the rings below it no longer stop the ball.
- **Same-frame events.** A ring at sunset counts with no bonus, and the frame order is fixed. BL3 aside, every simultaneous case the pass tried has an answer.
- **Colours left behind.** Sprites never write attributes, so there's no colour plane to restore. Jarful's M1 doesn't arise. The new-day reset restores dusk.
- **Snow and contention.** Keeping code and data above 32768 also keeps the interrupt vector table, and the I register that points at it, out of contended memory.
- **The check loop's worst case.** At most ten rings a day.
- **Model timing.** The day's length differs by model, and the brief says so.

## Open questions for the prototype and playtest

- With the windows drawn, what fraction of band entries survive? Every rule is fixed and nothing is random, so a scripted sweep can serve from every x in each direction and count the smashes. It's cheap, and it settles B1 and B2 with evidence.
- Can the three sprites' erase and redraw finish in the roughly 14,300 T-states between the interrupt and the first paper line on the 48K? If so, the beam never catches a sprite and the screen writes avoid contention. The Pentagon's timing differs and needs its own check.
- Is the ball, at 2 pixels a frame (100 pixels a second), quick enough to feel like assembly rather than BASIC, and slow enough to track at dusk?
- How often do side hits on rings happen in real play, against the estimate in BL2?
- Do 90, 80 and 70 seconds fit the ring counts once B3 is closed and players have to rally?
- Can a player aim at a chosen ring by Thursday? This is the brief's own check, and it only means something once B3 is closed.

## Coverage of the ten attacks

1. **Dominant strategy:** B3 and BL1.
2. **Tension collapse:** B1, BL1 and BL4.
3. **Unwinnable states:** closed.
4. **Verb interactions:** B3, BL1, M3 and M6.
5. **Edges and mid-states:** BL2, BL3, M2 and M4.
6. **Boredom:** BL5 and BL6.
7. **Discoverability:** B1 and BL2.
8. **The era bar:** BL6.
9. **Pedagogy collision:** B3 (a random serve), BL2 (the axis rule on rings) and M9 (masked sprites). Every other direction stays in budget. Ball slowing or gravity as an answer to B1 would need fractional speeds, which Starlings teaches, so the range counter is the in-budget form.
10. **Wants:** B1 (a doomed ball) and BL1 (a held serve). The fetch is two seconds of nothing, which B3 multiplies.

## Gating

**Before the prototype (Stage 2):** B1, B2, B3, BL2, BL3, M1, M2, M3, M4 and M5. Each needs a stated rule or number in the brief. B1 and B2 decide whether the game is fair at all, and the prototype can't test them until the windows and gaps have sizes.

**Before the brief is agreed, but not blocking the prototype:** BL1, BL4, BL5, BL6, M6, M7, M8 and M10.

**Playtest:** M9 and the open questions above.

## The brief's answers, and a second pass

The brief was revised the same day to answer every finding. A second pass then checked the revision. It found seven findings closed, one closed apart from small gaps, and eleven only partly closed. It also found nine new holes the revision had opened:

- **N1 (BREAKS):** the holiday never ended. Only smashes ended it, so a player who never played hard never lost.
- **N2:** the racket's middle played the risky shot.
- **N3:** the swat's odd heights broke the soft shot's turn.
- **N4:** waiting was free late in a day.
- **N5–N9:** blemishes. There was no cue for the soft turn, the cat guarded rings it couldn't reach, the serve wait could be held, a check couldn't fail, and the sun moved at a fractional speed.

The brief was revised again. It now states a rule for every finding from both passes, in its [answers table](brief.md#answers-to-the-stress-passes). The main changes:

- **Soft and hard shots.** The racket's middle plays soft shots, which never rise above y 104. Its ends play hard shots, which reach the high rings and the windows.
- **Serves** leave from the middle of the drive, alternating right and left, and serve themselves after three seconds.
- **The game is one week.** It ends at Sunday's sunset, or at the third smash.
- **A smash** costs the day's bonus and a strike, not the rings already scored.
- **Contacts:** any ring contact sends the ball down, and any contact with the cat swats it down at 4 pixels a frame.
- **The cat** arrives on Friday and guards brickwork rings above the door frame. Sunday adds a gold star.
- **Every clock** counts frames played. The sun steps 1 pixel every 20 frames.

BL6, the same week every time, is answered by choice rather than by a rule. The owner should confirm that choice, and the playtest checks a second week.

The new rules haven't been stressed against play. A pass against the prototype should attack the soft and hard shots, the fixed serves and the one-week arc first.
