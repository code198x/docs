# Jam Jar — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Draft for the owner's review, 7 December 2026. The owner chose Jam Jar as the first Sinclair BASIC game after playing its [prototype](prototype.md) against Hoard's (lineup plan decision 5). This brief turns the accepted prototype into rules. A [design stress pass](design-stress-2026-12-07.md) attacked the first draft; the owner then chose shy fireflies and a limited number of tries, and this revision answers the pass (see [Answers to the stress pass](#answers-to-the-stress-pass)). The holiday framing of the tries awaits the owner's confirmation, and B2's last target awaits measurement. |
| **System / track** | ZX Spectrum / Sinclair BASIC |
| **Position** | The first game after Meet BASIC, on the BASIC track. The [fresh Meet BASIC proposal](../../basic/meet-basic-fresh.md) is written to set it up. Two Moons follows in the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), with courses between them. The [skill tree](../../curriculum.md) sets the order once its Hoard techniques are reassigned. |
| **Target** | 48K Spectrum, and later models running 48K BASIC. Keyboard. Loads from tape. |
| **Implementation state** | Prototype accepted after native play; its listing is in the [prototype record](prototype.md). Source will live in code-samples under `sinclair-zx-spectrum/basic/jam-jar/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/basic/jam-jar/`. |

## Experience and scope

It's a hot summer night, and the player's little sister can't sleep because she is scared of the dark. The player takes a jam jar into the garden and fills it with firefly light before night falls; they will let the fireflies go in the morning.

Moment to moment, the player steers the jar towards fireflies that drift slowly about the dark garden. Each firefly glows green, then bright yellow, then flashes, and then goes out, and a new one appears somewhere else. Brighter fireflies give more light. So the central decision, every few seconds, is **which firefly next**: the near one, the bright one, or the one about to go out, which is worth the most if the jar gets there in time.

Across a night, the jar fills towards a line marked on its side while the sky darkens and the sun sets. A full jar by dark means she sleeps. Across the week, each night needs more light, and from midweek the fireflies' glows grow shorter.

**Finished-game promise:** a summer holiday of ten nights, in which the player needs seven good nights' sleep for their sister. A night whose jar falls short still uses up a night of the holiday, and she tries again the next night with the same target. Seven full jars before the holiday ends wins, and a closing screen counts the spare nights left. If the holiday runs out first, it's over gently ("the holiday's over"), and the player can start the holiday again. A session is about ten to fifteen minutes.

**Why it suits the target and language:** darkness costs nothing on the Spectrum, and each firefly's glow is its cell's attribute, so colour is game state from the first night. Everything moves one character cell at a time, at a pace Sinclair BASIC can keep with only a few things moving.

**Deliberate exclusions:** enemies, lives, banking (Jarful's lantern), a map to navigate, music, and custom characters. **Design risks:** the stress pass's findings, chiefly whether waiting beside a firefly for it to flash becomes the only strategy, and whether night 7 can be won.

### Screen

| Area | Rows | Columns | Contents |
|---|---|---|---|
| Sky | 0–1 | 0–31 | Paper colour shows dusk; the sun, then stars |
| Garden | 2–20 | 0–26 | Fireflies and the jar; black paper |
| Jar gauge | 3–20 | 28–31 | Block-graphic walls (columns 28 and 31) and base (row 20); light fills columns 29–30 from row 19 upwards |
| Status | 21 | 0–31 | Night number and LIGHT x/target |

### Rules

- **The jar** moves one cell per main-loop pass while Q, A, O or P is held (up, down, left, right), within the garden. One key is read per pass; there is no diagonal movement.
- **Fireflies.** There are five. Each pass serves one of them in rotation: its glow counts down by one, and on half its turns it drifts one cell within the garden. It is redrawn only if it moved or its glow stage changed.
- **Shy fireflies.** A firefly that starts its turn next to the jar (in any of the eight cells around it) always moves that turn, one cell directly away from the jar along the axis on which it is furthest; if that cell is blocked, it stays put. Otherwise it drifts in a random direction. So a firefly can be caught by moving onto it or by cornering it, but not by waiting beside it.
- **One firefly per cell.** A firefly never moves onto another firefly's cell; it stays put that turn instead.
- **Glow.** A new firefly's glow starts at 8 + RND × 6 (8 to 13), less 1 from night 3 and 1 more from night 5. Stages: **green** while the glow is 5 or more (1 light), **bright yellow** from 4 to 2 (3 light), **flashing** at 1 (5 light). At 0 it goes out and a new firefly appears at a random empty cell in the garden, at least three cells from the jar in each direction.
- **Catching.** A firefly is caught when the jar moves onto it. (Shy fireflies never drift onto the jar.) Its light is added to the jar, a short beep sounds (higher for brighter), and a new firefly appears.
- **The target** is 14 + 6 × the good night it would be (20, 26, 32, 38, 44, 50, 56), pending B2's measurement. The gauge shows light against the target, filled in sixteenths.
- **Dusk.** A night lasts 90 seconds in six steps of 15 seconds: bright blue, blue, bright dark blue, dark blue, black, then black with stars. The sun crosses the sky in the first four steps.
- **Night's end.** If the jar holds at least the target, she is fast asleep and the next good night's target applies. Otherwise she is still awake, and the next night of the holiday has the same target. Either way, the holiday has one night fewer left.
- **The holiday.** Ten nights. The status line shows nights left. Seven good nights win, with a closing screen that counts the spare nights; running out of nights ends the holiday. Either way, a key returns to the story screen.

### Nearest authored games

| Game | Status | Shares | Differs |
|---|---|---|---|
| [Jarful](../jarful/brief.md) (assembly) | Superseded | Summer night, fireflies, a glowing jar, a nightly target, the sky as the clock | Moths, bats and lives; banking at a lantern; pixel movement in eight directions; push-your-luck about when to bank |
| [Hoard](../hoard/prototype.md) | Retired after native play | Collecting against a change of light, night by night | A map, a load rule and banking at a cave; dawn rather than dusk |
| Two Moons (concepts document) | Proposal, game 2 | Collecting against nature's clock | Lanes that change their rule as the tide turns; returning home; a shop |
| *Imaginal* (2015) | Published modern game | Catching fireflies in a jar | Catches only while lit; relaxing, with no target |

Jam Jar is a deliberate revisit of Jarful's setting in Sinclair BASIC, with a different central decision. It should not sit next to Two Moons without a course or a different game between them.

## Learning and connections

**Assumed, from Meet BASIC (fresh proposal):** keyword entry, `PRINT AT`, `INK`, `PAPER`, `BRIGHT`, `FLASH`, `LET`, `IF`, `GO TO`, `GO SUB`, `FOR…NEXT`, `RND`, `BEEP`, `INKEY$` and the update loop from Keep Moving.

**Introduced:**
- **Arrays** (`DIM`) as many of the same thing: each firefly's position, glow and drawn stage. This is the game's one new idea.
- **Serving in turn:** one firefly per pass, because updating all of them each pass is too slow. Learners build the naive version first and feel it crawl.
- **A countdown per object:** each glow counts down independently.
- **Moving away from something:** comparing a firefly's position with the jar's to pick the direction that takes it further away.
- **Colour as state:** reading `ATTR` to tell an empty cell from a firefly.
- **Score against a target,** with failure and retry.

**Briefly, with local explanation:** `CHR$` for block graphics in the jar; the `FRAMES` system variable as a clock; and why `PAUSE 0` must not follow `INKEY$` polling (the bug the prototype found).

**Tree techniques** (in the [skill tree](../../curriculum.md) since 7 December 2026): BASIC score and retry, taken over from Hoard, and two techniques proposed with Jam Jar, BASIC object arrays and BASIC serving in turn. Of Hoard's other techniques, the game loop and keyboard polling moved to Meet BASIC, rewritten, and map collision to Two Moons, as the owner agreed. **Pedagogy note:** `DIM`, `ATTR` and `FRAMES` were taught by later courses (Keeping Data, Colour as Data, BASIC at Speed). Those courses must be reshaped so they build on Jam Jar rather than repeat it.

**Connections:** Maths for Games (counting down, fractions of a target in the gauge); The Craft (feedback and readability: the stages must read at a glance); Pattern Library (round-robin service, timed status); the Vault (the Spectrum's attributes).

## Target and tools

Runtime: a stock 48K Spectrum in Sinclair BASIC, keyboard only, loading from tape. Development: the listing is typed on the Spectrum or cross-developed as a `.bas` file and tokenised by `build198x basic`, whose linter enforces the listing form and keyword-free names. Verification uses Emu198x's Spectrum machine through its MCP interface for scripted runs, and its windowed build for native play.

## Graphics, sound and content

- **Fireflies:** the ROM's `*`. Green (`INK 4`), bright yellow (`INK 6; BRIGHT 1`), flashing (`FLASH 1`). The three stages must be told apart at a glance, including on a monochrome display, where flashing and brightness still differ.
- **The jar:** `U` in cyan, which reads as a jar from above.
- **The gauge:** block-graphic walls and base, with light as bright yellow paper rising.
- **The sky:** paper colours step towards black. The sun is `O` in yellow, and stars are white dots.
- **Sound:** one short beep per catch, pitched by the light. Silence otherwise, because `BEEP` stops the program.
- **Words:** the story screen, the night's end (fast asleep, or still awake) and the week's closing screen. Instructions stay in text.

## Runnable development sequence

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The story, then the garden at dusk with the jar's gauge | Recap: `PRINT AT` and colour; block graphics with `CHR$` | Story screen; scenery | Capture matches the layout table |
| 2 | The jar moves round the garden | Recap: Keep Moving's loop; bounds | Jar movement | Scripted keys move the jar each way and stop it at every edge |
| 3 | One firefly glows and goes out | A countdown; stages from the countdown | One firefly in plain variables | Scripted run shows green, yellow and flashing, then a new firefly |
| 4 | Five fireflies, all updated every pass, and it crawls | Arrays: `DIM` for many of the same thing | Arrays; a loop over all five | Measured frames a pass: about 25 for three fireflies; the learner sees the jar slow |
| 5 | Five fireflies served in turn, and the jar is lively again | Serving in turn: one per pass | Rotation index | Measured: about 14 frames a pass with five |
| 6 | Fireflies drift | `RND` for direction; drift on half the turns; redraw only on change | Drift | Scripted run: no firefly leaves the garden |
| 7 | Catching, with a beep | `ATTR` as state; which firefly was caught; light by stage | Catch | Scripted catches of each stage add 1, 3 or 5 |
| 8 | The jar fills | A target and a gauge in sixteenths | Gauge | Captures at several totals match the gauge rule |
| 9 | Dusk: a whole night (**fulfils a night**) | `FRAMES` as a clock; the sky by step | Clock, sky | A scripted night ends after 90 seconds of play, with the right verdict |
| 10 | The week (**finished-game promise**) | Rising targets and shorter glows; retry; the closing screen | Night state | Scripted runs reach success, failure-and-retry and the closing screen |

## Verification and finishing

Observable checks: jar bounds at every edge; held and released keys; opposite keys in succession; catching by the jar's move and by a firefly's drift; each stage's light value; a firefly never spawning on the jar or outside the garden; the gauge at 0, partial and full; the night's end at exactly 90 seconds of play; success, failure and retry; the week's end and return to the story; the `INKEY$` wait not skipping the night's end screen. Human playtests: the owner's native play for feel and difficulty, and a reader new to the game.

Record the Emu198x version and commit, the model, the loading method and `build198x`'s version for every run. A screenshot can't prove pace or input behaviour; measure frames per pass and play it.

Regression: the night's end screen must hold until a key is pressed after the night ends.

Pattern Library: serving in turn and per-object countdowns, linked back to Jam Jar.

## Make it yours

Ideas to build after the finished game, on your own.

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A hedge and a pond | Obstacles to steer round, which shape where fireflies can be reached | `ATTR` as state | Map collision, in Two Moons |
| More fireflies on later nights | A busier garden, at a cost in pace | Serving in turn | Nothing missing |
| A best week | The fewest retries, kept between games | Variables, comparison | Saving data to tape, in a later course |
| Two jars | Two players share the keyboard, each filling a jar | Input | Reading keyboard rows with `IN`, in Reading the Keyboard |
| A moth | One moth wanders the garden, and catching it by mistake dims the jar | Serving in turn, catching | Nothing missing |

## Answers to the stress pass

| Finding | Answer |
|---|---|
| B1. Two fireflies in one cell | One firefly per cell, and new ones only in empty cells (Rules). |
| B2. Night 7 may be unwinnable | **Open.** Measure a scripted greedy player's ceiling with shy fireflies, then set the last target below what a good human reaches. |
| BL1. Waiting for the flash | Shy fireflies, the owner's choice (Rules). Waiting beside a firefly now drives it away. |
| BL2. Unlimited retries | Limited, the owner's choice: a ten-night holiday for seven good nights, framed in the story rather than as lives. Awaiting the owner's confirmation of the framing. |
| BL3. Every night looks the same | **Open.** One small visible change per night is proposed. |
| BL4. Camping the spawn | Spawn at least three cells from the jar (Rules). |
| M1–M6 | Unchanged; for the next prototype. |

## Open questions for the owner

1. **The holiday:** ten nights for seven good ones, as drafted?
2. **B2:** the last target, once measured.
3. **BL3:** what changes visibly from night to night.
