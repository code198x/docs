# ZX Spectrum curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 30 November 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the [skill tree](skill-tree.toml), the single record of every Spectrum track. Games are the spine of each track. A demo, tool or app sits beside the game whose technique it needs. *Builds on* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Machine briefing

What the Spectrum is and why it shaped everything written for it. Every Spectrum track links to it; none requires it.

```mermaid
flowchart TD
  machine_meet_the_machine["Meet the Machine"]
```

| Rung | Production | Kind | Status | Builds on | Introduces |
|---|---|---|---|---|---|
|  | Meet the Machine | briefing | Published |  | Spectrum history, Z80 overview, Attribute colour, One bit sound, Memory map |

Notes:

- **Meet the Machine**: Five units. Live but not yet linked from the Spectrum pages; its catalogue still says in progress.

## Sinclair BASIC

Closed at Meet BASIC and fifteen games. Remaining work: the [polish pass](../../audit/2026-09-basic-polish/REPORT.md) to the 1982 to 1983 bar, tracked in [work.md](../../work.md), and Signwriter.

```mermaid
flowchart TD
  basic_meet_basic["Meet BASIC"]
  basic_bright_spark["Bright Spark"]
  basic_volley["Volley"]
  basic_touchdown["Touchdown"]
  basic_sonar["Sonar"]
  basic_crates["Crates"]
  basic_locksmith["Locksmith"]
  basic_three_in_a_row["Three in a Row"]
  basic_cipher["Cipher"]
  basic_tail_chase["Tail Chase"]
  basic_brick_bash["Brick Bash"]
  basic_drift["Drift"]
  basic_quickstep["Quickstep"]
  basic_the_caverns["The Caverns"]
  basic_yearfall["Yearfall"]
  basic_night_patrol["Night Patrol"]
  basic_basic_reference["Sinclair BASIC reference lessons"]
  basic_signwriter(["Signwriter"])
  basic_meet_basic --> basic_bright_spark
  basic_bright_spark --> basic_volley
  basic_volley --> basic_touchdown
  basic_touchdown --> basic_sonar
  basic_sonar --> basic_crates
  basic_touchdown --> basic_crates
  basic_sonar --> basic_locksmith
  basic_sonar --> basic_three_in_a_row
  basic_locksmith --> basic_cipher
  basic_crates --> basic_tail_chase
  basic_volley --> basic_tail_chase
  basic_volley --> basic_brick_bash
  basic_crates --> basic_brick_bash
  basic_touchdown --> basic_drift
  basic_brick_bash --> basic_drift
  basic_tail_chase --> basic_quickstep
  basic_crates --> basic_quickstep
  basic_sonar --> basic_the_caverns
  basic_three_in_a_row --> basic_the_caverns
  basic_the_caverns --> basic_yearfall
  basic_touchdown --> basic_signwriter
```

| Rung | Production | Kind | Status | Builds on | Introduces |
|---|---|---|---|---|---|
|  | Meet BASIC | teaching | Published |  | Keyword entry and editing; PRINT, LET and INPUT; Strings and readable output; Saving and recovering a program |
|  | Bright Spark | game | Published | Meet BASIC | Strings as growing sequences; STR$ / VAL / LEN / indexing; The flash (BRIGHT + BEEP); The game loop (show, repeat, check, grow) |
|  | Volley | game | Published | Bright Spark | Continuous movement and keyboard polling; Direction, boundaries and paddle contact; Score, serve and retry; PAPER shapes and selective redrawing |
|  | Touchdown | game | Published | Volley | Position, velocity, gravity and thrust; Fuel and simultaneous keyboard controls; Terrain arrays and contact checks; Custom characters and consecutive erase/redraw |
|  | Sonar | game | Published | Touchdown | Two-dimensional arrays and recorded knowledge; Coordinate validation and distance bands; Repeated probes and redraw from state; Random rounds, retry and tape saving |
|  | Crates | game | Published | Sonar, Touchdown | Four-character tiles and a separate player overlay; Grid-based movement and safe two-cell pushes; Target preservation and completion counts; Readable maps, validation and room progression |
|  | Locksmith | game | Published | Sonar | Editable input and numeric arrays; Exact positions and repeated-digit counts; Retained clues and deduction; Hidden codes, endings and replay |
|  | Three in a Row | game | Published | Sonar | A numbered board stored in an array; Winning triples in DATA; Ordered rules and visible move reasons; Forks and the limits of one-move decisions |
|  | Cipher | game | Published | Locksmith | Strings, character positions and slice assignment; Key validation and free repeat guesses; Stored alphabet and selective screen updates; DATA word lists, random selection and replay |
|  | Tail Chase | game | Published | Crates, Volley | Clocked movement and queued turns; Ordered positions and circular storage; Growth and grid-based occupancy; Random food, completion and replay |
|  | Brick Bash | game | Published | Volley, Crates | Pixel and character coordinates; Rectangle overlap and axis-by-axis contact; Stored bricks and regular-wall lookup; Paddle aiming, completion and replay |
|  | Drift | game | Published | Touchdown, Brick Bash | Direction tables and rotating vector artwork; Separate position, heading and velocity; Thrust, coasting and counterthrust; Readable motion and geometric docking |
|  | Quickstep | game | Published | Tail Chase, Crates | Cyclic positions and rotating character strings; Independent lane countdowns; Contact before and after movement; Buffered input and route planning |
|  | The Caverns | game | Published | Sonar, Three in a Row | Named rooms and a table of connections; Changing treasure flags and directional clues; An independent patrol and an escape turn; Update order and useful warnings |
|  | Yearfall | game | Published | The Caverns | Shared resource budgets and fed-worker limits; Draft plans, number editing and validation; Yearly accounting, population and land trading; Traveller choices and continued state across decades |
|  | Night Patrol | game | Published |  | Facing and predictable patrol routes; Map-based collision and wall-blocked sightlines; Visible danger, cover and a return objective |
|  | Sinclair BASIC reference lessons | reference | Published |  |  |
|  | Signwriter | tool | Proposal | Touchdown |  |

Notes:

- **Signwriter**: Screen and character designer whose output gives Volley, Brick Bash and Sonar loading screens and drawn titles. Optional post-period exercise: save, reopen and export a sign on DivMMC with esxDOS. [Proposal](games/signwriter/brief.md).

Retiring: The Hungry Maze, Blockstorm, Rooftops, Stonefall, Skyhold, Deepworks, Dungeons of Dorin, Thornwood Manor, Dungeons of Dorin II, Thornwood Manor II.

## Z80 assembly

The full ladder: rungs 0 to 22, a capstone and branches. Every rung is an original game, agreed one at a time through a brief. Demos, tools and apps sit beside the rung whose technique they need. Post-period enhancements (SD storage, ULAplus, enhanced sound, Spectranet) join classic productions where they change what a program can do; see the ladder's post-period section.

Detail: [assembly/ladder.md](assembly/ladder.md)

```mermaid
flowchart TD
  assembly_meet_assembly["Meet Assembly"]
  assembly_meteor_storm["Meteor Storm"]
  assembly_rung_2["Rung 2 game"]
  assembly_rung_3["Rung 3 game"]
  assembly_rung_4["Rung 4 game"]
  assembly_rung_5["Rung 5 game"]
  assembly_rung_6["Rung 6 game"]
  assembly_rung_7["Rung 7 game"]
  assembly_rung_8["Rung 8 game"]
  assembly_rung_9["Rung 9 game"]
  assembly_rung_10["Rung 10 game"]
  assembly_rung_11["Rung 11 game"]
  assembly_rung_12["Rung 12 game"]
  assembly_rung_13["Rung 13 game"]
  assembly_beeper_music_editor(["Beeper music editor"])
  assembly_rung_14["Rung 14 game"]
  assembly_enhanced_sound(["Enhanced sound production"])
  assembly_rung_15["Rung 15 game"]
  assembly_rung_16["Rung 16 game"]
  assembly_rung_17["Rung 17 game"]
  assembly_rung_18["Rung 18 game"]
  assembly_capstone["Capstone release"]
  assembly_networked_card_game["Networked card game"]
  assembly_rung_19["Rung 19 game"]
  assembly_rung_20["Rung 20 game"]
  assembly_eight_by_one(["Eight by One"])
  assembly_rung_21["Rung 21 game"]
  assembly_rung_22["Rung 22 game"]
  assembly_meteor_storm --> assembly_rung_2
  assembly_rung_2 --> assembly_rung_3
  assembly_rung_3 --> assembly_rung_4
  assembly_rung_4 --> assembly_rung_5
  assembly_rung_5 --> assembly_rung_6
  assembly_rung_6 --> assembly_rung_7
  assembly_rung_7 --> assembly_rung_8
  assembly_rung_8 --> assembly_rung_9
  assembly_rung_9 --> assembly_rung_10
  assembly_rung_10 --> assembly_rung_11
  assembly_rung_11 --> assembly_rung_12
  assembly_rung_12 --> assembly_rung_13
  assembly_rung_13 --> assembly_beeper_music_editor
  assembly_rung_13 --> assembly_rung_14
  assembly_rung_14 --> assembly_enhanced_sound
  assembly_rung_14 --> assembly_rung_15
  assembly_rung_15 --> assembly_rung_16
  assembly_rung_16 --> assembly_rung_17
  assembly_rung_17 --> assembly_rung_18
  assembly_rung_18 --> assembly_capstone
  assembly_capstone --> assembly_networked_card_game
  assembly_capstone --> assembly_rung_19
  assembly_rung_19 --> assembly_rung_20
  assembly_rung_20 --> assembly_eight_by_one
  assembly_rung_20 --> assembly_rung_21
  assembly_rung_21 --> assembly_rung_22
```

| Rung | Production | Kind | Status | Builds on | Introduces |
|---|---|---|---|---|---|
| 0 | Meet Assembly | teaching | Published |  | Z80 registers memory, Screen bytes, Keyboard input, Frame interrupts, Debugging |
| 1 | Meteor Storm | game | Published |  | Pixel sprites, Object pools, Collision, Frame clock, Beeper effects, Loading screen |
| 2 | Rung 2 game | game | Proposal | Meteor Storm | Rotation tables, Line clears, Fair random generator |
| 3 | Rung 3 game | game | Proposal | Rung 2 game | Formations, Projectiles, Attribute clash handling |
| 4 | Rung 4 game | game | Proposal | Rung 3 game | Masked sprites, Tile maps, Fixed point physics |
| 5 | Rung 5 game | game | Proposal | Rung 4 game | Grid pathfinding, Enemy state machines |
| 6 | Rung 6 game | game | Proposal | Rung 5 game | Two word parser, Text compression, Location pictures |
| 7 | Rung 7 game | game | Proposal | Rung 6 game | World data, Persistent state, Tape save, Beeper title tune |
| 8 | Rung 8 game | game | Proposal | Rung 7 game | Dirty rectangles, Compiled sprites, Stack blits, Frame budget profiling |
| 9 | Rung 9 game | game | Proposal | Rung 8 game | Circle collisions, Friction, Fixed point angles |
| 10 | Rung 10 game | game | Proposal | Rung 9 game | Move generation, Minimax, Alpha beta pruning |
| 11 | Rung 11 game | game | Proposal | Rung 10 game | Software scrolling, Back buffer |
| 12 | Rung 12 game | game | Proposal | Rung 11 game | Isometric projection, Depth sorting |
| 13 | Rung 13 game | game | Proposal | Rung 12 game | Two channel beeper music |
|  | Beeper music editor | tool | Proposal | Rung 13 game |  |
| 14 | Rung 14 game | game | Proposal | Rung 13 game | 128K paging, AY music on interrupts |
|  | Enhanced sound production | demo | Proposal | Rung 14 game |  |
| 15 | Rung 15 game | game | Proposal | Rung 14 game | Shadow screen double buffering |
| 16 | Rung 16 game | game | Proposal | Rung 15 game | Paged large maps, Influence maps, Fog of war |
| 17 | Rung 17 game | game | Proposal | Rung 16 game | Pseudo 3D road, Sprite scaling tables |
| 18 | Rung 18 game | game | Proposal | Rung 17 game | Filled 3D, Clipping, Fixed point trigonometry |
| capstone | Capstone release | game | Proposal | Rung 18 game | Turbo loader, Compressed levels, Multiload |
|  | Networked card game | game | Proposal | Capstone release | Turn agreement, Resuming a match |
| 19 | Rung 19 game | game | Proposal | Capstone release | Cycle exact timing, Contended memory, Border effects, Floating bus |
| 20 | Rung 20 game | game | Proposal | Rung 19 game | Multicolour |
|  | Eight by One | demo | Proposal | Rung 20 game |  |
| 21 | Rung 21 game | game | Proposal | Rung 20 game | Sampled sound |
| 22 | Rung 22 game | game | Proposal | Rung 21 game | Procedural worlds |

Notes:

- **Meteor Storm**: genre: dodge and collect. The agreed extension adds sound for every event, colour by place, an explosion, a voyage of harder storms, an attract screen and a loading screen.
- **Rung 2 game**: genre: falling-block puzzle; evidence: general
- **Rung 3 game**: genre: fixed-screen shooter; evidence: yes
- **Rung 4 game**: genre: single-screen platformer; evidence: yes
- **Rung 5 game**: genre: maze chase; evidence: general
- **Rung 6 game**: genre: text and graphics adventure; evidence: needs source
- **Rung 7 game**: genre: flip-screen arcade-adventure; evidence: yes; beeper and Follin engine references. Candidate: the flooded-complex exploration game (a workboat, changing water levels and route choices that carry between recoveries). [Proposal](https://github.com/code198x/docs/pull/324).
- **Rung 8 game**: genre: bat and ball; evidence: Z80 timings, ULA contention
- **Rung 9 game**: genre: pool or snooker; evidence: general
- **Rung 10 game**: genre: board game against the computer; evidence: general
- **Rung 11 game**: genre: scrolling shooter; evidence: yes
- **Rung 12 game**: genre: isometric exploration; evidence: general
- **Rung 13 game**: genre: music-driven action game; evidence: beeper and Follin engine references
- **Beeper music editor**: Candidate tool beside rung 13.
- **Rung 14 game**: genre: scrolling beat-'em-up; evidence: 128K paging, AY-3-8910
- **Enhanced sound production**: Post-period: a small sound production for enhanced sound hardware, beside rung 14.
- **Rung 15 game**: genre: eight-direction run-and-gun; evidence: paging yes; screen flipping needs source
- **Rung 16 game**: genre: turn-based strategy; evidence: general
- **Rung 17 game**: genre: racer; evidence: needs source
- **Rung 18 game**: genre: 3D combat, tank or flight; evidence: needs source
- **Capstone release**: genre: scrolling or flip-screen world; evidence: TZX yes; compression needs source
- **Networked card game**: genre: turn-based card game for two machines; evidence: Interface 1 reference. Networking branch. Rachel, Steve's own card game, is one candidate: period ZX Net, then a complete local Spectranet match. The branch can take other networked productions too.
- **Rung 19 game**: genre: arcade game with graphics in the border; evidence: ULA timing and snow
- **Rung 20 game**: genre: top-down role-playing game; evidence: needs source
- **Eight by One**: Multicolour party demo for the 48K, 128K, +2, +2A, +3 and Pentagon. It may be built before its rung; it explains its own timing. [Proposal](https://github.com/code198x/docs/pull/310).
- **Rung 21 game**: genre: sports game with a spoken commentator; evidence: partly
- **Rung 22 game**: genre: space trading and exploration; evidence: general

Retiring: Meet the Machine (assembly experiments), Lamplight, Ricochet, Deepdelve, Nibble Run, Skyhawk, Greypeak, Starfall, Hard Rain, Wyrmhold, Spectral Legacy.

## Spectrum Next: NextBASIC

An independent entry for the Spectrum Next. First draft for review: genres are suggestions.

Detail: [assembly/ladder.md#post-period-enhancements](assembly/ladder.md#post-period-enhancements)

```mermaid
flowchart TD
  next_basic_rung_1["NextBASIC rung 1 game"]
  next_basic_rung_2["NextBASIC rung 2 game"]
  next_basic_rung_3["NextBASIC rung 3 game"]
  next_basic_rung_1 --> next_basic_rung_2
  next_basic_rung_2 --> next_basic_rung_3
```

| Rung | Production | Kind | Status | Builds on | Introduces |
|---|---|---|---|---|---|
| 1 | NextBASIC rung 1 game | game | Proposal |  | NextBASIC editing, Hardware sprites BASIC |
| 2 | NextBASIC rung 2 game | game | Proposal | NextBASIC rung 1 game | Layer 2 BASIC, Palettes |
| 3 | NextBASIC rung 3 game | game | Proposal | NextBASIC rung 2 game | Tilemap BASIC, Memory banks BASIC, Procedures |

Notes:

- **NextBASIC rung 1 game**: genre: single-screen arcade game; evidence: SpecNext wiki snapshot. The independent entry: a small finished game using hardware sprites.
- **NextBASIC rung 2 game**: genre: puzzle game on a bitmap screen; evidence: SpecNext wiki snapshot
- **NextBASIC rung 3 game**: genre: larger adventure with tile screens; evidence: SpecNext wiki snapshot

## Spectrum Next: Z80N assembly

Next hardware from assembly, after Z80 basics. First draft for review: genres are suggestions.

Detail: [assembly/ladder.md#post-period-enhancements](assembly/ladder.md#post-period-enhancements)

```mermaid
flowchart TD
  next_z80n_rung_1["Z80N rung 1 game"]
  next_z80n_rung_2["Z80N rung 2 game"]
  next_z80n_rung_3["Z80N rung 3 game"]
  next_z80n_rung_4["Z80N rung 4 game"]
  next_z80n_turbosound_demo(["TurboSound music demo"])
  next_z80n_rung_5["Z80N rung 5 game"]
  next_z80n_capstone["Next capstone release"]
  assembly_meet_assembly["Meet Assembly"]
  assembly_meet_assembly --> next_z80n_rung_1
  next_z80n_rung_1 --> next_z80n_rung_2
  next_z80n_rung_2 --> next_z80n_rung_3
  next_z80n_rung_3 --> next_z80n_rung_4
  next_z80n_rung_4 --> next_z80n_turbosound_demo
  next_z80n_rung_4 --> next_z80n_rung_5
  next_z80n_rung_5 --> next_z80n_capstone
```

| Rung | Production | Kind | Status | Builds on | Introduces |
|---|---|---|---|---|---|
| 1 | Z80N rung 1 game | game | Proposal | Meet Assembly | Z80N instructions, Next registers, Hardware sprites |
| 2 | Z80N rung 2 game | game | Proposal | Z80N rung 1 game | Layer 2, Hardware scrolling, Clip windows |
| 3 | Z80N rung 3 game | game | Proposal | Z80N rung 2 game | Tilemap, Copper, Layer priority |
| 4 | Z80N rung 4 game | game | Proposal | Z80N rung 3 game | DMA, Sampled playback |
|  | TurboSound music demo | demo | Proposal | Z80N rung 4 game | Turbosound |
| 5 | Z80N rung 5 game | game | Proposal | Z80N rung 4 game | MMU paging, Streaming world data |
| capstone | Next capstone release | game | Proposal | Z80N rung 5 game | NEX release |

Notes:

- **Z80N rung 1 game**: genre: arcade game with many sprites; evidence: SpecNext wiki snapshot
- **Z80N rung 2 game**: genre: scrolling route-planning game; evidence: SpecNext wiki snapshot. The scrolling route-planning game is the candidate named in the post-period direction.
- **Z80N rung 3 game**: genre: platformer; evidence: SpecNext wiki snapshot
- **Z80N rung 4 game**: genre: rhythm game; evidence: SpecNext wiki snapshot
- **TurboSound music demo**: Candidate demo beside rung 4.
- **Z80N rung 5 game**: genre: large-world role-playing game; evidence: SpecNext wiki snapshot
- **Next capstone release**: genre: to choose

## Techniques

Where each technique is introduced and which later productions use it.

| Technique | Introduced by | Used by |
|---|---|---|
| 128K paging | Rung 14 game | Rung 15 game, Rung 16 game, Capstone release |
| Alpha beta pruning | Rung 10 game |  |
| Attribute clash handling | Rung 3 game |  |
| Attribute colour | Meet the Machine |  |
| AY music on interrupts | Rung 14 game | Enhanced sound production, Capstone release, Eight by One, Rung 21 game |
| Back buffer | Rung 11 game |  |
| Beeper effects | Meteor Storm |  |
| Beeper title tune | Rung 7 game | Rung 13 game |
| Border effects | Rung 19 game | Eight by One |
| Circle collisions | Rung 9 game |  |
| Clip windows | Z80N rung 2 game |  |
| Clipping | Rung 18 game |  |
| Collision | Meteor Storm | Rung 3 game, Rung 4 game |
| Compiled sprites | Rung 8 game |  |
| Compressed levels | Capstone release |  |
| Contended memory | Rung 19 game |  |
| Copper | Z80N rung 3 game | TurboSound music demo, Next capstone release |
| Cycle exact timing | Rung 19 game | Rung 20 game, Eight by One, Rung 21 game |
| Debugging | Meet Assembly |  |
| Depth sorting | Rung 12 game |  |
| Dirty rectangles | Rung 8 game |  |
| DMA | Z80N rung 4 game | TurboSound music demo, Z80N rung 5 game |
| Enemy state machines | Rung 5 game |  |
| Fair random generator | Rung 2 game | Rung 22 game |
| Filled 3D | Rung 18 game |  |
| Fixed point angles | Rung 9 game | Rung 18 game |
| Fixed point physics | Rung 4 game | Rung 9 game |
| Fixed point trigonometry | Rung 18 game |  |
| Floating bus | Rung 19 game |  |
| Fog of war | Rung 16 game |  |
| Formations | Rung 3 game |  |
| Frame budget profiling | Rung 8 game | Rung 11 game, Rung 13 game, Rung 19 game |
| Frame clock | Meteor Storm | Rung 2 game, Rung 8 game, Rung 14 game |
| Frame interrupts | Meet Assembly | Z80N rung 1 game |
| Friction | Rung 9 game |  |
| Grid pathfinding | Rung 5 game | Rung 16 game |
| Hardware scrolling | Z80N rung 2 game | Next capstone release |
| Hardware sprites | Z80N rung 1 game | Z80N rung 2 game, Z80N rung 3 game |
| Hardware sprites BASIC | NextBASIC rung 1 game | NextBASIC rung 3 game |
| Influence maps | Rung 16 game |  |
| Isometric projection | Rung 12 game |  |
| Keyboard input | Meet Assembly |  |
| Layer 2 | Z80N rung 2 game | Z80N rung 3 game |
| Layer 2 BASIC | NextBASIC rung 2 game |  |
| Layer priority | Z80N rung 3 game |  |
| Line clears | Rung 2 game |  |
| Loading screen | Meteor Storm | Capstone release |
| Location pictures | Rung 6 game |  |
| Masked sprites | Rung 4 game | Rung 7 game, Rung 8 game, Rung 12 game |
| Memory banks BASIC | NextBASIC rung 3 game |  |
| Memory map | Meet the Machine |  |
| Minimax | Rung 10 game |  |
| MMU paging | Z80N rung 5 game | Next capstone release |
| Move generation | Rung 10 game |  |
| Multicolour | Rung 20 game | Eight by One |
| Multiload | Capstone release |  |
| NEX release | Next capstone release |  |
| Next registers | Z80N rung 1 game | Z80N rung 2 game, Z80N rung 4 game |
| NextBASIC editing | NextBASIC rung 1 game | NextBASIC rung 2 game, NextBASIC rung 3 game |
| Object pools | Meteor Storm | Rung 3 game |
| One bit sound | Meet the Machine |  |
| Paged large maps | Rung 16 game | Rung 22 game |
| Palettes | NextBASIC rung 2 game |  |
| Persistent state | Rung 7 game |  |
| Pixel sprites | Meteor Storm | Rung 2 game, Rung 3 game, Rung 4 game |
| Procedural worlds | Rung 22 game |  |
| Procedures | NextBASIC rung 3 game |  |
| Projectiles | Rung 3 game | Rung 11 game |
| Pseudo 3D road | Rung 17 game |  |
| Resuming a match | Networked card game |  |
| Rotation tables | Rung 2 game |  |
| Sampled playback | Z80N rung 4 game | Next capstone release |
| Sampled sound | Rung 21 game |  |
| Screen bytes | Meet Assembly |  |
| Shadow screen double buffering | Rung 15 game | Rung 17 game, Rung 18 game |
| Software scrolling | Rung 11 game | Rung 14 game, Capstone release |
| Spectrum history | Meet the Machine |  |
| Sprite scaling tables | Rung 17 game |  |
| Stack blits | Rung 8 game |  |
| Streaming world data | Z80N rung 5 game |  |
| Tape save | Rung 7 game | Capstone release |
| Text compression | Rung 6 game |  |
| Tile maps | Rung 4 game | Rung 5 game, Rung 7 game |
| Tilemap | Z80N rung 3 game | Z80N rung 5 game |
| Tilemap BASIC | NextBASIC rung 3 game |  |
| Turbo loader | Capstone release |  |
| Turbosound | TurboSound music demo |  |
| Turn agreement | Networked card game |  |
| Two channel beeper music | Rung 13 game | Beeper music editor |
| Two word parser | Rung 6 game |  |
| World data | Rung 7 game | Rung 12 game, Capstone release |
| Z80 overview | Meet the Machine |  |
| Z80 registers memory | Meet Assembly | Z80N rung 1 game |
| Z80N instructions | Z80N rung 1 game |  |
