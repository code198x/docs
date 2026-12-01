# Commodore Amiga curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 1 December 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the Amiga [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

18 techniques, 13 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Hardware collision | 68000 assembly | Hardware sprites | Flock |
| Timed hazard patterns | 68000 assembly | Hardware sprites | Flock |
| Fixed point motion | 68000 assembly | 68000 registers and memory | *open slot* |
| Box collision | 68000 assembly | Object tables | *open slot* |
| Ball physics | 68000 assembly | Fixed point motion | *open slot* |
| Jump physics | 68000 assembly | Fixed point motion | *open slot* |
| Bullet patterns | 68000 assembly | Fixed point motion, Object tables | *open slot* |
| Camera dead zones | 68000 assembly | Hardware scrolling | *open slot* |
| Friction | 68000 assembly | Fixed point motion | *open slot* |
| Circle collisions | 68000 assembly | Fixed point motion | *open slot* |
| Formations | 68000 assembly | Fixed point motion, Object tables | *open slot* |
| AMAL movement | AMOS | AMOS bobs | Meet AMOS |
| AMOS collision | AMOS | AMOS bobs | Meet AMOS |
| AMOS gravity | AMOS | AMAL movement | *open slot* |
| AMOS projectiles | AMOS | AMOS object arrays | *open slot* |
| Blitz collision | Blitz Basic | Blitz shapes and blitting | Meet Blitz |
| Blitz projectile arcs | Blitz Basic | Blitz newtype lists | *open slot* |
| Blitz velocity and gravity | Blitz Basic | Blitz frame loop | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

65 techniques, 47 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Bitplane screen | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Copper colour | 68000 assembly | Bitplane screen | Meet the Machine |
| Blitter copy | 68000 assembly | Bitplane screen | Meet the Machine |
| Hardware sprites | 68000 assembly | Bitplane screen | Meet the Machine |
| Sprite animation | 68000 assembly | Hardware sprites | Flock |
| Blitter masked objects | 68000 assembly | Blitter copy | Exodus (candidate brief) |
| Double buffering | 68000 assembly | Blitter masked objects | *open slot* |
| Blitter line drawing | 68000 assembly | Blitter copy | *open slot* |
| Copper gradients and splits | 68000 assembly | Copper display lists | Copperplate |
| Copper transitions | 68000 assembly | Copper gradients and splits | *open slot* |
| Colour cycling | 68000 assembly | Copper colour, Vertical blank timing | Flock, rebuilt |
| Playfield sprite priority | 68000 assembly | Hardware sprites | *open slot* |
| Sprite reuse | 68000 assembly | Hardware sprites, Object tables | Flock, rebuilt |
| Attached sprites | 68000 assembly | Hardware sprites | Flock, rebuilt |
| ILBM pictures | 68000 assembly | Bitplane screen | *open slot* |
| Tile maps | 68000 assembly | Blitter copy | *open slot* |
| Hardware scrolling | 68000 assembly | Tile maps, Copper display lists | *open slot* |
| Dual playfield | 68000 assembly | Hardware scrolling | *open slot* |
| Parallax layers | 68000 assembly | Dual playfield | *open slot* |
| Sprite scaling | 68000 assembly | Blitter masked objects | *open slot* |
| Copper road | 68000 assembly | Copper gradients and splits, Sprite scaling | *open slot* |
| Large blitter objects | 68000 assembly | Double buffering | *open slot* |
| Y depth sorting | 68000 assembly | Blitter masked objects, Object tables | *open slot* |
| Isometric projection | 68000 assembly | Tile maps, Y depth sorting | *open slot* |
| HAM pictures | 68000 assembly | ILBM pictures | *open slot* |
| Hires and interlace | 68000 assembly | Bitplane screen | *open slot* |
| Overscan display | 68000 assembly | Bitplane screen | *open slot* |
| Copper sprite reuse | 68000 assembly | Sprite reuse, Copper display lists | *open slot* |
| Copper chunky effects | 68000 assembly | Copper display lists | *open slot* |
| Split screen two player | 68000 assembly | Copper display lists, Two player input | *open slot* |
| Blitter minterms | 68000 assembly | Blitter copy | *open slot* |
| Blitter area fill | 68000 assembly | Blitter line drawing | *open slot* |
| Clipping | 68000 assembly | Blitter line drawing | *open slot* |
| Wireframe 3D | 68000 assembly | Fixed point trigonometry, Clipping | *open slot* |
| Filled 3D | 68000 assembly | Wireframe 3D, Blitter area fill, Double buffering | *open slot* |
| ECS display modes | 68000 assembly | Bitplane screen | *open slot* |
| AGA palette | 68000 assembly | Copper colour | *open slot* |
| AGA eight bitplanes | 68000 assembly | AGA palette | *open slot* |
| AGA wide sprites | 68000 assembly | Hardware sprites, AGA fetch modes | *open slot* |
| Chunky to planar | 68000 assembly | 68020 instructions, Bitplane screen | *open slot* |
| Akiko chunky to planar (partly) | 68000 assembly | Chunky to planar | *open slot* |
| Texture mapped 3D | 68000 assembly | Chunky to planar, Filled 3D | *open slot* |
| Raycasting | 68000 assembly | Chunky to planar, Fixed point trigonometry | *open slot* |
| RTG graphics (needs source) | 68000 assembly | System libraries | *open slot* |
| PiStorm RTG (web sources) | 68000 assembly | RTG graphics, PiStorm acceleration | *open slot* |
| SAGA chunky screens (web sources) | Apollo Vampire: 68080 and SAGA | Vampire 68080 core, AGA palette | *open slot* |
| AMOS screens and palette | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS drawing | AMOS | AMOS screens and palette | Meet AMOS |
| AMOS bobs | AMOS | AMOS drawing | Meet AMOS |
| AMOS hardware sprites | AMOS | AMOS bobs | *open slot* |
| AMOS screen swap | AMOS | AMOS bobs | *open slot* |
| AMOS screen offset scrolling | AMOS | AMOS screen swap | *open slot* |
| AMOS rainbows | AMOS | AMOS screens and palette | *open slot* |
| AMOS IFF pictures | AMOS | AMOS screens and palette | *open slot* |
| AMOS 3D | AMOS | AMOS object arrays | *open slot* |
| Blitz slices | Blitz Basic | Blitz modes | Meet Blitz |
| Blitz shapes and blitting | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz shape animation | Blitz Basic | Blitz shapes and blitting | Meet Blitz |
| Blitz smooth scrolling | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz hardware sprites | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz dual playfield | Blitz Basic | Blitz smooth scrolling | *open slot* |
| Blitz tile maps | Blitz Basic | Blitz shapes and blitting | *open slot* |
| Blitz copper lists (needs source) | Blitz Basic | Blitz slices | *open slot* |
| Blitz AGA displays (needs source) | Blitz Basic | Blitz slices | *open slot* |
| Blitz copper splits | Blitz Basic | Blitz copper lists | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

11 techniques, 9 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Destructible terrain | 68000 assembly | Blitter masked objects | Exodus (candidate brief) |
| Room data | 68000 assembly | Tile maps | *open slot* |
| Persistent state | 68000 assembly | Room data | *open slot* |
| Connected world | 68000 assembly | Room data, Hardware scrolling | *open slot* |
| Procedural worlds | 68000 assembly | Pseudo random numbers, Room data | *open slot* |
| Fog of war | 68000 assembly | Tile maps | *open slot* |
| AMOS level data | AMOS | AMOS procedures | *open slot* |
| AMOS room data | AMOS | AMOS level data | *open slot* |
| Blitz board arrays | Blitz Basic | Blitz types | Switch puzzle |
| Blitz destructible terrain | Blitz Basic | Blitz shapes and blitting | *open slot* |
| Blitz track data | Blitz Basic | Blitz smooth scrolling | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

19 techniques, 11 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| 68000 registers and memory | 68000 assembly |  | Meet the Machine |
| Debugging by observation | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Level tables | 68000 assembly | 68000 registers and memory | Flock |
| Object tables | 68000 assembly | 68000 registers and memory | *open slot* |
| Debugging with symbols | 68000 assembly | Debugging by observation | *open slot* |
| Interleaved bitplanes | 68000 assembly | Blitter copy | *open slot* |
| Chip and fast memory | 68000 assembly | 68000 registers and memory | *open slot* |
| Data compression | 68000 assembly | 68000 registers and memory | *open slot* |
| 68020 instructions | 68000 assembly | 68000 registers and memory | *open slot* |
| Vampire 68080 core (web sources) | Apollo Vampire: 68080 and SAGA | 68020 instructions | *open slot* |
| AMOS programs and variables | AMOS |  | Meet AMOS |
| AMOS procedures | AMOS | AMOS decisions and loops | Meet AMOS |
| AMOS personal best | AMOS | AMOS programs and variables | Bank or Risk |
| AMOS object arrays | AMOS | AMOS procedures | *open slot* |
| AMOS banks | AMOS | AMOS bobs | *open slot* |
| AMOS high score table | AMOS | AMOS save and load | *open slot* |
| Blitz types | Blitz Basic | Blitz compile and run | Meet Blitz |
| Blitz newtype lists | Blitz Basic | Blitz types | Meet Blitz |
| Blitz statements and functions | Blitz Basic | Blitz types | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

7 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Ability gating | 68000 assembly | Connected world | *open slot* |
| Line clears | 68000 assembly | Tile maps | *open slot* |
| Recorded input demos | 68000 assembly | Joystick input, Pseudo random numbers | *open slot* |
| AMOS decisions and loops | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS turn rules | AMOS | AMOS decisions and loops | Bank or Risk |
| AMOS piece rotation | AMOS | AMOS object arrays | *open slot* |
| Blitz neighbour rules | Blitz Basic | Blitz board arrays | Switch puzzle |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

10 techniques, 7 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Joystick input | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Mouse input | 68000 assembly | 68000 registers and memory | *open slot* |
| Keyboard input | 68000 assembly | 68000 registers and memory | *open slot* |
| Two player input | 68000 assembly | Joystick input | *open slot* |
| Proportional controllers | 68000 assembly | Joystick input | *open slot* |
| CD32 pad (partly) | 68000 assembly | Joystick input | *open slot* |
| AMOS joystick | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS mouse zones | AMOS | AMOS screens and palette | *open slot* |
| AMOS two player | AMOS | AMOS joystick | *open slot* |
| Blitz joystick | Blitz Basic | Blitz frame loop | Meet Blitz |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

7 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Decimal score | 68000 assembly | 68000 registers and memory | Flock |
| Pseudo random numbers | 68000 assembly | 68000 registers and memory | *open slot* |
| Multiplying and dividing | 68000 assembly | 68000 registers and memory | *open slot* |
| Fixed point trigonometry | 68000 assembly | Fixed point motion, Multiplying and dividing | *open slot* |
| FPU maths | 68000 assembly | 68020 instructions | *open slot* |
| Vampire AMMX (web sources) | Apollo Vampire: 68080 and SAGA | Vampire 68080 core | *open slot* |
| AMOS random numbers | AMOS | AMOS programs and variables | Bank or Risk |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

5 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Bitmap text | 68000 assembly | Bitplane screen | Copperplate |
| Two word parser (needs source) | 68000 assembly | Bitmap text, Keyboard input | *open slot* |
| Text compression (needs source) | 68000 assembly | 68000 registers and memory | *open slot* |
| AMOS text and fonts | AMOS | AMOS screens and palette | *open slot* |
| AMOS parser (needs source) | AMOS | AMOS text and fonts | *open slot* |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

16 techniques, 14 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Flee and flock | 68000 assembly | Fixed point motion, Object tables | Flock, rebuilt |
| Autonomous walkers | 68000 assembly | Object tables | Exodus (candidate brief) |
| Enemy personalities | 68000 assembly | Tile maps, Object tables | *open slot* |
| Boss patterns | 68000 assembly | Object tables | *open slot* |
| Grid pathfinding | 68000 assembly | Tile maps | *open slot* |
| Enemy state machines | 68000 assembly | Object tables | *open slot* |
| Influence maps | 68000 assembly | Grid pathfinding | *open slot* |
| Move generation | 68000 assembly | Object tables | *open slot* |
| Minimax | 68000 assembly | Move generation | *open slot* |
| Alpha beta pruning | 68000 assembly | Minimax | *open slot* |
| AMOS chase ai | AMOS | AMOS object arrays | *open slot* |
| AMOS state machines | AMOS | AMOS object arrays | *open slot* |
| AMOS grid pathfinding | AMOS | AMOS level data | *open slot* |
| Blitz state machines | Blitz Basic | Blitz newtype lists | *open slot* |
| Blitz grid pathfinding | Blitz Basic | Blitz board arrays | *open slot* |
| Combat state machines | 68000 assembly | Enemy state machines | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

19 techniques, 16 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Paula tones | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Sound effects on events | 68000 assembly | Paula tones | Flock |
| Paula samples | 68000 assembly | Paula tones | *open slot* |
| Tracker music replay (needs source) | 68000 assembly | Paula samples, Vertical blank timing | *open slot* |
| Music and effects sharing | 68000 assembly | Tracker music replay, Sound effects on events | *open slot* |
| Paula streaming | 68000 assembly | Paula samples, Vertical blank interrupts | *open slot* |
| Paula modulation | 68000 assembly | Paula samples | *open slot* |
| Audio low pass filter | 68000 assembly | Paula samples | *open slot* |
| Software channel mixing (needs source) | 68000 assembly | Paula streaming | *open slot* |
| Music editor | 68000 assembly | Tracker music replay, Menus and options | *open slot* |
| Narrator speech | 68000 assembly | System libraries | *open slot* |
| CD32 CD audio (needs source) | 68000 assembly | System libraries | *open slot* |
| AHI audio (web sources) | 68000 assembly | System libraries | *open slot* |
| SAGA audio (web sources) | Apollo Vampire: 68080 and SAGA | Vampire 68080 core, Paula samples | *open slot* |
| AMOS sound | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS music | AMOS | AMOS sound | *open slot* |
| AMOS SAM samples | AMOS | AMOS sound | *open slot* |
| Blitz sound and samples | Blitz Basic | Blitz compile and run | *open slot* |
| Blitz MOD replay | Blitz Basic | Blitz sound and samples | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

18 techniques, 14 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Vertical blank timing | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Copper display lists | 68000 assembly | Copper colour, Vertical blank timing | Copperplate |
| Vertical blank interrupts | 68000 assembly | Vertical blank timing | *open slot* |
| Frame budget measuring | 68000 assembly | Vertical blank timing | *open slot* |
| Blitter scheduling | 68000 assembly | Blitter masked objects, Frame budget measuring | *open slot* |
| PAL NTSC detection | 68000 assembly | Vertical blank timing | *open slot* |
| Copper interrupts | 68000 assembly | Copper display lists, Vertical blank interrupts | *open slot* |
| Blitter interrupts | 68000 assembly | Blitter copy, Vertical blank interrupts | *open slot* |
| CIA timers | 68000 assembly | Vertical blank interrupts | *open slot* |
| AGA fetch modes | 68000 assembly | AGA palette | *open slot* |
| CPU caches | 68000 assembly | 68020 instructions | *open slot* |
| 68060 optimisation (partly) | 68000 assembly | CPU caches | *open slot* |
| PiStorm acceleration (web sources) | 68000 assembly | Running on every model | *open slot* |
| AMOS frame loop | AMOS | AMOS decisions and loops | Meet AMOS |
| AMOS measuring speed | AMOS | AMOS frame loop | *open slot* |
| AMOS compiler | AMOS | AMOS measuring speed | *open slot* |
| Blitz frame loop | Blitz Basic | Blitz types | Meet Blitz |
| Blitz many objects at speed | Blitz Basic | Blitz newtype lists, Blitz frame loop | *open slot* |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

9 techniques, 8 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Menus and options | 68000 assembly | Joystick input, Bitmap text | *open slot* |
| High score entry | 68000 assembly | Bitmap text, Joystick input | *open slot* |
| Level editor | 68000 assembly | Menus and options, Tile maps, Mouse input | *open slot* |
| Intuition windows and menus | 68000 assembly | System libraries | *open slot* |
| Intuition gadgets | 68000 assembly | Intuition windows and menus | *open slot* |
| AMOS scorecard | AMOS | AMOS drawing | Bank or Risk |
| AMOS menus | AMOS | AMOS mouse zones | *open slot* |
| Blitz GUI tools (needs source) | Blitz Basic | Blitz modes | *open slot* |
| Blitz level editor | Blitz Basic | Blitz GUI tools, Blitz tile maps | *open slot* |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

9 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| OS friendly startup | 68000 assembly | 68000 registers and memory | *open slot* |
| System libraries | 68000 assembly | OS friendly startup | *open slot* |
| Running on every model | 68000 assembly | OS friendly startup, CPU caches | *open slot* |
| Vampire standalone (web sources) | Apollo Vampire: 68080 and SAGA | Vampire 68080 core | *open slot* |
| Blitz compile and run | Blitz Basic |  | Meet Blitz |
| Blitz modes | Blitz Basic | Blitz compile and run | Meet Blitz |
| Blitz hardware access | Blitz Basic | Blitz modes | Meet Blitz |
| Blitz inline assembly (partly) | Blitz Basic | Blitz hardware access | *open slot* |
| OS return | 68000 assembly | OS friendly startup | Copperplate |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

12 techniques, 11 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| DOS file loading | 68000 assembly | System libraries | *open slot* |
| Custom disk loading | 68000 assembly | DOS file loading | *open slot* |
| Multi disk games | 68000 assembly | Custom disk loading | *open slot* |
| Save games | 68000 assembly | Persistent state, DOS file loading | *open slot* |
| Serial link play | 68000 assembly | 68000 registers and memory | *open slot* |
| Turn agreement | 68000 assembly | Serial link play | *open slot* |
| Resuming a match | 68000 assembly | Turn agreement, Persistent state | *open slot* |
| Hard drive installation | 68000 assembly | DOS file loading | *open slot* |
| Flash floppy and SD storage (needs source) | 68000 assembly | DOS file loading | *open slot* |
| AMOS saving programs | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS save and load | AMOS | AMOS room data, AMOS saving programs | *open slot* |
| Blitz file io and saving | Blitz Basic | Blitz types | *open slot* |

## Tracks

### 68000 assembly

Meet the Machine and Flock are published. The old lineup's sixteen coming-soon titles are retiring; their techniques stay as open slots. New games are designed to fill slots, good games first, and each is agreed through a brief. Flock is to be rebuilt as a herding game and moved to where the techniques it needs are already taught, so it can be the best version of itself; until a new first game replaces it, today's Flock stays the track's opening game. Later chipsets and CPUs (ECS, AGA, the CD32, the 68020 to 68060, RTG and AHI) and post-period accelerators such as PiStorm sit in this track as techniques that build on the classic ones.

```mermaid
flowchart TD
  assembly_meet_the_machine["Meet the Machine"]
  assembly_flock["Flock"]
  assembly_flock_rebuild["Flock, rebuilt"]
  assembly_exodus_candidate["Exodus (candidate brief)"]
  assembly_copperplate(["Copperplate"])
  assembly_meet_the_machine --> assembly_flock
  assembly_meet_the_machine -.-> assembly_flock_rebuild
  assembly_meet_the_machine -.-> assembly_exodus_candidate
  assembly_meet_the_machine -.-> assembly_copperplate
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | teaching | Published | Where the data lives, Drawing the screen, Time and coordination, Input, Sound |  | 68000 registers and memory, Bitplane screen, Copper colour, Vertical blank timing, Joystick input, Blitter copy, Hardware sprites, Paula tones, Debugging by observation |
| Flock | game | Published | Drawing the screen, Moving in real time, Numbers, Where the data lives, Sound | Meet the Machine | Sprite animation, Hardware collision, Timed hazard patterns, Decimal score, Level tables, Sound effects on events |
| Flock, rebuilt | game | Proposal | Minds, Drawing the screen | Meet the Machine (derived) | Flee and flock, Sprite reuse, Attached sprites, Colour cycling |
| Exodus (candidate brief) | game | Proposal | Drawing the screen, Reading a world, Minds | Meet the Machine (derived) | Blitter masked objects, Destructible terrain, Autonomous walkers |
| Copperplate | demo | Proposal | Time and coordination, Drawing the screen, Words and text, The system underneath | Meet the Machine (derived) | Copper display lists, Copper gradients and splits, Bitmap text, OS return |

Notes:

- **Meet the Machine**: Nineteen units: the 68000, the bitmap screen, the Copper, the Blitter, a sprite, Paula and debugging by observation.
- **Flock**: Today's lane-crossing game. It stays the track's opening game until a new first game replaces it; the rebuild below then takes its address.
- **Flock, rebuilt**: Candidate: the herding game. Placed mid-track on 1 December 2026 as the sprite showcase: it introduces flocking, sprite reuse, attached sprites and colour cycling, and earlier new games teach what else it uses: fixed-point motion and object tables, tile maps and Blitter objects, Copper splits and Paula samples, and tracker music. [Proposal](https://github.com/code198x/docs/pull/334).
- **Exodus (candidate brief)**: Candidate: walkers led through terrain a hand carves and raises. Its brief needs the Stage-1 revision before agreement, and a check that it reads as its own game rather than its 'Lemmings tradition' framing. [Proposal](games/exodus/brief.md).
- **Copperplate**: Candidate 40K intro in place of the How the Copper Works interval module. [Proposal](games/copperplate/brief.md).

Retiring: Exodus, Shatter Point, How the Copper Works, Signal, Ascent, Crypt, Gobble, Wanderer, Onslaught, Highway, Parallax, Brawler, Fortress, Echoes of the Ancients, Ascension: The Guru Meditation.

### AMOS

A full track in its own right, never a stepping stone to assembly, and held to the assembly bar. Meet AMOS is published; Bank or Risk is the agreed opening game. The old lineup's ten coming-soon titles are retiring.

Detail: [amos/course-brief.md](amos/course-brief.md)

```mermaid
flowchart TD
  amos_meet_amos["Meet AMOS"]
  amos_bank_or_risk["Bank or Risk"]
  amos_meet_amos --> amos_bank_or_risk
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet AMOS | teaching | Published | Where the data lives, Rules and their order, Drawing the screen, Time and coordination, Input, Moving in real time, Sound, Beyond the machine |  | AMOS programs and variables, AMOS decisions and loops, AMOS procedures, AMOS screens and palette, AMOS drawing, AMOS bobs, AMOS frame loop, AMOS joystick, AMAL movement, AMOS collision, AMOS sound, AMOS saving programs |
| Bank or Risk | game | Agreed | Numbers, Rules and their order, Where the data lives, Interfaces | Meet AMOS | AMOS random numbers, AMOS turn rules, AMOS personal best, AMOS scorecard |

Notes:

- **Bank or Risk**: The agreed opening game: bank a dice total or risk another roll. [Proposal](games/bank-or-risk/brief.md).

Retiring: Star Catcher, Crate Stack, Space Swarm, Bounce Back, Warren, Dungeon Doors, Knight Watch, Scroll Quest, Nomad, Block Drop.

### Blitz Basic

A full track in its own right, held to the assembly bar. Meet Blitz is published; the course brief proposes a switch puzzle as the opening game. The old lineup's seven coming-soon titles are retiring. The library's only Blitz source is a 2017 book; the period Blitz Basic 2 manual is missing, so several Blitz techniques need a source before a brief relies on them.

Detail: [blitz/course-brief.md](blitz/course-brief.md)

```mermaid
flowchart TD
  blitz_meet_blitz["Meet Blitz"]
  blitz_switch_puzzle["Switch puzzle"]
  blitz_meet_blitz -.-> blitz_switch_puzzle
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet Blitz | teaching | Published | The system underneath, Where the data lives, Time and coordination, Drawing the screen, Input, Moving in real time |  | Blitz compile and run, Blitz modes, Blitz types, Blitz frame loop, Blitz newtype lists, Blitz slices, Blitz shapes and blitting, Blitz joystick, Blitz shape animation, Blitz collision, Blitz smooth scrolling, Blitz hardware access, Blitz hardware sprites |
| Switch puzzle | game | Proposal | Reading a world, Rules and their order | Meet Blitz (derived) | Blitz board arrays, Blitz neighbour rules |

Notes:

- **Switch puzzle**: Candidate opening game: switching a cell also switches its neighbours, and the goal is all lights off. Compare it with the retiring Gridlock slot before agreement. [Proposal](blitz/course-brief.md).

Retiring: Flashpoint, Gridlock, Tarmac, Star Drift, Ballistic, Skyfire, Slipstream.

### Apollo Vampire: 68080 and SAGA

Post-period. Apollo's FPGA accelerators and the V4 standalone are close to a new machine, so they get their own track, as the Spectrum Next does. Specifications so far come mostly from Apollo's own pages, which disagree in places. No brief until Vampire programs can be run and checked.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

- **Flock, rebuilt** needs Fixed point motion, Object tables.
- **Exodus (candidate brief)** needs Object tables.
- **Copperplate** needs OS friendly startup.
- **Copperplate** waits for a game to sit beside.
