# NES curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** Draft. The shape of the curriculum below awaits the owner's agreement. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the NES [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

5 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Run movement | 6502 assembly | Fixed point numbers, Controller input | Dash |
| Jumps that feel right | 6502 assembly | Run movement | Dash |
| Tile collision | 6502 assembly | Nametables and attributes, Run movement | Dash |
| Ball tile collision | 6502 assembly | Tile collision | *open slot* |
| Tile grid movement | 6502 assembly | Nametables and attributes, Controller input | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

10 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| PPU window palettes | 6502 assembly | 6502 registers memory | Meet the Machine |
| Tile bitplanes | 6502 assembly | PPU window palettes | Dash |
| Metasprites | 6502 assembly | Tile bitplanes, NMI frame heartbeat | Dash |
| Sprite animation | 6502 assembly | Metasprites | Dash |
| Nametables and attributes | 6502 assembly | Tile bitplanes | Dash |
| Scrolling column feed | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash |
| Palette swaps | 6502 assembly | PPU window palettes, NMI frame heartbeat | Dash |
| Sprite multiplexing | 6502 assembly | Metasprites | *open slot* |
| Depth sorting | 6502 assembly | Sprite multiplexing | *open slot* |
| Raster road effects | 6502 assembly | Mid frame PPU updates | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

3 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Stage data | 6502 assembly | Scrolling column feed | Dash |
| Rooms and flip screens | 6502 assembly | Stage data | *open slot* |
| Connected world | 6502 assembly | Rooms and flip screens, MMC3 banking | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

5 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| 6502 registers memory | 6502 assembly |  | Meet the Machine |
| Graphics conversion | 6502 assembly | Tile bitplanes | Dash |
| Debugging with symbols | 6502 assembly | 6502 registers memory | Dash |
| Ring buffer | 6502 assembly | 6502 registers memory | *open slot* |
| Piece rotation tables | 6502 assembly | 6502 registers memory | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

6 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Test and branch | 6502 assembly | 6502 registers memory | Meet the Machine |
| Game states | 6502 assembly | Test and branch, Controller input | Dash |
| Power up state | 6502 assembly | Game states | *open slot* |
| Keys and doors | 6502 assembly | Rooms and flip screens | *open slot* |
| Lock and clear timing | 6502 assembly | Piece rotation tables, NMI frame heartbeat | *open slot* |
| Combo state machines | 6502 assembly | Game states, Controller input | *open slot* |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

2 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Controller input | 6502 assembly | 6502 registers memory | Dash |
| Two player input | 6502 assembly | Controller input | *open slot* |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

2 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Fixed point numbers | 6502 assembly | 6502 registers memory | Dash |
| Decimal counters | 6502 assembly | 6502 registers memory | Dash |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

3 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Chase ai | 6502 assembly | Tile grid movement | *open slot* |
| Enemy formations | 6502 assembly | Metasprites | *open slot* |
| Bosses | 6502 assembly | Enemy formations, Game states | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

3 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| APU sound | 6502 assembly | 6502 registers memory | Dash |
| APU music engine | 6502 assembly | APU sound | *open slot* |
| Effects over music | 6502 assembly | APU music engine | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

6 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| NMI frame heartbeat | 6502 assembly | 6502 registers memory | Meet the Machine |
| Sprite zero split | 6502 assembly | Scrolling column feed, Metasprites | Dash |
| NTSC PAL timing | 6502 assembly | NMI frame heartbeat, Fixed point numbers | Dash |
| Background tile animation | 6502 assembly | Nametables and attributes, NMI frame heartbeat | Dash |
| Mid frame PPU updates | 6502 assembly | Sprite zero split | *open slot* |
| MMC3 scanline IRQ | 6502 assembly | MMC3 banking, Mid frame PPU updates | *open slot* |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

4 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| CNROM CHR switching | 6502 assembly | Tile bitplanes | *open slot* |
| CHR ram tile streaming | 6502 assembly | Tile bitplanes, NMI frame heartbeat | *open slot* |
| MMC1 bank switching | 6502 assembly | 6502 registers memory | *open slot* |
| MMC3 banking | 6502 assembly | MMC1 bank switching | *open slot* |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

1 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Battery save | 6502 assembly | MMC1 bank switching | *open slot* |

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
| Meet the Machine | teaching | Published | Where the data lives, Drawing the screen, Rules and their order, Time and coordination |  | 6502 registers memory, PPU window palettes, Test and branch, NMI frame heartbeat |
| Dash | game | Published | Drawing the screen, Where the data lives, Input, Numbers, Moving in real time, Reading a world, Time and coordination, Rules and their order, Sound | Meet the Machine | Tile bitplanes, Graphics conversion, Metasprites, Sprite animation, Controller input, Fixed point numbers, Run movement, Jumps that feel right, Nametables and attributes, Tile collision, Scrolling column feed, Stage data, Sprite zero split, Decimal counters, NTSC PAL timing, Palette swaps, Background tile animation, Game states, APU sound, Debugging with symbols |

Notes:

- **Dash**: Listed as rebuilt: a scrolling cross-country race, agreed 1 December 2026 ([plan](../../plans/2026-12-01-dash-rebuild.md)). The published seventeen units teach a subset until the rebuild lands. It's a deep first game: the NES needs more machinery than the Spectrum before a scrolling game is playable.

Retiring: Crate Escape, Fracture Point, Pellet Panic, Fangs for the Memory, Thunder Run, Pixel Plains, Ion Trail, Crypt Crawler, Gridlock, Iron Assault, Pavement Justice, Tarmac Terror, Echoes of Eponium, Requiem for a Mapper.

### Family BASIC

The Famicom's keyboard BASIC. Working map only: the [feasibility note](basic/family-basic-feasibility.md) records what must be established first. No brief until Family BASIC programs can be run and checked, and primary sources are in reference/.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

None.
