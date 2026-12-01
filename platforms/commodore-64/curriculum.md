# Commodore 64 curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 1 December 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the C64 [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

16 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC moving shape | Commodore BASIC V2 | BASIC screen memory, BASIC joystick PEEK | Meet C64 BASIC |
| BASIC look ahead collision | Commodore BASIC V2 | BASIC moving shape | Rover |
| BASIC velocity and gravity | Commodore BASIC V2 | BASIC moving shape | Dropzone |
| BASIC sprite collision registers | Commodore BASIC V2 | BASIC sprites | *open slot* |
| BASIC ball physics | Commodore BASIC V2 | BASIC velocity and gravity | *open slot* |
| Sprite collision | 6510 assembly | Hardware sprites | Starfield |
| Projectiles | 6510 assembly | Hardware sprites | Starfield |
| Fixed point motion | 6510 assembly | Sixteen bit arithmetic | *open slot* |
| Tile collision | 6510 assembly | Tile maps | *open slot* |
| Sprite background collision | 6510 assembly | Hardware sprites, Custom charsets | *open slot* |
| Jump physics | 6510 assembly | Fixed point motion | *open slot* |
| Ball physics | 6510 assembly | Fixed point motion | *open slot* |
| Camera | 6510 assembly | Smooth scrolling | *open slot* |
| Friction | 6510 assembly | Fixed point motion | *open slot* |
| Circle collisions | 6510 assembly | Fixed point motion | *open slot* |
| Formations | 6510 assembly | Fixed point motion, Object tables | Starfield, rebuilt |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

33 techniques, 23 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| VIC-II overview | Machine briefing |  | Meet the Machine |
| BASIC screen memory | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC colour ram | Commodore BASIC V2 | BASIC screen memory | Meet C64 BASIC |
| BASIC screen codes | Commodore BASIC V2 | BASIC screen memory | Skyline |
| BASIC bar charts | Commodore BASIC V2 | BASIC screen memory | Tally |
| BASIC custom characters | Commodore BASIC V2 | BASIC VIC-II memory map | *open slot* |
| BASIC sprites | Commodore BASIC V2 | BASIC VIC-II memory map | *open slot* |
| BASIC sprite animation | Commodore BASIC V2 | BASIC sprites | *open slot* |
| BASIC many sprites | Commodore BASIC V2 | BASIC sprites | *open slot* |
| BASIC character pseudo 3D | Commodore BASIC V2 | BASIC custom characters | *open slot* |
| BASIC smooth scrolling | Commodore BASIC V2 | BASIC custom characters, BASIC raster reads | *open slot* |
| Screen and colour memory | 6510 assembly | 6510 registers and memory | Meet the Machine |
| Hardware sprites | 6510 assembly | Screen and colour memory | Starfield |
| Multicolour sprites | 6510 assembly | Hardware sprites | Starfield, rebuilt |
| Sprite animation states | 6510 assembly | Hardware sprites | Starfield, rebuilt |
| Custom charsets | 6510 assembly | Screen and colour memory | *open slot* |
| Tile maps | 6510 assembly | Custom charsets | *open slot* |
| Raster split screen | 6510 assembly | Raster interrupts | *open slot* |
| Smooth scrolling | 6510 assembly | Tile maps, Raster interrupts | *open slot* |
| Parallax layers | 6510 assembly | Smooth scrolling | *open slot* |
| Sprite multiplexing | 6510 assembly | Hardware sprites, Raster interrupts, Sorting | Starfield, rebuilt |
| Large sprites | 6510 assembly | Sprite multiplexing | *open slot* |
| Per line raster effects | 6510 assembly | Raster split screen | *open slot* |
| Pseudo 3D road | 6510 assembly | Per line raster effects | *open slot* |
| Sprite stretching | 6510 assembly | Hardware sprites, Per line raster effects | *open slot* |
| Isometric projection | 6510 assembly | Custom charsets, Hardware sprites | *open slot* |
| Depth sorting | 6510 assembly | Isometric projection, Sorting | *open slot* |
| Multicolour bitmaps | 6510 assembly | Screen and colour memory, Bank switching | *open slot* |
| FLI graphics | 6510 assembly | Multicolour bitmaps, Stable raster interrupts | *open slot* |
| Border opening | 6510 assembly | Hardware sprites, Stable raster interrupts | *open slot* |
| VSP scrolling | 6510 assembly | Smooth scrolling, Stable raster interrupts | *open slot* |
| Filled 3D | 6510 assembly | Fixed point trigonometry, Multicolour bitmaps | *open slot* |
| VIC iv modes (web sources) | MEGA65 | 45GS02 CPU, Custom charsets | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

9 techniques, 9 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC rooms and items | Commodore BASIC V2 | BASIC read data | *open slot* |
| BASIC inventory | Commodore BASIC V2 | BASIC rooms and items | *open slot* |
| BASIC procedural data | Commodore BASIC V2 | BASIC random numbers, BASIC read data | *open slot* |
| BASIC map data | Commodore BASIC V2 | BASIC read data | *open slot* |
| Level streaming | 6510 assembly | Smooth scrolling | *open slot* |
| Room data | 6510 assembly | Tile maps | *open slot* |
| Persistent state | 6510 assembly | Room data | *open slot* |
| Procedural worlds | 6510 assembly | LFSR random numbers, Room data | *open slot* |
| Fog of war | 6510 assembly | Tile maps | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

17 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| C64 memory map | Machine briefing |  | Meet the Machine |
| BASIC programs and variables | Commodore BASIC V2 |  | Meet C64 BASIC |
| BASIC fixing errors | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC arrays as counters | Commodore BASIC V2 | BASIC decisions and loops | Tally |
| BASIC sequences in arrays | Commodore BASIC V2 | BASIC decisions and loops | Bleeper |
| BASIC two dimensional arrays | Commodore BASIC V2 | BASIC decisions and loops | *open slot* |
| BASIC VIC-II memory map | Commodore BASIC V2 | BASIC screen memory | *open slot* |
| BASIC read data | Commodore BASIC V2 | BASIC programs and variables | *open slot* |
| 6510 registers and memory | 6510 assembly |  | Meet the Machine |
| Debugging by observation | 6510 assembly | 6510 registers and memory | Meet the Machine |
| Object tables | 6510 assembly | 6510 registers and memory | *open slot* |
| Sorting | 6510 assembly | Object tables | *open slot* |
| Bank switching | 6510 assembly | 6510 registers and memory | *open slot* |
| Decompression | 6510 assembly | 6510 registers and memory | *open slot* |
| REU DMA | 6510 assembly | Bank switching | *open slot* |
| 45GS02 CPU (web sources) | MEGA65 | 6510 registers and memory | *open slot* |
| MEGA65 DMA (web sources) | MEGA65 | 45GS02 CPU | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

11 techniques, 7 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC decisions and loops | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC subroutines and game loop | Commodore BASIC V2 | BASIC decisions and loops | Meet C64 BASIC |
| BASIC higher lower deduction | Commodore BASIC V2 | BASIC decisions and loops | Safe Cracker |
| BASIC fuel and outcomes | Commodore BASIC V2 | BASIC decisions and loops | Dropzone |
| BASIC board rules | Commodore BASIC V2 | BASIC two dimensional arrays | *open slot* |
| BASIC gravity over a grid | Commodore BASIC V2 | BASIC two dimensional arrays | *open slot* |
| BASIC state machines | Commodore BASIC V2 | BASIC subroutines and game loop | *open slot* |
| Power ups | 6510 assembly | Object tables | *open slot* |
| Weapon systems | 6510 assembly | Projectiles, Object tables | *open slot* |
| Line clears | 6510 assembly | Tile maps | *open slot* |
| Recorded input demos | 6510 assembly | Joystick input, LFSR random numbers | *open slot* |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

6 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC joystick PEEK | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC get keypress | Commodore BASIC V2 | BASIC programs and variables | Reflex |
| Keyboard input | 6510 assembly | 6510 registers and memory | Meet the Machine |
| Joystick input | 6510 assembly | 6510 registers and memory | Starfield |
| Two player input | 6510 assembly | Joystick input | *open slot* |
| Paddles and mouse | 6510 assembly | Joystick input | *open slot* |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

7 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC random numbers | Commodore BASIC V2 | BASIC programs and variables | Skyline |
| BASIC sin cos motion | Commodore BASIC V2 | BASIC moving shape | *open slot* |
| Sixteen bit arithmetic | 6510 assembly | 6510 registers and memory | Meet the Machine |
| LFSR random numbers | 6510 assembly | 6510 registers and memory | Starfield |
| Decimal score | 6510 assembly | Sixteen bit arithmetic | Starfield |
| Multiplying and dividing | 6510 assembly | Sixteen bit arithmetic | *open slot* |
| Fixed point trigonometry | 6510 assembly | Fixed point motion, Multiplying and dividing | *open slot* |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

4 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC string lists | Commodore BASIC V2 | BASIC programs and variables | Oracle |
| BASIC string handling | Commodore BASIC V2 | BASIC string lists | *open slot* |
| Two word parser | 6510 assembly | Custom charsets, Keyboard input | *open slot* |
| Text compression | 6510 assembly | 6510 registers and memory | *open slot* |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

10 techniques, 10 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC chase and flee | Commodore BASIC V2 | BASIC two dimensional arrays | *open slot* |
| Enemy state machines | 6510 assembly | Object tables | *open slot* |
| Enemy personalities | 6510 assembly | Tile maps, Enemy state machines | *open slot* |
| Boss patterns | 6510 assembly | Enemy state machines | *open slot* |
| Opponent ai | 6510 assembly | Enemy state machines | *open slot* |
| Grid pathfinding | 6510 assembly | Tile maps | *open slot* |
| Influence maps | 6510 assembly | Grid pathfinding | *open slot* |
| Move generation | 6510 assembly | Object tables | *open slot* |
| Minimax | 6510 assembly | Move generation | *open slot* |
| Alpha beta pruning | 6510 assembly | Minimax | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

15 techniques, 9 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| SID overview | Machine briefing |  | Meet the Machine |
| BASIC SID POKE | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC SID voice | Commodore BASIC V2 | BASIC SID POKE | Bleeper |
| BASIC full SID | Commodore BASIC V2 | BASIC SID voice | *open slot* |
| BASIC music from data | Commodore BASIC V2 | BASIC full SID, BASIC read data | *open slot* |
| First SID sound | 6510 assembly | 6510 registers and memory | Meet the Machine |
| SID sound effects | 6510 assembly | First SID sound | Starfield |
| SID music player | 6510 assembly | SID sound effects, Raster interrupts | *open slot* |
| Music and effects sharing | 6510 assembly | SID music player | Starfield, rebuilt |
| SID filter and ADSR | 6510 assembly | SID sound effects | *open slot* |
| SID digi samples | 6510 assembly | SID music player | *open slot* |
| SID 8580 differences | 6510 assembly | SID filter and ADSR | *open slot* |
| Music editor | 6510 assembly | SID music player, Menus and options | *open slot* |
| Stereo SID (needs source) | 6510 assembly | SID music player | *open slot* |
| MEGA65 audio (web sources) | MEGA65 | 45GS02 CPU, SID sound effects | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

10 techniques, 7 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC jiffy clock | Commodore BASIC V2 | BASIC programs and variables | Reflex |
| BASIC continuous game loop | Commodore BASIC V2 | BASIC subroutines and game loop | Rover |
| BASIC raster reads | Commodore BASIC V2 | BASIC VIC-II memory map | *open slot* |
| BASIC SID synced play | Commodore BASIC V2 | BASIC full SID, BASIC raster reads | *open slot* |
| Raster interrupts | 6510 assembly | 6510 registers and memory | Starfield |
| Stable raster interrupts | 6510 assembly | Raster interrupts | *open slot* |
| Raster time budgeting | 6510 assembly | Raster interrupts | *open slot* |
| CIA timers | 6510 assembly | Raster interrupts | *open slot* |
| SuperCPU 65816 (partly) | 6510 assembly | 6510 registers and memory | *open slot* |
| Ultimate 64 turbo (web sources) | 6510 assembly | Raster time budgeting | *open slot* |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

7 techniques, 6 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC colour feedback | Commodore BASIC V2 | BASIC colour ram | Safe Cracker |
| BASIC menus | Commodore BASIC V2 | BASIC get keypress | *open slot* |
| Status panel | 6510 assembly | Raster split screen, Custom charsets | *open slot* |
| GEOS applications | 6510 assembly | KERNAL routines | *open slot* |
| Menus and options | 6510 assembly | Joystick input, Custom charsets | *open slot* |
| High score entry | 6510 assembly | Custom charsets, Joystick input | *open slot* |
| Level editor | 6510 assembly | Menus and options, Tile maps | *open slot* |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

2 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC calling machine code | Commodore BASIC V2 | BASIC programs and variables | *open slot* |
| KERNAL routines | 6510 assembly | 6510 registers and memory | *open slot* |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

13 techniques, 11 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| C64 history | Machine briefing |  | Meet the Machine |
| BASIC saving a program | Commodore BASIC V2 | BASIC programs and variables | Meet C64 BASIC |
| BASIC file persistence | Commodore BASIC V2 | BASIC saving a program | *open slot* |
| Disk I/O | 6510 assembly | KERNAL routines | *open slot* |
| Save games | 6510 assembly | Disk I/O, Persistent state | *open slot* |
| Tape turbo loading | 6510 assembly | KERNAL routines | *open slot* |
| Fast loaders | 6510 assembly | Disk I/O | *open slot* |
| Drive code | 6510 assembly | Fast loaders | *open slot* |
| RS-232 user port | 6510 assembly | CIA timers | *open slot* |
| Turn agreement | 6510 assembly | RS-232 user port | *open slot* |
| Resuming a match | 6510 assembly | Turn agreement, Persistent state | *open slot* |
| Flash cart and SD storage (needs source) | 6510 assembly | Disk I/O | *open slot* |
| MEGA65 storage (web sources) | MEGA65 | 45GS02 CPU | *open slot* |

## Tracks

### Machine briefing

Proposed: what the C64 is and why it shaped everything written for it, linked from every C64 track and required by none. Nothing is agreed or authored.

```mermaid
flowchart TD
  machine_meet_the_machine["Meet the Machine"]
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | briefing | Proposal | Beyond the machine, Drawing the screen, Sound, Where the data lives |  | C64 history, VIC-II overview, SID overview, C64 memory map |

Notes:

- **Meet the Machine**: Candidate code-free briefing, like the Spectrum's. [Proposal](machine/proposal.md).

### Commodore BASIC V2

Meet C64 BASIC and eight games are published. They are short (19 to 50 lines) and fall below even the old early-release bar, so the owner chose on 1 December 2026 to rewrite the course, as the Spectrum's BASIC course was rewritten, to the raised BASIC bar: the best pure-BASIC games of the mid-to-late 1980s. The old lineup's twenty-five coming-soon titles are retiring; their techniques stay as open slots.

```mermaid
flowchart TD
  basic_meet_c64_basic["Meet C64 BASIC"]
  basic_skyline["Skyline"]
  basic_oracle["Oracle"]
  basic_reflex["Reflex"]
  basic_tally["Tally"]
  basic_bleeper["Bleeper"]
  basic_safe_cracker["Safe Cracker"]
  basic_rover["Rover"]
  basic_dropzone["Dropzone"]
  basic_meet_c64_basic --> basic_skyline
  basic_meet_c64_basic --> basic_oracle
  basic_meet_c64_basic --> basic_reflex
  basic_meet_c64_basic --> basic_tally
  basic_meet_c64_basic --> basic_bleeper
  basic_meet_c64_basic --> basic_safe_cracker
  basic_meet_c64_basic --> basic_rover
  basic_meet_c64_basic --> basic_dropzone
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet C64 BASIC | teaching | Published | Where the data lives, Rules and their order, Drawing the screen, Sound, Input, Moving in real time, Beyond the machine |  | BASIC programs and variables, BASIC decisions and loops, BASIC subroutines and game loop, BASIC screen memory, BASIC colour ram, BASIC SID POKE, BASIC joystick PEEK, BASIC moving shape, BASIC saving a program, BASIC fixing errors |
| Skyline | game | Published | Drawing the screen, Numbers | Meet C64 BASIC | BASIC screen codes, BASIC random numbers |
| Oracle | game | Published | Words and text | Meet C64 BASIC | BASIC string lists |
| Reflex | game | Published | Time and coordination, Input | Meet C64 BASIC | BASIC jiffy clock, BASIC get keypress |
| Tally | game | Published | Where the data lives, Drawing the screen | Meet C64 BASIC | BASIC arrays as counters, BASIC bar charts |
| Bleeper | game | Published | Sound, Where the data lives | Meet C64 BASIC | BASIC SID voice, BASIC sequences in arrays |
| Safe Cracker | game | Published | Rules and their order, Interfaces | Meet C64 BASIC | BASIC higher lower deduction, BASIC colour feedback |
| Rover | game | Published | Time and coordination, Moving in real time | Meet C64 BASIC | BASIC continuous game loop, BASIC look ahead collision |
| Dropzone | game | Published | Moving in real time, Rules and their order | Meet C64 BASIC | BASIC velocity and gravity, BASIC fuel and outcomes |

Retiring: Gridlock, Codebreaker, Meet the VIC-II, Glyph, Sidestep, Nibbler, Bouncer, Treasure Map, Quizmaster, Vectors, Cascade, Soundsmith, Raster, Salvage Run, Dungeon, Trackside, Showtime, Glide, part 1, Glide, part 2, Strongroom, part 1, Strongroom, part 2, Clash, Conductor, Homestead, Masterwork.

### 6510 assembly

Meet the Machine and Starfield are published. The old lineup's fifteen coming-soon titles are retiring; their techniques stay as open slots. New games are designed to fill slots, good games first, and each is agreed through a brief. Starfield is to be rebuilt with a late-era look and moved to where the techniques it needs are already taught; until a new first game replaces it, today's Starfield stays the track's opening game. Period upgrades (the RAM Expansion Unit, the SuperCPU, the 8580 SID) and post-period hardware such as the Ultimate 64 sit in this track as techniques that build on the classic ones.

```mermaid
flowchart TD
  assembly_meet_the_machine["Meet the Machine"]
  assembly_starfield["Starfield"]
  assembly_starfield_rebuild["Starfield, rebuilt"]
  assembly_meet_the_machine --> assembly_starfield
  assembly_starfield -.-> assembly_starfield_rebuild
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | teaching | Published | Where the data lives, Drawing the screen, Input, Numbers, Sound |  | 6510 registers and memory, Screen and colour memory, Keyboard input, Sixteen bit arithmetic, First SID sound, Debugging by observation |
| Starfield | game | Published | Drawing the screen, Input, Sound, Time and coordination, Moving in real time, Numbers | Meet the Machine | Hardware sprites, Joystick input, SID sound effects, Raster interrupts, Sprite collision, Projectiles, LFSR random numbers, Decimal score |
| Starfield, rebuilt | game | Proposal | Drawing the screen, Moving in real time, Sound | Starfield (derived) | Sprite multiplexing, Multicolour sprites, Sprite animation states, Formations, Music and effects sharing |

Notes:

- **Meet the Machine**: Sixteen units: registers and memory, the screen and colour maps, branching, the keyboard, loops, the stack, arithmetic, bits and debugging by observation.
- **Starfield**: Today's slide-and-fire shooter. It stays the track's opening game until a new first game replaces it; the rebuild then takes its address.
- **Starfield, rebuilt**: Candidate: Starfield with a late-era look. Placed mid-track on 1 December 2026 as a single-screen shooter: it introduces sprite multiplexing, multicolour sprites with animation states, formations, and sharing SID voices between music and effects, and earlier new games teach what else it uses: custom charsets, raster splits and a status panel, fixed-point motion and object tables, and a SID music player.

Retiring: Platform Panic, Maze Raider, Brick Basher, Night Raid, Velocity, Hornet, SID Symphony, Catacombs, Raster Rider, Maelstrom, Deephold, Tumbledown, Mega Blaster, Knuckle, Strata.

### MEGA65

Post-period. The MEGA65, a new machine in the line of Commodore's unreleased C65, gets its own track, as the Spectrum Next does. The library holds no MEGA65 sources yet. No brief until MEGA65 programs can be run and checked.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

- **Starfield, rebuilt** needs Sorting, Fixed point motion, Object tables, SID music player.
