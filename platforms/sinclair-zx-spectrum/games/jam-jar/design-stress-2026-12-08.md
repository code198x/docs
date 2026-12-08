# Jam Jar — independent design stress pass, 8 December 2026

This pass was run against the [brief](brief.md) as revised on 8 December 2026 and against prototype 3b, the 79-line listing in the [prototype record](prototype.md). The reviewer had not seen how the design developed, and read the [fresh Meet BASIC proposal](../../basic/meet-basic-fresh.md) only to learn what a learner knows on arrival. The pass looks for ways a player can break the design, and for ways it fails as a game or as teaching material. It does not cover matters of taste. Line numbers refer to the 3b listing.

## Working figures

These come from the listing and the measured pace. Where a figure is an estimate, it says so.

- **Pace.** A pass takes about 14 frames with a key held (measured), so the jar moves about 3.5 cells a second. A pass with no key held skips lines 220–245 and is shorter (estimate; not measured).
- **A firefly's turn.** Each firefly is served once every five passes. The jar makes five moves for each firefly turn.
- **Glow in turns.** A firefly with starting glow g0 lives g0 turns. It shows green for g0 − 4 turns, yellow for 3, and flashing for 1. Only the green phase depends on g0.
- **Flash reach.** A firefly turns to flashing on its own turn. The jar then gets five moves before the firefly's next turn puts it out. So a flash is a sure catch when the jar is within five moves of it (Manhattan distance, since moves are four-way). That covers 61 of the garden's 513 cells. From the first yellow, the reach is 20 moves. The longest path across the garden is 44 moves.
- **The clock** is read on every 15th pass, about every 4.2 seconds with a key held, or about 22 times a night.

## Findings

### BREAKS

**B1. A lost holiday keeps playing, and says "try again".**
- **Scenario:** the holiday is lost once the good nights still needed (7 − gd) are more than the nights left (hl). The listing checks only `gd=7` and `hl=0` (lines 940–942). So it keeps playing nights that can't change the result, and each failed one says "STILL AWAKE. TRY AGAIN."
- **Who meets it:** the players who struggle most. Targets rise only on good nights, so a player who can manage 35 but not 40 has three good nights after night 3. They fail nights 4–7, and nights 8–10 are lost before they start: four and a half minutes of a fifteen-minute session. A stronger player stuck at 45 usually loses only night 10. The greedy player's median of 41 suggests that walls at 40 and 45 will be common.
- **Discoverability:** the status line shows nights left but not good nights. The player can only work out that the holiday is lost from the night's-end panel, by subtracting.
- **The last night:** on night 10, a short jar prints "STILL AWAKE. TRY AGAIN." (line 920) and then "THE HOLIDAY'S OVER." (line 942) on the same panel.
- **Direction:** at the night's end, if `7-gd>hl`, go to the holiday's-over screen. That is one `IF` and costs nothing in the main loop. Print the verdict line after that test, so "TRY AGAIN" appears only when trying again can still win. Optionally, the night's-end panel says how many more she needs ("SHE NEEDS 3 MORE IN 5 NIGHTS"), which uses only `PRINT` and arithmetic. The brief's Night's end and Holiday rules should state the early end.

**B2. The listing teaches far more than "one new idea", and the development sequence doesn't cover the rules added since.**
- **Scenario:** the brief says arrays are "the game's one new idea", lists ATTR, serving in turn and the rest as introduced, and gives CHR$ and FRAMES brief local explanations. The listing also depends on:
  - **Comparisons used as numbers (1 or 0)**, in 11 lines: 220, 430, 450, 470, 620, 720, 840, 860, 880, 885 and 890. Line 220 needs AND's numeric result as well. Meet BASIC's endpoint and arc 4 don't mention this idiom, and the brief doesn't list it as assumed or introduced.
  - **ABS and SGN** (lines 420, 435, 437 and 610), which are in neither list.
  - **PEEK and a three-byte sum** for FRAMES (lines 150, 810, 982 and 990), and the paused-time arithmetic.
  - **The moon's character-code arithmetic** (lines 880–890), such as `CHR$ (128+5*(m>3)+8*(m>4))`. This is a puzzle even for experienced readers.
- **The sequence lags the rules.** The development sequence has no stage for shy fireflies (the brief's own "moving away from something"), one firefly per cell, spawning away from the jar, the pause, the moon or the catch value on the status line. As the listing stands, ATTR first appears in the spawn (line 610) and the drift (line 440), which belong to stages 3 and 6, before stage 7 introduces it. Stage 4's check measures three fireflies ("about 25 frames"), but the stage builds five.
- **What breaks:** the first game's teaching promise, as the brief and Meet BASIC set it. If lessons follow this listing line by line, a learner meets six or seven new constructs in what the course calls a one-idea game.
- **Direction:**
  - Teach "a comparison is worth 1 or 0" once, at stage 2, where line 220 first needs it, and add it to the brief's Introduced list. It is a period Spectrum idiom and pays for itself in pace there and in line 470.
  - Where pace doesn't matter, write plain `IF` lines instead. The moon is drawn twice a night: five `IF` lines can each print a fixed pair of graphics-mode characters, which Postcard teaches. The sky colour in line 840 can be done the same way.
  - Add a stage for shy fireflies (with ABS and SGN) and one for the pause, and put the one-per-cell and spawn rules in the stages that need ATTR. Alternatively, move ATTR's introduction earlier.
  - Measure stage 4 with five fireflies.
  - None of this changes play.

### BLEEDS

**BL1. Once the jar is full, the rest of the night is idle.**
- **Scenario:** nothing happens when the light reaches the target. The night runs on to 90 seconds, and light above the target counts for nothing. The gauge stops at full, and nothing carries over.
- **How much:** the measured greedy player scored 26 to 54 a night, median about 41. Against targets of 20, 25, 30 and 35, a player at that level fills the jar in roughly the first half to three quarters of the night. Across the first four good nights, that is about two to three minutes of moving a jar with nothing at stake. Combined with B1, much of a session can be play that can't change anything.
- **Current answer:** none. The brief's tension is all in the race to the target, and that race ends early on easy nights.
- **Direction:** the night ends when the jar is full ("she's asleep early"). Set `ov=1` in the catch routine when `sc>=tg`, which costs nothing in the main loop. So the player still sees the night sky and the moon (BL3's answer), draw the last dusk step before the panel: `LET e=5: GO SUB 840`. This also shortens sessions for players who are doing well. The alternative is to keep the full night and give the extra light a use, but every such use (a carried surplus, a best jar) adds a rule, and banking is excluded. The owner should choose.

**BL2. Shyness doesn't stop waiting for the flash, and at a wall it holds a firefly still.**
- **Scenario, open ground:** the jar stands beside a yellow firefly. On the firefly's turn it steps one cell away. The jar then has five moves before the firefly's next turn, so it follows and is beside it again within a move. Shyness can never stop a jar within reach from catching a flash (see Flash reach). Waiting beside a firefly is as good as it was before shyness.
- **Scenario, edges:** a firefly on row 2 with the jar directly below it must flee upwards, out of the garden, so it stays put (line 440). The flee replaces the drift, so the firefly never drifts either. It is held in place, turn after turn, until it flashes, and then the jar steps onto it. The same happens along every edge and in the corners. A diagonal tie flees along x, so a jar diagonally inside the firefly holds it against a side wall. Without shyness, half of the firefly's turns would drift it at random. With shyness, waiting beside it at a wall is a sure thing.
- **What bleeds:** the answers table says BL1 of the earlier pass is answered: "Waiting beside a firefly now drives it away." That isn't so. The rule's own last sentence, "but not by waiting beside it", is true only in the narrow sense that catching needs a move. Holding a firefly at a wall gives about 5 light per firefly lifetime, with long stretches of standing still.
- **Discoverability:** the flee fires only when the firefly's turn comes while the jar is beside it, roughly one approach in five. Most players will read it as random drift.
- **Direction:**
  - Decide whether waiting for the flash is a problem. This review thinks it is the game: the brief's central decision includes "the one about to go out", and its real cost is the other fireflies missed meanwhile. If the owner agrees, keep shyness as character and as the place to teach ABS and SGN, or drop it to lighten B2, and rewrite the answer to BL1 and the rule's last sentence.
  - If holding at a wall should be impossible: a shy firefly that can't flee steps along the other axis, choosing a direction at random when it is level with the jar, if that cell is free. That is one line in the firefly's turn.
  - Either way, compare a flash-hunter with the greedy player in the existing harness (see Open questions).

**BL3. Shorter glows give more light, not less.**
- **Scenario:** from the third good night, starting glows drop by 1, and by 2 from the fifth. Yellow (glow 4 to 2) and flashing (glow 1) always last four turns between them, whatever the starting glow. So a shorter glow cuts only the green phase. Fireflies reach yellow and flashing sooner, and more of them do so each minute. The bright share of a firefly's life rises from about 38% (mean starting glow 10.5) to about 47% (mean 8.5).
- **What bleeds:** the brief presents shorter glows as part of the holiday getting harder ("from midweek the fireflies' glows grow shorter"; prototype 2b brought them in after a score of 36 against 12). They offer more light per second, so they cancel part of each rise in target. The difficulty curve is flatter than the brief reads, and a lesson would teach the wrong reason for the rule.
- **A related mismatch:** the brief says "from night 3" and "from night 5". The listing counts good nights (`nt=gd+1`, line 620), which ties the change to progress. The brief should say "good night", unless this finding removes the rule.
- **Direction:** decide what the rule is for. To make later nights harder, lengthen the green phase instead, which means fewer flashes a minute. Alternatively, drop the rule and let the targets carry the curve, which also removes a line from the teaching. Either way, re-measure scores by good night, not across all nights.

### BLEMISHES

**M1. The clock.**
- **Reads that tear.** `PEEK 23672+256*PEEK 23673+65536*PEEK 23674` reads the three bytes at different moments. If the interrupt carries the low byte into the middle byte between the first two PEEKs, the result is about 256 frames (5 seconds) too large. The error is always too large. The gap between the two PEEKs is probably a millisecond or two (to verify in Emu198x). If so, roughly one night in a hundred gets a wrong read. Most wrong reads do nothing visible. Some move the sky a step early and then back again, because `st` then differs from the next, correct step, so the sun steps backwards. A few end the night up to 5 seconds early (a wrong d), or make it 5 seconds longer (a wrong t0). A carry into the top byte has a much smaller chance, but would make a night end at once or last 22 minutes.
- **A late end.** The night ends at the first clock read after 90 seconds, so up to about 4 seconds late. The brief's check of "the night's end at 90 seconds of play" needs that tolerance.
- **BEEP.** A 0.01-second beep can lose at most one interrupt. Each catch therefore lengthens the night by 0 or 1 frames, a fraction of a second over a whole night. The brief's "each catch lengthens the night by its beep" is true, but the lesson shouldn't make more of it than that.
- **Direction:** read FRAMES twice and keep the smaller value, since a torn read is always too large. That is one line, and a good thing for the FRAMES lesson to show ("the counter moves while you read it"). Give the end-of-night check its tolerance in the brief.

**M2. Small mismatches between brief and listing.** The brief should change in each case:
- The gauge occupies rows 4–20 (walls 4–19), not 3–20.
- The experience section mentions "a line marked on its side", but there is none. The top of the gauge is the target, which is enough.
- The listing's dusk colours are bright cyan, cyan, bright blue, blue, black, black (PAPER 5, 5, 1, 1, 0, 0). The brief's "bright blue, blue, bright dark blue, dark blue" will confuse a learner matching names to colour numbers.
- Stars appear in both of the last two steps (3, then 6). The step list says only the last has stars.
- The moon moves left each night. That is east for a view facing south, and the sun sets to the right, so the sky is consistent. The waxing moon is also lit on the right side, which is correct. The brief should say "left (east, facing south)", so that no reader "fixes" it.
- A shy firefly level on both axes flees along x. The brief should say so.

**M3. The night's-end panel.**
- "SHE SLEPT ALL HOLIDAY!" is untrue after any failed night. Something like "SHE'S SLEEPING FINE NOW" would be accurate.
- The panel's text covers only part of rows 8–16, and the frozen garden shows through around it. A flashing firefly can blink beside the verdict, and the jar can sit between lines. Padding each panel line to the garden's width, 27 characters, gives a clean box at no cost. B1 also covers "TRY AGAIN" on the last night.

**M4. RANDOMIZE runs before the story's wait.** Line 20 seeds from FRAMES straight after loading. With an emulator's instant or turbo load, the time from reset to line 20 may be the same on every load (to verify in Emu198x). If it is, every first holiday starts with the same five fireflies, and the sequence only drifts as the player's moves change the number of RND calls. *Direction:* move `RANDOMIZE` to line 95, after the key press, which the player's timing varies.

## Closed holes

The listing is careful. The pass tried each of these and found it sound:
- **Bounds.** The jar stays within columns 0–26 and rows 2–20 (line 220). A firefly's move is bounds-checked before ATTR is read, through a nested `IF` (line 440), so ATTR never gets an out-of-range argument.
- **ATTR as state.** An empty garden cell is 7 (permanent PAPER 0, INK 7). A firefly is 4, 70 or 198, and the jar is 5. Every erasure prints a space in the permanent colours, and CLS starts each night clean. Nothing else in the garden can read as anything but 7 during play.
- **One per cell and the jar.** A firefly moves only into a cell reading 7, so never onto another firefly or the jar. A catch therefore needs the jar's move, as the brief says. When the jar lands on a cell whose attribute isn't 7, line 710 always finds the firefly there.
- **Catch values.** The stage is recalculated on every turn and redrawn whenever it changes, so the value paid (line 720) always matches the colour on screen.
- **Spawning.** At most four other fireflies and 25 excluded cells, out of 513, so the retry loop at line 610 can't hang. The caught firefly's cell is under the jar and inside the excluded square.
- **The rotation and the clock's cadence** (line 250): `IF…THEN` carries the rest of the line, as intended.
- **The GO SUB stack.** The night's end is reached from the main loop, not from a subroutine. The jump out of the FOR loop at line 710 leaves nothing on the stack, because a Spectrum FOR loop keeps its state in its variable.
- **Key waits.** Lines 950–960 wait for a release and then a press. So the night's-end screen holds even when a key is held as the night ends, and the story screen after `RUN` does too. The resume key after a pause doesn't move the jar (line 985).
- **Precedence.** Every comparison, AND and OR in the listing evaluates as intended: comparisons bind tighter than AND and OR, and functions (PEEK, ABS, SGN, CHR$) bind tighter than arithmetic.
- **Screen writes.** The status fields fit: at most "LIGHT 99/50 +5 " ends at column 30. "PAUSED" is padded over "NIGHTS LEFT". Rows 21 printed without a trailing semicolon don't scroll, as the prototype's screenshots confirm. The moon is printed after the stars, so a star never covers it, and the sun and moon never share a step. The moon's phases follow the brief's table night by night.
- **Ends.** A seventh good night on night 10 shows the win, not the loss. `RUN` clears the variables and re-dimensions the arrays.
- **The core decision.** The flash's five-move reach makes "the one about to go out, if the jar gets there in time" a real choice. About an eighth of the garden is within reach of any one flash, and a yellow is within reach from almost anywhere. The moment-to-moment game holds.

## Open questions for measurement and playtest

- Run three policies through the existing harness and split the scores by good night: nearest-first, the greedy player, and a flash-hunter that holds fireflies at walls. This settles BL2, BL3 and whether any policy dominates.
- How long is a pass with no key held? Fireflies age by passes, so a still jar makes them age faster in seconds.
- Time the gap between the PEEKs (M1), and FRAMES at line 20 after an autoload (M4).
- With BL1 and B1 answered, re-measure session length.
- Ask a reader new to the game: do they notice shyness, and do they know when a holiday is lost?

## Coverage of the ten attacks

1. **Dominant strategy:** BL2 (waiting, holding at a wall). Nothing found dominates on the evidence; the open question above checks it.
2. **Tension collapse:** BL1 (the full jar), B1 (the lost holiday) and BL3 (a flatter curve).
3. **Unwinnable states:** B1. No single night is unwinnable by construction: every cell can be reached, and nothing blocks the jar.
4. **Verb interactions:** BL2 (the flee against the walls). Moving with pausing, catching and the night's end were all tried; see Closed holes.
5. **Edges and mid-states:** M1, M3 and M4. Bounds, ATTR, spawning, the rotation and the stack hold.
6. **Boredom:** BL1 and B1. Apart from these, the nights differ only in target and moon. That holds for a first game of 10–15 minutes, but only if the idle stretches go.
7. **Discoverability:** B1 (no good-night count during play) and BL2 (a flee seen once in five approaches). The values of the stages are told by the story and by the "+n" on the status line.
8. **The era bar:** holds. A single-screen game of 79 lines, with colour as state, a target, a clock in the sky and a ten-night arc, is at or above the bar for a 1982–83 magazine type-in. B1 is the kind of thing a reviewer of the time would notice.
9. **Pedagogy collision:** B2. Every direction in this pass stays within budget: one `IF` (B1, BL1), one line (BL2, M1), `IF` lines with graphics-mode characters (B2), a moved statement (M4). Teaching the 1-or-0 idiom is a decision for the brief, not a new technique from elsewhere in the tree.
10. **Wants:** to know whether the holiday can still be won (B1), something to do once the jar is full (BL1), and diagonal moves. The rules already explain why there are no diagonal moves, and Reading the Keyboard answers them.

## Gating

**Before the brief is agreed:** B1, BL1 and BL2, each of which needs the owner's decision and a stated rule. BL3, where the rule's purpose must be decided and stated in terms of good nights. B2's changes to the brief: the Introduced list (the 1-or-0 idiom, ABS and SGN) and the development sequence (stages for shyness and the pause, ATTR placed before its first use, stage 4 measured with five). M2, which is wording only.

**Before lessons:** B2's listing rewrites (the moon and the sky by `IF`), M1, M3 and M4, the harness runs in Open questions, and play by a reader new to the game.

None of the findings needs a technique the learner lacks. All the fixes together add a handful of lines, and nothing in the main loop.
