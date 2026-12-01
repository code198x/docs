# NES curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 1 December 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the NES [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

14 techniques, 8 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Simple jumps | 6502 assembly | Controller input | Dash, Fresh Coat |
| Run movement | 6502 assembly | Fixed point numbers, Button edges | Dash, rebuilt |
| Jumps that feel right | 6502 assembly | Run movement, Simple jumps | Dash, rebuilt |
| Tile collision | 6502 assembly | Nametables and attributes, Controller input | Dash, Fresh Coat |
| Box collision | 6502 assembly | OAM sprites | Dash, Orchard |
| Ball tile collision | 6502 assembly | Tile collision | *open slot* |
| Tile grid movement | 6502 assembly | Nametables and attributes, Controller input | *open slot* |
| Aimed shots | 6502 assembly | Fixed point numbers, Box collision | *open slot* |
| Ladders | 6502 assembly | Tile collision | Fresh Coat |
| One way platforms | 6502 assembly | Tile collision | *open slot* |
| Moving platforms | 6502 assembly | Tile collision, Box collision | *open slot* |
| Slopes | 6502 assembly | Tile collision | *open slot* |
| Surface response | 6502 assembly | Run movement, Tile collision | *open slot* |
| Swept collision | 6502 assembly | Box collision | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

18 techniques, 9 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| PPU window palettes | 6502 assembly | 6502 registers memory | Meet the Machine |
| Tile bitplanes | 6502 assembly | PPU window palettes | Meet the Machine |
| OAM sprites | 6502 assembly | Tile bitplanes, NMI frame heartbeat | Dash, Pop-up |
| Metasprites | 6502 assembly | OAM sprites | Rink |
| Sprite animation | 6502 assembly | OAM sprites | Dash, Rink |
| Nametables and attributes | 6502 assembly | Tile bitplanes, Indexed loops | Dash, Pop-up |
| Scrolling column feed | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash, rebuilt |
| Palette swaps | 6502 assembly | PPU window palettes, NMI frame heartbeat | Dash, rebuilt |
| Sprite flipping | 6502 assembly | Metasprites | Rink |
| Sprite priority | 6502 assembly | Metasprites, Nametables and attributes | *open slot* |
| Large sprites | 6502 assembly | Metasprites | *open slot* |
| Sprite multiplexing | 6502 assembly | Metasprites | *open slot* |
| Depth sorting | 6502 assembly | Sprite multiplexing | *open slot* |
| Palette fades | 6502 assembly | Palette swaps | *open slot* |
| Screen shake | 6502 assembly | Scrolling column feed | *open slot* |
| Vertical scrolling | 6502 assembly | Scrolling column feed | *open slot* |
| Colour emphasis | 6502 assembly | PPU window palettes | *open slot* |
| Raster road effects | 6502 assembly | Mid frame PPU updates | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

5 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Stage data | 6502 assembly | Scrolling column feed | Dash, rebuilt |
| Line of sight | 6502 assembly | Tile grid movement | *open slot* |
| Push blocks | 6502 assembly | Tile grid movement | *open slot* |
| Rooms and flip screens | 6502 assembly | Stage data | *open slot* |
| Connected world | 6502 assembly | Rooms and flip screens, MMC3 banking | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

10 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| 6502 registers memory | 6502 assembly |  | Meet the Machine |
| Indexed loops | 6502 assembly | Test and branch | Meet the Machine |
| Subroutines and stack | 6502 assembly | 6502 registers memory | Meet the Machine |
| Debugging by observation | 6502 assembly | 6502 registers memory | Meet the Machine |
| Graphics conversion | 6502 assembly | Tile bitplanes | Rink |
| Debugging with symbols | 6502 assembly | Debugging by observation | Fresh Coat |
| Object pools | 6502 assembly | Indexed loops | Orchard |
| Ring buffer | 6502 assembly | Indexed loops | *open slot* |
| Compression | 6502 assembly | Bit operations, Indexed loops | *open slot* |
| Piece rotation tables | 6502 assembly | Indexed loops | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

12 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Test and branch | 6502 assembly | 6502 registers memory | Meet the Machine |
| Game states | 6502 assembly | Test and branch, Controller input | Dash, Orchard |
| Power up state | 6502 assembly | Game states | *open slot* |
| Timed effects | 6502 assembly | Game states, NMI frame heartbeat | *open slot* |
| Combo state machines | 6502 assembly | Timed effects, Button edges | *open slot* |
| Damage rules | 6502 assembly | Box collision | *open slot* |
| Inventory and economy | 6502 assembly | Indexed loops | *open slot* |
| Turns | 6502 assembly | Game states | *open slot* |
| Undo | 6502 assembly | Ring buffer | *open slot* |
| Lock and clear timing | 6502 assembly | Piece rotation tables, NMI frame heartbeat | *open slot* |
| Keys and doors | 6502 assembly | Rooms and flip screens | *open slot* |
| High score table | 6502 assembly | Decimal counters, Indexed loops | *open slot* |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

7 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Controller input | 6502 assembly | Test and branch | Meet the Machine |
| Button edges | 6502 assembly | Controller input | Pop-up |
| Two player input | 6502 assembly | Controller input | Orchard |
| Button combos | 6502 assembly | Button edges | *open slot* |
| Zapper | 6502 assembly | Controller input, NMI frame heartbeat | *open slot* |
| Four score | 6502 assembly | Two player input | *open slot* |
| Analogue controllers | 6502 assembly | Controller input | *open slot* |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

10 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Number representation | 6502 assembly | 6502 registers memory | Meet the Machine |
| Add subtract carry | 6502 assembly | Number representation | Meet the Machine |
| Bit operations | 6502 assembly | Number representation | Meet the Machine |
| Multi byte numbers | 6502 assembly | Add subtract carry | Meet the Machine |
| Fixed point numbers | 6502 assembly | Multi byte numbers | Rink |
| Decimal counters | 6502 assembly | Add subtract carry | Dash, Pop-up |
| Multiply divide | 6502 assembly | Multi byte numbers, Bit operations | *open slot* |
| Random numbers | 6502 assembly | Bit operations | Orchard |
| Signed numbers | 6502 assembly | Add subtract carry | Rink |
| Distances | 6502 assembly | Signed numbers | *open slot* |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

3 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Tile text | 6502 assembly | Nametables and attributes | Dash, Pop-up |
| Text boxes | 6502 assembly | Tile text | *open slot* |
| Dialogue and flags | 6502 assembly | Text boxes, Game states | *open slot* |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

6 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Patrols and waypoints | 6502 assembly | Box collision | Fresh Coat |
| Chase ai | 6502 assembly | Tile grid movement | *open slot* |
| Grid pathfinding | 6502 assembly | Chase ai, Ring buffer | *open slot* |
| Enemy formations | 6502 assembly | Metasprites | *open slot* |
| Spawn timelines | 6502 assembly | Stage data | *open slot* |
| Bosses | 6502 assembly | Enemy formations, Game states | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

7 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| APU pulse tone | 6502 assembly | 6502 registers memory | Meet the Machine |
| APU sound effects | 6502 assembly | APU pulse tone | Dash, Pop-up |
| Volume envelopes | 6502 assembly | APU sound effects | *open slot* |
| APU music engine | 6502 assembly | Volume envelopes | *open slot* |
| Effects over music | 6502 assembly | APU music engine | *open slot* |
| Dmc samples | 6502 assembly | APU music engine | *open slot* |
| Expansion audio | 6502 assembly | APU music engine | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

10 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| NMI frame heartbeat | 6502 assembly | 6502 registers memory | Meet the Machine |
| Sprite zero split | 6502 assembly | Scrolling column feed, OAM sprites | Dash, rebuilt |
| Region detection | 6502 assembly | NMI frame heartbeat | Pop-up |
| NTSC PAL timing | 6502 assembly | Region detection, Fixed point numbers | Rink |
| Background tile animation | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash, rebuilt |
| Frame budgets | 6502 assembly | NMI frame heartbeat | *open slot* |
| Vblank update buffer | 6502 assembly | Background tile animation | *open slot* |
| Event queues | 6502 assembly | Ring buffer | *open slot* |
| Mid frame PPU updates | 6502 assembly | Sprite zero split | *open slot* |
| MMC3 scanline IRQ | 6502 assembly | MMC3 banking, Mid frame PPU updates | *open slot* |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

2 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Menus | 6502 assembly | Game states, Tile text | *open slot* |
| Text entry | 6502 assembly | Menus, Button combos | *open slot* |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

5 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Reset sequence | 6502 assembly | NMI frame heartbeat | *open slot* |
| CNROM CHR switching | 6502 assembly | Tile bitplanes | *open slot* |
| CHR ram tile streaming | 6502 assembly | Tile bitplanes, NMI frame heartbeat | *open slot* |
| MMC1 bank switching | 6502 assembly | Subroutines and stack | *open slot* |
| MMC3 banking | 6502 assembly | MMC1 bank switching | *open slot* |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

2 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Battery save | 6502 assembly | MMC1 bank switching | *open slot* |
| Famicom disk system | 6502 assembly | CHR ram tile streaming | *open slot* |

## Tracks

### 6502 assembly

Meet the Machine and Dash are published. Dash's rebuild, a scrolling race, sits mid-track. Before it come as many simpler new games as its techniques need, so each concept arrives gently. The owner set that direction on 1 December 2026. Every other technique is an open slot. New games are designed to fill slots, good games first, and each is agreed through a brief. The fourteen coming-soon slots on the website are retiring, but their techniques stay in this tree. The first game targets NROM; mappers arrive with later games that need them.

```mermaid
flowchart TD
  assembly_meet_the_machine["Meet the Machine"]
  assembly_dash["Dash"]
  assembly_pop_up["Pop-up"]
  assembly_orchard["Orchard"]
  assembly_rink["Rink"]
  assembly_fresh_coat["Fresh Coat"]
  assembly_dash_rebuild["Dash, rebuilt"]
  assembly_meet_the_machine --> assembly_dash
  assembly_meet_the_machine --> assembly_pop_up
  assembly_pop_up --> assembly_orchard
  assembly_orchard --> assembly_rink
  assembly_rink --> assembly_fresh_coat
  assembly_rink -.-> assembly_dash_rebuild
  assembly_pop_up -.-> assembly_dash_rebuild
  assembly_dash -.-> assembly_dash_rebuild
  assembly_meet_the_machine -.-> assembly_dash_rebuild
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | teaching | Published | Where the data lives, Numbers, Drawing the screen, Rules and their order, Time and coordination, Input, Sound |  | 6502 registers memory, Number representation, PPU window palettes, Tile bitplanes, Test and branch, NMI frame heartbeat, Controller input, Indexed loops, Subroutines and stack, Add subtract carry, Bit operations, Multi byte numbers, APU pulse tone, Debugging by observation |
| Dash | game | Published | Drawing the screen, Moving in real time, Numbers, Words and text, Rules and their order, Sound | Meet the Machine | OAM sprites, Sprite animation, Simple jumps, Nametables and attributes, Tile collision, Box collision, Decimal counters, Tile text, Game states, APU sound effects |
| Pop-up | game | Agreed | Drawing the screen, Input, Sound, Words and text, Numbers, Time and coordination | Meet the Machine | OAM sprites, Nametables and attributes, Button edges, APU sound effects, Tile text, Decimal counters, Region detection |
| Orchard | game | Agreed | Moving in real time, Where the data lives, Numbers, Rules and their order, Input | Pop-up | Box collision, Object pools, Random numbers, Game states, Two player input |
| Rink | game | Agreed | Drawing the screen, Numbers, Where the data lives, Time and coordination | Orchard | Metasprites, Sprite flipping, Sprite animation, Fixed point numbers, Signed numbers, Graphics conversion, NTSC PAL timing |
| Fresh Coat | game | Agreed | Moving in real time, Minds, Where the data lives | Rink | Tile collision, Simple jumps, Ladders, Patrols and waypoints, Debugging with symbols |
| Dash, rebuilt | game | Proposal | Moving in real time, Drawing the screen, Reading a world, Time and coordination | Rink (derived), Pop-up (derived), Dash (derived), Meet the Machine (derived) | Run movement, Jumps that feel right, Scrolling column feed, Stage data, Sprite zero split, Palette swaps, Background tile animation |

Notes:

- **Dash**: Today's seventeen-unit single-screen game. It stays the track's opening game until simpler new games replace it; the rebuild below then takes its address.
- **Pop-up**: Bonk critters in six holes laid out like the controller, for score, through tune rounds to a finale and overtime. The first of four new games before Dash, rebuilt; its brief was agreed on 1 December 2026 ([brief](games/pop-up/brief.md)).
- **Orchard**: Catch fruit in a basket and bank it at the cart before a rotten apple spoils it; game B adds wasps. The second of four new games before Dash, rebuilt; its brief was agreed on 1 December 2026 ([brief](games/orchard/brief.md)).
- **Rink**: Skate through numbered gates on a frozen pond against the clock, for medals, or race a second player. The third of four new games before Dash, rebuilt; its brief was agreed on 1 December 2026 ([brief](games/rink/brief.md)).
- **Fresh Coat**: Repaint every ledge of a building, tile by tile, with a limited bucket, ladders, committed jumps and patrolling pigeons. The last of four new games before Dash, rebuilt; its brief was agreed on 1 December 2026 ([brief](games/fresh-coat/brief.md)).
- **Dash, rebuilt**: The scrolling cross-country race. Its plan was agreed on 1 December 2026 as the first game ([plan](../../plans/2026-12-01-dash-rebuild.md), [brief](games/dash/brief.md)). The same day it moved mid-track as the movement and scrolling showcase, and its plan and brief are being reworked to match. Earlier new games, designed to fill the open slots, teach what else it uses: metasprites, button edges, fixed point, graphics conversion, debugging with symbols, and adapting to the region, which the owner moved to the first game on 1 December 2026.

Retiring: Crate Escape, Fracture Point, Pellet Panic, Fangs for the Memory, Thunder Run, Pixel Plains, Ion Trail, Crypt Crawler, Gridlock, Iron Assault, Pavement Justice, Tarmac Terror, Echoes of Eponium, Requiem for a Mapper.

### Family BASIC

The Famicom's keyboard BASIC. Working map only: the [feasibility note](basic/family-basic-feasibility.md) records what must be established first. No brief until Family BASIC programs can be run and checked, and primary sources are in reference/.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

None.
