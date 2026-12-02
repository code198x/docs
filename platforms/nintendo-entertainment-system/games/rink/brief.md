# Rink — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026. The owner chose the concept from three. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding it raised. The owner moved region adaptation earlier the same day: Pop-up detects the region, and Rink adds speed constants for each region. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | After [Orchard](../orchard/brief.md) and before [Fresh Coat](../fresh-coat/brief.md). It stands on its own; the [skill tree](../../curriculum.md) recommends the order. |
| **Target** | NES, Famicom or a Dendy-style clone, NTSC or 50 Hz (detected at start-up); one or two standard controllers; NROM cartridge (32 KB program, 8 KB tile data) |
| **Implementation state** | Nothing built. Source will live in code-samples under `nintendo-entertainment-system/assembly/rink/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/rink/`. |

## Experience and scope

A skater glides on a frozen pond and carves through numbered gates in order before the clock runs out. Ice keeps its momentum. Pushing the D-pad builds speed slowly, letting go coasts a long way, and B digs the blades in to brake with a spray of ice. The skill is choosing a line you can hold at speed: wide enough to make the next gate, tight enough to beat the clock.

Moment to moment, the player steers and judges when to brake. Across a course, they plan the line through every gate. Across the game, medal times pull them back to courses they've already finished.

- **Courses:**
  - ten courses, each a layout of gates on the same pond
  - the next gate's flags are raised, and the rest are lowered, so the route reads at a glance
  - gates are horizontal or vertical, and a gate counts when the skater's centre crosses the line between its posts, in either direction
- **The clock:**
  - each course has a time limit
  - finishing earns bronze, silver or gold by time, and the best time on each course is kept until the console is switched off
  - time left over becomes score in the championship
- **The bank:**
  - the pond's edge is a snowbank
  - meeting it slowly bounces the skater back gently
  - meeting it fast is a tumble: the skater falls, slides, and gets up, which costs time
  - what counts is the speed straight into the bank, tested on each axis, so gliding along it is safe and a corner tumbles if either speed is too high
- **Hazards:**
  - **Snowball throwers** stand on the bank from course 3. Each winds up visibly, then throws straight across the ice, never faster than a skater is wide. A hit is a tumble. Throwers stand where gliding along the bank would otherwise be the easy route.
  - **A goose** wanders the ice from course 5. Its random wandering is seeded by the course number, so it takes the same path on every attempt and medal times reward skating, not luck. It stays out of the gates. Skating into it is a tumble, and the goose flaps off honking.
  - **After getting up,** the skater has a short grace period: no hits, and no tumble at the bank.
- **Score:** gold-medal stars and leftover time on every course, and a championship high score.
- **Modes**, chosen on the title screen:
  - **Practice:** any course already reached, for medals.
  - **Championship:** all ten courses in order, with three retries for the whole run. Running out of time or tumbling three times on one course costs a retry.
  - **Race:** two players on the pond at once, on the same course, from fixed starting places apart. The first through every gate wins. If the clock runs out first, the skater through more gates wins, and equal gates is a draw. Skaters who meet bounce apart and never tumble each other.
- **Feedback:**
  - the blades' swish quickens with speed
  - braking sprays ice and scrapes
  - a gate chimes, and its flags drop
  - the clock ticks in its last five seconds
  - a tumble has a thump and a skid
  - a gold medal plays a short phrase
- **Failure and retry:**
  - Practice retries a course instantly with Start.
  - The championship ends when its retries run out and shows the score.
- **First course:** its opening message names B as the brake.
- **Content scale:** ten courses. A clean championship run takes about ten minutes. Gold times are set for practised play.
- **Finished-game promise:** the title screen, all three modes, ten courses, medals and best times, both hazards, animation for every action, and sound. Stage 23 of the sequence fulfils it.
- **Extensions after the promise:**
  - drawing your own skater
  - drawing your own pond
  - designing your own course
- **Deliberate exclusions:**
  - **Tile collision.** The bank is the screen's rectangle, and gates are lines between two points. Game 4 teaches collision against the nametable.
  - **Jumping.** Game 4 teaches it.
  - **Snowballs aimed at the skater.** They fly straight across. Aiming at a moving target is a later technique.
  - **Different medal times by region.** Speed constants for each region make the game play the same at 50 and 60 Hz, so one set of medal times holds everywhere.
- **Design risks:**
  - **Momentum that feels like mud or soap.** Acceleration, friction and braking are tuned in the first playtest, before any course is designed.
  - **Gates missed at speed.** A fast skater could jump past a narrow gate between frames. Crossing is tested on the line, not by overlap, so speed can't skip it.
  - **Gliding round the edge.** Running along the bank never tumbles, so it could become the safe route everywhere. Snowball throwers stand on the bank, and gates sit away from it.
  - **Sprite limits.** Two skaters, the goose and a snowball can share a row. Skaters are two sprites wide, the goose two, and a snowball one, so a row holds at most seven.
  - **Sprite tiles.** Only stroking, coasting and braking have five facings. The tumble, getting up and the twirl are drawn once, facing the viewer. The lessons show where frames share tiles, so a learner's own skater fits.

### Nearest authored games

Inspected:
- the brief for [Drift](../../../sinclair-zx-spectrum/games/drift/brief.md) on the Spectrum
- the [Orchard brief](../orchard/brief.md)
- the [Dash brief](../dash/brief.md)

How they compare:
- **Drift** shares momentum, but in space with no drag, ending in one slow docking. Rink has friction and braking, a course through gates against a clock, hazards, and a race. Its subject is carrying speed, not killing it.
- **Orchard** moves at whole pixels with no momentum.
- **Dash, rebuilt** uses the same arithmetic for running, with acceleration and skids. In Rink, momentum is the whole game.

Rink belongs to the time-trial and skating genres. Its pond, gates, throwers and goose are original.

## Learning and connections

**Introduced:**
- **Programming:**
  - fixed-point numbers: a position and a speed with a fraction, in two bytes each
  - signed numbers: velocities that run negative, and why two's complement makes adding them the same as adding positive ones
  - acceleration, friction and braking, and a top speed with a table for the diagonals
  - crossing a line: which side of the gate the skater was on last frame, and which side now
  - speed constants for each region: why Pop-up's catch-up update judders smooth movement, and how scaling acceleration, friction and speeds for 50 Hz keeps it smooth
- **Hardware:**
  - a character built from six sprites placed by an offset table, and moved as one
  - flipping sprites horizontally, so five drawn facings cover eight directions
  - animation: frames from a table, timed by speed
- **Assets:** drawing a character and a background in PNG, and converting them with Build198x within the sprite, tile and palette limits.
- **Game design:**
  - momentum as the skill
  - medal times as a reason to replay
  - a race where the players are also each other's hazard

**Reinforced:** from Pop-up and Orchard:
- tile text and decimal numbers, for the clock and best times
- the update queue, for the gate flags
- box collision
- random numbers, for the goose's wandering
- game states and the title screen
- the second controller

**Starting point:** Orchard, as knowledge rather than code. A reader arriving from elsewhere needs sprites, box collision and a title screen; the first unit restates them.

**Connections that exist:**
- **Craft:**
  - [Game Feel](https://code198x.com/craft/game-feel/): units 2–4, "Build up speed", "Let go and slow down" and "Reverse direction", match stages 7–10
  - [Maths for Games](https://code198x.com/craft/maths-for-games/), unit 6, "Place a point", for positions
- **NES patterns:**
  - [fractional position](https://code198x.com/patterns/nintendo-nes/assembly/physics/fractional-position/)
  - [bounded acceleration](https://code198x.com/patterns/nintendo-nes/assembly/physics/bounded-acceleration/)
  - [eight-way direction](https://code198x.com/patterns/nintendo-nes/assembly/physics/eight-way-direction/)
  - [reflected axis](https://code198x.com/patterns/nintendo-nes/assembly/physics/reflected-axis/)
  - [multi-sprite OAM](https://code198x.com/patterns/nintendo-nes/assembly/rendering/multi-sprite-oam/)
  - [animation timeline](https://code198x.com/patterns/nintendo-nes/assembly/rendering/animation-timeline/)
  - [signed byte order](https://code198x.com/patterns/nintendo-nes/assembly/framework/signed-byte-order/)
- **Vault:**
  - [sprite animation](https://code198x.com/vault/techniques/sprite-animation/)
  - [sprite flicker](https://code198x.com/vault/techniques/sprite-flicker/)

**Authoring work, not yet written:**
- a pattern for crossing a line between two points
- a pattern for a sprite-mode conversion with Build198x

**Neighbouring games:**
- **Orchard** comes before.
- **[Fresh Coat](../fresh-coat/brief.md)** follows, with tile collision, a simple jump and debugging with symbols. Rink's play doesn't need them:
  - its bank is only a rectangle
  - its skater can't leave the ice
  - its gate crossing was found wrong by reading numbers on screen, which a debugger makes easier

## Target and tools

- **Runtime hardware:** an NES or Famicom with one or two standard controllers. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file.
- **Graphics:** the Build198x NES tiles converter ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)), in sprite and screen modes. **The converter must be released before the conversion units are written.** Until then, Rink's lessons can be written up to stage 23 with supplied data.
- **Emulator:** Emu198x-NES, with scripted input on both controllers and capture runs for evidence.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** graphics conversion and course data happen at build time. Physics, animation and hazards happen at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the pond, the skaters (one per player, in different palettes), the goose, the throwers, the snowball, the gates and the title screen, with their PNG sources. Stages 24 and 25 show how to replace the skater and the pond with the learner's own.
- **Look:** the Dash [art board](../dash/art-board/README.md) sets the drawing style. The skater is 16×24, six sprites, with five drawn facings: up, up-right, right, down-right and down. Flipping gives the other three.
- **Animation:**
  - the skater: a stroke cycle while pushing, coasting and braking, in every facing; a tumble, getting up and a twirl for a gold medal, facing the viewer
  - the goose: a waddle, and flapping when struck
  - the throwers: a wind-up and a throw
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | The pond, the bank, gates with raised and lowered flags, the clock, the font and the title. Well below the limit. |
  | 256 sprite tiles | The skater's facings and frames take most: about 5 facings × 6 frames × 6 sprites, less shared tiles. The goose, throwers and snowball take the rest. Converting the learner's own skater checks the total. |
  | 64 sprites, 8 per scanline | Each skater is six sprites, two wide. The goose is four, two wide. A snowball is one. A row holds at most seven. |
  | Four background and four sprite palettes | Sprites: player 1, player 2, the goose, and the throwers with the snowball. Background: ice, bank, gates, text. |
  | Vertical-blank time | Gate flags and the clock digits. |
- **Sound:** the swish, braking, gate chimes, the ticking clock, tumbles, the honk, the throw, medals, and a title phrase, all on the two pulse channels.
- **Accessibility:**
  - Gates read by raised flags as well as colour.
  - Practice has no hazards until the courses that introduce them, and can be replayed without a clock penalty.
  - The tumble shakes nothing on screen.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The pond on screen | Recap: the screen, attributes, palettes | Pond screen | Capture matches the art |
| 2 | The skater stands on the ice | Six sprites from an offset table | Skater tiles, offset table | Capture shows six OAM entries in place |
| 3 | The skater moves as one | One position; offsets added each frame | Draw routine | Scripted moves keep the six sprites together |
| 4 | The skater faces left and right | Horizontal flipping: the flip bit and mirrored offsets | Flip flag | Captures match both facings |
| 5 | The D-pad moves the skater, stiffly | Recap: whole-pixel movement, and why it feels wrong on ice | Movement | Scripted input moves a whole pixel a frame |
| 6 | Movement at fractions of a pixel | Fixed point: two bytes, one of them a fraction | Position and speed bytes | A scripted push moves 0.25 pixel a frame on average |
| 7 | The skater speeds up and coasts | Acceleration and friction | Physics constants | A scripted push and release trace the expected speed curve |
| 8 | Skating left and up | Signed speeds and two's complement | Signed velocity | Equal pushes either way travel equal distances |
| 9 | Eight directions and a top speed | Clamping; a table for diagonal speed | Direction table | Diagonal top speed matches straight top speed within a pixel a second |
| 10 | Braking with B | Stronger friction; a skid | Brake rule | Braking stops sooner than coasting by the expected margin |
| 11 | The same glide at 50 Hz | Recap: the region check. Why a catch-up update judders smooth motion; speed constants for each region | Region constant tables | A scripted push and coast cover the same distance in the same time in NTSC and PAL modes, with no doubled steps |
| 12 | The skater strokes as it pushes | Animation frames from a table, timed by speed | Frame table | A clip shows the cycle quicken with speed |
| 13 | Facing in eight directions | Five drawn facings, three flipped | Facing table | Captures match all eight |
| 14 | The bank bounces or tumbles | Speed into the bank; a tumble animation | Bank rule, tumble frames | Slow contact bounces; fast contact tumbles; gliding along it never tumbles |
| 15 | Gates in order | Crossing a straight line between two posts: a sign change on one axis, a range on the other; raising the next flags. Recap: the update queue | Gate rule, flag tiles | A crossing at top speed counts; going round a post doesn't; out-of-order gates don't |
| 16 | A course against the clock | A course table. Recap: the clock in digits | Course data, clock | Scripted runs finish in a known time; the clock ending fails the course |
| 17 | Medals and best times | Recap: comparing decimal numbers | Medal table, best times | Medals match the thresholds; best times keep the fastest |
| 18 | Snowball throwers | A telegraphed throw on a straight fixed-point path; a grace period after getting up. Recap: box collision | Thrower slots, grace timer | A hit tumbles; no hit lands during a tumble or the grace period |
| 19 | The goose | A second character with its own animation; wandering at random, seeded by the course. Recap: random numbers | Goose rules | It never enters a gate's zone; two attempts at one course give the same path; contact tumbles the skater |
| 20 | Sounds for every event | Recap: sound effects; a swish whose rate follows speed | Sound tables | Audio captures hold each sound |
| 21 | Practice and championship | Recap: game states; retries across a run | Modes, title | Scripted championship ends when retries run out |
| 22 | Two skaters race | Recap: the second controller; skaters bouncing apart | Second skater, bump rule | Skaters never stay overlapped; the first through every gate wins; the clock ends a race with a winner or a draw |
| 23 | Ten courses, tuned | Course design: lines, spacing and medal times | Courses 1–10 | Every course finishes within its gold time in a scripted reference run. **Fulfils the finished-game promise.** |
| 24 | Your own skater | Drawing in PNG and converting with Build198x within sprite limits | Learner PNG | The converter accepts a valid sheet and refuses one that breaks a limit |
| 25 | Your own pond and course | Converting a background within attribute limits; a course table | Learner PNG, course data | The learner's pond builds; a new course runs |

## Verification and finishing

- **Physics:**
  - scripted pushes, releases and brakes trace the expected speed curves in all eight directions
  - top speed is equal in straight lines and diagonals within a pixel a second
  - the same scripted runs in Emu198x's PAL mode cover the same distances in the same times, with no doubled steps
- **Gates:**
  - a crossing at top speed counts
  - skimming a post doesn't count
  - a crossing in the wrong order doesn't count
  - crossing back through a gate already passed changes nothing
- **The bank:** bounce below the tumble speed, tumble above it, no tumble when gliding along it at any speed, and a corner met fast on either axis tumbles.
- **Hazards:**
  - no snowball hits during a tumble, getting up or the grace period, and no snowball passes through a skater at top speed
  - the goose never stands in a gate's zone, and repeats its path on every attempt at a course
  - two skaters never remain overlapped
- **Modes:**
  - practice retries instantly
  - the championship's retries end the run
  - a race ends when the first skater finishes, or on the clock with a winner or a draw
- **Learner art:** the converter refuses a skater wider than the budget or with too many colours, with a message the learner can act on.
- **Playtests:**
  - momentum first, before any course
  - then the first five courses for line and medal times
  - then the race with two people
- **Sound and timing:** checked by ear and from audio captures.
- **What would change this design:**
  - If momentum frustrates new players, practice gets a grippier ice setting.
  - If the race is decided by bumping, bumps cost both skaters speed.
- **Patterns to extract:** crossing a line, a six-sprite character with flipped facings, and speed-timed animation.
