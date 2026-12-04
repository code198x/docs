# ZX Spectrum curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 30 November 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the Spectrum [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

10 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC velocity and gravity | Sinclair BASIC | BASIC keyboard polling | Touchdown |
| BASIC rectangle contact | Sinclair BASIC | BASIC keyboard polling | Brick Bash |
| BASIC heading and velocity | Sinclair BASIC | BASIC velocity and gravity | Drift |
| Collision | Z80 assembly | Pixel sprites, Keyboard input | Meteor Storm, Jarful |
| Fixed point motion | Z80 assembly | Collision, Fixed point numbers | Lamplight |
| Formations | Z80 assembly | Object pools, Collision | *open slot* |
| Projectiles | Z80 assembly | Object pools, Collision | *open slot* |
| Circle collisions | Z80 assembly | Fixed point motion | *open slot* |
| Friction | Z80 assembly | Fixed point motion | *open slot* |
| Fixed point angles | Z80 assembly | Fixed point motion | *open slot* |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

41 techniques, 14 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Attribute colour | Machine briefing |  | Meet the Machine |
| BASIC selective redraw | Sinclair BASIC |  | Volley |
| BASIC custom characters | Sinclair BASIC | BASIC selective redraw | Touchdown |
| BASIC tiles and overlay | Sinclair BASIC | BASIC custom characters | Crates |
| BASIC pixel coordinates | Sinclair BASIC | BASIC selective redraw | Brick Bash |
| BASIC rotating vector art | Sinclair BASIC | BASIC pixel coordinates | Drift |
| BASIC drawn titles | Sinclair BASIC | BASIC custom characters | Signwriter |
| Screen bytes | Z80 assembly | Z80 registers memory | Meet Assembly |
| Pixel sprites | Z80 assembly | Screen bytes | Meteor Storm, Jarful |
| Sprite bytes | Z80 assembly |  | A sprite the Spectrum can show |
| Attribute art | Z80 assembly | Sprite bytes | A sprite the Spectrum can show |
| Sprite masks | Z80 assembly | Sprite bytes | A sprite the Spectrum can show |
| Sprite sheets | Z80 assembly | Sprite masks | Animating a sprite |
| Sprite animation | Z80 assembly | Sprite sheets | Animating a sprite |
| Attribute clash handling | Z80 assembly | Pixel sprites | Jarful |
| Masked sprites | Z80 assembly | Pixel sprites, Sprite masks | Lamplight |
| Tile maps | Z80 assembly | Screen bytes | Allotment |
| Location pictures (needs source) | Z80 assembly | Screen bytes | *open slot* |
| Dirty rectangles | Z80 assembly | Masked sprites, Frame budget profiling | Lamplight |
| Compiled sprites | Z80 assembly | Masked sprites, Frame budget profiling | *open slot* |
| Stack blits | Z80 assembly | Compiled sprites | *open slot* |
| Back buffer | Z80 assembly | Dirty rectangles | Lamplight |
| Software scrolling | Z80 assembly | Back buffer, Tile maps | Meteor Storm, rebuilt |
| Isometric projection | Z80 assembly | Masked sprites, World data | *open slot* |
| Depth sorting | Z80 assembly | Isometric projection | *open slot* |
| Shadow screen double buffering ([Sinclair 128 service manual, §§4.3–4.4](https://www.rwapsoftware.co.uk/DOC/spectrum128servicemanual.pdf#page=6)) | Z80 assembly | 128K paging, Back buffer | Meteor Storm, rebuilt |
| Sprite scaling tables (needs source) | Z80 assembly | Compiled sprites | *open slot* |
| Pseudo 3D road (needs source) | Z80 assembly | Sprite scaling tables, Shadow screen double buffering | *open slot* |
| Clipping (needs source) | Z80 assembly | Screen bytes | *open slot* |
| Filled 3D (needs source) | Z80 assembly | Fixed point trigonometry, Clipping, Shadow screen double buffering | *open slot* |
| Border effects | Z80 assembly | Cycle exact timing | Eight by One |
| Multicolour (needs source) | Z80 assembly | Cycle exact timing, Attribute clash handling | Eight by One |
| ULAplus palette | Z80 assembly | Attribute clash handling | *open slot* |
| Hardware sprites BASIC | Spectrum Next: NextBASIC | NextBASIC editing | NextBASIC entry game |
| Layer 2 BASIC | Spectrum Next: NextBASIC | NextBASIC editing | *open slot* |
| Palettes BASIC | Spectrum Next: NextBASIC | Layer 2 BASIC | *open slot* |
| Hardware sprites | Spectrum Next: Z80N assembly | Next registers | *open slot* |
| Layer 2 | Spectrum Next: Z80N assembly | Next registers | Scrolling route-planning game |
| Hardware scrolling | Spectrum Next: Z80N assembly | Layer 2 | Scrolling route-planning game |
| Clip windows | Spectrum Next: Z80N assembly | Layer 2 | Scrolling route-planning game |
| Layer priority | Spectrum Next: Z80N assembly | Layer 2, Hardware sprites | *open slot* |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

15 techniques, 6 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC terrain array | Sinclair BASIC |  | Touchdown |
| BASIC two dimensional board | Sinclair BASIC | BASIC terrain array | Sonar |
| BASIC safe grid changes | Sinclair BASIC | BASIC two dimensional board | Crates |
| BASIC retained clues | Sinclair BASIC | BASIC two dimensional board | Locksmith |
| BASIC grid occupancy | Sinclair BASIC | BASIC safe grid changes | Tail Chase |
| BASIC rooms and connections | Sinclair BASIC | BASIC two dimensional board | The Caverns |
| BASIC map collision | Sinclair BASIC |  | Night Patrol |
| World data | Z80 assembly | Tile maps | Flooded complex |
| Persistent state | Z80 assembly | World data | Flooded complex |
| Paged large maps | Z80 assembly | World data, 128K paging | *open slot* |
| Fog of war | Z80 assembly | Paged large maps | *open slot* |
| Procedural worlds | Z80 assembly | Fair random generator, Paged large maps | *open slot* |
| Tilemap BASIC | Spectrum Next: NextBASIC | Hardware sprites BASIC | *open slot* |
| Tilemap | Spectrum Next: Z80N assembly | Next registers | *open slot* |
| Streaming world data | Spectrum Next: Z80N assembly | MMU paging, DMA, Tilemap | *open slot* |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

14 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Z80 overview | Machine briefing |  | Meet the Machine |
| Memory map | Machine briefing |  | Meet the Machine |
| BASIC variables and input | Sinclair BASIC |  | Meet BASIC |
| BASIC circular storage | Sinclair BASIC |  | Tail Chase |
| Z80 registers memory | Z80 assembly, Spectrum Next: Z80N assembly |  | Meet Assembly, Meet the Next |
| Debugging with evidence | Z80 assembly | Z80 registers memory | Meet Assembly |
| Object pools | Z80 assembly | Z80 registers memory | Meteor Storm, Jarful |
| Rotation tables | Z80 assembly | Z80 registers memory | *open slot* |
| 128K paging | Z80 assembly | Z80 registers memory | Splash! |
| Compressed levels (needs source) | Z80 assembly | Text compression, World data | *open slot* |
| NextBASIC editing | Spectrum Next: NextBASIC |  | NextBASIC entry game |
| Memory banks BASIC | Spectrum Next: NextBASIC | NextBASIC editing | *open slot* |
| Z80N instructions | Spectrum Next: Z80N assembly | Z80 registers memory | Meet the Next |
| MMU paging | Spectrum Next: Z80N assembly | Next registers | *open slot* |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

7 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC game loop | Sinclair BASIC | BASIC variables and input | Bright Spark |
| BASIC score and retry | Sinclair BASIC | BASIC game loop | Volley |
| BASIC ordered rules | Sinclair BASIC | BASIC game loop | Three in a Row |
| BASIC update order | Sinclair BASIC | BASIC ordered rules | The Caverns |
| BASIC resource budgets | Sinclair BASIC | BASIC update order | Yearfall |
| Line clears | Z80 assembly | Tile maps | *open slot* |
| Procedures BASIC | Spectrum Next: NextBASIC | NextBASIC editing | *open slot* |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

4 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC keyboard polling | Sinclair BASIC | BASIC game loop | Volley |
| BASIC buffered input | Sinclair BASIC | BASIC keyboard polling | Quickstep |
| Keyboard input | Z80 assembly | Z80 registers memory | Meet Assembly |
| Joystick interfaces | Z80 assembly | Keyboard input | Allotment |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

5 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Fixed point numbers | Z80 assembly | Z80 registers memory | Lamplight |
| Multiplying and dividing | Z80 assembly | Z80 registers memory | *open slot* |
| Decimal scores | Z80 assembly | Z80 registers memory | Jarful |
| Fair random generator | Z80 assembly | Z80 registers memory | Splash! |
| Fixed point trigonometry (needs source) | Z80 assembly | Fixed point angles, Multiplying and dividing | *open slot* |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

5 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC strings | Sinclair BASIC | BASIC variables and input | Bright Spark |
| BASIC string slicing | Sinclair BASIC | BASIC strings | Cipher |
| Printing text | Z80 assembly | Screen bytes | *open slot* |
| Two word parser (needs source) | Z80 assembly | Keyboard input | *open slot* |
| Text compression (needs source) | Z80 assembly | Z80 registers memory | *open slot* |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

9 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC rule based opponent | Sinclair BASIC | BASIC two dimensional board | Three in a Row |
| BASIC independent patrol | Sinclair BASIC |  | The Caverns |
| BASIC sightlines | Sinclair BASIC |  | Night Patrol |
| Enemy state machines | Z80 assembly | Object pools | Allotment |
| Grid pathfinding | Z80 assembly | Tile maps | Allotment |
| Move generation | Z80 assembly | Z80 registers memory | *open slot* |
| Minimax | Z80 assembly | Move generation | *open slot* |
| Alpha beta pruning | Z80 assembly | Minimax | *open slot* |
| Influence maps | Z80 assembly | Grid pathfinding, Paged large maps | *open slot* |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

12 techniques, 5 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| One bit sound | Machine briefing |  | Meet the Machine |
| BASIC beep | Sinclair BASIC |  | Bright Spark |
| BASIC sound in play | Sinclair BASIC | BASIC beep, BASIC game loop | *open slot* |
| Beeper effects | Z80 assembly | Z80 registers memory | Meteor Storm, Jarful |
| Beeper title tune | Z80 assembly | Beeper effects | Flooded complex |
| Two channel beeper music | Z80 assembly | Beeper title tune, Frame budget profiling | *open slot* |
| AY music on interrupts | Z80 assembly | Frame clock, Beeper effects | Splash! |
| Sampled sound (partly) | Z80 assembly | Cycle exact timing, AY music on interrupts | *open slot* |
| Music editing | Z80 assembly | Two channel beeper music, On machine editor | Beeper music editor |
| Enhanced sound arrangement | Z80 assembly | AY music on interrupts | Enhanced sound production |
| Sampled playback | Spectrum Next: Z80N assembly | DMA | *open slot* |
| Turbosound | Spectrum Next: Z80N assembly | Next registers | *open slot* |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

11 techniques, 4 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC clocked movement | Sinclair BASIC | BASIC keyboard polling | Tail Chase |
| BASIC independent countdowns | Sinclair BASIC | BASIC clocked movement | Quickstep |
| Frame interrupts | Z80 assembly | Z80 registers memory | Meet Assembly |
| Frame clock | Z80 assembly | Frame interrupts | Meteor Storm, Jarful |
| Drawing budgets | Z80 assembly | Frame clock, Pixel sprites | Meteor Storm, Jarful |
| Frame budget profiling | Z80 assembly | Drawing budgets | Lamplight |
| Contended memory | Z80 assembly | Frame budget profiling | *open slot* |
| Cycle exact timing | Z80 assembly | Contended memory | Eight by One |
| Floating bus | Z80 assembly | Cycle exact timing | *open slot* |
| Copper | Spectrum Next: Z80N assembly | Next registers | *open slot* |
| DMA | Spectrum Next: Z80N assembly | Next registers | *open slot* |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

5 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC editable input | Sinclair BASIC | BASIC variables and input | Locksmith |
| BASIC number editing | Sinclair BASIC | BASIC variables and input | Yearfall |
| BASIC on machine editor | Sinclair BASIC | BASIC editable input, BASIC custom characters | Signwriter |
| Menus and options | Z80 assembly | Keyboard input, Screen bytes | Allotment |
| On machine editor | Z80 assembly | Menus and options | *open slot* |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

4 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC calling machine code | Sinclair BASIC | BASIC variables and input | *open slot* |
| ROM routines | Z80 assembly | Z80 registers memory | Splash! |
| NextZXOS calls | Spectrum Next: NextBASIC | NextBASIC editing | *open slot* |
| Next registers | Spectrum Next: Z80N assembly | Z80N instructions | Meet the Next |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

11 techniques, 3 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Spectrum history | Machine briefing |  | Meet the Machine |
| BASIC saving a program | Sinclair BASIC |  | Meet BASIC |
| BASIC saving data to tape | Sinclair BASIC | BASIC saving a program | Sonar |
| SD storage esxDOS | Sinclair BASIC | BASIC saving a program | Signwriter |
| Loading screen | Z80 assembly | Screen bytes | Meteor Storm, Jarful |
| Tape save | Z80 assembly | Persistent state, ROM routines | Flooded complex |
| Turbo loader | Z80 assembly | Loading screen, Contended memory | *open slot* |
| Multiload | Z80 assembly | Turbo loader, Compressed levels | *open slot* |
| Turn agreement | Z80 assembly | Persistent state | Networked turn-based game |
| Resuming a match | Z80 assembly | Turn agreement | Networked turn-based game |
| NEX release | Spectrum Next: Z80N assembly | MMU paging | *open slot* |

## Tracks

### Machine briefing

What the Spectrum is and why it shaped everything written for it. Every Spectrum track links to it; none requires it.

```mermaid
flowchart TD
  machine_meet_the_machine["Meet the Machine"]
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Machine | briefing | Published | Beyond the machine, Where the data lives, Drawing the screen, Sound |  | Spectrum history, Z80 overview, Attribute colour, One bit sound, Memory map |

Notes:

- **Meet the Machine**: Five units, linked from the Spectrum system page and both track pages.

### Sinclair BASIC

Meet BASIC and fifteen published games. A second rewrite to the raised BASIC bar was agreed on 1 December 2026; the current course stays published until it lands. The [polish audit](../../audit/2026-09-basic-polish/REPORT.md) and the 1 December visual review list what the rewrite fixes, tracked in [work.md](../../work.md), and Signwriter.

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
  basic_locksmith --> basic_signwriter
  basic_meet_basic --> basic_signwriter
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet BASIC | teaching | Published | Where the data lives, Beyond the machine |  | BASIC variables and input, BASIC saving a program |
| Bright Spark | game | Published | Words and text, Rules and their order, Sound | Meet BASIC | BASIC strings, BASIC game loop, BASIC beep |
| Volley | game | Published | Input, Drawing the screen, Rules and their order | Bright Spark | BASIC keyboard polling, BASIC selective redraw, BASIC score and retry |
| Touchdown | game | Published | Moving in real time, Drawing the screen, Reading a world | Volley | BASIC velocity and gravity, BASIC custom characters, BASIC terrain array |
| Sonar | game | Published | Reading a world, Beyond the machine | Touchdown | BASIC two dimensional board, BASIC saving data to tape |
| Crates | game | Published | Drawing the screen, Reading a world | Sonar, Touchdown | BASIC tiles and overlay, BASIC safe grid changes |
| Locksmith | game | Published | Reading a world, Interfaces | Sonar | BASIC retained clues, BASIC editable input |
| Three in a Row | game | Published | Minds, Rules and their order | Sonar | BASIC rule based opponent, BASIC ordered rules |
| Cipher | game | Published | Words and text | Locksmith | BASIC string slicing |
| Tail Chase | game | Published | Time and coordination, Where the data lives, Reading a world | Crates, Volley | BASIC clocked movement, BASIC circular storage, BASIC grid occupancy |
| Brick Bash | game | Published | Drawing the screen, Moving in real time | Volley, Crates | BASIC pixel coordinates, BASIC rectangle contact |
| Drift | game | Published | Moving in real time, Drawing the screen | Touchdown, Brick Bash | BASIC heading and velocity, BASIC rotating vector art |
| Quickstep | game | Published | Time and coordination, Input | Tail Chase, Crates | BASIC independent countdowns, BASIC buffered input |
| The Caverns | game | Published | Reading a world, Minds, Rules and their order | Sonar, Three in a Row | BASIC rooms and connections, BASIC independent patrol, BASIC update order |
| Yearfall | game | Published | Rules and their order, Interfaces | The Caverns | BASIC resource budgets, BASIC number editing |
| Night Patrol | game | Published | Minds, Reading a world |  | BASIC sightlines, BASIC map collision |
| Sinclair BASIC reference lessons | reference | Published |  |  |  |
| Signwriter | tool | Agreed | Interfaces, Drawing the screen, Beyond the machine | Touchdown, Locksmith, Meet BASIC | BASIC on machine editor, BASIC drawn titles, SD storage esxDOS |

Notes:

- **Signwriter**: Screen and character designer whose output gives Volley, Brick Bash and Sonar loading screens and drawn titles, with an optional DivMMC save-and-reopen exercise. [Proposal](games/signwriter/brief.md).

### Z80 assembly

Meet Assembly and Meteor Storm are published. Every other technique is an open slot or has a candidate. New games are chosen for being worth playing and introduce only what their play needs; supporting machinery goes to courses, and each game is agreed through a brief. Post-period enhancements join classic productions where they change what a program can do.

Detail: [assembly/track.md](assembly/track.md)

```mermaid
flowchart TD
  assembly_meet_assembly["Meet Assembly"]
  assembly_meteor_storm["Meteor Storm"]
  assembly_sprites[["A sprite the Spectrum can show"]]
  assembly_animation[["Animating a sprite"]]
  assembly_jarful["Jarful"]
  assembly_lamplight["Lamplight"]
  assembly_splash["Splash!"]
  assembly_meteor_storm_rebuild["Meteor Storm, rebuilt"]
  assembly_allotment["Allotment"]
  assembly_flooded_complex["Flooded complex"]
  assembly_beeper_music_editor(["Beeper music editor"])
  assembly_enhanced_sound(["Enhanced sound production"])
  assembly_networked_turn_based_game["Networked turn-based game"]
  assembly_eight_by_one(["Eight by One"])
  assembly_meet_assembly --> assembly_meteor_storm
  assembly_sprites --> assembly_animation
  assembly_meet_assembly --> assembly_jarful
  assembly_sprites --> assembly_jarful
  assembly_jarful --> assembly_lamplight
  assembly_sprites --> assembly_lamplight
  assembly_allotment --> assembly_lamplight
  assembly_lamplight --> assembly_splash
  assembly_splash -.-> assembly_meteor_storm_rebuild
  assembly_lamplight -.-> assembly_meteor_storm_rebuild
  assembly_allotment -.-> assembly_meteor_storm_rebuild
  assembly_meet_assembly --> assembly_allotment
  assembly_jarful --> assembly_allotment
  assembly_allotment -.-> assembly_flooded_complex
  assembly_splash -.-> assembly_flooded_complex
  assembly_meteor_storm -.-> assembly_flooded_complex
  assembly_splash -.-> assembly_enhanced_sound
  assembly_flooded_complex -.-> assembly_networked_turn_based_game
  assembly_jarful -.-> assembly_eight_by_one
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet Assembly | teaching | Published | Where the data lives, Drawing the screen, Input, Time and coordination |  | Z80 registers memory, Screen bytes, Keyboard input, Frame interrupts, Debugging with evidence |
| Meteor Storm | game | Published | Drawing the screen, Where the data lives, Moving in real time, Time and coordination, Sound, Beyond the machine | Meet Assembly | Pixel sprites, Object pools, Collision, Frame clock, Drawing budgets, Beeper effects, Loading screen |
| A sprite the Spectrum can show | course | Agreed | Drawing the screen |  | Sprite bytes, Attribute art, Sprite masks |
| Animating a sprite | course | Proposal | Drawing the screen | A sprite the Spectrum can show | Sprite sheets, Sprite animation |
| Jarful | game | Agreed | Drawing the screen, Where the data lives, Moving in real time, Time and coordination, Sound, Beyond the machine, Numbers | Meet Assembly, A sprite the Spectrum can show | Pixel sprites, Object pools, Collision, Frame clock, Drawing budgets, Beeper effects, Loading screen, Attribute clash handling, Decimal scores |
| Lamplight | game | Agreed | Drawing the screen, Time and coordination, Numbers, Moving in real time | Jarful, A sprite the Spectrum can show, Allotment | Masked sprites, Frame budget profiling, Dirty rectangles, Back buffer, Fixed point numbers, Fixed point motion |
| Splash! | game | Agreed | Where the data lives, Sound, Numbers, The system underneath | Lamplight | 128K paging, AY music on interrupts, Fair random generator, ROM routines |
| Meteor Storm, rebuilt | game | Proposal | Drawing the screen | Splash! (derived), Lamplight (derived), Allotment (derived) | Shadow screen double buffering, Software scrolling |
| Allotment | game | Agreed | Drawing the screen, Minds, Input, Interfaces | Meet Assembly, Jarful | Tile maps, Grid pathfinding, Enemy state machines, Joystick interfaces, Menus and options |
| Flooded complex | game | Proposal | Reading a world, Beyond the machine, Sound | Allotment (derived), Splash! (derived), Meteor Storm (derived) | World data, Persistent state, Tape save, Beeper title tune |
| Beeper music editor | tool | Proposal | Sound |  | Music editing |
| Enhanced sound production | demo | Proposal | Sound | Splash! (derived) | Enhanced sound arrangement |
| Networked turn-based game | game | Proposal | Beyond the machine | Flooded complex (derived) | Turn agreement, Resuming a match |
| Eight by One | demo | Proposal | Time and coordination, Drawing the screen | Jarful (derived) | Cycle exact timing, Border effects, Multicolour |

Notes:

- **Meteor Storm**: Its extension, units 24 to 35, adds sound for every event, colour by place, an explosion, a voyage of harder storms, an attract screen and a loading screen. It stays the track's opening game until Jarful replaces it; the rebuild below then takes its address.
- **A sprite the Spectrum can show**: Asset course, agreed on 3 December 2026 for the course pilot. Six stages take supplied art from bytes through the one-ink-one-paper cell rule, imported PNGs and masks to a masked sprite on the page's Spectrum. It is designed around its techniques, not one game, so it stands if the track's games change. Runs on: 48K. [Proposal](courses/sprites/brief.md).
- **Animating a sprite**: Asset course, proposed on 3 December 2026 as the follow-on to the sprite course, in four stages: a sheet of frames, keeping frames aligned, timing frames, and an animation on the page's Spectrum. No game follows it yet. Runs on: 48K. [Proposal](courses/animation/brief.md).
- **Jarful**: Working title. Brief agreed on 1 December 2026 as the new opening game, replacing today's Meteor Storm: carry a jar through a dark meadow, catching fireflies whose glow draws moths, and bank the load at a lantern before the moon sets. Runs on: 48K, 128K, +2, +2A, +3, Pentagon 128. [Proposal](games/jarful/brief.md).
- **Lamplight**: Working title. Brief agreed for now on 1 December 2026, to be pushed further before building starts: a lamplighter crosses detailed rooftops at dusk, lighting every lamp on each screen, through four streets of five screens. It teaches the drawing the rebuilt Meteor Storm needs. Runs on: 48K, 128K, +2, +2A, +3, Pentagon 128. [Proposal](games/lamplight/brief.md).
- **Splash!**: Working title. Brief agreed on 1 December 2026: quarterstaff duels on a log over a river at a summer fair, against a ladder of eight rivals or a second player. Each rival's animation fills a paged bank. Runs on: 128K, +2, +2A, +3, Pentagon 128. [Proposal](games/splash/brief.md).
- **Meteor Storm, rebuilt**: Candidate: Meteor Storm with a late-era look on the 128K, placed mid-track on 1 December 2026 after the visual review, as a vertical scrolling voyage. It introduces double buffering with the shadow screen and software scrolling. Earlier new games teach what else it uses: Jarful teaches pixel sprites, object pools, collision and the frame clock; Lamplight teaches masked sprites, dirty rectangles, the back buffer and profiling; and Splash! teaches 128K paging and AY music and effects on interrupts.
- **Allotment**: Working title. Pests path to a prize marrow through hedges the player plants, so the player builds the maze; a planting that seals the marrow off is refused. Runs on: 48K. [Proposal](games/allotment/brief.md).
- **Flooded complex**: Candidate: a workboat, changing water levels and route choices that carry between recoveries. [Proposal](games/flooded-complex/brief.md).
- **Beeper music editor**: Candidate tool: write the tunes a two-channel beeper player performs.
- **Enhanced sound production**: Post-period: a small sound production around an original tune.
- **Networked turn-based game**: A turn-based game played across two machines; the networking techniques can hold other productions too. Rachel is not a candidate: it joins a teaching cycle only if the lessons build it up gradually, on every machine it suits.
- **Eight by One**: Multicolour party demo. It explains its own timing, so it can be built before the games it would otherwise follow. Runs on: 48K, 128K, +2, +2A, +3, Pentagon 128. [Proposal](demos/eight-by-one/brief.md).

### Spectrum Next: NextBASIC

An independent entry for the Spectrum Next. The working map: no brief until Next programs can be run and checked and primary sources are in reference/.

Detail: [assembly/track.md#post-period-enhancements](assembly/track.md#post-period-enhancements)

```mermaid
flowchart TD
  next_basic_entry_game["NextBASIC entry game"]
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| NextBASIC entry game | game | Proposal | Where the data lives, Drawing the screen |  | NextBASIC editing, Hardware sprites BASIC |

Notes:

- **NextBASIC entry game**: A small finished game using hardware sprites, as the post-period direction sets out.

### Spectrum Next: Z80N assembly

Next hardware from assembly, with its own entry, Meet the Next. The working map: no brief until Next programs can be run and checked and primary sources are in reference/. Evidence so far: a SpecNext wiki snapshot in reference/ (contextual).

Detail: [assembly/track.md#post-period-enhancements](assembly/track.md#post-period-enhancements)

```mermaid
flowchart TD
  next_z80n_meet_the_next["Meet the Next"]
  next_z80n_route_planner["Scrolling route-planning game"]
  next_z80n_meet_the_next -.-> next_z80n_route_planner
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Next | teaching | Proposal | Where the data lives, The system underneath |  | Z80 registers memory, Z80N instructions, Next registers |
| Scrolling route-planning game | game | Proposal | Drawing the screen | Meet the Next (derived) | Layer 2, Hardware scrolling, Clip windows |

Notes:

- **Meet the Next**: The Z80N track's own entry: Z80 basics on the Next, then what Z80N and the Next registers add. Readers who finished Meet Assembly already have the Z80 basics, which both modules teach.
- **Scrolling route-planning game**: The candidate named in the post-period direction.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

- **Beeper music editor** needs Two channel beeper music, On machine editor.
- **Eight by One** needs Contended memory.
- **Beeper music editor** waits for a game to sit beside.
- **Animating a sprite** waits for a production to feed.
