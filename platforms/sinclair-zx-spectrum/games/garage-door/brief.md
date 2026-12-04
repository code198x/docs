# Garage Door — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Proposal, 4 December 2026, for the owner's agreement. The owner agreed the game as the first new assembly game under the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md); this brief works out its rules. A [design stress pass](design-stress-2026-12-04.md) followed the first draft, and this brief answers every finding (see [Answers to the stress pass](#answers-to-the-stress-pass)). |
| **System / track** | ZX Spectrum / Z80 assembly (PasmoNext syntax) |
| **Position** | The first game after Meet Assembly, on the assembly track's core path. Starlings follows. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model: 128K, +2, +2A, +3 and the Pentagon. Keyboard. Loads from tape. |
| **Implementation state** | Nothing built. Source will live in code-samples under `sinclair-zx-spectrum/assembly/garage-door/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/assembly/garage-door/`. |

## Experience and scope

It's the summer holidays. A kid has a tennis racket, a ball and the garage door at the front of the house. Chalk rings on the door score points. The bedroom windows are just above it. A ball through a window ends the day, and three smashes get the kid grounded for the rest of the holiday.

The screen is the front of the house, seen from the drive. A ball's height on the screen is how high it strikes the house. A soft shot drops back before it reaches the upper door, so it's safe but can only reach the low rings. A hard shot flies until it meets something, so it can reach the high rings and the brickwork, and the windows above them. Where the ball meets the racket decides which shot it is and which way it goes. Each day the rings climb higher, until dusk ends the day.

### Geometry

The screen's cells are 8 pixels square. Rows and columns count from 0 at the top left.

| Part | Where | Size and behaviour |
|---|---|---|
| Sky and sun | Row 0 | The sun crosses it during the day. |
| Gutter | Row 1 (y 8–15) | Stops the ball. A ball's top never goes above y 16. |
| Windows | Rows 2–4 (y 16–39), columns 2–5, 14–17 and 26–29 | Three windows, each 32 by 24 pixels. A ball that touches one smashes it. |
| Brickwork gaps | Rows 2–4, columns 6–13 and 18–25 | Two gaps of 64 pixels between the windows. The ball passes. |
| Brickwork | Rows 5–7 (y 40–63) | The ball passes, except where a brickwork ring is chalked on row 6. |
| Door frame | Row 8 (y 64–71), columns 8–23 | The cat walks along it. The ball passes when the cat isn't there. |
| Garage door | Rows 9–16 (y 72–135), columns 8–23 | 128 pixels wide. The ball passes, except at rings. Door rows are numbered 1 at the bottom (screen row 16) to 8 at the top (screen row 9). |
| House wall beside the door | Rows 9–16, columns 1–7 and 24–30 | The ball passes. |
| Fences | Columns 0 and 31 | Stop the ball. The play area is x 8 to 247. |
| Drive | Rows 17–21 (y 136–175) | The kid stands on rows 20–21. The racket's head is the top 4 pixel rows of the kid's sprite, y 160–163. |
| Kerb | Row 22 (y 176–183) | A ball whose top passes y 176 is a miss. |
| Status line | Row 23 | See Progress. |

### Rules

- **The kid.**
  - Moves left and right along the drive, 3 pixels a frame, between the fences. O and P move; opposite keys together cancel.
  - Can always keep up with the ball, whose widest drift is 2 pixels a frame.
- **The ball.**
  - It's 4×4 pixels. It moves 2 pixels a frame up or down, and 1 or 2 pixels sideways. It never moves straight up or down, so it can't bounce in place.
  - It moves on each axis separately: sideways first, checked for contact, then up or down, checked again. At a fence it turns sideways; at the gutter it turns down.
  - When it touches anything that stops it, it goes back to where it was before that step, then turns. So it never sits inside anything after a contact.
- **The racket's four zones.**
  - The racket acts only on a falling ball. It picks a zone from the ball's centre, clamped to the racket's 16 pixels, so a ball overhanging either end uses the end zone.

    | Zone, left to right | Shot | Sideways | Rises to |
    |---|---|---|---|
    | 1 (pixels 0–3) | Soft | 2 left | y 104, then falls |
    | 2 (pixels 4–7) | Hard | 1 left | until it meets something |
    | 3 (pixels 8–11) | Hard | 1 right | until it meets something |
    | 4 (pixels 12–15) | Soft | 2 right | y 104, then falls |

  - A soft shot turns down when its top reaches y 104, so it can reach door rows 1 to 4 and nothing above them. It's shallow, so it spreads wide.
  - A hard shot is steep. It reaches anything above it, including the windows.
- **Serving.** The ball waits on the racket's centre and moves with the kid. Space serves it as a soft shot, towards the side the kid last walked, or to the right at the start of a day. After three seconds it serves itself. So a serve can only reach the low rings.
- **A miss.** A ball that passes the kerb rolls into the road. The kid fetches it, and the next serve is ready on the racket after two seconds, wherever the kid stands. The kid can walk during the fetch. The day's clock keeps running, so a miss costs time.
- **Chalk rings.**
  - Each is a ring 16 pixels wide and 8 high, lined up with the cells: on a door row, or on brickwork row 6 from Thursday.
  - A ball that touches a ring from any side scores it, and the ring is crossed out. The ball goes back to where it was before that step and falls, keeping its sideways direction. A crossed-out ring no longer stops the ball.
  - Rings are worth more the higher they are: 10 on door rows 1–2, 20 on rows 3–4, 30 on rows 5–6, 50 on rows 7–8, and 100 on the brickwork.
  - Rows 5 to 8 and the brickwork can only be reached with a hard shot.
- **Windows.**
  - A ball that touches a window smashes it. The day ends at once, its points are lost, and the kid has one smash fewer left.
  - A hard shot that rises through a brickwork gap reaches the gutter and comes back down. While any part of it is level with the windows, it drifts 27 pixels at most, so a gap of 64 pixels leaves 37 pixels of room to aim.
  - A brickwork ring under a window is worth the most and guards that window: hit it and the ball comes back; miss it and the ball flies on into the glass.
- **The neighbour's cat.**
  - From Friday the cat walks along the door frame, from one side to the other, then waits out of sight and comes back, on a timetable set by the day. On Friday it walks 1 pixel every 2 frames; from Saturday, 1 pixel a frame.
  - A ball that touches the cat from any side, or that the cat walks into, is swatted. The ball goes back to where it was before that step and falls at 3 pixels a frame and 1 pixel sideways, in the direction it was going, until it meets the racket or the kerb.
  - The cat yowls and runs off. It touches nothing more until its next walk.
  - So the cat blocks hard shots at the brickwork rings, and returns them fast. A kid standing under the ball when the cat yowls can always reach it.
- **The day's clock.**
  - It counts only frames played, so a pause stops it.
  - The sun crosses the sky above the roof. In the last fifth of the day the light fades: the house loses its BRIGHT colours, the sky turns from cyan to blue, and a two-note warning plays.
  - When the sun sets, the day ends and its points are kept.
  - Crossing out every ring ends the day early, with a bonus of 1 point for each second of daylight left, counted up on screen.
- **The week.** Seven days, Monday to Sunday, each from a row of a table:

  | Day | New, named on the day's card | Rings | Highest | Cat | Day length |
  |---|---|---|---|---|---|
  | Monday | Chalk rings on the door | 6 | door row 2 | — | 90 s |
  | Tuesday | The rings climb | 7 | door row 4 | — | 90 s |
  | Wednesday | High rings need a hard hit | 8 | door row 8 | — | 90 s |
  | Thursday | Rings on the brickwork | 8 | 2 on brickwork | — | 90 s |
  | Friday | The neighbour's cat | 8 | 2 on brickwork | 1 px every 2 frames | 90 s |
  | Saturday | The cat's in a hurry | 9 | 3 on brickwork | 1 px a frame | 80 s |
  | Sunday | Everything, on the shortest day | 10 | 4 on brickwork | 1 px a frame | 70 s |

  Each day's ring positions and cat timetable are set in its own table. These numbers are a first guess; the playtest sets them.
- **The holiday goes on.** After Sunday a new week starts, with every position mirrored left to right and each day 10 seconds shorter, down to a floor of 50 seconds. The holiday ends when the kid is grounded after the third smash.
- **Score.** Each day's points are held apart from the score and added to it when the day ends without a smash. The score stops at 999,999 rather than wrapping.
- **Rules for awkward moments:**
  - **Order within a frame:** the kid moves, then the cat, then the ball's sideways step and its checks, then its up-or-down step and its checks.
  - **Checks for each step, in order:** the fences and gutter, the racket, the cat, the rings, then the windows. The first contact decides the step. Because the ball goes back before it turns, a ball that touches a ring and a window in the same step scores the ring and falls, and the window survives, in that frame and every frame after.
  - **A ring and sunset in the same frame:** the ring counts, then the day ends at sunset with no bonus.
  - **The last ring and a smash** can't happen in the same frame, because the ring sends the ball back first.
  - **A ball in flight when the day ends** is erased, and the day's card follows.
  - **H** pauses and unpauses when it's pressed, not while it's held.
  - **A new day** resets the rings, the windows, the cat's place in its timetable and its ran-off flag, the sun, the colours, the swat speed, the fetch timer, the serve wait, any sound playing, the pause state, the kid's position at the middle of the drive, and the day's points. Each sprite has a flag that says whether it's on the screen, so nothing is erased that isn't drawn. A new game also resets the score, the day, the week and the smashes.
- **Feedback:**
  - The racket makes a thock, higher for a hard shot. The gutter and fences make a dull tock, and a ring a chalky tick.
  - A smash makes a crash, the window shows the crack, and the day's card says the kid is kept indoors for the rest of the day.
  - The cat yowls when it's hit.
  - The fading light has a two-note warning.
- **Progress:** the status line shows the score (six digits), today's points (four), the day and week (`MON 1`), the rings left (two), a window for each smash left, and the high score (six digits).
- **Failure and retry:**
  - A smash costs the day's points and one of three smashes. A miss costs time.
  - The third smash ends the game. A key press returns to the title. The high score is kept until the machine is reset.
- **Game flow:** a title screen with the keys and the high score, a card before each day naming what's new, the day, a card after it with the day's points, and a grounded screen at the end. Pause is H.
- **Content scale:**
  - seven days of authored rings, mirrored on alternate weeks
  - a first week should take about ten minutes
- **Finished-game promise:** all seven days with their rings, the brickwork and the cat; soft and hard shots; serves, misses and smashes; the clock and the bonus; later weeks; the score and high score; sound for every event; and a loading screen on a tape that loads on a fresh machine. Stage 20 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **Masked sprites and colour per sprite.** The ball, kid and cat are drawn with exclusive-or (XOR), and take the colour of the cells they cross. Outer Hull teaches masked sprites and managing colour clash.
  - **More than one ball, and object pools.** Starlings teaches object pools.
  - **Fractional speeds.** Every speed is whole pixels a frame. Starlings teaches fixed-point motion.
  - **Random numbers.** Serves, rings and the cat's walks come from tables. Later weeks vary by mirroring, not chance. A fair random generator comes later in the tree.
  - **Joysticks, redefinable keys and options.** Outer Hull teaches joystick interfaces and menus.
  - **Music.** Sound for every event, but no tune.
- **Design risks:**
  - **Safe play.** A player could take only soft shots and wait for sunset. Soft shots reach only door rows 1 to 4, worth 10 or 20. From Wednesday the rest are worth 30 to 100, and the bonus needs every ring. The playtest checks that safe play scores well below a skilled week.
  - **Serve and drop.** A serve is aimed by where the kid stands, so a player could serve at a ring and let every return go. A serve is always soft, so it reaches only the low rings, and each drop costs two seconds of fetching. The high rings need a rally.
  - **Unfair windows.** The windows are short and set high, so a hard shot through a gap drifts 27 pixels while it's level with them, against a gap of 64. The scripted sweep below counts the smashes from every serve and return position, and the playtest checks that a skilled player can finish a day without one.
  - **The cat's swat.** A swatted ball falls 84 pixels from the door frame to the racket in 28 frames, drifting 28 pixels. A kid under the ball when the cat yowls has 84 pixels of reach for 28 pixels of drift.
  - **Readability.** XOR inverts the pixels it crosses. The brickwork's mortar is drawn sparse, and the cells around the windows, gaps and rings are kept plain, so the ball reads where aim matters. The playtest checks it there and at dusk.
  - **The abstraction.** The ball passes over the door's paintwork, which a real door would bounce. The soft and hard shots give the convention a reason: a ball's height on the screen is how high it strikes. The art and the day's cards make the rings and windows read as the things that matter.
  - **Flicker.** XOR sprites flicker if they're redrawn while the beam passes. Drawing starts straight after the frame interrupt, from the top of the screen. The three sprites should finish before the beam reaches the picture; the 48K budget measure confirms it.

### Nearest authored games

Inspected:
- the published [Brick Bash](../brick-bash/brief.md) course in Spectrum BASIC, which is retiring under the lineup plan
- the published [Volley](../volley/brief.md) course in Spectrum BASIC, also retiring
- the lineup plan's Sinclair BASIC games, among them Gully, a street-cricket game

How they compare:
- **Brick Bash** clears a wall of bricks with a ball and paddle, with three return zones. Garage Door has no wall to clear. The rings are spread out on purpose, soft and hard shots trade safety for reach, and the windows punish an overshoot. A clock ends each day, and a week of authored days repeats mirrored.
- **Volley** returns the ball against a wall with no targets. Garage Door is about aiming.
- **Gully** is a batting game too, in BASIC. It's about where the fielders stand, not about aiming at fixed targets.

Garage Door is a bat-and-ball game. Its ancestor is Atari's [Breakout](https://code198x.com/vault/games/breakout/) (1976), where the bat's position steers the ball. Garage Door keeps that rule. The soft and hard shots, rings, windows, cat, dusk and the holiday are original.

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
  - decimal digits for the score, one per byte, with a carry between them
  - a clock that counts frames played
  - a drawing budget: measuring a frame with the border colour
  - beeper effects in short slices, one slice per frame, so play goes on while they sound
  - each day as a row of a table, and mirroring a table for a later week
- **Game design:**
  - a choice of shot that trades safety for reach
  - risk and reward by height
  - a hazard that punishes overshooting
  - a clock that makes waiting costly
  - failure that costs a day's points, and three strikes for the game
  - a week of authored days, each adding one thing, then repeating harder

**Skill tree:** Garage Door introduces `pixel-sprites`, `collision`, `frame-clock`, `drawing-budgets`, `decimal-scores` and `loading-screen`.

**Assumes:**
- [Meet Assembly](../../assembly/meet-assembly.md): registers and memory, screen bytes, keyboard reading, the frame interrupt and debugging with evidence.
- [A sprite the Spectrum can show](../../courses/sprites/brief.md): the sprite bytes for the ball, kid and cat.
- Beeper Sounds, a proposed asset course: the beeper and its effects. Its brief must be agreed before Garage Door's lessons are written. Garage Door adds playing them in slices during a game.

**Worth making on its own?** Yes. It's a complete score-attack game that goes on until the third smash, with a high score to beat. It would be worth making if no later game used what it teaches.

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

- **Supplied assets:** the lessons supply the house front, the kid, the ball, the cat, the rings, the crossed-out ring, the cracked window, the sun, the font digits and the loading screen, with their PNG sources. The learner may replace any of them, within the budgets below.
- **Look:**
  - The house fills the screen, as the geometry table lays it out.
  - The door is green with white chalk rings. The brickwork is red with sparse mortar, the window panes cyan and the drive black.
  - Sprites take the ink of the cells they cross, as many early Spectrum games did. The ball shows white on the door and the drive.
  - At dusk the house loses BRIGHT, and the sky turns from cyan to blue.
  - The look is bright and simple, in the style of the best single-screen Spectrum games of 1982 and 1983. The art is drawn on Garage Door's own art board, original, and checked against well-known games before it's frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | One frame | Erase and redraw of the ball, kid and cat, plus the game's logic and one sound slice. Measured on the 48K with a border-colour stripe. |
  | Sound | Each effect plays one short slice a frame, so play never stops for it. The crash plays after the day ends. |
  | Sprite sizes | Ball 4×4, drawn in an 8×8 cell; kid 16×16; cat 16×8. |
  | Rings | At most ten a day, so the check loop has a fixed worst case. |
- **Sound:** soft and hard thocks, tock, ring, crash, yowl, fading-light warning, day's end and the bonus count. All on the beeper.
- **Accessibility:**
  - Rings, crossed-out rings and windows differ in shape, not only colour.
  - The rings left and the smashes left are shown in the status line.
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
| 7 | The racket returns the ball, and a miss means a new serve | Rectangle overlap from stored positions, only for a falling ball; a serve state; a two-second wait read from the frame counter | Racket check, serve | Scripted returns bounce; near misses don't; a miss serves again after 100 frames; a waiting ball serves itself after 150 |
| 8 | Where the ball meets the racket decides the shot | A table of four zones giving direction and reach, in place of arithmetic; clamping the ball's centre to the racket | Zone table | Scripted hits in each zone and overhanging each end leave at the table's angles; soft shots turn at y 104 |
| 9 | One ring, scored and crossed out | A rectangle on the door; any contact sends the ball down | Ring data, check | Scripted hits from below and from the side cross the ring out and send the ball down |
| 10 | A day's rings, from a table | A table of rectangles checked in a loop; the first contact decides | Ring table | Scripted runs cross out every ring; a crossed-out ring lets the ball pass |
| 11 | Rings score, by height | Decimal digits with a carry; values from the ring's row; today's points held apart | Score, value table | Scripted hits add 10, 20, 30, 50 and 100; digits roll over 9, 99 and 999 correctly |
| 12 | A ball through a window ends the day | A second table of rectangles, checked after the rings | Window table | A scripted smash ends the day and drops today's points; a ring and window in one step scores the ring, and the window survives the next frame too |
| 13 | Every event has a sound, and play goes on | The beeper on port 254; effects in slices, one per frame | Sound tables, slice player | Audio captures hold each sound; the frame counter shows no missed frames while they play |
| 14 | The busiest moment runs at full speed without flicker | Measuring a frame with the border colour; drawing from the top straight after the interrupt | Draw order | The border stripe stays inside the frame in the 48K model with the cat, kid, ball and a sound; captures show no torn sprites |
| 15 | The sun crosses the sky, the light fades, and clearing every ring earns a bonus | A clock of frames played; changing attributes without touching pixels; a counted-up bonus; a pause that stops the clock | Sun, dusk, bonus, pause | Scripted days end at sunset with points kept, and on the last ring with the bonus; a ring at sunset counts with no bonus; a paused minute leaves the sun where it was |
| 16 | The cat walks the door frame and swats the ball | A moving obstacle on a timetable; a faster fall until the next racket hit | Cat data, walk table | Scripted hits on the cat from below, the side and above all swat; the cat walking into the ball swats; the cat leaves and returns on time |
| 17 | A week of seven days, each from a table | Each day as a row of data; resetting everything a day changed | Day table, reset | Scripted runs start each day with its rings, cat and length; a new day after a smash, a swat or a miss matches a fresh start of that day, with no ghost sprites |
| 18 | Three smashes and the kid is grounded; later weeks mirror the first | Mirroring a table's positions; a shorter day with a floor | Smash count, mirroring | Scripted games end on the third smash; week 2's rings mirror week 1's; days shorten to 50 seconds and no further |
| 19 | Title, pause, day cards, the grounded screen and the high score | A state for each screen; comparing decimal numbers digit by digit | Game flow, high score | Scripted games pass every state; each card names what's new; a lower score leaves the high score, a higher one replaces it |
| 20 | The game on tape, with a loading screen | A tape with a loading screen and the code; snapshot versus tape | Tape build, loading screen | A fresh tape load on the 48K, 128K and Pentagon models plays to grounded and starts again. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a racket hit in each zone, at each end, and with the ball overhanging each end
  - soft shots turning at y 104 and never touching a ring above door row 4
  - a ring hit from below, from the side and from above
  - a ring and a window in the same step, and the frame after
  - a crossed-out ring letting the ball pass
  - a hard shot crossing a brickwork gap to the gutter and back without a smash
  - a smash ending the day and dropping today's points, and the third smash ending the game
  - hits on the cat from each side, the cat walking into the ball, the swat and the cat's return
  - a miss and the next serve, serving left and right, and the serve that serves itself
  - the last ring with daylight left, a ring at sunset, and a pause holding the clock
- **A sweep of every shot:** because nothing is random, a scripted sweep plays a hard shot from every racket position in each direction, on each day's ring layout, and counts the smashes. It settles whether the windows are fair, with evidence, before the playtest.
- **Score:** every ring value, digits rolling over 9, 99, 999 and 9,999, the bonus count, and the score stopping at 999,999. The high score survives a new game; reset clears it, and the lessons say so.
- **Boundaries:**
  - The kid stops at both fences.
  - The ball never leaves the play area, never sits inside anything after a contact, and never passes through a ring, the cat or the racket between frames.
- **Retry:** a new game from the title clears everything but the high score. A scripted second game matches a first.
- **Drawing budget and flicker:** the border-stripe measure on the 48K model for the busiest moment, and captures checked by eye for torn sprites.
- **Models:** the finished tape loads and plays on the 48K, 128K, +2A and Pentagon models in Emu198x. The frame lengths differ by model, so the day's length is checked on each; a day may run slightly longer on the Pentagon, and the lessons say why.
- **Playtests:**
  - first with Monday to Wednesday, then the whole week, then into week 2
  - checking that safe play scores well below a skilled week
  - checking that a player can aim at a chosen ring by Wednesday
  - checking that a skilled player can finish a day without a smash
  - checking that a swatted ball can be returned by a kid under it
  - checking that the ball is readable over the brickwork, the rings and at dusk
  - checking that 2 pixels a frame feels quick, not like BASIC
- **Sound and timing:** checked by ear and from audio captures, not screenshots.
- **What would change this design:**
  - If safe play still pays, soft shots reach only door rows 1 and 2.
  - If the windows feel unfair, the windows shrink to two rows.
  - If the swat can't be returned, the cat sends the ball down at 2 pixels a frame instead, and only blocks.
  - If later weeks feel the same, the cat walks in the opposite direction on mirrored weeks too.
- **Patterns to extract:** steering by where the ball meets the bat, moving on each axis separately against a table of rectangles, and beeper effects in slices.

## Answers to the stress pass

| Finding | Answer |
|---|---|
| B1. Every miss flies into the windows, and height doesn't set the risk | Soft and hard shots. Soft shots fall back before the upper door; only hard shots reach the windows. |
| B2. The window band can't be crossed | Windows are three rows tall, set high, with gaps of 64 pixels. A hard shot drifts 27 pixels while level with them. The geometry table gives every size. |
| B3. Serve, drop, serve | A serve is always soft, so it reaches only the low rings. |
| BL1. Holding the serve until sunset | The ball serves itself after three seconds. |
| BL2. Ring hits that keep the ball rising | Any ring contact sends the ball down. The axis rule is taught at the fences and gutter. |
| BL3. A bounce that leaves the ball inside a window | A contact moves the ball back before it turns. Stage 12 checks the frame after. |
| BL4. The bonus outweighs the rings | 1 point a second. |
| BL5. A week whose curve dips | The cat arrives on Friday, after the brickwork rings it can block. Wednesday brings hard-hit rings. Sunday brings everything on the shortest day. |
| BL6. The same week every time | The holiday goes on: later weeks mirror the first, with shorter days, until the third smash. |
| M1. Missing geometry | The geometry table. |
| M2. The racket's ends | The zone comes from the ball's centre, clamped to the racket. |
| M3. The serve | The rules for serving and missing say where the ball waits, how it serves, and when the kid can move. The racket acts only on a falling ball. |
| M4. The cat's contacts and the swat | Any contact swats; the cat walking into the ball counts. Speeds are given. The reach check is restated. |
| M5. What a new day resets | The full list, with an on-screen flag for each sprite. |
| M6. Pause | The clock counts frames played; H acts when pressed. |
| M7. Sound against the frame budget | Effects play a slice each frame. |
| M8. The brickwork's tock | The tock belongs to the gutter and fences; the brickwork never stops the ball. |
| M9. Readability where aim matters | Sparse mortar and plain cells around the windows, gaps and rings. The playtest checks it. |
| M10. The status line's digits | Each field's width is given. |
