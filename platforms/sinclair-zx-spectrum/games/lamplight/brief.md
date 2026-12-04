# Lamplight — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Before that: Agreed for now, 1 December 2026. The owner chose the concept and its main rules one decision at a time: a rooftop platformer, a lamplighter lighting every lamp on each screen, fixed-point gravity with pitched roofs, falls, creatures and weather as the dangers, four streets of five screens, sprites that take the scene's colour, lighting by holding the pole up, and the working title. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding. The owner chose three of the answers: the pole takes time to raise and lower and the flame gutters, a countdown bonus per screen with three continues, and light that reveals hidden ledges. The owner agreed the brief for now, expecting to push the design further before building starts. That review comes first, then a stress pass on the prototype, starting with hidden ledges and the lighting timings. |
| **System / track** | ZX Spectrum / Z80 assembly (PasmoNext syntax) |
| **Position** | The third new game, after [Jarful](../jarful/brief.md) and [Allotment](../allotment/brief.md). It teaches the drawing techniques the rebuilt [Meteor Storm](../../../../plans/2026-12-01-meteor-storm-rebuild.md) needs: masked sprites, profiling, dirty rectangles and the back buffer. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model: 128K, +2, +2A, +3 and the Pentagon. Keyboard, or a Kempston or Sinclair joystick. Loads from tape. |
| **Implementation state** | Nothing built. Source will live in code-samples under `sinclair-zx-spectrum/assembly/lamplight/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/assembly/lamplight/`. |

## Experience and scope

Dusk falls over a northern town, and the gas lamps are out. The lamplighter climbs onto the rooftops with a long pole and lights them one by one. Each lit lamp warms the brickwork around it, so every screen turns from cold blue to lamplight as the player works across it. Light every lamp on a screen and the way to the next opens. Light the whole town and the game is won.

Moment to moment, the player runs, jumps and climbs over pitched roofs, gutters, chimneys and ledges, judging each jump and each drop. At each lamp they decide when it's safe to stop: lighting takes a moment, standing still, with the pole raised. Across a street, the hazards build, and each street ends in a set piece.

- **The lamplighter.**
  - Walks left and right, up and down pitched roofs, and along flat ledges and gutters.
  - Jumps higher the longer the jump key is held, up to a limit, and can steer a little in the air.
  - Positions and speeds are fixed-point numbers, so gravity, jumps and slopes move by fractions of a pixel.
- **Lighting a lamp.**
  - Stand under a lamp and hold fire. Raising the pole takes a quarter of a second, then the flame takes over about a second.
  - Letting go lowers the pole, which takes another quarter of a second. While the pole is up or coming down, the lamplighter can't move, turn or jump.
  - While the pole is down, the lamp's progress drains back to nothing over about a second. Short taps lose more than they gain, so lighting means committing to stand exposed.
  - A push from smoke or wind stops lighting at once: the pole drops and the lamplighter can move straight away.
  - A lost life clears any partial progress.
  - A lit lamp warms the cells around it: their ink changes from dusk blue to lamplight yellow, and they turn BRIGHT.
  - With every lamp on the screen lit, the exit opens: a door, a skylight or a gap in the parapet, shown by a lamp of its own.
- **Hidden ledges.** From Harbour Row onwards, some ledges are lost in the dark. They aren't drawn and can't be stood on until a nearby lamp is lit. Lighting draws them into the scene. The order of lighting then shapes the route.
- **Falls.**
  - Dropping more than a set height costs a life, and so does falling to the street.
  - The safe height is the same on every screen. A landing close to it makes the lamplighter stagger for a moment, so the limit is felt before it kills.
- **Hazards, introduced street by street:**

  | Street | Name | New hazards | Set piece (fifth screen) |
  |---|---|---|---|
  | 1 | Mill Lane | Cats patrolling the ridges; chimney smoke that pushes in puffs | The mill chimney, climbed from the inside out |
  | 2 | Harbour Row | Gulls that swoop after a cry; wind gusts, shown by washing on the lines | The harbour light at the end of the pier |
  | 3 | Church Hill | Loose slates that shake, then slide down slopes; pigeons that burst up as the player passes | The church spire |
  | 4 | Market Square | All of them together | The clock tower, with the town's last lamp at the top |

  A cat, gull, slate or pigeon that touches the lamplighter costs a life. Smoke and wind push but never kill on their own.
- **Hazard rules:**
  - A gull swoops along a fixed line from the screen's data. Its shadow marks the line on the roof when it cries. Every line leaves room to step aside.
  - A wind gust can't begin while the lamplighter is in the air, so a jump started in still air finishes in still air.
  - Every jump a screen needs is checked against the jump's reach in that screen's strongest push, with a margin.
- **Lives and restarting.**
  - Five lives.
  - A lost life restarts the screen from where the player entered it. Lamps already lit stay lit.
  - After a lost life, the lamplighter blinks for two seconds. Nothing can touch them, and smoke and wind don't push them.
  - Reaching a new street sets a restart point. After game over, the player can continue from the latest street with full lives and the score reset to zero. There are three continues, so the town can be lost.
  - **A lost life resets:** every hazard to its start, including slates that slid and pigeons that flew; any partial lighting; and the back buffer and dirty-rectangle list, rebuilt from the scenery copy. Lit lamps, their warmed colours and the ledges they revealed stay.
  - **A continue resets:** the street's lamps to unlit, its colours to dusk, its hidden ledges to hidden, and the score to zero.
- **Score.**
  - Each lamp lit scores, and so does each screen finished without losing a life.
  - Each screen also has a bonus that counts down while the player is on it, and what's left is added when the exit is reached. It never fails anyone, but it rewards pace.
  - The high score is kept until the machine is reset.
- **Rules for awkward moments:**
  - **Lighting and a hazard in the same frame:** the hazard wins.
  - **The last lamp lit as a hazard arrives:** the lamp counts, the life is lost, and the exit stays open for the restart.
  - **Being pushed off a ledge by smoke or wind** counts as a fall like any other.
  - **Landing on a slope** keeps the lamplighter's speed along it. Standing on a slope doesn't make them slide.
  - **Pausing while lighting** keeps the pole up and the progress unchanged.
  - **Pushed while lighting:** the push wins, the lighting stops, and the lamplighter is free to move.
  - **A hidden ledge revealed under the lamplighter's path** is solid from the frame it's drawn.
- **Feedback:**
  - The pole rising and the flame growing show lighting progress.
  - A lit lamp warms its part of the screen, and a short rising chime plays.
  - Cats and gulls give a cry before they move; a loose slate shakes first.
  - A fall too far makes a thud; a life lost, a falling note.
- **Progress:** a status panel below the play area shows lamps lit on this screen, the bonus, the street, the screen within it, lives, continues, score and high score.
- **Game flow:** a title screen with a menu: keys, Kempston or Sinclair joystick, and start. Then a short card naming each street before it begins, the game, pause on H, game over with the offer to continue, and an ending in which the whole town glows.
- **Content scale:**
  - twenty screens in four streets, each street with its own tile set and colours
  - a first run to the end should take about 25 minutes
- **Finished-game promise:** all twenty screens with every hazard, hidden ledge and set piece, lighting, falls, lives, restart points and continues, the score, bonus and high score, the title menu with joysticks, sound for every event, the ending, and a loading screen on a tape that loads on a fresh machine. Stage 26 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **Music.** The game has sound for every event, but no tune.
  - **128K features.** The game runs on a 48K machine. The next new game teaches 128K paging.
  - **Free exploration.** The screens are played in order. Exploring a connected world needs world data and saved state, which a later game introduces.
  - **Fighting back.** The lamplighter has no attack. The hazards are avoided, never defeated.
- **Design risks:**
  - **Masked sprites over detail.** The brickwork and slates are dense. Without masks, every sprite would smear into the scenery; with masks, each costs more to draw. The budget is measured, not assumed.
  - **Flicker.** Erasing and redrawing sprites on the screen itself flickers over a detailed backdrop. The back buffer removes the flicker, and dirty rectangles keep the copy affordable.
  - **Pixel-perfect jumps.** Fixed-point jumps over detailed tiles can produce gaps that need frame-perfect timing. Each screen's jumps are checked against the jump's reach, with a margin.
  - **Unreadable scenery.** In detailed art, what's solid can be hard to see. Solid edges, slopes and ledges follow consistent drawing rules that the art board sets.
  - **Lighting as a trap.** A lamp placed where a patrol always arrives mid-light would be unfair. Every lamp has a safe window long enough to light it.
  - **Memory.** A clean copy of the scenery and the back buffer take 5 KB each on the 48K, and pre-shifted masked sprites are large. The play area is shorter than the full screen and the status panel isn't buffered. The budget table below lists every claim on memory, and the memory map is checked at every stage.

### Nearest authored games

Inspected:
- the [Jarful brief](../jarful/brief.md), whose sprites, pools and frame clock this game builds on
- the [Allotment brief](../allotment/brief.md), whose tile maps, state machines, joysticks and menus it reuses
- the rebuilt [Meteor Storm plan](../../../../plans/2026-12-01-meteor-storm-rebuild.md), which needs what this game teaches

How they compare:
- **Jarful** draws with XOR on a black field and never needs masks. Lamplight puts its sprites over detailed art, which is why it needs them.
- **Allotment** is seen from above, on a grid. Lamplight is seen from the side, with gravity and slopes.

Lamplight is a single-screen platform game. Firebird's Black Lamp (1988) is the nearest Spectrum game by theme: a platformer in which the player recovers lamps and carries each one to a chest. In Lamplight the lamps stay where they are, the player lights them in place, and the scene changes as they do. The town, the lamplighter, the hazards and the set pieces are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - why the Spectrum's lack of sprite hardware makes drawing over detailed art expensive
  - how long copying a block of memory to the screen takes, and why copying the whole screen every frame doesn't fit
- **Programming:**
  - masked sprites: AND the mask to cut a hole, OR the image into it, with pre-shifted copies
  - profiling: measuring routines by source range in Emu198x, then changing one thing and measuring again
  - dirty rectangles: restoring only the areas sprites touched, from a clean copy of the scenery
  - a back buffer: drawing the frame off-screen, then copying only its dirty rectangles to the screen
  - fixed-point numbers: a whole part and a fraction in two bytes
  - fixed-point motion: gravity, variable jump height and air control
  - slopes from tile properties
  - lighting as attribute changes over an area
  - drawing new scenery into both the screen and the clean scenery copy, for revealed ledges
- **Game design:**
  - a verb that costs safety: standing still to light, with a cost for hesitating
  - pressure without a failure clock: a countdown bonus
  - progress shown in the art itself
  - hazards introduced one street at a time, then combined
  - set pieces that end each street

**Skill tree:** Lamplight introduces `masked-sprites`, `frame-budget-profiling`, `dirty-rectangles`, `back-buffer`, `fixed-point-numbers` and `fixed-point-motion`.

**Reinforced:** pixel sprites, object pools, collision, the frame clock, drawing budgets, beeper effects, colour as attributes and decimal scores from Jarful. Tile maps, enemy state machines, joystick interfaces and menus from Allotment.

**Starting point:** Jarful and Allotment. A reader arriving from another Z80 course needs sprites, an object pool, tile maps and a frame clock; the opening units restate each briefly.

**Connections that exist:**
- **Spectrum patterns:**
  - [masked sprites](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/masked-sprites/)
  - [pre-shifted sprites](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/pre-shifted-sprites/)
  - [dirty cells](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/dirty-cells/)
  - [profile a routine](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/profile-a-routine/)
  - [tile map](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/tile-map/)
  - [tile properties](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/tile-properties/)
  - [fractional position](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/fractional-position/)
  - [jump windows](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/jump-windows/)
  - [slope height](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/slope-height/)
  - [surface response](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/surface-response/)
  - [endpoint patrol](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/endpoint-patrol/)
  - [checkpoint state](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/checkpoint-state/)
  - [attribute writing](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/attribute-writing/)
- **Cross-platform patterns:**
  - [fixed-point maths](https://code198x.com/patterns/cross-platform/physics/fixed-point-math/)
  - [grace window](https://code198x.com/patterns/cross-platform/physics/grace-window/)
  - [escalation as data](https://code198x.com/patterns/cross-platform/framework/escalation-as-data/)
- **Vault:**
  - [ULA](https://code198x.com/vault/hardware/ula/)
  - [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/)

**Authoring work, not yet written:**
- a pattern for a back buffer copied by dirty rectangles
- a pattern for lighting an area by attributes
- a Vault entry on the single-screen platform game, once its history is sourced

**Neighbouring games:** Jarful and Allotment come before. The next new game teaches 128K paging, and the rebuilt Meteor Storm then builds on both: its double buffering with the shadow screen grows from this game's back buffer.

## Target and tools

- **Runtime hardware:** a 48K Spectrum or any later model: 128K, +2, +2A, +3 or a Pentagon. Keyboard (redefinable), or a Kempston or Sinclair joystick.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect. It writes the snapshot each unit runs and, in the last stage, the tape.
- **Graphics:** tiles, sprites, masks and the loading screen are supplied as bytes with their PNG sources, converted with Build198x's image converter. Masks are made at build time from the sprite art.
- **Emulator:** Emu198x-Spectrum, with scripted input, capture runs and profiling by source range. Its 48K model sets the budget; the 128K and Pentagon models check the game runs the same.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** art conversion, masks and pre-shifting happen at build time. Everything else happens at runtime.

## Graphics, sound and content

- **Supplied assets:** four street tile sets, the lamplighter (walking, jumping, lighting, falling), cats, gulls, pigeons, slates, smoke puffs, lamps unlit and lit, the status panel font, the title and ending screens, and the loading screen, with their PNG sources. The learner may replace any of them, within the budgets below.
- **Look:**
  - Detailed brickwork, slates, chimneys, gutters, washing lines and windows, drawn from 8×8 tiles in 16×16 groups, in the style of the best Spectrum platformers of the late 1980s.
  - Each street has its own palette at dusk: Mill Lane in blue, Harbour Row in cyan, Church Hill in magenta, Market Square in white.
  - Lit lamps turn the cells around them yellow and BRIGHT.
  - Sprites never write colour. They take the ink of the cells they cross, so there's no clash, and a sprite in lamplight turns warm with it.
  - Solid edges are drawn by consistent rules, so the player can read what can be stood on.
  - All art is drawn on Lamplight's own art board, original, and checked against well-known games before it's frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | One frame | Restore, draw and copy the dirty rectangles of up to eight moving sprites, plus the game's logic and one beeper slice, on the 48K. Profiled, not assumed. |
  | Play area | 256 × 160 pixels; the status panel below isn't buffered. |
  | Clean scenery copy | 5 KB for the play area's pixels. |
  | Back buffer | 5 KB, the same size. |
  | Screens | Twenty tile maps of 16 × 10 tiles, about 160 bytes each. |
  | Tiles | Four street sets, sharing common tiles; their size is set by the art board within the memory that remains. |
  | Sprites | The lamplighter 16 × 24 with a mask; hazards 16 × 16 or smaller. Eight pre-shifted copies of every frame of animation would take about 9 KB for the lamplighter alone, so the profile and the memory map decide between pre-shifting, fewer copies, and shifting at runtime. |
- **Sound:** footsteps, jump, land, pole up, lamp lit, exit open, cat cry, gull cry, slate shake, smoke puff, fall thud, life lost, street card, game over and the ending. All on the beeper, in slices across frames as Jarful taught.
- **Accessibility:**
  - Every hazard warns before it moves, by sound and by sight.
  - What's solid is drawn by consistent rules.
  - The lighting progress is shown by the pole and flame, not by colour alone.
  - Keys are redefinable, and two joystick types are supported.
  - Nothing flashes the whole screen.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The first rooftop screen at dusk | Recap: drawing a screen from a tile map | Mill Lane tiles, screen map | Capture matches the art |
| 2 | The lamplighter drawn over the brickwork, and smeared by it | Recap: XOR sprites, and why they fail over detail | Lamplighter data | Capture shows the smear |
| 3 | The lamplighter drawn cleanly over the brickwork | Masked sprites: AND the mask, OR the image; saving what was underneath | Masks, save-under | Captures at eight X positions over detailed tiles show clean edges |
| 4 | The lamplighter walks and stops at walls | Tile properties for solid tiles; recap joystick and key reading | Tile property table | Scripted walks stop at walls |
| 5 | The lamplighter falls and lands | Fixed-point numbers: position and speed in two bytes; gravity | Fixed-point update | Scripted drops land on the first solid tile, at speeds matching a worked calculation |
| 6 | Jumps that go higher the longer the key is held | Variable jump height; a little steering in the air | Jump rules | Scripted short and long presses reach the predicted heights |
| 7 | The lamplighter walks up and down pitched roofs | Slopes as tile properties; height within a tile | Slope tiles | Scripted walks follow both slopes and land on them correctly |
| 8 | A long drop costs a life | Measuring a fall by its speed; lives; restarting the screen | Fall rule, lives | A scripted drop just under the limit survives; just over it doesn't |
| 9 | Holding fire under a lamp lights it, and the scene warms | Timers for raising, lighting and lowering; progress that drains; changing attributes over an area | Lamp table, lighting | Scripted holds light the lamp in the stated time; scripted taps never light it; captures show the warmed area |
| 10 | Lighting every lamp opens the way to the next screen | Screens from data; the exit | Screen list | Scripted runs reach screen 2 only after the last lamp |
| 11 | Cats patrol the ridges | Recap: state machines and pools; several masked sprites overlapping, restored in reverse order | Cat data | Captures with cats crossing the lamplighter show clean scenery afterwards |
| 12 | The busy screen flickers and slows; the profile shows why | Profiling by source range in Emu198x: where the frame goes | Profiling runs | The profile names the save, draw and restore routines and their T-states |
| 13 | Only what moved is restored | Dirty rectangles, restored from a clean copy of the scenery | Scenery copy, rectangle list | The profile shows the saving; captures stay clean |
| 14 | No flicker at all | A back buffer: draw off-screen, then copy only the dirty rectangles to the screen | Back buffer, copy routine | Captures show no torn sprites on the busiest screen; the profile stays within the frame |
| 15 | Chimney smoke pushes in puffs | A push added to the lamplighter's speed; a push that stops lighting | Smoke rule | Scripted runs show the push; a push off a ledge counts as a fall; a push mid-light drops the pole and frees movement |
| 16 | After a lost life, the lamplighter blinks safely and the screen resets | A grace time; resetting the screen's hazards and rebuilding the buffers | Grace timer, reset | Nothing touches or pushes the blinking lamplighter; after a lost life, every hazard is at its start and lit lamps stay lit |
| 17 | Mill Lane is complete, with its set piece | Five screens of one street; the mill chimney | Street 1 data | A scripted run completes Mill Lane |
| 18 | Gulls swoop after a cry; wind blows | Telegraphing with a shadow; a push that varies over time and never starts mid-jump | Gull and wind rules | Scripted gusts and swoops match their warnings; no gust begins while airborne |
| 19 | Lighting a lamp reveals hidden ledges | Drawing new tiles into the screen and the scenery copy; tile properties that change | Hidden ledge data | A ledge can't be stood on before its lamp is lit and can after; captures stay clean as sprites cross it |
| 20 | Harbour Row is complete | A second tile set and palette | Street 2 data | A scripted run completes Harbour Row; the reach script passes with the strongest gust |
| 21 | Loose slates shake, then slide; pigeons burst up | An object moving along a slope; an object triggered by distance | Slate and pigeon rules | Slates slide along the slope; pigeons trigger at the set distance |
| 22 | Church Hill and Market Square are complete | Streets from data; restart points; three continues | Streets 3 and 4 | Scripted runs complete both; a game over continues from the latest street with its lamps unlit; a fourth game over ends the run |
| 23 | Every event has a sound | Recap: beeper slices | Sound tables | Audio captures hold each sound |
| 24 | Score, bonus and high score | Recap: decimal scores; a countdown bonus | Score rules | Scripted lamps, clean screens and timed exits score the expected totals |
| 25 | Title menu, street cards, pause, game over and the ending | Recap: menus; the game's states | Game flow | Scripted games pass every state |
| 26 | The game on tape, with a loading screen | Recap: tape and loading screen | Tape build | A fresh tape load on the 48K, 128K and Pentagon models plays, continues and ends. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a jump of every height, and landing on both slopes
  - a fall just under and just over the limit
  - a push off a ledge
  - a full hold lighting a lamp, taps that never light it, and a release that drains
  - a push arriving mid-light
  - a hidden ledge before and after its lamp is lit
  - a hazard arriving mid-light, and on the frame the last lamp is lit
  - every hazard type
  - a lost life restarting at the screen's entry with lit lamps kept and every hazard reset
  - a landing just under the fall limit making the lamplighter stagger
  - a continue from each street, and the run ending after the third
- **Reach:** every jump in every screen is checked against the jump's reach in the screen's strongest push, with a margin, by a script that reads the screen maps. Gull lines are checked the same way for room to step aside.
- **Lighting windows:** every lamp has a safe window, checked by scripted runs.
- **Drawing:** captures on each street's busiest screen show no torn or smeared sprites, and the profile stays within the frame on the 48K.
- **Memory:** the memory map at the last stage shows every buffer, table and tile set fits. Code and data the profile shows are time-critical sit above address 32768, out of contended memory.
- **Models:** the finished tape loads and plays on the 48K, 128K, +2A and Pentagon models in Emu198x.
- **Playtests:**
  - first with Mill Lane, then the whole town
  - checking that solid edges can be read without guessing
  - checking that each hazard can be read and avoided the first time it appears
  - checking that the set pieces feel like climaxes
- **Sound and timing:** checked by ear and from audio captures.
- **What would change this design:**
  - If eight masked sprites don't fit the frame, the hazards per screen drop to what the profile allows.
  - If memory runs short, the streets share more tiles.
- **Patterns to extract:** the back buffer with dirty rectangles, lighting by attributes, and a variable-height jump in fixed point.
