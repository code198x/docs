# NES curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** Draft. The shape of the curriculum below awaits the owner's agreement. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the NES [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

13 techniques, 9 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Run movement | 6502 assembly | Fixed point numbers, Button edges | Dash |
| Jumps that feel right | 6502 assembly | Run movement | Dash |
| Tile collision | 6502 assembly | Nametables and attributes, Run movement | Dash |
| Box collision | 6502 assembly | Metasprites | Dash |
| Ball tile collision | 6502 assembly | Tile collision | *open slot* |
| Tile grid movement | 6502 assembly | Nametables and attributes, Controller input | *open slot* |
| Aimed shots | 6502 assembly | Fixed point numbers, Box collision | *open slot* |
| Ladders | 6502 assembly | Tile collision | *open slot* |
| One way platforms | 6502 assembly | Tile collision | *open slot* |
| Moving platforms | 6502 assembly | Tile collision, Box collision | *open slot* |
| Slopes | 6502 assembly | Tile collision | *open slot* |
| Surface response | 6502 assembly | Run movement, Tile collision | *open slot* |
| Swept collision | 6502 assembly | Box collision | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

17 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| PPU window palettes | 6502 assembly | 6502 registers memory | Meet the Machine |
| Tile bitplanes | 6502 assembly | PPU window palettes | Meet the Machine |
| Metasprites | 6502 assembly | Tile bitplanes, NMI frame heartbeat | Dash |
| Sprite animation | 6502 assembly | Metasprites | Dash |
| Nametables and attributes | 6502 assembly | Tile bitplanes, Indexed loops | Dash |
| Scrolling column feed | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash |
| Palette swaps | 6502 assembly | PPU window palettes, NMI frame heartbeat | Dash |
| Sprite flipping | 6502 assembly | Metasprites | *open slot* |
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
| Stage data | 6502 assembly | Scrolling column feed | Dash |
| Line of sight | 6502 assembly | Tile grid movement | *open slot* |
| Push blocks | 6502 assembly | Tile grid movement | *open slot* |
| Rooms and flip screens | 6502 assembly | Stage data | *open slot* |
| Connected world | 6502 assembly | Rooms and flip screens, MMC3 banking | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

10 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| 6502 registers memory | 6502 assembly |  | Meet the Machine |
| Indexed loops | 6502 assembly | Test and branch | Meet the Machine |
| Subroutines and stack | 6502 assembly | 6502 registers memory | Meet the Machine |
| Debugging by observation | 6502 assembly | 6502 registers memory | Meet the Machine |
| Graphics conversion | 6502 assembly | Tile bitplanes | Dash |
| Debugging with symbols | 6502 assembly | Debugging by observation | Dash |
| Object pools | 6502 assembly | Indexed loops | *open slot* |
| Ring buffer | 6502 assembly | Indexed loops | *open slot* |
| Compression | 6502 assembly | Bit operations, Indexed loops | *open slot* |
| Piece rotation tables | 6502 assembly | Indexed loops | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

12 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Test and branch | 6502 assembly | 6502 registers memory | Meet the Machine |
| Game states | 6502 assembly | Test and branch, Button edges | Dash |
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

7 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Controller input | 6502 assembly | Test and branch | Meet the Machine |
| Button edges | 6502 assembly | Controller input | Dash |
| Two player input | 6502 assembly | Controller input | *open slot* |
| Button combos | 6502 assembly | Button edges | *open slot* |
| Zapper | 6502 assembly | Controller input, NMI frame heartbeat | *open slot* |
| Four score | 6502 assembly | Two player input | *open slot* |
| Analogue controllers | 6502 assembly | Controller input | *open slot* |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

10 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Number representation | 6502 assembly | 6502 registers memory | Meet the Machine |
| Add subtract carry | 6502 assembly | Number representation | Meet the Machine |
| Bit operations | 6502 assembly | Number representation | Meet the Machine |
| Multi byte numbers | 6502 assembly | Add subtract carry | Meet the Machine |
| Fixed point numbers | 6502 assembly | Multi byte numbers | Dash |
| Decimal counters | 6502 assembly | Add subtract carry | Dash |
| Multiply divide | 6502 assembly | Multi byte numbers, Bit operations | *open slot* |
| Random numbers | 6502 assembly | Bit operations | *open slot* |
| Signed numbers | 6502 assembly | Add subtract carry | *open slot* |
| Distances | 6502 assembly | Signed numbers | *open slot* |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

3 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Tile text | 6502 assembly | Nametables and attributes | Dash |
| Text boxes | 6502 assembly | Tile text | *open slot* |
| Dialogue and flags | 6502 assembly | Text boxes, Game states | *open slot* |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

6 techniques, 6 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Patrols and waypoints | 6502 assembly | Box collision | *open slot* |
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
| APU sound effects | 6502 assembly | APU pulse tone | Dash |
| Volume envelopes | 6502 assembly | APU sound effects | *open slot* |
| APU music engine | 6502 assembly | Volume envelopes | *open slot* |
| Effects over music | 6502 assembly | APU music engine | *open slot* |
| Dmc samples | 6502 assembly | APU music engine | *open slot* |
| Expansion audio | 6502 assembly | APU music engine | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

9 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| NMI frame heartbeat | 6502 assembly | 6502 registers memory | Meet the Machine |
| Sprite zero split | 6502 assembly | Scrolling column feed, Metasprites | Dash |
| NTSC PAL timing | 6502 assembly | NMI frame heartbeat, Fixed point numbers | Dash |
| Background tile animation | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash |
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

Meet the Machine and Dash are published, and Dash's rebuild is agreed ([plan](../../plans/2026-12-01-dash-rebuild.md), [brief](games/dash/brief.md)). Every other technique is an open slot. New games are designed to fill slots, good games first, and each is agreed through a brief. The fourteen coming-soon slots on the website are retiring, but their techniques stay in this tree. The first game targets NROM; mappers arrive with later games that need them.

```mermaid
flowchart TD
  assembly_meet_the_machine["Meet the Machine"]
  assembly_dash["Dash"]
  assembly_meet_the_machine --> assembly_dash
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | teaching | Published | Where the data lives, Numbers, Drawing the screen, Rules and their order, Time and coordination, Input, Sound |  | 6502 registers memory, Number representation, PPU window palettes, Tile bitplanes, Test and branch, NMI frame heartbeat, Controller input, Indexed loops, Subroutines and stack, Add subtract carry, Bit operations, Multi byte numbers, APU pulse tone, Debugging by observation |
| Dash | game | Published | Where the data lives, Drawing the screen, Input, Numbers, Moving in real time, Reading a world, Time and coordination, Words and text, Rules and their order, Sound | Meet the Machine | Graphics conversion, Metasprites, Sprite animation, Button edges, Fixed point numbers, Run movement, Jumps that feel right, Nametables and attributes, Tile collision, Box collision, Scrolling column feed, Stage data, Sprite zero split, Decimal counters, Tile text, NTSC PAL timing, Palette swaps, Background tile animation, Game states, APU sound effects, Debugging with symbols |

Notes:

- **Dash**: Listed as rebuilt: a scrolling cross-country race, agreed 1 December 2026 ([plan](../../plans/2026-12-01-dash-rebuild.md)). The published seventeen units teach a subset until the rebuild lands. It's a deep first game: the NES needs more machinery than the Spectrum before a scrolling game is playable. It also re-teaches tiles and the controller for readers who start here.

Retiring: Crate Escape, Fracture Point, Pellet Panic, Fangs for the Memory, Thunder Run, Pixel Plains, Ion Trail, Crypt Crawler, Gridlock, Iron Assault, Pavement Justice, Tarmac Terror, Echoes of Eponium, Requiem for a Mapper.

### Family BASIC

The Famicom's keyboard BASIC. Working map only: the [feasibility note](basic/family-basic-feasibility.md) records what must be established first. No brief until Family BASIC programs can be run and checked, and primary sources are in reference/.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

None.
