# Jarful — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Before that: Agreed specification, 1 December 2026. The owner chose the concept and its main rules one decision at a time: night catch, a glowing jar banked at a lantern, a target and moon clock, moths that spill and bats that kill, colour per type with the jar winning, eight nights then endless, and the working title. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding. The owner chose two of the answers: the lantern moves each night and nights 5 and 7 bring new behaviours, and a night's points are lost if the moon sets. The owner then agreed the brief. Moth pairs and wisps haven't been stressed yet, so the prototype's stress pass attacks them first. |
| **System / track** | ZX Spectrum / Z80 assembly (PasmoNext syntax) |
| **Position** | The first game after Meet Assembly. It replaces today's Meteor Storm as the opener, and teaches the same techniques. [Allotment](../allotment/brief.md) follows. The rebuilt [Meteor Storm](../../../../plans/2026-12-01-meteor-storm-rebuild.md) comes mid-track. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model: 128K, +2, +2A, +3 and the Pentagon. Keyboard. Loads from tape. |
| **Implementation state** | Nothing built. Source will live in code-samples under `sinclair-zx-spectrum/assembly/jarful/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/assembly/jarful/`. |

## Experience and scope

It's a summer night in a dark meadow. Fireflies drift over the grass, and the player carries a jar to catch them. Every firefly caught makes the jar glow brighter, and the glow draws moths. Carry the jar back to the lantern to bank the catch, or push on for a bigger load that scores far more. Each night has a target, and the moon crossing the sky is the clock.

Moment to moment, the player steers the jar through the dark in eight directions, picking off fireflies and slipping between moths. Across a night, they decide when to bank:
- an empty jar is safe and dim
- a full jar is worth a lot and draws every moth on the field

Later nights add bats, which swoop fast and straight and cost a life. Night 8 is midsummer. After it the nights repeat, faster each time, until the last life goes.

- **The jar.**
  - It moves one pixel a frame on each axis, in eight directions. Opposite keys pressed together cancel on that axis.
  - "Within reach" means within 24 pixels of the jar's edge, wherever the rules use it.
  - It holds up to ten fireflies. A full jar passes through fireflies without catching them.
  - Its glow has three steps, at 1, 4 and 8 fireflies. Each step changes how it looks and how far away moths notice it.
- **The lantern.** It stands somewhere different each night, set in the night table, so the routes home change. It never stands where the jar can't reach it.
- **Banking.**
  - Touching the lantern banks the whole load at once. An empty jar banks nothing.
  - Banking k fireflies scores 10 × k × k, read from a ten-entry table: one at a time scores 10 each, and a full jar scores 1,000.
  - The night's target counts fireflies, not points. So the target rewards banking often, and the score rewards banking big.
  - A night's points are held apart from the score and added to it only when the night is won. The status line shows both.
- **Fireflies.**
  - They drift slowly and blink: mostly lit, with short dark moments.
  - A dark firefly can still be caught. Blinking is for show and atmosphere, not a trap.
  - When fireflies are caught, new ones drift in from entry points on the edges farthest from the lantern, so the field never empties and the lantern's side stays bare.
  - From night 4 they shy away from the jar when it comes close.
- **Moths.**
  - On night 1 they drift on fixed paths.
  - From night 2 they steer towards the jar when it's within range of its glow. A dim jar is noticed only up close; a full one across most of the field.
  - No moth is ever as fast as the jar, on any night or pass, so a moving jar can always outrun one.
  - A moth that reaches the jar knocks it. Half the load, rounded up, spills out: a jar of one loses it, and a full jar loses five.
  - Spilled fireflies fly fast towards the side of the field away from the jar for a second, and can't be caught while they fly. Then they slow to an ordinary drift.
  - After a knock, the moth flutters away and can't knock again for a second.
  - From night 5, moths come in pairs. When a pair homes, one aims to the jar's left and the other to its right, so they close from both sides.
- **Bats.**
  - From night 3, a bat swoops across the field in a straight line, fast.
  - It's telegraphed: a marker appears at the edge it will come from, with a squeak, a second before it swoops.
  - If the jar is within reach of the start of the table's line, the bat uses the mirrored line from the opposite edge instead. The marker always shows the edge actually used.
  - A bat never moves farther in a frame than the jar is wide, so it can't pass through the jar between frames.
  - A bat that reaches the jar costs a life, and the whole load is lost.
- **Will-o'-the-wisps.** From night 7, pale lights drift among the fireflies. They can't be caught: the jar passes through them. They're decoys that waste the player's time, and they differ from fireflies in shape and colour.
- **Nights.** Each night comes from a row of a table:

  | Night | New, named in the message before it | Lantern | Fireflies | Moths | Bats | Wisps | Target |
  |---|---|---|---|---|---|---|---|
  | 1 | Moths drift | Left | 8 | 2 | 0 | 0 | 15 |
  | 2 | Moths love the glow | Right | 8 | 3 | 0 | 0 | 20 |
  | 3 | Bats swoop | Top left | 8 | 3 | 1 | 0 | 20 |
  | 4 | Fireflies are shy | Bottom right | 8 | 3 | 1 | 0 | 25 |
  | 5 | Moths hunt in pairs | Centre | 7 | 4 | 1 | 0 | 25 |
  | 6 | A second bat | Top right | 7 | 4 | 2 | 0 | 30 |
  | 7 | Wisps lead you astray | Bottom left | 6 | 4 | 2 | 2 | 30 |
  | 8 | Midsummer: a swarm | Left | 12 | 6 | 2 | 2 | 40 |

  These numbers and positions are a first guess; the playtest sets them. The moon's length per night is set the same way.
- **The moon clock.**
  - The moon crosses the top of the screen during the night.
  - Bank the target and the night ends, with a bonus for the moon left.
  - If the moon sets first, the player loses a life and the night's points, and replays the night from the start.
- **Endless nights.**
  - After midsummer, the eight nights repeat, harder on each pass, until the last life goes.
  - Each pass adds a moth to every night until the moth pool is full, and raises moth and bat speeds towards their ceilings: a moth below the jar's speed, and a bat below the jar's width per frame.
  - The moon shortens on each pass, down to a floor that the playtest proves still lets a skilled player bank the target. So runs end through the creatures, not through an impossible clock.
  - The score stops at 999,999 rather than wrapping.
- **Lives.** Three. There are no extra lives.
- **Rules for awkward moments:**
  - **Order within a frame:** catches first, then banking, then moth knocks, then bats. A firefly caught in the same frame a moth arrives is in the jar before the spill.
  - **A bat and a moth in the same frame:** the bat's rule applies, and the moth's doesn't.
  - **Target and moonset in the same frame:** the target wins.
  - **Banking past the target** scores the whole load, and the night ends.
  - **After a lost life,** the jar reappears empty at the lantern and blinks for two seconds, during which nothing can touch it. The moon waits until the blinking stops.
  - **A spill** always fits: the firefly pool has room for the busiest field, its wisps and the largest spill.
  - **Fireflies drifting in** never appear within reach of the jar. If the next entry point is within reach, the next one in the table is used.
  - **The last life lost to moonset** ends the game, as any other last life does.
  - **Replaying a night** resets everything the night changed: the jar's load, the banked count, the night's points, all three pools, the spawn table's position, the moon, the glow, any bat warning, the sound playing, every grace timer and the attribute layer. A new game also resets the score, the night and the endless pass.
  - **Colours left behind:** each frame, a cell a mover has left takes back its colour from a copy of the scenery's attributes, so the lantern, the moon row and the grass never keep a mover's colour.
- **Feedback:**
  - A catch makes a chirp, and the jar's glow steps up visibly at 1, 4 and 8.
  - Banking plays a rising run of notes, longer for a bigger load, and the points appear by the lantern.
  - A moth knock makes a dull clink, and the spilled fireflies scatter.
  - A bat makes a squeak before it swoops and a crash when it strikes.
  - The moon's last stretch is marked, and a warning sound plays as it begins.
- **Progress:** the bottom row shows the score, the night's points, the jar's load, the fireflies banked against the target, the night, the lives and the high score.
- **Failure and retry:**
  - Losing the last life ends the game.
  - A key press returns to the title, and another starts a fresh game. The high score is kept until the machine is reset.
- **Game flow:** a title screen with the keys and the high score, the game, a short message before each night naming what's new, and game over. Pause is H, and the game waits until H is pressed again.
- **Content scale:**
  - eight nights, then endless nights
  - a run to midsummer should take about eight minutes
- **Finished-game promise:** all eight nights with every creature and lantern position, the moon clock, banking and its score, lives, endless nights, title and game over, the high score, sound for every event, and a loading screen on a tape that loads on a fresh machine. Stage 25 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **Masked sprites.** Every mover is drawn with exclusive-or (XOR) over a black field, which needs no mask. The next new game teaches masked sprites over a detailed backdrop.
  - **Random numbers.** Spawn points, drift paths and bat lines come from each night's tables. Nights you can learn are a design choice in themselves. A fair random generator comes later in the tree.
  - **Fractional speeds.** Movers step whole pixels, slowed by moving only on some frames. Fixed-point motion comes later.
  - **Joysticks, redefinable keys and options.** Allotment teaches joystick interfaces and menus.
  - **Music.** The game has sound for every event, but no tune. A beeper title tune comes later in the tree.
- **Design risks:**
  - **Hugging the lantern.** A player could bank one firefly at a time near the lantern and never risk anything. Fireflies enter only on the edges farthest from the lantern, and the targets and the moon push the player out into the field. The playtest checks that banking one at a time can't meet night 4's target.
  - **Banking just under a glow step.** Carrying three keeps the jar dim. Whether that's the best play depends on the moon's length, which the playtest sets so that small loads stop meeting the target from night 4.
  - **Moths that trap the jar.** Several homing moths, or a pair closing from both sides, could pin a full jar in a corner. No moth is as fast as the jar, and a knock sends a moth away. The playtest checks that a full jar can reach the lantern from anywhere on nights 5 and 8.
  - **Flicker.** Erasing and redrawing with XOR flickers if the screen is redrawn while the beam is passing. Drawing starts straight after the frame interrupt, in screen order from the top. Captures and play by eye check the busiest night.
  - **The drawing budget.** Night 8 has up to 19 fireflies and wisps, 6 moths, 2 bats and the jar. Not all of them can be erased and redrawn every frame. Fireflies are small and drift slowly, so half of them update each frame; moths, bats and the jar update every frame. The budget is measured, not assumed, on the 48K, where contended memory makes it tightest.
  - **Colour clash.** Two movers in the same 8×8 cell share one colour. The priority rule keeps the jar visible, and the field is black, so clash shows only as a brief colour change, never as a hidden jar.
  - **Unfair bats.** A bat from the jar's own edge could be unavoidable. The edge marker gives a second's warning, and a bat whose line starts within reach of the jar takes the mirrored line instead.
  - **Spills that cost nothing.** If spilled fireflies stayed beside the jar, a knock would cost only a moment. They fly to the far side first, so a knock costs a trip.

### Nearest authored games

Inspected:
- the published Meteor Storm course on the Spectrum, which Jarful replaces as the opener
- the [Allotment brief](../allotment/brief.md), which follows it
- the [Flock rebuild plan](../../../../plans/2026-12-01-flock-rebuild.md), where animals react to the player
- the NES [Pop-up brief](../../../nintendo-entertainment-system/games/pop-up/brief.md), another first game written to this format

How they compare:
- **Meteor Storm** asks the player to dodge and collect while the course moves. In Jarful the player chooses where to go, and the choice that matters is when to go home.
- **Flock** moves animals by pressure from the dog. In Jarful the creatures react to the jar's glow, which the player controls only by how much they carry.
- **Pop-up** fixes everything in place. In Jarful everything moves.

Jarful is a collect-and-return arcade game. The genre's best-known Spectrum example is Ultimate's Jetpac (1983), where the player carries parts and fuel back to a rocket while shooting aliens. Jarful has no shooting. Its load draws the danger, and banking is the player's choice rather than a fixed sequence. The fireflies, jar, glow, moths, bats, wisps, lantern and moon clock are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - the bitmap's layout in thirds and character rows, and finding the address of any pixel row
  - the attributes: one ink, paper, BRIGHT and FLASH setting per 8×8 cell
  - the 50 Hz frame interrupt, taken over with interrupt mode 2 and a vector table
  - the beeper, through bit 4 of port 254
  - contended memory, only as a rule: code and data stay above address 32768, and the budget is measured on the 48K
  - tape loading, with a loading screen
- **Programming:**
  - sprites drawn with XOR at any pixel position, shifted into place
  - an object pool: fixed-size records, an index register, and free and busy slots
  - a game loop paced by HALT and a frame counter
  - rectangle overlap for collision, using stored positions, never pixel colours
  - steering towards a target, one step at a time, and away from one
  - object kinds within a pool: fireflies and wisps share one, drawn and touched differently
  - a priority order for attributes where movers share a cell, restored each frame from a copy of the scenery's attributes
  - decimal digits for the score, one per byte, with a carry between them
  - a lookup table in place of arithmetic, for the bank values
  - a drawing budget: measuring a frame's work with the border colour, and updating half a pool each frame
  - beeper effects in short slices, one slice per frame, so the game keeps running while they play
  - each night as a row of a table
- **Game design:**
  - risk and reward in when to bank
  - a clock that makes waiting costly
  - two kinds of danger, one that costs progress and one that costs a life
  - telegraphing before a hazard strikes
  - a difficulty curve in eight steps, a climax, and an open-ended mode for mastery

**Skill tree:** Jarful introduces the techniques today's Meteor Storm does (`pixel-sprites`, `object-pools`, `collision`, `frame-clock`, `drawing-budgets`, `beeper-effects`, `loading-screen`) and also `attribute-clash-handling` and `decimal-scores`, which no game yet introduces.

**Reinforced:** registers and memory, screen bytes, keyboard reading, calls and the stack, counted loops, and debugging with evidence, all from Meet Assembly. Meet Assembly's clock borrowed the ROM's interrupt; Jarful takes it over, as Meet Assembly promised.

**Starting point:** Meet Assembly's eight lessons. A reader arriving from another Z80 course can start at unit 1, which restates the screen layout and the keyboard.

**Connections that exist:**
- **Spectrum patterns:**
  - [keyboard reading](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/input/keyboard-reading/)
  - [eight-way direction](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/eight-way-direction/)
  - [bitmap addressing](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/bitmap-addressing/)
  - [pre-shifted sprites](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/pre-shifted-sprites/)
  - [sprite lifecycle](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/sprite-lifecycle/)
  - [attribute writing](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/attribute-writing/)
  - [attribute clash](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/attribute-clash/)
  - [object pool](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/object-pool/)
  - [rectangle overlap](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/physics/rectangle-overlap/)
  - [game loop with HALT](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/game-loop-halt/)
  - [decimal format](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/decimal-format/)
  - [numeric display](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/numeric-display/)
  - [game flow](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/game-flow/)
- **Cross-platform patterns:**
  - [collect and respond](https://code198x.com/patterns/cross-platform/framework/collect-and-respond/)
  - [escalation as data](https://code198x.com/patterns/cross-platform/framework/escalation-as-data/)
  - [grace window](https://code198x.com/patterns/cross-platform/physics/grace-window/)
  - [blink on a clock](https://code198x.com/patterns/cross-platform/rendering/blink-on-a-clock/)
- **Vault:**
  - [ULA](https://code198x.com/vault/hardware/ula/)
  - [Z80](https://code198x.com/vault/hardware/z80/)
  - [Spectrum hardware ports](https://code198x.com/vault/reference/zx-spectrum-hardware-ports/)
  - [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/)

**Authoring work, not yet written:**
- a pattern for steering towards a target one step at a time
- a pattern for beeper effects played in slices across frames
- a pattern for updating half a pool each frame
- a Vault entry on the collect-and-return genre, once its history is sourced

**Neighbouring games:** Meet Assembly comes before. Allotment follows. Its pests come from Jarful's object pool. Allotment adds what Jarful leaves out: joysticks, menus and options, and enemies that think in states. The new game after Allotment teaches masked sprites over a detailed backdrop, which Jarful's black field avoids.

## Target and tools

- **Runtime hardware:** a 48K Spectrum or any later model: 128K, +2, +2A, +3 or a Pentagon. Keyboard only. Q, A, O and P move, two together for diagonals; H pauses.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect. It writes the snapshot each unit runs and, in the last stage, the tape.
- **Graphics:** sprite and loading-screen data are supplied as bytes, with their PNG sources, converted with Build198x's image converter. Each unit says what the bytes are.
- **Emulator:** Emu198x-Spectrum, with scripted input and capture runs for evidence. Its 48K model sets the drawing budget; the 128K and Pentagon models check the game runs the same.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** sprite shifting is done at runtime; art conversion happens at build time.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the jar, lantern, fireflies, wisps, moths, bats, moon, font digits, meadow edge and loading screen, with their PNG sources. The learner may replace any of them, within the budgets below.
- **Look:**
  - The field is black. A low line of grass at the bottom and the lantern are the only scenery, and no mover crosses the grass. The lantern stands on a post or hangs from a branch, depending on where the night puts it.
  - The fireflies are yellow, the wisps green, the moths white, the bats magenta, the jar cyan and the lantern bright yellow.
  - The jar's glow steps from dim cyan to BRIGHT, then to BRIGHT with its ink cycling.
  - Where movers share a cell, the priority is jar, then bat, then moth, then wisp, then firefly.
  - The look is crisp and spare, in the style of the best single-screen Spectrum games of the mid-1980s. The art is drawn on Jarful's own art board, original, and checked against well-known games before it's frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | One frame | Erase and redraw of every mover that updates this frame, plus the game's logic and one beeper slice. Measured on the 48K with a border-colour stripe. |
  | Firefly pool: 20 | Fireflies and wisps. The busiest field (12 fireflies and 2 wisps on night 8) plus the largest spill (5). |
  | Moth pool: 6; bat pool: 2 | Night 8's maximums. |
  | Sprite sizes | Jar 16×16; moths and bats 16×8; wisps 8×8; fireflies 8×4. |
  | Screen space | The top row holds the moon; the bottom row the status line; the grass sits above it. Movers stay between them. |
- **Sound:** catch, bank (longer for bigger loads), moth knock, bat warning, bat strike, moon warning, night clear and game over. All on the beeper, played in slices across frames.
- **Accessibility:**
  - Each creature differs in shape and movement, not only colour.
  - The jar's load is shown in the status line as a number, as well as by its glow.
  - Bats warn by sound and by an edge marker.
  - Nothing flashes the whole screen.
  - The browser player's keyboard layout is checked so diagonals are comfortable.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The meadow: black field, grass and lantern | Recap: the screen bytes and attributes, in a fresh project | Field drawing, lantern data | Capture matches the art; build passes |
| 2 | The jar sits anywhere, to the pixel | Finding a pixel row's address; shifting a sprite into place; drawing with XOR | Jar data, draw routine | Captures at eight X positions show the jar shifted correctly |
| 3 | The jar moves smoothly with no trail | Erasing by drawing again with XOR | Erase-and-redraw | A scripted run leaves the field clean |
| 4 | The jar moves in eight directions and stops at the edges | Recap: keyboard reading; two keys at once; opposite keys cancelling; bounds | Input and bounds | Scripted presses move it each way, stop it at every edge, and hold it still on opposite keys |
| 5 | The jar moves exactly once a frame | Interrupt mode 2, a vector table and a frame counter, taking over Meet Assembly's borrowed clock | Interrupt setup, HALT loop | Frame-counter readings match frames elapsed in Emu198x |
| 6 | One firefly drifts across the field | An object with its own position and speed | Firefly data and update | Capture sequence shows steady drift |
| 7 | Touching the firefly catches it | Rectangle overlap from stored positions | Collision check | Scripted touches catch; near misses don't |
| 8 | Many fireflies drift at once | An object pool: fixed-size records, an index register, free and busy slots | Firefly pool | Inspector shows each record; a full pool takes no more |
| 9 | Caught fireflies are replaced from the far edges | Filling a free slot from a table of entry points; skipping one within reach | Spawn table | Scripted catches keep the count steady; no spawn lands within 24 pixels of the jar or on the lantern's side |
| 10 | Touching the lantern banks the load and scores it | A ten-entry table of bank values; decimal digits with a carry; the night's points held apart | Bank table, score | Scripted banks of 1, 4 and 10 add 10, 160 and 1,000 to the night's points |
| 11 | Every mover has its colour, and the jar always shows | Attributes per cell, written in priority order and restored from a copy of the scenery's | Attribute pass, scenery copy | Captures with movers sharing cells show the jar's colour; the lantern's cells keep their colour after the jar leaves |
| 12 | The jar glows as it fills, and fireflies blink | Changing attributes without touching pixels; a blink on the frame clock | Glow steps, blink timer | Captures at loads 0, 1, 4 and 8 show each glow step |
| 13 | Moths drift; a moth knocks the jar and half the load spills | A second pool; spilling into free firefly slots, flying away; a grace time | Moth pool, spill | Scripted knocks on loads of 1, 3 and 10 spill 1, 2 and 5; spilled fireflies reach the far side before they can be caught |
| 14 | Moths home on the glow | Steering one step towards a target; a range from the glow step; a speed ceiling | Homing | Scripted runs show range growing with load; a full jar outruns any moth |
| 15 | The busiest field runs at full speed without flicker | Measuring a frame with the border colour; half the fireflies each frame; drawing from the top straight after the interrupt | Update order, budget split | Border stripe stays inside the frame on night 8's field in the 48K model; captures show no torn sprites |
| 16 | Every event has a sound | The beeper on port 254; effects in slices, one per frame | Sound tables, slice player | Audio captures hold each sound; frame counter shows no missed frames while sounds play |
| 17 | The moon crosses the sky; a target ends the night | A clock read from the frame counter; winning adds the night's points, moonset loses them | Moon, target | Scripted nights end on the target and on moonset; target and moonset in one frame favours the target; a moonset leaves the score unchanged |
| 18 | Bats swoop after a warning; lives are lost and the jar returns | A third pool; telegraphing; a mirrored line when the jar is near the start; lives and a grace time after loss | Bat pool, lives | Scripted strikes cost a life and the load; nothing touches the blinking jar; a jar at a line's start makes the bat take the mirrored line |
| 19 | Eight nights, each from a table, with the lantern in a new place | Each night as a row of data; resetting everything a night changed | Night table, reset | Scripted runs start each night with its counts, target and lantern; a replay after moonset matches a fresh start of the night |
| 20 | Fireflies shy from the jar from night 4 | Steering away rather than towards | Shy rule | Scripted approaches on night 4 make fireflies move away |
| 21 | Moths hunt in pairs from night 5 | Two objects aiming at offsets either side of one target | Pair rule | Scripted runs show a pair closing from both sides; a full jar still escapes |
| 22 | Wisps lead the player astray from night 7 | Object kinds within one pool, drawn and touched differently | Kind field, wisp data | The jar passes through a wisp; captures show wisps distinct from fireflies |
| 23 | Title, pause, messages before each night and game over; the high score is kept | A state for each screen; comparing decimal numbers digit by digit | Game flow, high score | Scripted games pass every state; each night's message names what's new; a lower score leaves the high score, a higher one replaces it |
| 24 | Endless nights after midsummer | Repeating the table harder each pass, up to ceilings and a floor; a score that stops at its top | Pass counter, ceilings | Scripted passes add moths and speed, stop at the ceilings and the moon's floor; a score near 999,999 stops there |
| 25 | The game on tape, with a loading screen | A tape with a loading screen and the code; snapshot versus tape | Tape build, loading screen | A fresh tape load on the 48K, 128K and Pentagon models plays, ends and retries. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a catch at every glow step, and a full jar passing through a firefly
  - banking 1, 4 and 10, and touching the lantern with an empty jar
  - a moth knock at each glow step, including a jar of one, and a second knock within the moth's grace time
  - spilled fireflies flying to the far side before they can be caught
  - a pair of moths closing on a full jar, and the jar escaping
  - the jar passing through a wisp
  - a catch and a knock in the same frame
  - a bat strike, and a bat and a moth in the same frame
  - target and moonset in the same frame
  - the last life lost to moonset, and a moonset leaving the score unchanged
  - a bat whose line starts within reach of the jar taking the mirrored line
  - spawns after a catch never landing within reach of the jar or on the lantern's side
  - a replayed night matching a fresh start of that night, including the lantern's colours
- **Score:** banks score the expected totals, digits roll over 9, 99, 999 and 9,999 correctly, and the score stops at 999,999. The high score survives a new game; reset clears it, and the lessons say so.
- **Boundaries:**
  - Night 8's field fits its pools, and a spill always fits.
  - Endless passes stop at the moth and bat speed ceilings and the moon's floor, and a scripted skilled run still banks the target at the floor.
  - The jar stops at every edge and never enters the grass or the status line.
- **Retry:** a new game from the title clears everything but the high score. A scripted second game matches a first.
- **Drawing budget and flicker:** the border-stripe measure on the 48K model for night 8's busiest moment, and captures checked by eye for torn sprites.
- **Models:** the finished tape loads and plays on the 48K, 128K, +2A and Pentagon models in Emu198x. The frame lengths differ by model, so the moon's timing is checked on each; a night may run slightly longer on the Pentagon, and the lessons say why.
- **Playtests:**
  - first with nights 1–4, then the whole game
  - checking that banking one at a time can't meet night 4's target
  - checking that a full jar can reach the lantern from anywhere on nights 5 and 8
  - checking whether banking at three, just under the second glow step, is the best play
  - checking that the lantern's positions give each night a different shape
  - checking that bats are avoidable after their warning
  - checking that the glow steps are readable at a glance
- **Sound and timing:** checked by ear and from audio captures, not screenshots.
- **What would change this design:**
  - If hugging the lantern still pays, fireflies are banned from spawning in the lantern's half of the field during later nights.
  - If half-pool updates make fireflies look jerky, their drift slows so a two-frame step looks smooth.
  - If XOR flicker can't be controlled on night 8, the swarm shrinks.
- **Patterns to extract:** steering towards a target, beeper effects in slices, half-pool updates, and attribute priority restored from a scenery copy.
