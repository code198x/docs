# Fresh Coat — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026. The owner chose the concept from three. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding it raised. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | After [Rink](../rink/brief.md) and before [Dash, rebuilt](../dash/brief.md). It stands on its own; the [skill tree](../../curriculum.md) recommends the order. |
| **Target** | NES, Famicom or a Dendy-style clone, NTSC or 50 Hz (detected at start-up); one or two standard controllers; NROM cartridge (32 KB program, 8 KB tile data) |
| **Implementation state** | Nothing built. Source will live in code-samples under `nintendo-entertainment-system/assembly/fresh-coat/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/fresh-coat/`. |

## Experience and scope

A painter must repaint every ledge on the front of a building. Each ledge tile changes colour as the painter walks over it. Ladders join the floors, gaps between ledges need a jump, and pigeons patrol the ledges. The bucket holds a limited amount of paint, and paint pots on the building refill it. A building is finished when every ledge tile is painted, and then its windows light up.

Moment to moment, the player times walks and jumps around the pigeons. Across a building, the route is the puzzle: which ledges to paint before the bucket runs dry, when to detour to a pot, and how to cover the far corner without walking back over finished paint. The bonus clock pulls them towards the shortest route.

- **The painter:**
  - walks, climbs ladders, and jumps
  - a jump has a fixed height, and its direction is chosen at take-off; with no direction pressed it goes straight up; it can't be steered in the air
  - ladders can't be caught in the air, only climbed from a ledge
  - a fall from any height is safe; the painter lands and carries on
  - a ceiling stops a jump short
- **Paint:**
  - every ledge tile walked on is painted, using one measure of paint; tiles already painted cost nothing
  - jumping over a tile doesn't paint it
  - the bucket holds 24 measures; a pot refills it completely, and every pot can be used any number of times
  - an empty bucket paints nothing, and the painter can still walk to a pot
- **Pigeons:**
  - each walks back and forth along its own section of a ledge, turning at the ends; two pigeons' sections never overlap
  - patrols end short of ladder tops, so the top of every ladder is safe ground
  - no pigeon patrols a ledge where a ceiling cuts the jump short, so every pigeon can be jumped
  - touching one costs a life
  - jumping over one scores, but each pigeon only once per building, so there's nothing to farm
  - later buildings have more pigeons and faster ones
- **Drips:** from building 3, gutters drip. A drip gathers visibly before it falls straight down, for longer than a whole jump lasts, so a jump already under way can always clear it. A hit costs a life.
- **The bonus clock:**
  - counts down from the start of each building
  - what's left is added to the score when the building is finished
  - at zero, a life is lost and the clock restarts
- **Buildings:**
  - eight buildings, each one screen: a house, a shop, a school and a lighthouse among them, each with its own palette
  - after building 8, the eight repeat with faster pigeons and a shorter clock, for score
- **Lives:**
  - three, with one extra life at a set score
  - a lost life restarts the painter at the building's start, and keeps every painted tile
- **Players:** one or two, chosen on the title screen. Two players take turns, each with their own buildings, painted tiles, lives and score. Start and Select are read from controller 1.
- **Feedback:**
  - a brush stroke for each painted tile
  - the tile count left shown beside the bucket gauge
  - a slosh at a pot
  - a coo before a pigeon turns
  - a splash when hit
  - a short tune as the windows light up
- **Failure and retry:** game over returns to the title screen, keeping the high score.
- **Content scale:** eight buildings. Painting one takes about two minutes, so a first run to building 8 takes about twenty.
- **Finished-game promise:** the title screen, one and two players, all eight buildings and the repeating loop, paint, pots, ladders, jumps, pigeons, drips, the bonus clock, lives, the high score and sound for every event. Stage 23 of the sequence fulfils it. Stage 24, designing your own building, extends it.
- **Deliberate exclusions:**
  - **Scrolling.** Each building is one screen. Dash, rebuilt teaches scrolling.
  - **Steering in the air, and jumps that vary with the press.** Dash, rebuilt teaches jumps that feel right. Fresh Coat's committed jump is a deliberate early-1980s feel, and it makes route planning matter.
  - **One-way platforms and slopes.** Later techniques.
  - **A separate jump for each region by hand.** Speed constants for each region are recapped from Rink and applied to the jump. Scaling the jump's speed and gravity together keeps its height and length the same at 50 and 60 Hz.
- **Design risks:**
  - **Unpaintable tiles and traps.** A badly laid-out building could hold a tile no route reaches, or a pocket the painter can fall into and never leave. Every building is checked both ways: every tile can be reached, and from everywhere the painter can stand, the start can be reached. A scripted reference run also paints every tile and passes every pigeon without a hit.
  - **Committed jumps that feel unfair.** A fixed arc into a pigeon is the player's mistake only if the arc is readable. The arc is the same everywhere, and the first building teaches it with no pigeons near a gap.
  - **Respawning into danger.** The start point sits on a ledge no pigeon patrols, under no gutter.
  - **Sprite limits.** The painter is two sprites wide, a pigeon two, a drip one. No more than two pigeons share a ledge, so a row holds at most seven.

### Nearest authored games

Inspected:
- the [Dash brief](../dash/brief.md) and today's published Dash
- the [Rink brief](../rink/brief.md)
- the [Orchard brief](../orchard/brief.md)
- the list of family briefs, which holds no painting or tile-covering game

How they compare:
- **Today's Dash** is a single-screen platformer about running and collecting; Dash, rebuilt is a scrolling race. Fresh Coat's goal is covering every tile, so the route, not speed, is the challenge.
- **Rink** is about momentum on open ice. Fresh Coat is about exact positions on a grid of ledges.
- **Orchard** has catching and banking, with no platforms.

Fresh Coat belongs to the tile-covering and single-screen platform genres. Its painter, buildings, paint supply and pigeons are original.

## Learning and connections

**Introduced:**
- **Programming:**
  - tile collision: turning a position into a row and column, and asking the level what's there
  - a building's tiles read from its data in ROM, with the painted state kept as one bit per ledge tile in RAM
  - a fixed-height jump: an upward speed, gravity, landing, and a ceiling
  - ladders: climbing, and getting on and off
  - tile properties from a table: solid, ladder, paintable, pot
  - patrols: walking between two ends and turning
- **Tools:** breakpoints, watching variables and stepping through code with Debug198x symbols in Emu198x. The first real collision bug is found this way, not by reading numbers on screen.
- **Game design:**
  - routes as puzzles
  - a resource that shapes the route
  - level design that guarantees every tile can be reached

**Reinforced:** from the first three games:
- the painter as a multi-sprite character with animation and flipping
- fixed-point speeds, for the jump and fall, with Rink's constants for each region
- box collision, for pigeons and drips
- the update queue, for painted tiles and the bucket gauge
- game states, two players, decimal score and the high score
- random numbers, for when drips gather

**Starting point:** Rink, as knowledge rather than code. A reader arriving from elsewhere needs multi-sprite characters, fixed point and box collision; the first unit restates them.

**Connections that exist:**
- **NES patterns:**
  - [tile properties](https://code198x.com/patterns/nintendo-nes/assembly/rendering/tile-properties/)
  - [tile map](https://code198x.com/patterns/nintendo-nes/assembly/rendering/tile-map/)
  - [ladder controller](https://code198x.com/patterns/nintendo-nes/assembly/physics/ladder-controller/)
  - [endpoint patrol](https://code198x.com/patterns/nintendo-nes/assembly/framework/endpoint-patrol/)
  - [jump windows](https://code198x.com/patterns/nintendo-nes/assembly/physics/jump-windows/), as a contrast to Fresh Coat's committed jump
  - [dirty cells](https://code198x.com/patterns/nintendo-nes/assembly/rendering/dirty-cells/)
- **Vault:**
  - [tile collision](https://code198x.com/vault/techniques/tile-collision/)
  - [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/)

**Authoring work, not yet written:**
- a pattern for a reachability check over a single-screen level
- a Vault entry on Debug198x, once its format page is public

**Neighbouring games:**
- **Rink** comes before.
- **Dash, rebuilt** follows, with what Fresh Coat leaves out:
  - the committed jump can't be steered
  - each building fits on one screen
  - the painter walks at one speed

## Target and tools

- **Runtime hardware:** an NES or Famicom with one or two standard controllers. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file and Debug198x symbols.
- **Debugger:** Emu198x-NES reading Debug198x symbols, for breakpoints by label, watched variables by name, and stepping. The debugging units are checked against the released Emu198x before they're written.
- **Graphics:** the Build198x NES tiles converter, which learners met in Rink.
- **Emulator:** Emu198x-NES, with scripted input and capture runs for evidence.
- **On the website:** each unit's program runs in the browser player. The debugging units run in Emu198x on the learner's machine.
- **Build time versus runtime:** buildings and the reachability check are prepared at build time. The collision map, painting and hazards run at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the buildings, the painter, the pigeons, the drips, the pots and the title screen, with their PNG sources. Learners who drew their own skater in Rink can draw their own painter the same way.
- **Look:** the Dash [art board](../dash/art-board/README.md) sets the drawing style. Unpainted ledges are weathered grey with cracks; painted ones are bright and clean, so progress reads across the screen. Painting changes a tile, not its palette area, so each 16×16 area's palette holds both the old and the new colours.
- **Animation:** the painter walks, climbs, jumps, paints with a brush flick and celebrates; pigeons strut, turn and flap.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | Each building's facade, ledges unpainted and painted, ladders, gutters, pots, the font and the title. Buildings share ledge and ladder tiles; facades are where the budget goes. |
  | 256 sprite tiles | The painter's frames, pigeons and drips. |
  | 64 sprites, 8 per scanline | The painter is six sprites, two wide; at most two pigeons per ledge, two wide each; a drip is one. |
  | Four background and four sprite palettes | Each building has its own background palettes, loaded before it's drawn. |
  | Vertical-blank time | Painted tiles, the bucket gauge, the clock and the tile count: a few tiles a frame through the update queue. |
  | RAM | Solidity, ladders and pots come from the building's data in ROM. Only the painted state lives in RAM: one bit per ledge tile, per player. |
- **Sound:** brush strokes, the slosh, jumps, landings, the coo, the splash, the clock's last seconds, windows lighting, an extra life and game over, on the two pulse channels.
- **Accessibility:**
  - Painted and unpainted ledges differ in pattern as well as colour.
  - Pigeons coo before turning.
  - Drips gather before falling.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The first building on screen | Recap: the screen from data | Building 1 | Capture matches the art |
| 2 | The painter stands on the street | Recap: a six-sprite character | Painter | Capture shows the painter in place |
| 3 | The painter walks, animated | Recap: animation and flipping | Walk cycle | A clip shows the cycle both ways |
| 4 | The painter falls until standing on a ledge | Tile collision: position to row and column; asking the building's data what's there | Tile lookup, fall | The painter lands on every ledge in scripted drops |
| 5 | Walking off an edge falls | Checking both feet | Foot checks | The painter falls only when both feet are clear |
| 6 | Walls stop the painter | Checking ahead | Side checks | Scripted walks stop at walls |
| 7 | A snag at ledge corners, found and fixed | Breakpoints, watching variables and stepping with Debug198x symbols | Symbols build option | A breakpoint on the landing code shows the wrong row; the fix lands cleanly |
| 8 | The painter jumps | A fixed-height jump; a ceiling. Recap: fixed-point speeds and speed constants for each region | Jump | Scripted jumps peak at the same height everywhere; a ceiling stops them |
| 9 | Ledges paint as the painter walks | A painted bit per ledge tile, and the screen changed to match. Recap: the update queue | Paint bits, paint rule | Walked tiles change; jumped tiles don't |
| 10 | A building can be finished | Counting what's left | Tile count | Painting the last tile finishes the building |
| 11 | Ladders | Climbing, getting on and off | Ladder rules | Scripted climbs reach every floor; getting off lands on the ledge; a jump past a ladder doesn't catch it |
| 12 | One table for every tile's behaviour | Tile properties | Property table | Each tile behaves by its property in scripted tests |
| 13 | The bucket and the pots | A resource with a refill | Bucket, pots | An empty bucket paints nothing; a pot fills it |
| 14 | Pigeons patrol | Walking between two ends and turning | Pigeon slots | Pigeons turn at both ends, never leave their section, and never reach a ladder top |
| 15 | Pigeons cost lives; the painter restarts safely | Lives, a safe start, painted tiles kept. Recap: box collision | Lives | A hit restarts at the start; painted tiles remain |
| 16 | Jumping over pigeons scores | A test above the pigeon during a jump; a flag per pigeon | Jump-over rule | The first jump over each pigeon scores; later jumps over it don't |
| 17 | The bonus clock | Recap: a decimal countdown | Clock | Zero costs a life and restarts the clock; finishing adds what's left |
| 18 | Drips from gutters | Telegraphed falling hazards, timed at random. Recap: random numbers | Drip slots | A drip gathers for longer than a jump before it falls; a hit costs a life |
| 19 | Sounds for every event | Recap: sound effects | Sound tables | Audio captures hold each sound |
| 20 | Eight buildings | A level format; loading palettes per building | Buildings 2–8 | A scripted reference run paints every tile of every building |
| 21 | The title screen and two players | Recap: game states and turns; a painted map per player | Title, player blocks | Turns keep each player's painted tiles apart |
| 22 | The loop and an extra life | Repeating with harder settings; one extra life at a score | Loop table | Building 9 is building 1, faster; the extra life arrives once only |
| 23 | The high score | Recap: comparing decimal numbers | High score | It survives game over. **Fulfils the finished-game promise.** |
| 24 | Your own building | Designing a level within the layout rules; checking it with a supplied checker | Learner data | The supplied checker passes a good building, and names an unreachable tile or a trap in a bad one |

## Verification and finishing

- **Collision:**
  - scripted walks, falls and jumps on every ledge edge, wall, ceiling and ladder top in every building
  - no position where the painter sinks into a ledge, sticks to a wall or passes through a ceiling
- **Painting:**
  - walked tiles paint once and cost one measure
  - jumped tiles don't paint
  - an empty bucket paints nothing
  - the count reaches zero exactly when the last tile is painted
- **Reachability:** a reference run paints every tile of all eight buildings and passes every pigeon without a hit. The build-time check agrees both ways: every tile reachable, and the start reachable from everywhere.
- **Hazards:**
  - pigeons never leave their section, patrol the start or reach a ladder top
  - drips always gather for longer than a jump before falling
  - no hit lands in the moment after a restart
- **Players:** two players' painted tiles, lives and buildings never mix.
- **Debugging:** the stage 7 bug reproduces from the stage 6 source, and the breakpoint shows it as the lesson describes.
- **Playtests:**
  - the jump and ladders first
  - then buildings 1–4 for routes and the clock
  - then the loop
- **Sound and timing:** checked by ear and from audio captures.
- **What would change this design:**
  - If the committed jump frustrates, the first buildings get narrower gaps, not a steerable jump; steering belongs to Dash, rebuilt.
  - If pots make routes trivial, buildings get fewer pots.
- **Patterns to extract:** painted bits over a ROM level, a committed jump, and safe patrol rules.
- **The checker:** the build-time reachability checker is a supplied tool, explained in stage 24 but not written by the learner. Writing one is a flood fill, a later technique.
