# Allotment — game brief

**Status:** Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Before that: agreed by the owner on 30 November 2026, to teach the tile-map
techniques in the [Spectrum skill tree](../../curriculum.md). Nothing is built
yet; the next step is a native prototype of the central planting decision.
"Allotment" is a working title.
**Target:** Stock 48K ZX Spectrum, PAL, Z80 assembly. Keyboard, or a Kempston
or Sinclair joystick. Tape loading.
**Role:** An assembly game after Jarful that introduces tile maps, grid
pathfinding, enemy state machines, joystick interfaces and menus.

Apply [the charter](../../../../PROJECT.md) and
[game-brief guidance](../../../../specifications/brief.md). Implementation
state was checked against `website/src/content/modules/` and the tree on
30 November 2026.

## Experience and scope

Grow a prize marrow on an allotment through one season and get it to the
village show. Rabbits, slugs and pigeons come in through gaps in the boundary
hedge and head for the marrow. Between and during the nightly raids, the player
moves a cursor over the plot and plants hedges, puts up scarecrows and sets slug
traps. Every hedge changes the route the pests take, so the player is building
the maze the pests must solve.

The central decision is where to make the pests walk. A long, winding path
gives scarecrows and traps more time to work, but hedges cost compost, and the
plot has room for only so many. The game refuses any planting that would seal
the marrow off completely: there must always be a way in. That rule makes the
puzzle fair and makes pathfinding part of the rules, not only of the enemies.

**The season.** About eight weeks, each a night raid of a few minutes. Pests that
reach the marrow eat some of it; a week without damage lets it grow. Compost
comes from each week survived and each pest turned away. The season ends at the
show, where the marrow's weight is the score. The game keeps the best weight for
the session. A marrow eaten away ends the season early; the player can retry the
week or start a new season.

**Pests** differ in how they move, so each asks a different answer:

- **Rabbits** are quick, follow the shortest path, and flee from a scarecrow for
  a while before coming back.
- **Slugs** are slow, follow the same path, and stop to eat seedlings along the
  way; a trap catches them.
- **Pigeons** fly straight to the marrow over hedges; only a scarecrow turns
  them.

**Session length.** A season of 10 to 15 minutes.

**Exclusions.** No shooting, no player character moving through the plot, no
scrolling, no randomly generated plots. The plot is one screen. Weather, a
second crop and more pest types are possible later, not part of this brief.

**Design risks.** Tower defence is a later genre than the Spectrum's own
library; this brief makes no claim that the game is typical of the period. A
dominant layout (one long zigzag that wins every week) would flatten the
season; pigeons and changing hedge gaps exist to break it, and the prototype
must test for it. Pests that path perfectly can feel mechanical, so rabbits
fleeing and slugs stopping to eat give them visible character.

### Nearest games

Checked against every module catalogue in `website/src/content/modules/` and the
Spectrum skill tree:

- **Night Patrol** (Spectrum BASIC, published): the player sneaks past a guard
  on a fixed map. Here the player never enters the map; they change it, and the
  enemies find their own way.
- **Maze chases** (C64 BASIC and assembly, Amiga assembly, NES assembly,
  published; Spectrum assembly's Nibble Run, a coming-soon slot being retired):
  enemies chase a player through a fixed maze. Here nothing chases the player,
  and the maze is the player's work.
- **Flock** (Amiga assembly, published): the player guides sheep home past
  hazards. Here the animals are the threat.
- **The flooded complex** (Spectrum assembly, proposal, docs#324): exploration
  of a changing map. It follows this game and builds on its tile maps.

No catalogue holds a game where the player builds the maze.

## Controls and feedback

Move the cursor with O, P, Q and A, or a joystick; plant with Space or fire;
cycle hedge, scarecrow and trap with M. H holds the raid while the player
plans. A title menu chooses keys, Kempston or Sinclair joystick before play.

A refused planting flashes the cell and makes a short low sound, so the player
learns the sealing rule from the game. A key shows the path the pests will take
now, drawn over the plot; it makes the pathfinding visible and is a real aid to
planning. Pests show their state: a fleeing rabbit faces away, a feeding slug
stops. The marrow's size on screen and a weight readout show damage and growth.

## Learning and connections

**Introduces:**

- **Tile maps.** The plot is a grid of 16 × 16-pixel tiles, held as a byte per
  cell and drawn from that data. Tiles sit on character cells, so each tile owns
  its attributes. Pests take the colours of the cells they cross, and the plot's
  colours are chosen so that stays readable; handling attribute clash properly
  is a later technique.
- **Grid pathfinding.** A breadth-first search from the marrow fills a distance
  map; every pest steps to a neighbour one closer. One search serves every pest,
  and it runs again only when the plot changes. The same search decides whether
  a planting would seal the marrow off.
- **Enemy state machines.** Each pest has a state (enter, walk, eat, flee,
  caught) and a table of what each state does each frame.
- **Joystick interfaces.** Reading the Kempston port and the Sinclair keys, and
  letting the player choose.
- **Menus and options.** A title menu and the planting choice.

**Reinforces** from Meet Assembly and Jarful: registers and memory,
keyboard input, screen bytes, pixel sprites, object pools (the pests), the frame
clock, drawing budgets (many pests at once) and beeper effects.

A reader arriving without Jarful needs Meet Assembly's registers, memory
addresses, calls and branches, and Jarful's sprites and object pool. The
opening lessons recall each briefly.

**Upgrade from a naive version.** First, a rabbit steps towards the marrow in a
straight line and gets stuck behind the first hedge. That failure is the reason
for the search, which replaces it.

**Connections.** The Spectrum assembly Pattern Library already has a shortest
grid path, a flood fill and a state-machine loop
(`website/src/content/patterns/sinclair-zx-spectrum/assembly/ai/bounded-grid-path.mdx`,
`ai/bounded-flood-fill.mdx`, `framework/state-machine-loop.mdx`). The game's
search works over the whole plot rather than a bounded grid; the lessons
should link the patterns and explain the difference. The Craft's game AI
module and Maths for Games' grid distance are candidate links once their pages
are checked.

**What follows.** The tree opens world data and persistent state (the flooded
complex), line clears, scrolling over a tile map, compressed levels and, with
128K paging, larger maps and influence maps.

## Target and tools

Runtime: stock 48K Spectrum, PAL. Optional Kempston interface or a Sinclair
joystick (Interface 2 or a +2's ports, which read as keys). Tape loading.

Development: sources in
`code-samples/sinclair-zx-spectrum/assembly/allotment/`, built with Asm198x
(`--dialect pasmonext --cpu z80`, tape output with loader). Run on Emu198x's
48K model, which has a Kempston joystick; driving it from a capture script is
to be verified. Tiles and sprites are drawn as original art and converted with
`build198x image`. No build or execution result is claimed by this brief.

## Graphics, sound and content

**Graphics.** Original tiles for soil, hedge, path, seedlings, scarecrow, trap
and the marrow bed, and pixel sprites for the three pests. Pests must read by
shape, not colour alone. The marrow grows through a few drawn sizes.

**Sound.** Beeper effects for planting, a refused planting, a pest caught, a
pest fleeing and the marrow being eaten. Silence during planning.

**Content.** One plot layout per week, as data, with hedge gaps that move
between weeks so a single layout cannot win the whole season. Raid make-up per
week (how many of each pest, and when) as a table.

**Credits.** All art, sound and text are original.

## Runnable development sequence

| Stage | Playable or inspectable result | New idea and local explanation | Changes | How to check it |
|---|---|---|---|---|
| The plot | The plot drawn from data; a cursor plants hedges | A tile map: one byte per cell, drawn by look-up | Plot data, tile graphics, cursor | Drawn plot matches the data; edges; planting on every tile type |
| A rabbit gets in | One rabbit walks straight at the marrow and sticks behind a hedge | Pests as tile-to-tile movement with pixel steps between | Rabbit sprite and movement | It reaches an open marrow; it sticks behind a hedge (the failure taught) |
| Finding the way | The rabbit always finds a route; the path key shows it | Breadth-first search into a distance map, re-run on change | Search, distance map, overlay | Shortest route on hand-made plots; recomputes after each planting |
| Keep a way in | Sealing plantings are refused | The search as a rule check | Placement check, refusal feedback | Every sealing planting refused, every other allowed |
| A raid | Waves of rabbits from the gaps; the marrow loses weight | An object pool of pests driven by a raid table | Raid table, damage, end of night | Pests never pass through hedges; damage counted once per bite |
| Scarecrows and traps | Rabbits flee and return; slugs feed and get caught | Pest state machines | States, scarecrow radius, traps | Each state's entry and exit; fleeing pests rejoin the path |
| Pigeons | Pigeons fly straight over hedges | Two movement rules in one state machine | Pigeon type | Pigeons ignore hedges and turn only at scarecrows |
| The season | Eight weeks, compost, growth and the show | Week flow, economy, result and best weight | Season data, show screen | Full season won and lost; retry week; new season resets everything **(finished-game promise)** |
| Title and controls | Menu, joystick choice, instructions, tape | Menus; Kempston and Sinclair reading | Title, menu, input layer | Each control scheme; held keys at start; fresh tape load |

Exact lesson boundaries follow the accepted prototype, not this table.

## Verification and finishing

Scripted checks: the distance map against hand-worked plots; refusal of every
sealing planting on test plots; no pest crossing a hedge; one damage per bite;
state transitions for each pest; a complete season both won and lost; reset of
all state on a new season; each control scheme, including held keys at the
title. Captures confirm drawing; sound is listened to; the owner plays a full
season before acceptance.

**What would change this recommendation:** one layout winning every week,
raids too short for planting choices to matter, a search that costs a visible
stall when the plot changes, or pests that look as if they cheat. Fix the
central planting decision before adding pest types.

**Pattern Library.** The whole-plot distance map with the sealing check is a
candidate pattern, linked back to this game.
