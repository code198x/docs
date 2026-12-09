# Meteor Storm — first assembly game brief

**Status:** On 9 December 2026 the owner brought Meteor Storm back as the first assembly game, to be built in layers; the [layer map](layers.md) is a proposal. It had been set to retire on 4 December 2026. The rest of this status is as it stood on publication.
The user selected Meteor Storm as the first replacement assembly
project. The [implemented prototype](prototype.md) is accepted after native play. Its
[teaching progression](lesson-brief.md) has twenty-three [executed checkpoints](checkpoints.md)
and twenty-four [authored lessons](lessons.md), approved by the user and published.
**Target:** Stock 48K ZX Spectrum, PAL, Z80 assembly, keyboard, tape loading.
**Role:** First-game trial under the [replacement opening](../../assembly/opening.md).

Apply [the charter](../../../../PROJECT.md) and [game-brief guidance](../../../../specifications/brief.md).

## Experience and scope

Pilot a small ship through a meteor storm to reach clear space. Read the incoming
paths, find a gap and decide when to cross towards it. The destination supplies a
finite goal: survive the passage, rather than collect an arbitrary quota or play
until an inevitable loss.

Use most of the screen for the storm, with a compact timer, speed and score display.
The ship starts near the bottom and initially moves horizontally. Meteors enter
from above at independent X positions and different speeds, so the player dodges
individual trajectories and faster meteors overtake slower ones. The user rejected
uniform rows with gaps as boring. Use a scattered, verified field for the next
trial. The user requested a timed fixed-course run with unlimited boost. Holding Space
doubles forward progress; releasing returns to normal speed. Faster travel
shortens reaction time and increases scoring opportunities. Use the accepted gentle sideways meteor drift and vertical star motion. Screen motion represents travelling through the field, not gravity.

Encounters should have an opening, increasing pressure and a final passage into
clear space. Preserve the accepted duration, speeds, one-life rule and density.
The opening should offer a decision promptly without placing a hazard on the
ship before the player has control. Do not make the whole field a tiny central
play area or rely on a random generator to produce survivable gaps.

The user requested gentle horizontal variation and collectible bonuses after
completing the straight-falling trial first time. Meteors now receive small
left/right/straight drifts, limited to one pixel every four updates after native
feedback. Stars must fall straight down. Add distinct stars worth 10 points, letting players
choose whether a collection is worth leaving a safe position. Stars award 20 points while boosting. Award a larger finish bonus for a faster
successful run. Preserve the time and score at the result, with separate best
successful time and best score across retries. Collecting a star must not damage
the ship.
Shooting, bosses, upgrades, free rotation, thrust physics and elaborate scenery
are outside the initial scope. A driving game is a later possibility, not part
of this first game or a settled next slot.

## Controls and feedback

Controls are O/P for direct left/right steering, Space to start or hold for unlimited boost, R to
retry at a result and Q to return to the title during play. Holding both movement
keys leaves the ship still. There is no inertia in the first trial. Explain the
controls and destination before starting and retain compact movement reminders.

The ship and meteors need distinct silhouettes, with shape carrying information
independently of colour. Create their original pixel artwork alongside the code.
Motion must reveal a meteor's trajectory early enough to react. Show time, speed and score clearly; distinguish impact, destruction and arrival.

One life: the first meteor contact ends the run immediately. This replaces the
initial hull/recovery trial at the user's request. Collecting a star is harmless.
A sound reinforces impact feedback without extending play after destruction.

Finishing the spawn sequence alone does not mean the ship is safe: let the last
hazards pass before arrival. Fatal contact takes precedence over arrival in the
same update. Result screens explain whether the ship escaped or was destroyed;
retry resets the encounter sequence, positions, hull, timers and inputs.

## Learning and representation

Give registers, memory, branches, loops and routines a purpose through input,
position, movement, drawing, contact and a small set of active objects. Explain
the new concept beside the observable change. BASIC and Foundations attendance
are not prerequisites.

Store ship position and meteor position, movement and activity in explicit data.
The image is drawn from that state. Contact uses an explained geometric bound,
not colours or screen pixels. Teach the chosen approximation and ensure fast
meteors cannot skip through the ship between updates. Cosmetic palette changes
must not change the rules.

Begin with one meteor, then add a small fixed-capacity collection for overlapping
trajectories. Teach its layout and iteration rather than importing an engine.
Represent authored encounters as straightforward data once repetition makes the
need clear. Rendering choices should follow the accepted motion: investigate
smooth pixel movement without imposing masking, pre-shifting and buffering all
at once. A plain background is acceptable if objects remain readable and motion
leaves no trails.

Maths supplies position, velocity and contact explanations; The Craft supplies
readability, anticipation and difficulty. Explain immediate essentials locally
and link only to shared material that actually exists.

## Proposed runnable stages

| Stage | Observable result | New idea and change | Check |
|---|---|---|---|
| Ship under control | A learner-drawn ship crosses the playfield | State, input, bounds, drawing and a clock | Held input, both keys, edges and clean redraw |
| One approaching meteor | An impact or safe pass has a visible consequence | Independent movement and geometric contact | Hit, near miss, edge contact and one impact per object |
| Find a passage | Several paths create a choice of gap and crossing time | Active-object collection and authored encounter data | Readable trajectories, reachable gaps and bounded object count |
| Through the storm | An encounter sequence ends in destruction or clear space | Progress, hull, end conditions and event ordering | Successful passage, failure, final hazard clearance and terminal precedence |
| Fly again | Instructions, title, retry and tape recovery | Input transitions, complete reset and packaging | Held start key, repeated attempts, title return and fresh loading |

These are prototype concerns, not a fixed lesson count. Exact teaching stages
and edits follow acceptance of the native game.

## Tools and verification

Maintain sources at `code-samples/sinclair-zx-spectrum/assembly/meteor-storm/`.
Build with Asm198x using explicit `--dialect pasmonext --cpu z80` and a tape output
with loader. State entry address, stack and interrupt assumptions. Use Emu198x's
stock 48K model and record actual tool and ROM identities. Host-side preparation
does not add target hardware. No build or execution result is claimed by this brief.

Check fresh tape loading, steering, meteor lifecycle, contact, scoring, event
exhaustion, arrival, destruction, reset and repeated play. Verify a successful
route through each encounter and through the complete sequence. Inspect captures,
measure update behaviour and listen to sound; then have the user play. Separate
scripted correctness from human judgements of readability, responsiveness and fun.

Reshape the prototype if staying in one lane wins, crossing opportunities are
unreadable, damage feels arbitrary, encounters repeat without developing, or the
rendering machinery dominates the teaching. Improve the central passage before
adding further systems. The selected premise is not a reason to
accept an uninteresting first game.

## Proposed extension

**Status:** Agreed on 2026-09-29, including more than one storm and colour
bands. The charter asks assembly games to go as far as they reasonably can.
Units 1 to 24 may be restated where they are not right, including moving
new material into them where it fits better than at the end; a changed URL
gets a redirect. Otherwise these units follow them, one idea each. The list is the working plan, not a fixed
count: split a unit wherever one change needs its own experiment.

What the published game already has: a title, instructions, best time and
score for the session, phases, retry, a black border, a bright cyan HUD over a
white-on-black playfield, and one short impact sound (`impact_sound`).

A review of units 1 to 24 on 2026-09-29 found each unit carries one idea
with correct arithmetic, but unit 11's program swapped unit 10's simple
ending for the finished game's machinery: phases and results (taught in unit
22), the run reset (unit 21), the frame measurement (unit 17), and `hull` and
`ship_visible`, which no unit taught. A program must contain only what has
been taught, so the units are reordered, agreed on 2026-09-29:

| Unit | Title (working) | Change |
|---|---|---|
| 1 to 10 | unchanged | |
| 11 | Give the game clear phases (was 22) | Moved to right after the first loss. Title, play and result; R and Q; key release; the run reset as one block of memory; `hull` taught as the alive flag; `ship_visible` hides the ship between phases. A one-meteor game with a title and result. |
| 12 to 22 | was 11 to 21 | Each one place later. The frame measurement arrives with the time unit (now 18). Records (now 22) keeps session bests outside the run block unit 11 introduced. |
| 23, 24 | unchanged | Instructions, then keep and share. |

A new checkpoint, `phases`, carries unit 11. Checkpoints from `object-pool`
to `records` are rebuilt without code taught later; `finished` is unchanged,
so the extension below builds on it as planned. The URLs for units 11 to 22
each move one place. Unit 10 gains a sentence naming the speaker bit; the
old unit 24, a closing unit, moves to the end and merges with the new release
unit. Weaving sound or colour into earlier units was rejected: it would
rebuild more checkpoints for little gain, and sound as data only makes sense
once all four events exist.

| Unit | Title (working) | New idea | Observable result |
|---|---|---|---|
| 24 | Turn a click into a tone | The speaker bit, a square wave's period from a delay loop, and length as a cycle count; keep the border bits when writing the port | The impact, a click of about 1 ms before, becomes an audible tone |
| 25 | Give every event a sound | Sound effects as data: pitch and length tables, one routine | Distinct sounds for a star, boost, arrival and impact |
| 26 | Pay for sound in the frame | A beeper tone needs the CPU; measure the cost with unit 20's counters, then spread an effect across frames | Sound plays while the storm keeps moving |
| 27 | Break the ship apart | A destroyed phase: debris between impact and result | The player sees the collision instead of a cut to the result |
| 28 | Colour the storm by place | The existing HUD and playfield colours explained, then attribute bands | Meteors change colour as they fall through bands, with no clash |
| 29 | Chain storms into a voyage | A table of five courses: arriving in clear space leads into the next storm; the time starts fresh each storm | The run continues through five storms, and the one-byte score visibly wraps past 255 |
| 30 | Let the score outgrow a byte | A two-byte score and its decimal display | Scores past 255 display correctly |
| 31 | Reward each storm cleared | Storm *n*'s finish bonus is multiplied by *n* | A fast fifth storm is worth five times a fast first one |
| 32 | Make each storm harder | Per-storm parameters as data: speed, density, drift and band colours | Later storms are faster, denser and look different |
| 33 | Remember the furthest storm | Records across a voyage, not one passage | The title shows the best storm reached with its score |
| 34 | Let the title play itself | An attract screen: reuse the object pool behind the title | Meteors drift behind the title; the prompt flashes |
| 35 | Draw a loading screen | A SCREEN$ made with `build198x image`, loaded before the code | The tape shows a picture while the game loads |
| 36 | Keep and share the game | Fresh tape, loading screen, full voyage (the old unit 24, merged) | The complete release loads and plays from a fresh tape |

Published so far (2026-09-30): units 24 to 28, on checkpoints `tone`,
`sound-table`, `sound-frames`, `debris` and `colour-bands`.

Merged on 2026-10-04 (code-samples #42 to #48, website #607 to #613): units
29 to 35 on checkpoints `voyage`,
`two-byte-score`, `storm-bonus`, `harder-storms`, `furthest-storm`, `attract`
and `loading-screen`, with keep and share as unit 36. Choices made while
building, still to review in play:

- **Storm rules** (unit 32): extra speed 0/1/1/2/2, gap cut 0/1/2/2/3, drift
  every 4th/4th/2nd/2nd/every update, hotter colours per storm. The route model
  proves each storm has a keyboard route; play-testing should tune them.
- **Record** (unit 33): storms crossed, then score, replaces the best score;
  the fastest storm stays as BEST STORM.
- **Attract layout** (unit 34): the prompt flashes through the FLASH attribute
  and moves to row 1, above the course, so falling meteors do not flash; the
  record moves to row 20.
- **Tape** (unit 35): a BASIC loader with `POKE 23739,111` so the ROM cannot
  print over the loading screen, then the SCREEN$ and the code. The picture
  is composed from the game's sprites and coloured by row.

Keep and share stays the last unit. Numbered URLs therefore change topic as
it moves: an old link to keep and share lands on the unit that replaced it,
which links on to the current closing unit.

The goal becomes a voyage: several storms, each ending in clear space, rather
than one passage. The accepted first storm stays as the voyage's opening, with
its duration, speeds and density. Later storms must stay survivable by design,
not by luck; verify a successful route through each.

Settled on 2026-10-03:

- **Time.** The time display starts fresh for each storm, so it stays under
  100 seconds and the existing display still fits.
- **Finish bonus.** Each storm keeps the existing bonus (one point for each
  second below 100), multiplied by the storm's number: ×1 for the first, ×5 for
  the fifth. The multiplied bonus overflows a one-byte score, so the two-byte
  score moves ahead of it (units 30 and 31) and unit 29 shows the wrap that
  motivates it.
- **Lives.** One hit ends the run, across the whole voyage.
- **Voyage length.** Five storms.

Still to do while drafting:

- **Verification.** Each unit needs executed checkpoints, like units 1 to 24,
  and the timing of unit 26 needs measurement, not estimates.
