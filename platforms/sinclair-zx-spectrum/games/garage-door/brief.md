# Garage Door — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed for now, 4 December 2026. The owner agreed the game as the first new assembly game under the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md); this brief works out its rules. A [design stress pass](design-stress-2026-12-04.md) attacked the first draft, and a second pass checked the revision. This brief answers every finding from both (see [Answers to the stress passes](#answers-to-the-stress-passes)). The owner agreed it for now with its choices: soft and hard shots, serves that can't be aimed, one week with two endings, a smash costing the bonus and a strike, the cat from Friday, and Beeper Sounds as an assumed course. The new rules haven't been stressed against play, so the prototype's stress pass attacks soft and hard shots, the fixed serves and the one-week arc first. |
| **System / track** | ZX Spectrum / Z80 assembly (PasmoNext syntax) |
| **Position** | The second game on the assembly track's core path, after Orchard. It was agreed as the first; the owner put Orchard first on 8 December 2026. This brief has not yet been revised for that: it still teaches pixel sprites and collision, which Orchard now introduces. Starlings follows. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model: 128K, +2, +2A, +3 and the Pentagon. Keyboard. Loads from tape. |
| **Implementation state** | Nothing built. Source will live in code-samples under `sinclair-zx-spectrum/assembly/garage-door/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/assembly/garage-door/`. |

## Experience and scope

It's the last week of the summer holidays. A kid has a tennis racket, a ball and the garage door at the front of the house. Chalk rings on the door score points. The bedroom windows are just above it. A ball through a window ends the day, and a third smash gets the kid grounded for the rest of the holidays.

The screen is the front of the house, seen from the drive. A ball's height on the screen is how high it strikes the house. A soft shot drops back before it reaches the upper door, so it's safe but can only reach the low rings. A hard shot flies until it meets something, so it can reach the high rings and the brickwork, and the windows above them. Where the ball meets the racket decides which shot it is: the middle of the racket plays soft, and a reach to either end plays hard. Each day the rings climb higher, until dusk ends the day. On Sunday the holidays are over.

### Geometry

The screen's cells are 8 pixels square. Rows and columns count from 0 at the top left.

| Part | Where | Size and behaviour |
|---|---|---|
| Sky and sun | Row 0 | The sun crosses it during the day. |
| Gutter | Row 1 (y 8–15) | Stops the ball. A ball's top never goes above y 16. |
| Windows | Rows 2–4 (y 16–39), columns 2–5, 14–17 and 26–29 | Three windows, each 32 by 24 pixels. A ball that touches one smashes it. |
| Brickwork gaps | Rows 2–4, columns 6–13 and 18–25 | Two gaps of 64 pixels between the windows. The ball passes. |
| Edge strips | Rows 2–4, columns 1 and 30 | 8 pixels of brickwork between the fence and an outer window. The ball passes, but a ball there meets the outer window within about 9 frames. |
| Brickwork | Rows 5–7 (y 40–63), and row 8 beside the door frame | The ball passes, except where a brickwork ring is chalked on row 6. |
| Door frame | Row 8 (y 64–71), columns 8–23 | The cat walks along it. The ball passes when the cat isn't there. |
| Garage door | Rows 9–16 (y 72–135), columns 8–23 | 128 pixels wide. The ball passes, except at rings. Door rows are numbered 1 at the bottom (screen row 16) to 8 at the top (screen row 9). A panel line at y 104 marks how high a soft shot reaches. |
| House wall beside the door | Rows 9–16, columns 1–7 and 24–30 | The ball passes. |
| Fences | Columns 0 and 31 | Stop the ball. The play area is x 8 to 247. |
| Drive | Rows 17–21 (y 136–175) | The kid stands on rows 20–21. The racket's head is the top 4 pixel rows of the kid's sprite, y 160–163. A ball waiting to be served sits with its top at y 156. |
| Kerb | Row 22 (y 176–183) | A ball whose top passes y 176 is a miss. |
| Status line | Row 23 | See Progress. |

Every height the ball reaches is even: it starts at y 156 and moves 2 or 4 pixels at a time, and a contact puts it back where it was.

### Rules

- **The kid.**
  - Moves left and right along the drive, 3 pixels a frame, between the fences. O and P move; opposite keys together cancel.
  - Can always keep up with the ball, whose widest drift is 2 pixels a frame.
- **The ball.**
  - It's 4×4 pixels; its centre is its third pixel from the left. It moves 2 pixels a frame up or down, and 1 or 2 pixels sideways. It never moves straight up or down, so it can't bounce in place.
  - It moves on each axis separately: sideways first, checked for contact, then up or down, checked again. At a fence it turns sideways; at the gutter it turns down.
  - When it touches anything that stops it, it goes back to where it was before that step, then turns. So it never sits inside anything after a contact.
- **The racket's four zones.**
  - The racket acts only on a falling ball. It picks a zone from the ball's centre, clamped to the racket's 16 pixels, so a ball overhanging either end uses the end zone.

    | Zone, left to right | Shot | Sideways | Rises to |
    |---|---|---|---|
    | 1 (pixels 0–3) | Hard | 1 left | until it meets something |
    | 2 (pixels 4–7) | Soft | 2 left | y 104, then falls |
    | 3 (pixels 8–11) | Soft | 2 right | y 104, then falls |
    | 4 (pixels 12–15) | Hard | 1 right | until it meets something |

  - A soft shot's top never goes above y 104. The step that would take it higher stops it at y 104 and turns it down, with a soft pat. So it can reach door rows 1 to 4 and nothing above them. It's shallow, so it spreads wide.
  - A hard shot is steep. It reaches anything above it, including the windows. The racket makes a sharper thock for it.
  - A kid who simply gets under the ball plays soft. A hard shot takes a deliberate reach.
- **Serving.** At the start of each day and after a miss, the kid stands in the middle of the drive with the ball on the racket's centre, and can't walk until it's served. Space serves it as a soft shot, to the right and then to the left, alternating through the day. After three seconds it serves itself. A serve can't be aimed, so the rings need a rally.
- **A miss.** A ball that passes the kerb rolls into the road. The kid fetches it, and two seconds later is back in the middle of the drive, ready to serve. The day's clock keeps running, so a miss costs time.
- **Chalk rings.**
  - Each is a ring 16 pixels wide and 8 high, lined up with the cells: on a door row, or on brickwork row 6 from Thursday.
  - A ball that touches a ring from any side scores it, and the ring is crossed out. The ball goes back to where it was before that step and falls at its current speed, keeping its sideways direction. A crossed-out ring no longer stops the ball.
  - Rings are worth more the higher they are: 10 on door rows 1–2, 20 on rows 3–4, 30 on rows 5–6, 50 on rows 7–8, and 100 on the brickwork. Sunday's gold star, on the brickwork, is worth 250.
  - Rows 5 to 8 and the brickwork can only be reached with a hard shot.
  - Points go straight onto the score.
- **Windows.**
  - A ball that touches a window smashes it. The day ends at once, the day's bonus is lost, and the kid has one smash fewer left. The rings already scored stay scored.
  - A hard shot that rises through a brickwork gap reaches the gutter and comes back down. While it's level with the windows it drifts 24 pixels, and its 4 pixels sweep 28, so a gap of 64 pixels leaves 36 pixels of room to aim.
  - A brickwork ring under a window guards it: hit the ring and the ball comes back; miss it and the ball flies on into the glass.
- **The neighbour's cat.**
  - From Friday the cat walks along the door frame, from one end to the other, then waits out of sight beyond the end for a time the day's timetable sets, and comes back. On Friday it walks 1 pixel every 2 frames; from Saturday, 1 pixel a frame.
  - A ball that touches the cat from any side is swatted: it goes back to where it was before that step. If the cat's own step would overlap the ball, the cat stays where it was instead, and the ball is swatted.
  - A swatted ball falls at 4 pixels a frame and 1 pixel sideways, in the direction it was going, until it meets the racket or the kerb. A ring it touches on the way down is scored, and it keeps falling at 4.
  - The cat yowls and runs off. It touches nothing more until its next walk.
  - So the cat blocks hard shots at the brickwork rings above the door frame, and returns them fast. A swatted ball falls 84 pixels from the frame in 21 frames and drifts 21; the kid can walk 63. So a kid under the ball when the cat yowls always reaches it, and so does a kid who stayed where they played the shot.
- **The day's clock.**
  - It counts only frames played, so a pause stops it. So do the fetch wait and the serve wait.
  - The sun crosses the sky above the roof, 1 pixel every 20 frames. It sets at the same place every day; a longer day starts it further back.
  - In the last fifth of the day the light fades, a row at a time over 22 frames: the house loses its BRIGHT colours, the sky turns from cyan to blue, and a two-note warning plays.
  - When the sun sets, the day ends.
  - Crossing out every ring ends the day early, with a bonus of 1 point for each second of daylight left, counted up on screen.
- **The week.** Seven days, Monday to Sunday, each from a row of a table:

  | Day | New, named on the day's card | Rings | Where | Cat | Length | Ring points |
  |---|---|---|---|---|---|---|
  | Monday | Chalk rings on the door | 6 | door rows 1–2 | — | 90 s | 60 |
  | Tuesday | The rings climb | 7 | up to door row 4 | — | 90 s | 100 |
  | Wednesday | High rings need a hard hit | 8 | up to door row 8 | — | 90 s | 220 |
  | Thursday | Rings on the brickwork | 8 | 2 on the brickwork | — | 90 s | 360 |
  | Friday | The neighbour's cat | 8 | 2 on the brickwork, above the door frame | 1 px every 2 frames | 90 s | 360 |
  | Saturday | The cat's in a hurry | 9 | 3 on the brickwork, above the door frame | 1 px a frame | 80 s | 490 |
  | Sunday | A gold star | 10 | 3 on the brickwork and the star | 1 px a frame | 70 s | 740 |

  Each day's ring positions and cat timetable are set in its own table. The bonus is at most a day's length in seconds, so it never outweighs the rings after Tuesday. It's earned only by crossing out the last ring, so going for the last high ring risks a strike, never points already scored. These numbers are a first guess; the playtest sets them.
- **The end.** Sunday's sunset ends the holidays: "Back to school", with the score and the high score. The third smash ends them early: "Grounded".
- **Score.** The score stops at 999,999 rather than wrapping; a perfect week scores under 3,000.
- **Rules for awkward moments:**
  - **Order within a frame:** the kid moves, then the cat, then the ball's sideways step and its checks, then its up-or-down step and its checks.
  - **Checks for each step, in order:** the fences and gutter, the racket, the cat, the rings, then the windows. The first contact decides the step.
  - **A ring and a window in one step** can't happen: the windows end at y 39, the brickwork rings start at y 48, and the ball is 4 pixels tall.
  - **A ring and sunset in the same frame:** the ring counts, then the day ends at sunset with no bonus.
  - **A ball in flight when the day ends** is erased, and the day's card follows.
  - **H** pauses and unpauses when it's pressed, not while it's held.
  - **A new day** resets the rings, the windows, the cat's place in its timetable and its ran-off flag, the sun, the colours and the dusk warning, the ball's shot and speed, the fetch and serve waits, the serve's next direction, any sound playing, the pause state, the kid's position in the middle of the drive, and the day's points. Each sprite has a flag that says whether it's on the screen, so nothing is erased that isn't drawn. A new game also resets the score, the day and the smashes.
- **Feedback:**
  - The racket makes a thock, sharper for a hard shot. A soft shot pats as it turns. The gutter and fences make a dull tock, and a ring a chalky tick.
  - A smash makes a crash, the window shows the crack, and the day's card says the kid is kept indoors for the rest of the day.
  - The cat yowls when it's hit.
  - The fading light has a two-note warning.
- **Progress:** the status line shows the score (six digits), today's points (four), the day (`MON`), the rings left (two), a window for each smash left, and the high score (six digits): 29 of its 32 characters with the spaces.
- **Failure and retry:**
  - A smash costs the day's bonus and one of three smashes. A miss costs time.
  - A key press after "Back to school" or "Grounded" returns to the title. The high score is kept until the machine is reset.
- **Game flow:** a title screen with the keys and the high score, a card before each day naming what's new, the day, a card after it with the day's points, and the end screen. Pause is H.
- **Content scale:**
  - seven days of authored rings
  - a week should take about ten minutes
- **Finished-game promise:** all seven days with their rings, the brickwork, the cat and the gold star; soft and hard shots; serves, misses and smashes; the clock and the bonus; both endings; the score and high score; sound for every event; and a loading screen on a tape that loads on a fresh machine. Stage 20 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **Masked sprites and colour per sprite.** The ball, kid and cat are drawn with exclusive-or (XOR), and take the colour of the cells they cross. Outer Hull teaches masked sprites and managing colour clash.
  - **More than one ball, and object pools.** Starlings teaches object pools.
  - **Fractional speeds.** Every speed is whole pixels a frame, and the sun steps 1 pixel every 20 frames. Starlings teaches fixed-point motion.
  - **Random numbers.** Serves, rings and the cat's walks come from tables. A fair random generator comes later in the tree.
  - **Endless play.** The week is the game, and every week is the same. A known week rewards mastery, as a set of puzzles does, and Make it yours suggests a day designer for more. The playtest checks that a second week still feels worth playing.
  - **Joysticks, redefinable keys and options.** Outer Hull teaches joystick interfaces and menus.
  - **Music.** Sound for every event, but no tune.
- **Design risks:**
  - **Safe play.** A player could take only soft shots, or let serves run until sunset. Soft shots reach only door rows 1 to 4, worth 10 or 20, and from Wednesday the rest are worth 30 to 250. Waiting forfeits the bonus and every ring left. The playtest checks that safe play scores well below a skilled week.
  - **Unfair windows.** A hard shot drifts 24 pixels while it's level with the windows, against gaps of 64. By the second pass's sums, about 31% of hard shots that reach the window band get through, so a hard shot is a real risk that aim reduces. The scripted sweep below measures it on each day's layout, and the playtest checks that a skilled player can finish a day without a smash.
  - **Readability.** XOR inverts the pixels it crosses. The brickwork's mortar is drawn sparse, and the cells around the windows, gaps and rings are kept plain, so the ball reads where aim matters. The playtest checks it there and at dusk.
  - **The abstraction.** The ball passes over the door's paintwork, which a real door would bounce. The soft and hard shots give the convention a reason: a ball's height on the screen is how high it strikes. The panel line, the art and the day's cards make the rings and windows read as the things that matter.
  - **Flicker.** XOR sprites flicker if they're redrawn while the beam passes. Drawing starts straight after the frame interrupt, from the top of the screen. The three sprites should finish before the beam reaches the picture; the 48K budget measure confirms it.
  - **Dusk's cost.** Rewriting every attribute in one frame takes about half a 48K frame, so the light fades a row a frame instead.

### Nearest authored games

Inspected:
- the published [Brick Bash](../brick-bash/brief.md) course in Spectrum BASIC, which is retiring under the lineup plan
- the published [Volley](../volley/brief.md) course in Spectrum BASIC, also retiring
- the lineup plan's Sinclair BASIC games, among them Gully, a street-cricket game

How they compare:
- **Brick Bash** clears a wall of bricks with a ball and paddle, with three return zones. Garage Door has no wall to clear. The rings are spread out on purpose, soft and hard shots trade safety for reach, and the windows punish an overshoot. A clock ends each day, and a week of authored days ends the game.
- **Volley** returns the ball against a wall with no targets. Garage Door is about aiming.
- **Gully** is a batting game too, in BASIC. It's about where the fielders stand, not about aiming at fixed targets.

Garage Door is a bat-and-ball game. Its ancestor is Atari's [Breakout](https://code198x.com/vault/games/breakout/) (1976), where the bat's position steers the ball. Garage Door keeps that rule. The soft and hard shots, rings, windows, cat, dusk and the holiday week are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - the bitmap's layout in thirds and character rows, and finding the address of any pixel row
  - the 50 Hz frame interrupt, taken over with interrupt mode 2 and a vector table
  - the border colour, as a measuring stick for a frame's work
  - contended memory, only as a rule: code and data stay above address 32768, and the budget is measured on the 48K
  - tape loading, with a loading screen
- **Programming:**
  - sprites drawn with XOR at any pixel position, shifted into place, with a flag for whether each is on the screen
  - a game loop paced by HALT and a frame counter
  - moving on each axis separately, going back on contact, and reversing one axis
  - rectangle overlap for collision, using stored positions, never pixel colours
  - a table of rectangles checked in a loop, for the rings and windows
  - a lookup table in place of arithmetic, for the racket's zones and their shots
  - a ceiling on a moving value, for the soft shot
  - decimal digits for the score, one per byte, with a carry between them
  - a clock that counts frames played, and a slow mover stepped every so many frames
  - a drawing budget: measuring a frame with the border colour, and spreading a big change across frames
  - beeper effects in short slices, one slice per frame, so play goes on while they sound
  - each day as a row of a table
- **Game design:**
  - a choice of shot that trades safety for reach
  - risk and reward by height
  - a hazard that punishes overshooting
  - a clock that makes waiting costly
  - failure that costs a day's bonus, and three strikes for the game
  - a week of authored days, each adding one thing

**Skill tree:** Garage Door introduces `pixel-sprites`, `collision`, `frame-clock`, `drawing-budgets`, `decimal-scores` and `loading-screen`.

**Assumes:**
- [Meet Assembly](../../assembly/meet-assembly.md): registers and memory, screen bytes, keyboard reading, the frame interrupt and debugging with evidence.
- [A sprite the Spectrum can show](../../courses/sprites/brief.md): the sprite bytes for the ball, kid and cat.
- Beeper Sounds, a proposed asset course: the beeper and its effects. Its brief must be agreed before Garage Door's lessons are written. Garage Door adds playing them in slices during a game.

**Worth making on its own?** Yes. It's a complete score-attack game: a week with two endings and a high score to beat. It would be worth making if no later game used what it teaches.

**Reinforced:** calls and the stack, counted loops, compares and branches, and debugging with evidence, all from Meet Assembly. Meet Assembly's clock borrowed the ROM's interrupt; Garage Door takes it over.

**Starting point:** a reader arriving from another Z80 course can start at stage 1, which restates the screen layout and the keyboard, with the sprite and sound bytes supplied.

**Connections that exist:**
- **Spectrum patterns:**
  - [keyboard reading](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/input/keyboard-reading/)
  - [input debounce](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/input/input-debounce/)
  - [bitmap addressing](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/bitmap-addressing/)
  - [attribute writing](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/attribute-writing/)
  - [rectangle overlap](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/rectangle-overlap/)
  - [reflected axis](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/reflected-axis/)
  - [game loop with HALT](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/game-loop-halt/)
  - [decimal format](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/decimal-format/)
  - [numeric display](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/numeric-display/)
  - [game flow](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/game-flow/)
  - [pause clock](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/pause-clock/)
- **Cross-platform patterns:**
  - [escalation as data](https://code198x.com/patterns/cross-platform/framework/escalation-as-data/)
- **Vault:**
  - [Breakout](https://code198x.com/vault/games/breakout/)
  - [ULA](https://code198x.com/vault/hardware/ula/)
  - [Z80](https://code198x.com/vault/hardware/z80/)
  - [Spectrum hardware ports](https://code198x.com/vault/reference/zx-spectrum-hardware-ports/)

**Authoring work, not yet written:**
- a pattern for steering a ball by where it meets the bat, with the shot's reach in the same table
- a pattern for moving on each axis separately against a table of rectangles
- a pattern for beeper effects played in slices across frames

**Neighbouring games:** Meet Assembly comes before. Starlings follows, with dozens of birds in an object pool on fixed-point paths, where Garage Door has one ball moving in whole pixels. Outer Hull then masks its sprites over a detailed backdrop, which Garage Door's XOR avoids.

## Target and tools

- **Runtime hardware:** a 48K Spectrum or any later model: 128K, +2, +2A, +3 or a Pentagon. Keyboard only. O and P move, Space serves, H pauses.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect. It writes the snapshot each stage runs and, in the last stage, the tape.
- **Graphics:** sprite, scenery and loading-screen data are supplied as bytes, with their PNG sources, converted with Build198x's image converter. The sprite course has shown how art becomes bytes.
- **Emulator:** Emu198x-Spectrum, with scripted input and capture runs for evidence. Its 48K model sets the drawing budget; the 128K and Pentagon models check the game runs the same.
- **On the website:** each stage's program runs in the browser player.
- **Build time versus runtime:** sprite shifting is done at runtime; art conversion happens at build time.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the house front, the kid, the ball, the cat, the rings, the crossed-out ring, the gold star, the cracked window, the sun, the font digits and the loading screen, with their PNG sources. The learner may replace any of them, within the budgets below.
- **Look:**
  - The house fills the screen, as the geometry table lays it out.
  - The door is green with white chalk rings and panel lines. The brickwork is red with sparse mortar, the window panes cyan and the drive black.
  - Sprites take the ink of the cells they cross, as many early Spectrum games did. The ball shows white on the door and the drive.
  - At dusk the house loses BRIGHT, and the sky turns from cyan to blue.
  - The look is bright and simple, in the style of the best single-screen Spectrum games of 1982 and 1983. The art is drawn on Garage Door's own art board, original, and checked against well-known games before it's frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | One frame | Erase and redraw of the ball, kid and cat, plus the game's logic, one sound slice and at most one row of dusk. Measured on the 48K with a border-colour stripe. |
  | Sound | Each effect plays one short slice a frame, so play never stops for it. The crash plays after the day ends. |
  | Sprite sizes | Ball 4×4, drawn in an 8×8 cell; kid 16×16; cat 16×8. |
  | Rings | At most ten a day, so the check loop has a fixed worst case. |
- **Sound:** soft and hard thocks, the soft pat, tock, ring, crash, yowl, fading-light warning, day's end and the bonus count. All on the beeper.
- **Accessibility:**
  - Rings, crossed-out rings, the star and windows differ in shape, not only colour.
  - The rings left and the smashes left are shown in the status line.
  - The soft shot's turn is marked by a sound and by the panel line.
  - The fading light warns by sound as well as colour.
  - Nothing flashes the whole screen.
  - The ball stays readable over the brickwork, the rings and at dusk; the playtest checks it.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The front of the house | Recap: the screen bytes and attributes, in a fresh project; drawing scenery from data | Scenery data, draw routine | Capture matches the art; build passes |
| 2 | The ball sits anywhere, to the pixel | Finding a pixel row's address; shifting a sprite into place; drawing with XOR | Ball data, draw routine | Captures at eight X positions show the ball shifted correctly |
| 3 | The ball moves with no trail | Erasing by drawing again with XOR; a flag for whether it's on the screen | Erase-and-redraw | A scripted run leaves the scenery unchanged |
| 4 | The ball moves exactly once a frame | Interrupt mode 2, a vector table and a frame counter, taking over Meet Assembly's borrowed clock | Interrupt setup, HALT loop | Frame-counter readings match frames elapsed in Emu198x |
| 5 | The ball bounces round the screen | Moving on each axis separately; going back on contact and reversing one axis, at the fences, the gutter and the kerb | Bounds | Scripted runs show each bounce; a ball never leaves the play area or sits in a fence |
| 6 | The kid walks the drive | Recap: keyboard reading; opposite keys cancelling; bounds | Kid data, input | Scripted presses move the kid each way, stop them at both fences, and hold them still on opposite keys |
| 7 | The racket returns the ball, and a miss means a new serve | Rectangle overlap from stored positions, only for a falling ball; a serve state; waits counted in frames played | Racket check, serve | Scripted returns bounce; near misses don't; a miss serves again from the middle after 100 frames; serves alternate right and left; a waiting ball serves itself after 150; the kid can't walk while holding the ball |
| 8 | Where the ball meets the racket decides the shot | A table of four zones giving direction and reach, in place of arithmetic; clamping the ball's centre to the racket; a ceiling for the soft shot | Zone table | Scripted hits in each zone and overhanging each end leave at the table's angles; soft shots stop at y 104 and turn |
| 9 | One ring, scored and crossed out | A rectangle on the door; any contact sends the ball down | Ring data, check | Scripted hits from below, the side and above cross the ring out and send the ball down |
| 10 | A day's rings, from a table | A table of rectangles checked in a loop; the first contact decides | Ring table | Scripted runs cross out every ring; a crossed-out ring lets the ball pass |
| 11 | Rings score, by height | Decimal digits with a carry; values from the ring's row | Score, value table | Scripted hits add 10, 20, 30, 50, 100 and 250; digits roll over 9, 99 and 999 correctly |
| 12 | A ball through a window ends the day | A second table of rectangles, checked after the rings | Window table | A scripted hard shot that misses smashes and ends the day; one that meets a brickwork ring under the window scores it and falls, and the window is whole in the frames after |
| 13 | Every event has a sound, and play goes on | The beeper on port 254; effects in slices, one per frame | Sound tables, slice player | Audio captures hold each sound; the frame counter shows no missed frames while they play |
| 14 | The busiest moment runs at full speed without flicker | Measuring a frame with the border colour; drawing from the top straight after the interrupt | Draw order | The border stripe stays inside the frame in the 48K model with the cat, kid, ball, a sound and a dusk row; captures show no torn sprites |
| 15 | The sun crosses the sky, the light fades, and clearing every ring earns a bonus | A clock of frames played; a slow mover stepped every 20 frames; changing attributes a row a frame; a counted-up bonus; a pause that stops every clock | Sun, dusk, bonus, pause | Scripted days end at sunset, and on the last ring with the bonus; a ring at sunset counts with no bonus; a paused minute leaves the sun, the fetch and the serve wait where they were |
| 16 | The cat walks the door frame and swats the ball | A moving obstacle on a timetable; a faster fall until the next racket hit | Cat data, walk table | Scripted hits on the cat from below, the side and above all swat; the cat walking into the ball swats; a swatted ball scores a ring on the way down and keeps falling at 4; a kid at the launch point reaches the swat; the cat leaves and returns on time |
| 17 | A week of seven days, each from a table | Each day as a row of data; resetting everything a day changed | Day table, reset | Scripted runs start each day with its rings, cat and length; a new day after a smash, a swat or a miss matches a fresh start of that day, with no ghost sprites |
| 18 | Back to school, or grounded | Counting smashes; two endings | Smash count, endings | Scripted games end on Sunday's sunset and on the third smash; a smash keeps the rings scored and loses the bonus |
| 19 | Title, pause, day cards, the end screens and the high score | A state for each screen; comparing decimal numbers digit by digit | Game flow, high score | Scripted games pass every state; each card names what's new; a lower score leaves the high score, a higher one replaces it |
| 20 | The game on tape, with a loading screen | A tape with a loading screen and the code; snapshot versus tape | Tape build, loading screen | A fresh tape load on the 48K, 128K and Pentagon models plays a week and starts again. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a racket hit in each zone, at each end, and with the ball overhanging each end
  - soft shots stopping at y 104, after a swat as well as after a serve, and never touching a ring above door row 4
  - a ring hit from below, from the side and from above
  - a crossed-out ring letting the ball pass
  - a hard shot crossing a brickwork gap to the gutter and back without a smash, and one entering an edge strip
  - a smash ending the day with the rings kept and the bonus lost, and the third smash ending the game
  - hits on the cat from each side, the cat walking into the ball, the swat and the cat's return
  - a miss and the next serve from the middle, alternating serves, and the serve that serves itself
  - the last ring with daylight left, a ring at sunset, and a pause holding every clock
- **A sweep of every hard shot:** because nothing is random, a scripted sweep plays a hard shot from every racket position in each direction, on each day's ring layout, and counts the smashes. It measures how risky hard shots are, with evidence, before the playtest.
- **Score:** every ring value, digits rolling over 9, 99, 999 and 9,999, and the bonus count. The high score survives a new game; reset clears it, and the lessons say so.
- **Boundaries:**
  - The kid stops at both fences.
  - The ball never leaves the play area, never sits inside anything after a contact, and never passes through a ring, the cat or the racket between frames.
- **Retry:** a new game from the title clears everything but the high score. A scripted second game matches a first.
- **Drawing budget and flicker:** the border-stripe measure on the 48K model for the busiest moment, and captures checked by eye for torn sprites.
- **Models:** the finished tape loads and plays on the 48K, 128K, +2A and Pentagon models in Emu198x. The frame lengths differ by model, so the day's length is checked on each; a day may run slightly longer on the Pentagon, and the lessons say why.
- **Playtests:**
  - first with Monday to Wednesday, then the whole week, then a second week
  - checking that safe play scores well below a skilled week
  - checking that a player can aim at a chosen ring by Wednesday, including low rings from a rally
  - checking that a skilled player can finish a day without a smash
  - checking that new players play soft by default and find the hard shot when Wednesday's card names it
  - checking that the ball is readable over the brickwork, the rings and at dusk
  - checking that 2 pixels a frame feels quick, not like BASIC
- **Sound and timing:** checked by ear and from audio captures, not screenshots.
- **What would change this design:**
  - If safe play still pays, soft shots reach only door rows 1 and 2.
  - If hard shots smash too often, the windows shrink to two rows.
  - If the swat can't be returned, the cat sends the ball down at 2 pixels a frame instead, and only blocks.
  - If a second week feels flat, the game gains a second, harder week of authored days.
- **Patterns to extract:** steering by where the ball meets the bat, moving on each axis separately against a table of rectangles, and beeper effects in slices.

## Make it yours

Ideas to build after the finished game, on your own ([charter](../../../../PROJECT.md#what-makes-a-finished-game)).

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| Practice | Choose any day from the title, to learn its rings | Game flow, the day table | Nothing missing |
| Spin | A kid walking as they hit adds a pixel of sideways speed, for finer aim | The zone table, the kid's movement | Nothing missing |
| Two players | Players take turns day by day, each with their own score and smashes | Game flow, decimal scores, resetting a day | Nothing missing |
| A day designer | Chalk your own rings with the keys, then play the day | Keyboard reading, the ring table, drawing with XOR | An on-machine editor, taught later in the assembly track |
| A title tune | A tune on the title screen | The beeper, effects in slices | A beeper title tune, taught in the Beeper Sounds course |
| A joystick | Play with a Kempston joystick | Keyboard reading as a model for another input | Joystick interfaces, taught later in the assembly track |

## Answers to the stress passes

The first pass attacked the first draft; the second checked the revision and found new holes (N1–N9). Both are recorded in the [stress report](design-stress-2026-12-04.md).

| Finding | Answer |
|---|---|
| B1. Every miss flies into the windows, and height doesn't set the risk | Soft and hard shots. A soft shot's top never goes above y 104; only hard shots reach the windows. |
| B2. The window band can't be crossed | Windows three rows tall, set high, with gaps of 64 pixels. A hard shot drifts 24 pixels while level with them and sweeps 28. The geometry table gives every size, including the edge strips. |
| B3. Serve, drop, serve | Serves leave from the middle of the drive, alternating right and left, as soft shots. A serve can't be aimed. |
| BL1. Holding the serve until sunset | The ball serves itself after three seconds. Waiting forfeits the bonus and the rings left. |
| BL2. Ring hits that keep the ball rising | Any ring contact sends the ball down. The axis rule is taught at the fences and gutter. |
| BL3. A bounce that leaves the ball inside a window | A contact moves the ball back before it turns, and a ring and a window can't be touched in one step. |
| BL4. The bonus outweighs the rings | 1 point a second. The week table shows each day's ring points. |
| BL5. A week whose curve dips | Wednesday brings hard shots, the cat arrives on Friday to block brickwork rings above the door frame, and Sunday brings the gold star. |
| BL6. The same week every time | Accepted as a choice: the week is the game, and mastery of it is the challenge. Make it yours suggests a day designer, and the playtest checks a second week. |
| M1. Missing geometry | The geometry table. |
| M2. The racket's ends | The zone comes from the ball's centre, its third pixel, clamped to the racket. |
| M3. The serve | Serving rules: where, which way, when, and that the kid can't walk while holding the ball. The racket acts only on a falling ball. |
| M4. The cat's contacts and the swat | Any contact swats, including the cat walking into the ball, when the cat stays put. A swat falls at 4 pixels a frame, through any ring it meets. Reach is worked out from the frame and the launch point. |
| M5. What a new day resets | The full list, with an on-screen flag for each sprite. |
| M6. Pause | Every clock counts frames played; H acts when pressed. |
| M7. Sound against the frame budget | Effects play a slice each frame. |
| M8. The brickwork's tock | The tock belongs to the gutter and fences; the brickwork never stops the ball. |
| M9. Readability where aim matters | Sparse mortar and plain cells around the windows, gaps and rings. The playtest checks it. |
| M10. The status line's digits | Each field's width is given: 29 characters. |
| N1. The holiday never ends | One week; Sunday's sunset ends the game, or the third smash first. |
| N2. The natural return is the risky shot | Hard shots moved to the racket's ends; the middle plays soft. |
| N3. The soft ceiling leaks at odd heights | The swat falls at 4, so every height is even, and the soft turn is a ceiling, tested after a swat. |
| N4. Waiting is free late in a day | A smash costs the bonus and a strike, not the rings scored. The bonus comes only with the last ring, so going for it risks a strike and nothing already won. |
| N5. The soft turn has no cue | A soft pat, and a panel line at y 104. |
| N6. The cat only guards rings above the door | Cat days put their brickwork rings above the door frame. Every brickwork ring is worth 100. |
| N7. The serve wait is underspecified | The kid can't walk while holding the ball, and the wait counts frames played. |
| N8. A check that can't fail | The impossible case is stated as impossible, and stage 12 tests a ring guarding a window instead. |
| N9. The sun's speed | 1 pixel every 20 frames; the day's length sets where it starts. |
