# Commodore Amiga curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 1 December 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the Amiga [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

13 techniques, 8 open.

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
| AMAL movement | AMOS | AMOS bobs | Meet AMOS |
| AMOS collision | AMOS | AMOS bobs | Meet AMOS |
| AMOS gravity | AMOS | AMAL movement | *open slot* |
| Blitz collision | Blitz Basic | Blitz shapes and blitting | Meet Blitz |
| Blitz projectile arcs | Blitz Basic | Blitz newtype lists | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

37 techniques, 19 open.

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
| AMOS screens and palette | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS drawing | AMOS | AMOS screens and palette | Meet AMOS |
| AMOS bobs | AMOS | AMOS drawing | Meet AMOS |
| AMOS hardware sprites | AMOS | AMOS bobs | *open slot* |
| AMOS screen swap | AMOS | AMOS bobs | *open slot* |
| AMOS screen offset scrolling | AMOS | AMOS screen swap | *open slot* |
| Blitz slices | Blitz Basic | Blitz modes | Meet Blitz |
| Blitz shapes and blitting | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz shape animation | Blitz Basic | Blitz shapes and blitting | Meet Blitz |
| Blitz smooth scrolling | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz hardware sprites | Blitz Basic | Blitz slices | Meet Blitz |
| Blitz copper splits | Blitz Basic | Blitz slices | *open slot* |
| Blitz dual playfield | Blitz Basic | Blitz smooth scrolling | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

9 techniques, 7 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Destructible terrain | 68000 assembly | Blitter masked objects | Exodus (candidate brief) |
| Room data | 68000 assembly | Tile maps | *open slot* |
| Persistent state | 68000 assembly | Room data | *open slot* |
| Connected world | 68000 assembly | Room data, Hardware scrolling | *open slot* |
| AMOS level data | AMOS | AMOS procedures | *open slot* |
| AMOS room data | AMOS | AMOS level data | *open slot* |
| Blitz board arrays | Blitz Basic | Blitz types | Switch puzzle |
| Blitz destructible terrain | Blitz Basic | Blitz shapes and blitting | *open slot* |
| Blitz track data | Blitz Basic | Blitz smooth scrolling | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

12 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| 68000 registers and memory | 68000 assembly |  | Meet the Machine |
| Debugging by observation | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Level tables | 68000 assembly | 68000 registers and memory | Flock |
| Object tables | 68000 assembly | 68000 registers and memory | *open slot* |
| Debugging with symbols | 68000 assembly | Debugging by observation | *open slot* |
| AMOS programs and variables | AMOS |  | Meet AMOS |
| AMOS procedures | AMOS | AMOS decisions and loops | Meet AMOS |
| AMOS personal best | AMOS | AMOS programs and variables | Bank or Risk |
| AMOS object arrays | AMOS | AMOS procedures | *open slot* |
| AMOS banks | AMOS | AMOS bobs | *open slot* |
| Blitz types | Blitz Basic | Blitz compile and run | Meet Blitz |
| Blitz newtype lists | Blitz Basic | Blitz types | Meet Blitz |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

5 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Ability gating | 68000 assembly | Connected world | *open slot* |
| AMOS decisions and loops | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS turn rules | AMOS | AMOS decisions and loops | Bank or Risk |
| AMOS piece rotation | AMOS | AMOS object arrays | *open slot* |
| Blitz neighbour rules | Blitz Basic | Blitz board arrays | Switch puzzle |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

4 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Joystick input | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Mouse input | 68000 assembly | 68000 registers and memory | *open slot* |
| AMOS joystick | AMOS | AMOS programs and variables | Meet AMOS |
| Blitz joystick | Blitz Basic | Blitz frame loop | Meet Blitz |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

3 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Decimal score | 68000 assembly | 68000 registers and memory | Flock |
| Pseudo random numbers | 68000 assembly | 68000 registers and memory | *open slot* |
| AMOS random numbers | AMOS | AMOS programs and variables | Bank or Risk |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

1 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Bitmap text | 68000 assembly | Bitplane screen | Copperplate |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

6 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Flee and flock | 68000 assembly | Fixed point motion, Object tables | Flock, rebuilt |
| Autonomous walkers | 68000 assembly | Object tables | Exodus (candidate brief) |
| Enemy personalities | 68000 assembly | Tile maps, Object tables | *open slot* |
| Boss patterns | 68000 assembly | Object tables | *open slot* |
| Combat state machines | 68000 assembly | Object tables | *open slot* |
| AMOS chase ai | AMOS | AMOS object arrays | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

8 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Paula tones | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Sound effects on events | 68000 assembly | Paula tones | Flock |
| Paula samples | 68000 assembly | Paula tones | *open slot* |
| Tracker music replay (needs source) | 68000 assembly | Paula samples, Vertical blank timing | *open slot* |
| Music and effects sharing | 68000 assembly | Tracker music replay, Sound effects on events | *open slot* |
| AMOS sound | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS music | AMOS | AMOS sound | *open slot* |
| AMOS SAM samples | AMOS | AMOS sound | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

10 techniques, 6 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Vertical blank timing | 68000 assembly | 68000 registers and memory | Meet the Machine |
| Copper display lists | 68000 assembly | Copper colour, Vertical blank timing | Copperplate |
| Vertical blank interrupts | 68000 assembly | Vertical blank timing | *open slot* |
| Frame budget measuring | 68000 assembly | Vertical blank timing | *open slot* |
| Blitter scheduling | 68000 assembly | Blitter masked objects, Frame budget measuring | *open slot* |
| PAL NTSC detection | 68000 assembly | Vertical blank timing | *open slot* |
| AMOS frame loop | AMOS | AMOS decisions and loops | Meet AMOS |
| AMOS measuring speed | AMOS | AMOS frame loop | *open slot* |
| Blitz frame loop | Blitz Basic | Blitz types | Meet Blitz |
| Blitz many objects at speed | Blitz Basic | Blitz newtype lists, Blitz frame loop | *open slot* |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

2 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Menus and options | 68000 assembly | Joystick input, Bitmap text | *open slot* |
| AMOS scorecard | AMOS | AMOS drawing | Bank or Risk |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

4 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| OS return | 68000 assembly | 68000 registers and memory | Copperplate |
| Blitz compile and run | Blitz Basic |  | Meet Blitz |
| Blitz modes | Blitz Basic | Blitz compile and run | Meet Blitz |
| Blitz hardware access | Blitz Basic | Blitz modes | Meet Blitz |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

6 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| DOS file loading | 68000 assembly | 68000 registers and memory | *open slot* |
| Custom disk loading | 68000 assembly | DOS file loading | *open slot* |
| Multi disk games | 68000 assembly | Custom disk loading | *open slot* |
| Save games | 68000 assembly | Persistent state, DOS file loading | *open slot* |
| AMOS saving programs | AMOS | AMOS programs and variables | Meet AMOS |
| AMOS save and load | AMOS | AMOS room data, AMOS saving programs | *open slot* |

## Tracks

### 68000 assembly

Meet the Machine and Flock are published. The old lineup's sixteen coming-soon titles are retiring; their techniques stay as open slots. New games are designed to fill slots, good games first, and each is agreed through a brief. Flock is to be rebuilt as a herding game and moved to where the techniques it needs are already taught, so it can be the best version of itself; until a new first game replaces it, today's Flock stays the track's opening game.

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

A full track in its own right, held to the assembly bar. Meet Blitz is published; the course brief proposes a switch puzzle as the opening game. The old lineup's seven coming-soon titles are retiring.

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

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

- **Flock, rebuilt** needs Fixed point motion, Object tables.
- **Exodus (candidate brief)** needs Object tables.
- **Copperplate** waits for a game to sit beside.
