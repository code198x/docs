# Jam Jar — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | **Agreed** by the owner, 8 December 2026 ("Let's keep this one"), after two stress passes and native play of prototype 3d. Drafted 7 December 2026. The owner chose Jam Jar as the first Sinclair BASIC game after playing its [prototype](prototype.md) against Hoard's (lineup plan decision 5). This brief turns the accepted prototype into rules. A [design stress pass](design-stress-2026-12-07.md) attacked the first draft; the owner then chose shy fireflies and a limited number of tries, and this revision answers the pass (see [Answers to the stress pass](#answers-to-the-stress-pass)). Prototype 3, built to these rules on 8 December 2026, measured B2 and set the targets; the owner played it and confirmed it ("I'm happy with this"), holiday framing included. Prototype 3b then answered BL3 and the blemishes (the moon, a pause and catch values), and the owner accepted it the same day. An [independent stress pass](design-stress-2026-12-08.md) then found a lost holiday that kept playing, idle full nights, wall-holding, a glow rule that made later nights easier, and far more than one new idea in the listing. The owner chose the answers, and prototype 3c builds them (see [Answers to the independent pass](#answers-to-the-independent-pass)). The owner played 3c and accepted it: "That's fine, go with it." The pass's open measurements followed: the owner found the keys sluggish, and profiling showed the main loop had slowed to 19 frames a pass with a key held. Prototype 3d restores the pace (14.5 frames) and scales the targets to match, and the owner accepted it: "Yes, this is fine now." |
| **System / track** | ZX Spectrum / Sinclair BASIC |
| **Position** | The first game after Meet BASIC, on the BASIC track. The [fresh Meet BASIC proposal](../../basic/meet-basic-fresh.md) is written to set it up. Two Moons follows in the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), with courses between them. The [skill tree](../../curriculum.md) sets the order once its Hoard techniques are reassigned. |
| **Target** | 48K Spectrum, and later models running 48K BASIC. Keyboard. Loads from tape. |
| **Implementation state** | Prototype 3d, built to the independent pass's answers and its measurements, checked by scripted runs and accepted after the owner's native play; its listing is in the [prototype record](prototype.md). Source will live in code-samples under `sinclair-zx-spectrum/basic/jam-jar/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/basic/jam-jar/`. |

## Experience and scope

It's a hot summer night, and the player's little sister can't sleep because she is scared of the dark. The player takes a jam jar into the garden and fills it with firefly light before night falls; they will let the fireflies go in the morning.

Moment to moment, the player steers the jar towards fireflies that drift slowly about the dark garden. Each firefly glows green, then bright yellow, then flashes, and then goes out, and a new one appears somewhere else. Brighter fireflies give more light. So the central decision, every few seconds, is **which firefly next**: the near one, the bright one, or the one about to go out, which is worth the most if the jar gets there in time.

Across a night, the jar fills towards its top while the sky darkens and the sun sets. A full jar means she falls asleep, and the night ends there. Across the holiday, each good night needs more light, and the moon waxes from a sliver to full.

**Finished-game promise:** a summer holiday of ten nights, in which the player needs seven good nights' sleep for their sister. A night whose jar falls short still uses up a night of the holiday, and she tries again the next night with the same target. Seven full jars before the holiday ends wins, and a closing screen counts the spare nights left. If the holiday runs out first, it's over gently ("the holiday's over"), and the player can start the holiday again. A session is about ten to fifteen minutes.

**Why it suits the target and language:** darkness costs nothing on the Spectrum, and each firefly's glow is its cell's attribute, so colour is game state from the first night. Everything moves one character cell at a time, at a pace Sinclair BASIC can keep with only a few things moving.

**Deliberate exclusions:** enemies, lives, banking (Jarful's lantern), a map to navigate, music, and custom characters. **Design risks:** answered by the first stress pass (shy fireflies, a measured last target); an independent pass is still to come.

### Screen

| Area | Rows | Columns | Contents |
|---|---|---|---|
| Sky | 0–1 | 0–31 | Paper colour shows dusk; the sun, then stars and the moon |
| Garden | 2–20 | 0–26 | Fireflies and the jar; black paper |
| Jar gauge | 4–20 | 28–31 | Block-graphic walls (columns 28 and 31, rows 4–19) and base (row 20); light fills columns 29–30 from row 19 upwards |
| Status | 21 | 0–31 | Nights left, LIGHT x/target and the last catch's value; PAUSED while paused |

### Rules

- **The jar** moves one cell per main-loop pass while Q, A, O or P is held (up, down, left, right), within the garden: four directions, one at a time. One key is read per pass, so holding two picks one; Reading the Keyboard later shows why.
- **Pause.** H pauses and any key resumes. The night's clock leaves out the time spent paused.
- **Fireflies.** There are five. Each pass serves one of them in rotation: its glow counts down by one, and on half its turns it drifts one cell within the garden. It is redrawn only if it moved or its glow stage changed.
- **Shy fireflies.** A firefly that starts its turn next to the jar (in any of the eight cells around it) always tries to move that turn, one cell directly away from the jar along the axis on which it is furthest (along x when it is level on both). If that cell is blocked by a wall or another firefly, it slips sideways instead, one cell along the other axis, away from the jar, or either way at random when it is level with the jar on that axis. Only if both cells are blocked, as in a corner, does it stay put. Otherwise it drifts in a random direction on half its turns. So a firefly is caught by moving onto it or by cornering it, and a jar can't hold one against a wall while it waits for the flash.
- **One firefly per cell.** A firefly never moves onto another firefly's cell; it stays put that turn instead.
- **Glow.** A new firefly's glow starts at 8 + RND × 6 (8 to 13) on every night; the rising targets carry the difficulty. Stages: **green** while the glow is 5 or more (1 light), **bright yellow** from 4 to 2 (3 light), **flashing** at 1 (5 light). At 0 it goes out and a new firefly appears at a random empty cell in the garden, outside the five-by-five square centred on the jar (at least three cells away along one axis or the other).
- **Catching.** A firefly is caught when the jar moves onto it. (Shy fireflies never drift onto the jar.) Its light is added to the jar, a short beep sounds (higher for brighter), the status line shows the value (+1, +3 or +5), and a new firefly appears.
- **The target** is 18 + 6 × the good night it would be (24, 30, 36, 42, 48, 54, 60), set by measurement at the main loop's restored pace (see Answers to the independent pass). The gauge shows light against the target, filled in sixteenths.
- **Dusk.** A night lasts up to 90 seconds in six steps of 15 seconds: bright cyan, cyan, bright blue, blue, black, black (`PAPER` 5, 5, 1, 1, 0, 0). The sun crosses the sky in the first four steps. In the last two, stars come out and the moon shows; it stands two columns further left (east, for a garden facing south, with the sun setting to the right) each night of the holiday, and waxes on a 2×2 block of quarter-block characters: a sliver (nights 1–2), a crescent (3–4), half (5–6), gibbous (7–9) and full (night 10). A repeated night therefore looks different from the one before. The clock reads `FRAMES` twice and keeps the smaller value, because the counter can change mid-read and a torn read is always too large. It is checked about every four seconds, so a night ends up to four seconds after its 90. A catch's `BEEP` can stop the counter for a frame at most.
- **Night's end.** The night ends as soon as the jar holds the target: she is fast asleep, the sky jumps to its last step so the stars and moon show, and the next good night's target applies. Otherwise it ends at dark, she is still awake, and the next night of the holiday has the same target. Either way, the holiday has one night fewer left, and the panel clears a box over the garden for its text.
- **The holiday.** Ten nights. The status line shows nights left. Seven good nights win, with a closing screen ("seven good nights!") that counts the spare nights. The holiday ends as soon as seven good nights are out of reach (more still needed than nights left), and a night that ends it says only "still awake", not "try again". Either way, a key returns to the story screen. `RANDOMIZE` runs after the story's key press, so the player's timing seeds each holiday.

### Nearest authored games

| Game | Status | Shares | Differs |
|---|---|---|---|
| [Jarful](../jarful/brief.md) (assembly) | Superseded | Summer night, fireflies, a glowing jar, a nightly target, the sky as the clock | Moths, bats and lives; banking at a lantern; pixel movement in eight directions; push-your-luck about when to bank |
| [Hoard](../hoard/prototype.md) | Retired after native play | Collecting against a change of light, night by night | A map, a load rule and banking at a cave; dawn rather than dusk |
| Two Moons (concepts document) | Proposal, game 2 | Collecting against nature's clock | Lanes that change their rule as the tide turns; returning home; a shop |
| *Imaginal* (2015) | Published modern game | Catching fireflies in a jar | Catches only while lit; relaxing, with no target |

Jam Jar is a deliberate revisit of Jarful's setting in Sinclair BASIC, with a different central decision. It should not sit next to Two Moons without a course or a different game between them.

## Learning and connections

**Assumed, from Meet BASIC (fresh proposal):** keyword entry, `PRINT AT`, `INK`, `PAPER`, `BRIGHT`, `FLASH`, `LET`, `IF`, `GO TO`, `GO SUB`, `FOR…NEXT`, `RND`, `BEEP`, `INKEY$` and the update loop from Keep Moving; block graphics with `CHR$` from Postcard; and, since the owner moved them on 8 December 2026, a comparison worth 1 or 0 and waiting for a key properly, from Keep Moving's last two stages ([course brief](../../courses/meet-basic/brief.md)).

**Introduced:**
- **Arrays** (`DIM`) as many of the same thing: each firefly's position, glow and drawn stage. This is the game's main new idea.
- **Serving in turn:** one firefly per pass, because updating all of them each pass is too slow. Learners build the naive version first and feel it crawl.
- **A countdown per object:** each glow counts down independently.
- **Moving away from something:** `ABS` for how far, and `SGN` for which way, to pick the direction that takes a firefly further from the jar, and the sideways slip when a wall is in the way.
- **Colour as state:** reading `ATTR` to tell an empty cell from a firefly.
- **Score against a target,** with failure and retry.

**Briefly, with local explanation:** making the busiest variables first, in one line, because Sinclair BASIC finds a variable by searching them in the order they were made (worth a fifth of the main loop's time here; BASIC at Speed explains it fully); `CHR$` for block graphics in the jar and the moon; the `FRAMES` system variable as a clock, with `PEEK`, its three bytes and why it is read twice; a pause that leaves out the time paused; and a reminder, where the night's end waits for a key, of why Meet BASIC waits for a release before a press.

**Tree techniques** (in the [skill tree](../../curriculum.md) since 7 December 2026): BASIC score and retry, taken over from Hoard, and two techniques proposed with Jam Jar, BASIC object arrays and BASIC serving in turn. Of Hoard's other techniques, the game loop and keyboard polling moved to Meet BASIC, rewritten, and map collision to Two Moons, as the owner agreed. **Pedagogy note:** `DIM`, `ATTR` and `FRAMES` were taught by later courses (Keeping Data, Colour as Data, BASIC at Speed). Those courses must be reshaped so they build on Jam Jar rather than repeat it.

**Connections:** Maths for Games (counting down, fractions of a target in the gauge); The Craft (feedback and readability: the stages must read at a glance); Pattern Library (round-robin service, timed status); the Vault (the Spectrum's attributes).

## Target and tools

Runtime: a stock 48K Spectrum in Sinclair BASIC, keyboard only, loading from tape. Development: the listing is typed on the Spectrum or cross-developed as a `.bas` file and tokenised by `build198x basic`, whose linter enforces the listing form and keyword-free names. Verification uses Emu198x's Spectrum machine through its MCP interface for scripted runs, and its windowed build for native play.

## Graphics, sound and content

- **Fireflies:** the ROM's `*`. Green (`INK 4`), bright yellow (`INK 6; BRIGHT 1`), flashing (`FLASH 1`). The three stages must be told apart at a glance, including on a monochrome display, where flashing and brightness still differ.
- **The jar:** `U` in cyan, which reads as a jar from above.
- **The gauge:** block-graphic walls and base, with light as bright yellow paper rising.
- **The sky:** paper colours step towards black. The sun is `O` in yellow, stars are white dots, and the moon is bright white quarter-block graphics picked by arithmetic from the night of the holiday.
- **Sound:** one short beep per catch, pitched by the light. Silence otherwise, because `BEEP` stops the program.
- **Words:** the story screen, the night's end (fast asleep, or still awake) and the holiday's closing screen. Instructions stay in text.

## Runnable development sequence

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The story, then the garden at dusk with the jar's gauge | Recap: `PRINT AT` and colour; block graphics with `CHR$` | Story screen; scenery | Capture matches the layout table |
| 2 | The jar moves round the garden | Recap: Keep Moving's loop and bounds, and a comparison worth 1 or 0 | Jar movement | Scripted keys move the jar each way and stop it at every edge |
| 3 | One firefly glows and goes out | A countdown; stages from the countdown | One firefly in plain variables | Scripted run shows green, yellow and flashing, then a new firefly |
| 4 | Five fireflies, all updated every pass, and it crawls | Arrays: `DIM` for many of the same thing | Arrays; a loop over all five | Measured frames a pass with five (to measure; three cost about 25); the learner sees the jar slow |
| 5 | Five fireflies served in turn, and the jar is lively again | Serving in turn: one per pass | Rotation index | Measured: about 14 frames a pass with five |
| 6 | Fireflies drift, never two in a cell | `RND` for direction; drift on half the turns; `ATTR` as state, so a firefly moves and appears only in an empty cell; redraw only on change | Drift; empty-cell checks | Scripted run: no firefly leaves the garden or shares a cell |
| 7 | Catching, with a beep and its value | Which firefly was caught; light by stage | Catch; status line | Scripted catches of each stage add 1, 3 or 5 and show +1, +3 or +5 |
| 8 | Shy fireflies | `ABS` and `SGN`: moving away; the sideways slip at a wall; new fireflies away from the jar | Flee; spawn distance | Scripted runs: a firefly beside the jar moves away, slips along a wall, and stays put only in a corner |
| 9 | The jar fills, and she falls asleep | A target and a gauge in sixteenths; ending the night when it's full | Gauge | Captures at several totals match the gauge rule; the night ends at the catch that fills it |
| 10 | Dusk: a whole night (**fulfils a night**) | `FRAMES` as a clock, read twice; the sky by step | Clock, sky | A scripted night ends between 90 and 95 seconds of play, with the right verdict |
| 11 | A pause | Leaving paused time out of the clock | Pause | A scripted pause delays the night's end by its length |
| 12 | The holiday (**finished-game promise**) | Rising targets; nights left; ending a lost holiday early; the moon; the closing screens | Night state | Scripted runs reach a win, a repeated target, an early loss, and each night's moon |

## Verification and finishing

Observable checks: jar bounds at every edge; held and released keys; opposite keys in succession; catching only by the jar's move; a shy firefly moving away, slipping along a wall, and staying put only in a corner; never two fireflies in one cell; each stage's light value; a firefly never spawning within two cells of the jar, on another firefly or outside the garden; the gauge at 0, partial and full; the night's end between 90 and 95 seconds of play, including after a pause, and at the catch that fills the jar; the moon's place and phase on each night of the holiday; success, failure and a repeated target; nights left on the status line; a win, a holiday lost early once seven good nights are out of reach, and the return to the story; the `INKEY$` wait not skipping the night's end screen. Human playtests: the owner's native play for feel and difficulty, and a reader new to the game.

Record the Emu198x version and commit, the model, the loading method and `build198x`'s version for every run. A screenshot can't prove pace or input behaviour; measure frames per pass and play it.

Regression: the night's end screen must hold until a key is pressed after the night ends.

Pattern Library: serving in turn and per-object countdowns, linked back to Jam Jar.

## Make it yours

Ideas to build after the finished game, on your own.

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A hedge and a pond | Obstacles to steer round, which shape where fireflies can be reached | `ATTR` as state | Map collision, in Two Moons |
| More fireflies on later nights | A busier garden, at a cost in pace | Serving in turn | Nothing missing |
| A best holiday | The most spare nights, kept between games | Variables, comparison | Saving data to tape, in a later course |
| Two jars | Two players share the keyboard, each filling a jar | Input | Reading keyboard rows with `IN`, in Reading the Keyboard |
| A moth | One moth wanders the garden, and catching it by mistake dims the jar | Serving in turn, catching | Nothing missing |

## Answers to the stress pass

| Finding | Answer |
|---|---|
| B1. Two fireflies in one cell | One firefly per cell, and new ones only in empty cells (Rules). |
| B2. Night 7 may be unwinnable | Measured with prototype 3: over two scripted holidays a greedy player scored 26 to 54 light a night (median about 41) and never reached 56. Targets now rise by 5 to a last target of 50, which a good night clears and which the owner confirmed in native play ([prototype record](prototype.md#evidence)). |
| BL1. Waiting for the flash | Shy fireflies, the owner's choice (Rules). Waiting beside a firefly in open ground still works if the jar follows it; the independent pass's BL2 found it could be held at a wall, and prototype 3c stops that. |
| BL2. Unlimited retries | Limited, the owner's choice: a ten-night holiday for seven good nights, framed in the story rather than as lives. Confirmed by the owner after playing prototype 3. |
| BL3. Every night looks the same | A waxing moon that moves east each night (Rules, Dusk), accepted by the owner after playing prototype 3b. |
| BL4. Camping the spawn | Spawn at least three cells from the jar (Rules). |
| M1. The clock pauses during beeps | At most a frame a catch, as the independent pass measured; the lesson that teaches `FRAMES` says so briefly (Rules, Dusk). |
| M2. No pause | H pauses (Rules). |
| M3. Catch feedback | The status line shows the catch's value (Rules). |
| M4. One key per pass | Stated in the rules: four directions, one at a time. |
| M5. The gauge rounds down | Accepted; the status line shows the exact number. |
| M6. The ending is new | Built in prototype 3; scripted runs reach both closing screens. |

## Answers to the independent pass

The [independent pass](design-stress-2026-12-08.md) of 8 December 2026. The owner chose the answers to BL1, BL2, BL3 and B2's teaching load; prototype 3c builds them all.

| Finding | Answer |
|---|---|
| B1. A lost holiday keeps playing | The holiday ends as soon as seven good nights are out of reach, and that night's panel says "still awake" without "try again" (Rules). |
| B2. Far more than one new idea | The owner's choice: teach "a comparison is worth 1 or 0" once (at stage 2 at first; since 8 December 2026 in Meet BASIC's Keep Moving, which Jam Jar assumes), and use plain `IF` lines where pace doesn't matter (the sky and the moon). `ABS` and `SGN` are introduced with shy fireflies. The development sequence gains stages for shyness and the pause, puts `ATTR` at stage 6 before its first use, and measures stage 4 with five fireflies (Learning; Runnable development sequence). |
| BL1. Idle full nights | The owner's choice: the night ends when the jar is full, with the stars and moon drawn before the panel (Rules). |
| BL2. Held at a wall | The owner's choice: a cornered firefly slips sideways along the wall. A jar can still hold one in a corner, which is four cells of 513 (Rules). |
| BL3. Shorter glows gave more light | The owner's choice: the rule is dropped, and glows start at 8 to 13 every night. Measured on prototype 3c over 23 full nights, a greedy player scored 28 to 52 (median 41), as before, so the targets stand ([prototype record](prototype.md#evidence)). |
| M1. The clock | `FRAMES` is read twice and the smaller kept; the end-of-night check allows four seconds (Rules, Dusk). |
| M2. Wording | The brief now matches the listing: the gauge rows, the jar's top as the target, the sky's colours, stars in the last two steps, the moon's direction, and the level-on-both-axes flee. |
| M3. The night's-end panel | It clears a box over the garden before its text, and the win line is "seven good nights!" (Rules). |
| Open measurements | Done on 8 December 2026 ([prototype record](prototype.md#evidence)). Three playing styles (best light per distance, nearest first, waiting beside a yellow for its flash) scored medians of 41, 37 and 41.5 on prototype 3c, so none dominates and waiting for the flash is part of the game. A pass took 13.6 frames with no key held and 19.2 with one; making the busiest variables first and giving each key its own `IF` brought these to 11.1 and 14.5 (prototype 3d). At that pace the greedy player's median rose from 41 to 49, so the targets were scaled by the same fifth. Two `PEEK`s are about 4 ms apart, so a single read of `FRAMES` tears about once in 1,300; the double read makes that negligible. |
| M4. `RANDOMIZE` | Moved after the story's key press (Rules). Scripted runs confirmed that a harness pressing keys on fixed frames replays the same holiday, so measurement runs vary their timing. |

## Open questions for the owner

None. Answered on 8 December 2026: the holiday (ten nights for seven good ones), B2's targets, BL3's moon, and the independent pass's BL1, BL2, BL3 and B2. Still to come before lessons: play by a reader new to the game.
