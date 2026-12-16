# ZX Spectrum curriculum map

<!-- Generated from skill-tree.toml by scripts/skill_tree.py. Edit the tree, then run `python scripts/skill_tree.py --write`. -->

**Status:** The shape of the curriculum below was agreed on 30 November 2026. Each production keeps its own status: a proposal still needs its brief agreed before it is built, and nothing unagreed appears on the site.

This map is a view of the Spectrum [skill tree](skill-tree.toml). Techniques form the tree: each sits on one of the family-wide [skill branches](../../specifications/skill-branches.toml) and builds on earlier techniques. Productions introduce techniques. A technique nothing introduces yet is an **open slot**, where a new game, demo, tool or app could go. *Follows* names the earlier productions that help; it never locks anything, because every track can be entered on its own.

## Skill branches

### Moving in real time

Continuous movement, velocity, gravity, jumps, physics and steering.

10 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC velocity and gravity | Sinclair BASIC | BASIC keyboard polling | Snow Day |
| BASIC rectangle contact | Sinclair BASIC | BASIC keyboard polling | Snow Day |
| BASIC heading and velocity | Sinclair BASIC | BASIC velocity and gravity | Snow Day |
| Collision | Z80 assembly | Pixel sprites, Keyboard input | Meteor Storm, Meteor Storm, in layers |
| Fixed point motion | Z80 assembly | Collision, Fixed point numbers | Starlings |
| Formations | Z80 assembly | Object pools, Collision | Starlings |
| Projectiles | Z80 assembly | Object pools, Collision | Skyliner |
| Circle collisions | Z80 assembly | Fixed point motion | Tilt |
| Friction | Z80 assembly | Fixed point motion | Salvage |
| Fixed point angles | Z80 assembly | Fixed point motion | Salvage |

### Drawing the screen

Characters, pixels, sprites, masks, colour limits, scrolling, layers, projection and 3D.

41 techniques, 2 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Attribute colour | Machine briefing |  | Meet the Machine |
| BASIC selective redraw | Sinclair BASIC |  | Meet BASIC, rewritten |
| BASIC custom characters | Sinclair BASIC | BASIC selective redraw | Characters of Your Own |
| BASIC tiles and overlay | Sinclair BASIC | BASIC custom characters | Lamplighter |
| BASIC pixel coordinates | Sinclair BASIC | BASIC selective redraw | Snow Day |
| BASIC rotating vector art | Sinclair BASIC | BASIC pixel coordinates | *open slot* |
| BASIC drawn titles | Sinclair BASIC | BASIC custom characters | Characters of Your Own |
| Screen bytes | Z80 assembly | Z80 registers memory | Meet Assembly, Meet Assembly, rewritten |
| Pixel sprites | Z80 assembly | Screen bytes | Meteor Storm, A sprite at any pixel |
| Sprite bytes | Z80 assembly |  | A sprite the Spectrum can show |
| Attribute art | Z80 assembly | Sprite bytes | A sprite the Spectrum can show |
| Sprite masks | Z80 assembly | Sprite bytes | A sprite the Spectrum can show |
| Sprite sheets | Z80 assembly | Sprite masks | Animating a sprite |
| Sprite animation | Z80 assembly | Sprite sheets | Animating a sprite |
| Attribute clash handling | Z80 assembly | Pixel sprites | Outer Hull |
| Masked sprites | Z80 assembly | Pixel sprites, Sprite masks | Outer Hull |
| Tile maps | Z80 assembly | Screen bytes | Outer Hull |
| Location pictures (needs source) | Z80 assembly | Screen bytes | Free Trade |
| Dirty rectangles | Z80 assembly | Masked sprites, Frame budget profiling | Spoil |
| Compiled sprites | Z80 assembly | Masked sprites, Frame budget profiling | Riposte |
| Stack blits | Z80 assembly | Compiled sprites | The Gryphon |
| Back buffer | Z80 assembly | Dirty rectangles | Spoil |
| Software scrolling | Z80 assembly | Back buffer, Tile maps | Skyliner |
| Isometric projection | Z80 assembly | Masked sprites, World data | Removals |
| Depth sorting | Z80 assembly | Isometric projection | Removals |
| Shadow screen double buffering ([Sinclair 128 service manual, §§4.3–4.4](https://www.rwapsoftware.co.uk/DOC/spectrum128servicemanual.pdf#page=6)) | Z80 assembly | 128K paging, Back buffer | Skyliner |
| Sprite scaling tables (needs source) | Z80 assembly | Compiled sprites | Alpine Post |
| Pseudo 3D road (needs source) | Z80 assembly | Sprite scaling tables, Shadow screen double buffering | Alpine Post |
| Clipping (needs source) | Z80 assembly | Screen bytes | Survey |
| Filled 3D (needs source) | Z80 assembly | Fixed point trigonometry, Clipping, Shadow screen double buffering | *open slot* |
| Border effects | Z80 assembly | Cycle exact timing | Clash |
| Multicolour (needs source) | Z80 assembly | Cycle exact timing, Attribute clash handling | Clash |
| ULAplus palette | Z80 assembly | Attribute clash handling | Clash |
| Hardware sprites BASIC | Spectrum Next: NextBASIC | NextBASIC editing | Hoard (Next edition) |
| Layer 2 BASIC | Spectrum Next: NextBASIC | NextBASIC editing | Sketchbook |
| Palettes BASIC | Spectrum Next: NextBASIC | Layer 2 BASIC | Sketchbook |
| Hardware sprites | Spectrum Next: Z80N assembly | Next registers | Thaw |
| Layer 2 | Spectrum Next: Z80N assembly | Next registers | Rooftops |
| Hardware scrolling | Spectrum Next: Z80N assembly | Layer 2 | Rooftops |
| Clip windows | Spectrum Next: Z80N assembly | Layer 2 | Rooftops |
| Layer priority | Spectrum Next: Z80N assembly | Layer 2, Hardware sprites | Rooftops |

### Reading a world

Boards, maps, rooms, hidden information, and what the player can and cannot see.

15 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC terrain array | Sinclair BASIC |  | Keeping Data |
| BASIC two dimensional board | Sinclair BASIC | BASIC terrain array | Keeping Data |
| BASIC safe grid changes | Sinclair BASIC | BASIC two dimensional board | Two Moons |
| BASIC retained clues | Sinclair BASIC | BASIC two dimensional board | Great Fire |
| BASIC grid occupancy | Sinclair BASIC | BASIC safe grid changes | Wire |
| BASIC rooms and connections | Sinclair BASIC | BASIC two dimensional board | Tea Race |
| BASIC map collision | Sinclair BASIC |  | Two Moons |
| World data | Z80 assembly | Tile maps | Firedamp |
| Persistent state | Z80 assembly | World data | Firedamp |
| Paged large maps | Z80 assembly | World data, 128K paging | Pothole |
| Fog of war | Z80 assembly | Paged large maps | Free Trade |
| Procedural worlds | Z80 assembly | Fair random generator, Paged large maps | Pothole |
| Tilemap BASIC | Spectrum Next: NextBASIC | Hardware sprites BASIC | Overdue |
| Tilemap | Spectrum Next: Z80N assembly | Next registers | Thaw |
| Streaming world data | Spectrum Next: Z80N assembly | MMU paging, DMA, Tilemap | Free Trade (Next edition) |

### Where the data lives

Variables, arrays, records, pools, memory layout, encoding, compression and paging.

15 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Z80 overview | Machine briefing |  | Meet the Machine |
| Memory map | Machine briefing |  | Meet the Machine |
| BASIC variables and input | Sinclair BASIC |  | Meet BASIC, Meet BASIC, rewritten |
| BASIC object arrays | Sinclair BASIC | BASIC game loop | Jam Jar |
| BASIC circular storage | Sinclair BASIC |  | The Exchange |
| Z80 registers memory | Z80 assembly, Spectrum Next: Z80N assembly |  | Meet Assembly, Meet Assembly, rewritten, Meet the Next |
| Debugging with evidence | Z80 assembly | Z80 registers memory | Meet Assembly, Meet Assembly, rewritten |
| Object pools | Z80 assembly | Z80 registers memory | Meteor Storm, Meteor Storm, in layers |
| Rotation tables | Z80 assembly | Z80 registers memory | Salvage |
| 128K paging | Z80 assembly | Z80 registers memory | The 128K |
| Compressed levels (needs source) | Z80 assembly | Text compression, World data | Packing Data |
| NextBASIC editing | Spectrum Next: NextBASIC |  | Meet NextBASIC |
| Memory banks BASIC | Spectrum Next: NextBASIC | NextBASIC editing | River |
| Z80N instructions | Spectrum Next: Z80N assembly | Z80 registers memory | Meet the Next |
| MMU paging | Spectrum Next: Z80N assembly | Next registers | Big Memory |

### Rules and their order

Game loops, turns, update order, game rules, scoring, economies and fairness.

7 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC game loop | Sinclair BASIC | BASIC variables and input | Meet BASIC, rewritten |
| BASIC score and retry | Sinclair BASIC | BASIC game loop | Jam Jar |
| BASIC ordered rules | Sinclair BASIC | BASIC game loop | Two Moons |
| BASIC update order | Sinclair BASIC | BASIC ordered rules | Wire |
| BASIC resource budgets | Sinclair BASIC | BASIC update order | Gully |
| Line clears | Z80 assembly | Tile maps | *open slot* |
| Procedures BASIC | Spectrum Next: NextBASIC | NextBASIC editing | Overdue |

### Input

Reading the player: keyboards, joysticks, paddles, light guns, analogue sticks, mice and touch; debouncing, chords, repeats and deadzones.

4 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC keyboard polling | Sinclair BASIC | BASIC game loop | Meet BASIC, rewritten |
| BASIC buffered input | Sinclair BASIC | BASIC keyboard polling | Reading the Keyboard |
| Keyboard input | Z80 assembly | Z80 registers memory | Meet Assembly, Meet Assembly, rewritten |
| Joystick interfaces | Z80 assembly | Keyboard input | Outer Hull |

### Numbers

Arithmetic on the machine: multi-byte and signed values, multiplying and dividing without hardware help, decimal and BCD, fixed point, lookup tables, trigonometry and random numbers.

5 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Fixed point numbers | Z80 assembly | Z80 registers memory | Numbers Without Decimals |
| Multiplying and dividing | Z80 assembly | Z80 registers memory | Numbers Without Decimals |
| Decimal scores | Z80 assembly | Z80 registers memory | Garage Door |
| Fair random generator | Z80 assembly | Z80 registers memory | Chance |
| Fixed point trigonometry (needs source) | Z80 assembly | Fixed point angles, Multiplying and dividing | Survey |

### Words and text

Strings, printing and wrapping text, parsing commands, dictionaries, dialogue, text compression and character sets.

5 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC strings | Sinclair BASIC | BASIC variables and input | Meet BASIC, rewritten |
| BASIC string slicing | Sinclair BASIC | BASIC strings | Stop Press |
| Printing text | Z80 assembly | Screen bytes | Survey |
| Two word parser (needs source) | Z80 assembly | Keyboard input | *open slot* |
| Text compression (needs source) | Z80 assembly | Z80 registers memory | Packing Data |

### Minds

Opponents and enemies: fixed rules, patrols, state machines, pathfinding, search and influence.

9 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC rule based opponent | Sinclair BASIC | BASIC two dimensional board | Tafl |
| BASIC independent patrol | Sinclair BASIC |  | Lamplighter |
| BASIC sightlines | Sinclair BASIC |  | Lamplighter |
| Enemy state machines | Z80 assembly | Object pools | Sighting |
| Grid pathfinding | Z80 assembly | Tile maps | Sighting |
| Move generation | Z80 assembly | Z80 registers memory | Monsoon |
| Minimax | Z80 assembly | Move generation | Monsoon |
| Alpha beta pruning | Z80 assembly | Minimax | Monsoon |
| Influence maps | Z80 assembly | Grid pathfinding, Paged large maps | Day Trippers |

### Sound

Effects, tunes, several voices, sound chips, samples and composing for them.

12 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| One bit sound | Machine briefing |  | Meet the Machine |
| BASIC beep | Sinclair BASIC |  | Sound Effects |
| BASIC sound in play | Sinclair BASIC | BASIC beep, BASIC game loop | Fete |
| Beeper effects | Z80 assembly | Z80 registers memory | Meteor Storm |
| Beeper title tune | Z80 assembly | Beeper effects | Beeper Sounds |
| Two channel beeper music | Z80 assembly | Beeper title tune, Frame budget profiling | Two Voices |
| AY music on interrupts | Z80 assembly | Frame clock, Beeper effects | The 128K |
| Sampled sound (partly) | Z80 assembly | Cycle exact timing, AY music on interrupts | *open slot* |
| Music editing | Z80 assembly | Two channel beeper music, On machine editor | Two Voices |
| Enhanced sound arrangement | Z80 assembly | AY music on interrupts | Alpine Post |
| Sampled playback | Spectrum Next: Z80N assembly | DMA | Lost Property |
| Turbosound | Spectrum Next: Z80N assembly | Next registers | Skyliner (Next edition) |

### Time and coordination

Frame clocks, interrupts, budgets, contention, beam timing, and processors that work in parallel.

12 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC serving in turn | Sinclair BASIC | BASIC object arrays | Jam Jar |
| BASIC clocked movement | Sinclair BASIC | BASIC keyboard polling | Two Moons |
| BASIC independent countdowns | Sinclair BASIC | BASIC clocked movement | Two Moons |
| Frame interrupts | Z80 assembly | Z80 registers memory | Meet Assembly, Meet Assembly, rewritten |
| Frame clock | Z80 assembly | Frame interrupts | Meteor Storm, Meteor Storm, in layers |
| Drawing budgets | Z80 assembly | Frame clock, Pixel sprites | Meteor Storm, Meteor Storm, in layers |
| Frame budget profiling | Z80 assembly | Drawing budgets | The Frame Budget |
| Contended memory | Z80 assembly | Frame budget profiling | Timing to the Cycle |
| Cycle exact timing | Z80 assembly | Contended memory | Timing to the Cycle |
| Floating bus | Z80 assembly | Cycle exact timing | Clash |
| Copper | Spectrum Next: Z80N assembly | Next registers | Skyliner (Next edition) |
| DMA | Spectrum Next: Z80N assembly | Next registers | Big Memory |

### Interfaces

Dealing with people: menus, editing, text entry, mice, windows and on-machine editors.

5 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC editable input | Sinclair BASIC | BASIC variables and input | Graph Paper |
| BASIC number editing | Sinclair BASIC | BASIC variables and input | Gully |
| BASIC on machine editor | Sinclair BASIC | BASIC editable input, BASIC custom characters | Graph Paper |
| Menus and options | Z80 assembly | Keyboard input, Screen bytes | Outer Hull |
| On machine editor | Z80 assembly | Menus and options | Two Voices |

### The system underneath

What the machine provides: ROM routines, operating system calls, libraries, files and multitasking.

4 techniques, 1 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| BASIC calling machine code | Sinclair BASIC | BASIC variables and input | *open slot* |
| ROM routines | Z80 assembly | Z80 registers memory | Meet Assembly, rewritten |
| NextZXOS calls | Spectrum Next: NextBASIC | NextBASIC editing | Sketchbook |
| Next registers | Spectrum Next: Z80N assembly | Z80N instructions | Meet the Next |

### Beyond the machine

Tape, disks, loaders, peripherals, networks and sharing work between machines.

11 techniques, 0 open.

| Technique | Track | Builds on | Taught in |
|---|---|---|---|
| Spectrum history | Machine briefing |  | Meet the Machine |
| BASIC saving a program | Sinclair BASIC |  | Meet BASIC, Meet BASIC, rewritten |
| BASIC saving data to tape | Sinclair BASIC | BASIC saving a program | Keeping Data |
| SD storage esxDOS | Sinclair BASIC | BASIC saving a program | Graph Paper |
| Loading screen | Z80 assembly | Screen bytes | Meteor Storm |
| Tape save | Z80 assembly | Persistent state, ROM routines | Spoil |
| Turbo loader | Z80 assembly | Loading screen, Contended memory | Tape |
| Multiload | Z80 assembly | Turbo loader, Compressed levels | Tape |
| Turn agreement | Z80 assembly | Persistent state | Monsoon |
| Resuming a match | Z80 assembly | Turn agreement | Monsoon |
| NEX release | Spectrum Next: Z80N assembly | MMU paging | Free Trade (Next edition) |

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

Meet BASIC and fifteen published games. On 4 December 2026 the owner replaced the lineup with a track designed from nothing, under the [lineup plan](../../plans/2026-12-04-spectrum-lineup-replacement.md). The published games stay until the games that replace them ship, then retire with redirects. Hoard is the first new game, and Meet BASIC is rewritten to lead into it.

```mermaid
flowchart TD
  basic_meet_basic["Meet BASIC"]
  basic_basic_reference["Sinclair BASIC reference lessons"]
  basic_meet_basic_rewritten["Meet BASIC, rewritten"]
  basic_characters_of_your_own[["Characters of Your Own"]]
  basic_sound_effects[["Sound Effects"]]
  basic_jam_jar["Jam Jar"]
  basic_keeping_data[["Keeping Data"]]
  basic_two_moons["Two Moons"]
  basic_reading_the_keyboard[["Reading the Keyboard"]]
  basic_wire["Wire"]
  basic_graph_paper(["Graph Paper"])
  basic_snow_day["Snow Day"]
  basic_gully["Gully"]
  basic_stop_press["Stop Press"]
  basic_lamplighter["Lamplighter"]
  basic_fete["Fete"]
  basic_tafl["Tafl"]
  basic_tea_race["Tea Race"]
  basic_great_fire["Great Fire"]
  basic_changes["Changes"]
  basic_ten_lines["Ten Lines"]
  basic_the_exchange["The Exchange"]
  basic_meet_basic_rewritten -.-> basic_characters_of_your_own
  basic_meet_basic_rewritten --> basic_jam_jar
  basic_meet_basic -.-> basic_keeping_data
  basic_meet_basic_rewritten -.-> basic_two_moons
  basic_keeping_data -.-> basic_two_moons
  basic_meet_basic_rewritten -.-> basic_reading_the_keyboard
  basic_reading_the_keyboard --> basic_wire
  basic_two_moons -.-> basic_wire
  basic_jam_jar --> basic_graph_paper
  basic_characters_of_your_own -.-> basic_graph_paper
  basic_meet_basic_rewritten -.-> basic_snow_day
  basic_meet_basic -.-> basic_gully
  basic_wire -.-> basic_gully
  basic_meet_basic_rewritten -.-> basic_stop_press
  basic_characters_of_your_own -.-> basic_lamplighter
  basic_sound_effects -.-> basic_fete
  basic_meet_basic_rewritten -.-> basic_fete
  basic_keeping_data -.-> basic_tafl
  basic_keeping_data -.-> basic_tea_race
  basic_keeping_data -.-> basic_great_fire
  basic_jam_jar --> basic_ten_lines
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet BASIC | teaching | Published | Where the data lives, Beyond the machine |  | BASIC variables and input, BASIC saving a program |
| Sinclair BASIC reference lessons | reference | Published |  |  |  |
| Meet BASIC, rewritten | teaching | Proposal | Where the data lives, Words and text, Drawing the screen, Beyond the machine, Rules and their order, Input |  | BASIC variables and input, BASIC strings, BASIC selective redraw, BASIC saving a program, BASIC game loop, BASIC keyboard polling |
| Characters of Your Own | course | Proposal | Drawing the screen | Meet BASIC, rewritten (derived) | BASIC custom characters, BASIC drawn titles |
| Sound Effects | course | Proposal | Sound |  | BASIC beep |
| Jam Jar | game | Agreed | Rules and their order, Where the data lives, Time and coordination | Meet BASIC, rewritten | BASIC score and retry, BASIC object arrays, BASIC serving in turn |
| Keeping Data | course | Proposal | Reading a world, Beyond the machine | Meet BASIC (derived) | BASIC terrain array, BASIC two dimensional board, BASIC saving data to tape |
| Two Moons | game | Proposal | Time and coordination, Rules and their order, Reading a world | Meet BASIC, rewritten (derived), Keeping Data (derived) | BASIC clocked movement, BASIC ordered rules, BASIC safe grid changes, BASIC independent countdowns, BASIC map collision |
| Reading the Keyboard | course | Proposal | Input | Meet BASIC, rewritten (derived) | BASIC buffered input |
| Wire | game | Proposal | Reading a world, Rules and their order | Reading the Keyboard, Two Moons (derived) | BASIC grid occupancy, BASIC update order |
| Graph Paper | tool | Proposal | Interfaces, Beyond the machine | Jam Jar, Characters of Your Own (derived) | BASIC editable input, BASIC on machine editor, SD storage esxDOS |
| Snow Day | game | Proposal | Drawing the screen, Moving in real time | Meet BASIC, rewritten (derived) | BASIC pixel coordinates, BASIC velocity and gravity, BASIC heading and velocity, BASIC rectangle contact |
| Gully | game | Proposal | Interfaces, Rules and their order | Meet BASIC (derived), Wire (derived) | BASIC number editing, BASIC resource budgets |
| Stop Press | game | Proposal | Words and text | Meet BASIC, rewritten (derived) | BASIC string slicing |
| Lamplighter | game | Proposal | Drawing the screen, Minds | Characters of Your Own (derived) | BASIC tiles and overlay, BASIC independent patrol, BASIC sightlines |
| Fete | game | Proposal | Sound | Sound Effects (derived), Meet BASIC, rewritten (derived) | BASIC sound in play |
| Tafl | game | Proposal | Minds | Keeping Data (derived) | BASIC rule based opponent |
| Tea Race | game | Proposal | Reading a world | Keeping Data (derived) | BASIC rooms and connections |
| Great Fire | game | Proposal | Reading a world | Keeping Data (derived) | BASIC retained clues |
| Changes | game | Proposal |  |  |  |
| Ten Lines | game | Proposal |  | Jam Jar |  |
| The Exchange | game | Proposal | Where the data lives |  | BASIC circular storage |

Notes:

- **Meet BASIC, rewritten**: The opening course rewritten so it sets up exactly what Jam Jar needs. A [fresh design](basic/meet-basic-fresh.md) and its [course brief](courses/meet-basic/brief.md), with twenty-one checked stages, are proposed: Hello, Spectrum; Postcard; Bust; and Keep Moving, which ends with the update loop and keyboard polling (taken over from Hoard on 2026-12-07).
- **Characters of Your Own**: Asset course: 8×8 designs with BIN and POKE USR, figures built from several characters, and readable colour.
- **Sound Effects**: Asset course: BEEP pitch and length, short effects that don't stall play, and knowing when to stay quiet.
- **Jam Jar**: The first BASIC game since 7 December 2026, replacing Hoard after both were prototyped and played (lineup plan decision 5). A jam jar of firefly light, filled before dark so a little sister scared of the dark can sleep. [Brief](games/jam-jar/brief.md) agreed 2026-12-08 after two stress passes; [prototype](games/jam-jar/prototype.md) 3d accepted.
- **Keeping Data**: Machine course: DIM, DATA, READ and RESTORE, and saving data to tape.
- **Two Moons**: A settler gathers crystal shells on tidal flats that two moons pull at once. Takes over map collision from Hoard (2026-12-07): the channels are a map whose walls change with the tide.
- **Reading the Keyboard**: Machine course: the limits of INKEY$, keyboard rows with IN, two players at once and the Kempston joystick.
- **Wire**: Two telegraph companies race to wire up towns, for two players or one against a rival that plans routes.
- **Graph Paper**: Designer for the 21 user-defined characters and loading screens, used for every game's art from Snow Day on. Its closing chapter saves to an SD card through esxDOS on a DivMMC or a Next.
- **Snow Day**: A turn-based snowball battle between two school gangs, for two players.
- **Gully**: Captaining a street cricket side through a Mumbai summer holiday.
- **Stop Press**: A hand compositor sets falling type before the presses roll.
- **Lamplighter**: Lighting a district's gas lamps before dark, while urchins blow them out.
- **Fete**: A village fete for up to four players: running stalls and competing in events.
- **Tafl**: A Norse siege board game on the 7×7 brandubh board, played through a saga against rival jarls, or by two players.
- **Tea Race**: A text adventure aboard a tea clipper racing home from China.
- **Great Fire**: A city's fire chief, inspired by London in 1666. Needs the 128K.
- **Changes**: Learning to ring church bells, on the 128K's AY chip. Its closing chapter adds a larger band on three AY chips, on a TurboSound card or a Next.
- **Ten Lines**: A first game rebuilt in ten lines, as today's ten-line BASIC competitions require. Was Hoard; Jam Jar by default until the owner decides (lineup plan decision 5).
- **The Exchange**: Capstone: a night switchboard operator in 1952 overhears a plot. Needs the 128K.

Retiring: Bright Spark, Volley, Touchdown, Sonar, Crates, Locksmith, Three in a Row, Cipher, Tail Chase, Brick Bash, Drift, Quickstep, The Caverns, Yearfall, Night Patrol.

### Z80 assembly

Meet Assembly and Meteor Storm are published. On 4 December 2026 the owner replaced the lineup with a track designed from nothing, under the [lineup plan](../../plans/2026-12-04-spectrum-lineup-replacement.md). On 9 December 2026 the owner brought Meteor Storm back as the first game, to be built in layers, and dropped Orchard after playing its prototype. The core path is Meteor Storm, Garage Door, Starlings, Outer Hull, Firedamp, Spoil, Sighting, Riposte, Pothole and Free Trade; the other games form the Physics, Speed and Minds branches, and the Metal branch holds the timing and tape courses and the Clash demo. New games are chosen for being worth playing and introduce only what their play needs; supporting machinery goes to courses, and each game is agreed through a brief. Post-period enhancements join classic productions where they change what a program can do.

Detail: [assembly/track.md](assembly/track.md)

```mermaid
flowchart TD
  assembly_meet_assembly["Meet Assembly"]
  assembly_meteor_storm["Meteor Storm"]
  assembly_meet_assembly_rewritten["Meet Assembly, rewritten"]
  assembly_pixel_sprites[["A sprite at any pixel"]]
  assembly_meteor_storm_layers["Meteor Storm, in layers"]
  assembly_sprites[["A sprite the Spectrum can show"]]
  assembly_beeper_sounds[["Beeper Sounds"]]
  assembly_garage_door["Garage Door"]
  assembly_numbers_without_decimals[["Numbers Without Decimals"]]
  assembly_chance[["Chance"]]
  assembly_starlings["Starlings"]
  assembly_animation[["Animating a sprite"]]
  assembly_outer_hull["Outer Hull"]
  assembly_firedamp["Firedamp"]
  assembly_frame_budget[["The Frame Budget"]]
  assembly_spoil["Spoil"]
  assembly_two_voices(["Two Voices"])
  assembly_salvage["Salvage"]
  assembly_tilt["Tilt"]
  assembly_removals["Removals"]
  assembly_sighting["Sighting"]
  assembly_riposte["Riposte"]
  assembly_survey["Survey"]
  assembly_monsoon["Monsoon"]
  assembly_the_128k[["The 128K"]]
  assembly_skyliner["Skyliner"]
  assembly_the_gryphon["The Gryphon"]
  assembly_alpine_post["Alpine Post"]
  assembly_pothole["Pothole"]
  assembly_day_trippers["Day Trippers"]
  assembly_timing_to_the_cycle[["Timing to the Cycle"]]
  assembly_clash(["Clash"])
  assembly_packing_data[["Packing Data"]]
  assembly_tape[["Tape"]]
  assembly_free_trade["Free Trade"]
  assembly_meet_assembly --> assembly_meteor_storm
  assembly_pixel_sprites --> assembly_meteor_storm
  assembly_meet_assembly --> assembly_pixel_sprites
  assembly_pixel_sprites --> assembly_meteor_storm_layers
  assembly_meteor_storm -.-> assembly_beeper_sounds
  assembly_meteor_storm --> assembly_garage_door
  assembly_meet_assembly --> assembly_garage_door
  assembly_sprites --> assembly_garage_door
  assembly_beeper_sounds --> assembly_garage_door
  assembly_meet_assembly -.-> assembly_numbers_without_decimals
  assembly_meet_assembly -.-> assembly_chance
  assembly_meteor_storm -.-> assembly_starlings
  assembly_numbers_without_decimals -.-> assembly_starlings
  assembly_sprites --> assembly_animation
  assembly_animation --> assembly_outer_hull
  assembly_meet_assembly -.-> assembly_outer_hull
  assembly_pixel_sprites -.-> assembly_outer_hull
  assembly_outer_hull -.-> assembly_firedamp
  assembly_meteor_storm -.-> assembly_frame_budget
  assembly_outer_hull -.-> assembly_spoil
  assembly_frame_budget -.-> assembly_spoil
  assembly_firedamp -.-> assembly_spoil
  assembly_meet_assembly_rewritten -.-> assembly_spoil
  assembly_tilt --> assembly_two_voices
  assembly_beeper_sounds -.-> assembly_two_voices
  assembly_frame_budget -.-> assembly_two_voices
  assembly_outer_hull -.-> assembly_two_voices
  assembly_starlings -.-> assembly_salvage
  assembly_meet_assembly -.-> assembly_salvage
  assembly_starlings -.-> assembly_tilt
  assembly_outer_hull -.-> assembly_removals
  assembly_firedamp -.-> assembly_removals
  assembly_meteor_storm -.-> assembly_sighting
  assembly_outer_hull -.-> assembly_sighting
  assembly_outer_hull -.-> assembly_riposte
  assembly_frame_budget -.-> assembly_riposte
  assembly_salvage -.-> assembly_survey
  assembly_numbers_without_decimals -.-> assembly_survey
  assembly_meet_assembly -.-> assembly_survey
  assembly_meet_assembly -.-> assembly_monsoon
  assembly_firedamp -.-> assembly_monsoon
  assembly_meet_assembly -.-> assembly_the_128k
  assembly_meteor_storm -.-> assembly_the_128k
  assembly_meteor_storm -.-> assembly_skyliner
  assembly_spoil -.-> assembly_skyliner
  assembly_outer_hull -.-> assembly_skyliner
  assembly_the_128k -.-> assembly_skyliner
  assembly_riposte -.-> assembly_the_gryphon
  assembly_riposte -.-> assembly_alpine_post
  assembly_skyliner -.-> assembly_alpine_post
  assembly_the_128k -.-> assembly_alpine_post
  assembly_firedamp -.-> assembly_pothole
  assembly_the_128k -.-> assembly_pothole
  assembly_chance -.-> assembly_pothole
  assembly_sighting -.-> assembly_day_trippers
  assembly_pothole -.-> assembly_day_trippers
  assembly_frame_budget -.-> assembly_timing_to_the_cycle
  assembly_garage_door --> assembly_clash
  assembly_tape --> assembly_clash
  assembly_timing_to_the_cycle -.-> assembly_clash
  assembly_outer_hull -.-> assembly_clash
  assembly_meet_assembly -.-> assembly_packing_data
  assembly_firedamp -.-> assembly_packing_data
  assembly_meteor_storm -.-> assembly_tape
  assembly_timing_to_the_cycle -.-> assembly_tape
  assembly_packing_data -.-> assembly_tape
  assembly_pothole -.-> assembly_free_trade
  assembly_meet_assembly -.-> assembly_free_trade
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet Assembly | teaching | Published | Where the data lives, Drawing the screen, Input, Time and coordination |  | Z80 registers memory, Screen bytes, Keyboard input, Frame interrupts, Debugging with evidence |
| Meteor Storm | game | Published | Drawing the screen, Where the data lives, Moving in real time, Time and coordination, Sound, Beyond the machine | Meet Assembly, A sprite at any pixel | Pixel sprites, Object pools, Collision, Frame clock, Drawing budgets, Beeper effects, Loading screen |
| Meet Assembly, rewritten | teaching | Proposal | Where the data lives, Drawing the screen, Input, Time and coordination, The system underneath |  | Z80 registers memory, Screen bytes, Keyboard input, Frame interrupts, ROM routines, Debugging with evidence |
| A sprite at any pixel | course | Published | Drawing the screen | Meet Assembly | Pixel sprites |
| Meteor Storm, in layers | game | Agreed | Moving in real time, Time and coordination, Where the data lives | A sprite at any pixel | Collision, Frame clock, Object pools, Drawing budgets |
| A sprite the Spectrum can show | course | Agreed | Drawing the screen |  | Sprite bytes, Attribute art, Sprite masks |
| Beeper Sounds | course | Proposal | Sound | Meteor Storm (derived) | Beeper title tune |
| Garage Door | game | Agreed | Numbers | Meteor Storm, Meet Assembly, A sprite the Spectrum can show, Beeper Sounds | Decimal scores |
| Numbers Without Decimals | course | Proposal | Numbers | Meet Assembly (derived) | Fixed point numbers, Multiplying and dividing |
| Chance | course | Proposal | Numbers | Meet Assembly (derived) | Fair random generator |
| Starlings | game | Proposal | Moving in real time | Meteor Storm (derived), Numbers Without Decimals (derived) | Formations, Fixed point motion |
| Animating a sprite | course | Proposal | Drawing the screen | A sprite the Spectrum can show | Sprite sheets, Sprite animation |
| Outer Hull | game | Proposal | Drawing the screen, Input, Interfaces | Animating a sprite, Meet Assembly (derived), A sprite at any pixel (derived) | Tile maps, Masked sprites, Attribute clash handling, Joystick interfaces, Menus and options |
| Firedamp | game | Proposal | Reading a world | Outer Hull (derived) | World data, Persistent state |
| The Frame Budget | course | Proposal | Time and coordination | Meteor Storm (derived) | Frame budget profiling |
| Spoil | game | Proposal | Drawing the screen, Beyond the machine | Outer Hull (derived), The Frame Budget (derived), Firedamp (derived), Meet Assembly, rewritten (derived) | Dirty rectangles, Back buffer, Tape save |
| Two Voices | tool | Proposal | Sound, Interfaces | Tilt, Beeper Sounds (derived), The Frame Budget (derived), Outer Hull (derived) | Two channel beeper music, Music editing, On machine editor |
| Salvage | game | Proposal | Moving in real time, Where the data lives | Starlings (derived), Meet Assembly (derived) | Fixed point angles, Rotation tables, Friction |
| Tilt | game | Proposal | Moving in real time | Starlings (derived) | Circle collisions |
| Removals | game | Proposal | Drawing the screen | Outer Hull (derived), Firedamp (derived) | Isometric projection, Depth sorting |
| Sighting | game | Proposal | Minds | Meteor Storm (derived), Outer Hull (derived) | Enemy state machines, Grid pathfinding |
| Riposte | game | Proposal | Drawing the screen | Outer Hull (derived), The Frame Budget (derived) | Compiled sprites |
| Survey | game | Proposal | Numbers, Drawing the screen, Words and text | Salvage (derived), Numbers Without Decimals (derived), Meet Assembly (derived) | Fixed point trigonometry, Clipping, Printing text |
| Monsoon | game | Proposal | Minds, Beyond the machine | Meet Assembly (derived), Firedamp (derived) | Move generation, Minimax, Alpha beta pruning, Turn agreement, Resuming a match |
| The 128K | course | Proposal | Where the data lives, Sound | Meet Assembly (derived), Meteor Storm (derived) | 128K paging, AY music on interrupts |
| Skyliner | game | Proposal | Moving in real time, Drawing the screen | Meteor Storm (derived), Spoil (derived), Outer Hull (derived), The 128K (derived) | Projectiles, Software scrolling, Shadow screen double buffering |
| The Gryphon | game | Proposal | Drawing the screen | Riposte (derived) | Stack blits |
| Alpine Post | game | Proposal | Drawing the screen, Sound | Riposte (derived), Skyliner (derived), The 128K (derived) | Sprite scaling tables, Pseudo 3D road, Enhanced sound arrangement |
| Pothole | game | Proposal | Reading a world | Firedamp (derived), The 128K (derived), Chance (derived) | Paged large maps, Procedural worlds |
| Day Trippers | game | Proposal | Minds | Sighting (derived), Pothole (derived) | Influence maps |
| Timing to the Cycle | course | Proposal | Time and coordination | The Frame Budget (derived) | Contended memory, Cycle exact timing |
| Clash | demo | Proposal | Drawing the screen, Time and coordination | Garage Door, Tape, Timing to the Cycle (derived), Outer Hull (derived) | Border effects, Multicolour, Floating bus, ULAplus palette |
| Packing Data | course | Proposal | Words and text, Where the data lives | Meet Assembly (derived), Firedamp (derived) | Text compression, Compressed levels |
| Tape | course | Proposal | Beyond the machine | Meteor Storm (derived), Timing to the Cycle (derived), Packing Data (derived) | Turbo loader, Multiload |
| Free Trade | game | Proposal | Reading a world, Drawing the screen | Pothole (derived), Meet Assembly (derived) | Fog of war, Location pictures |

Notes:

- **Meteor Storm**: The first assembly game. It was set to retire under the [lineup plan](../../plans/2026-12-04-spectrum-lineup-replacement.md); on 9 December 2026 the owner brought it back (decision 7), to be built in layers so that something to dodge arrives early. The [layer map](games/meteor-storm/layers.md) is a proposal. Until it is agreed, this one production stands for the whole published game and every technique it teaches today.
- **Meet Assembly, rewritten**: On 8 December 2026 the owner agreed to revise the published lessons instead of rewriting them: trim lesson 1 to a recap of the languages course, add checked stages, add a lesson on ROM routines, and lead into Meteor Storm. The earlier intent was a rewrite that set up exactly what Garage Door needs: machine code, binary and hex, registers and memory, flags and jumps, DJNZ, the stack, addressing modes, the screen, the keyboard, HALT, ROM routines and debugging with evidence.
- **A sprite at any pixel**: Machine course, agreed on 9 December 2026 as the first piece of the Meteor Storm slice. Five stages take one row of the ship from a shift to a sprite that moves a pixel at a time across a field of stars. It is published, and Meteor Storm now follows it. Meteor Storm still teaches pixel sprites in its first five units, and keeps the technique in the tree until the slice replaces it. Runs on: 48K. [Proposal](courses/pixel-sprites/brief.md).
- **Meteor Storm, in layers**: The first slice of the layered game, agreed on 9 December 2026: layers 1 to 4 of the [layer map](games/meteor-storm/layers.md), ending with the game the owner approved by play. It is built beside the published Meteor Storm and replaces it once it is done, so both are in the tree until then and both name these techniques. The frame clock is taught by a course of its own after layer 1; until the tree splits the slice into its courses and layers, this entry carries it. [Proposal](games/meteor-storm/layers.md).
- **A sprite the Spectrum can show**: Asset course, agreed on 3 December 2026 for the course pilot. Six stages take supplied art from bytes through the one-ink-one-paper cell rule, imported PNGs and masks to a masked sprite on the page's Spectrum. It is designed around its techniques, not one game. Garage Door is the first game it feeds. Runs on: 48K. [Proposal](courses/sprites/brief.md).
- **Beeper Sounds**: Asset course: a beeper title tune. Beeper effects are taught by Meteor Storm today; where they sit once it is layered is open.
- **Garage Door**: On the core path. Agreed on 4 December 2026 under the [lineup plan](../../plans/2026-12-04-spectrum-lineup-replacement.md), then as its first game; since 9 December 2026 it follows Meteor Storm. The owner said that day that it has not yet proven its worth: it keeps its place only if a prototype is played and liked. Its brief is agreed for now and still claims pixel sprites, collision, the frame clock, drawing budgets and a loading screen, which Meteor Storm teaches. A tennis ball against chalk targets on a garage door, with the house windows just above. [Proposal](games/garage-door/brief.md).
- **Numbers Without Decimals**: Machine course: fixed-point numbers, multiplying and dividing.
- **Chance**: Machine course: a fair random generator.
- **Starlings**: On the core path. A bird scarer drives a murmuration off a ripening field.
- **Animating a sprite**: Asset course, proposed on 3 December 2026 as the follow-on to the sprite course, in four stages: a sheet of frames, keeping frames aligned, timing frames, and an animation on the page's Spectrum. Outer Hull is the first game it feeds. Runs on: 48K. [Proposal](courses/animation/brief.md).
- **Outer Hull**: On the core path. Spacewalk repairs on a spinning station, with tethers you place yourself.
- **Firedamp**: On the core path. A mine rescue in first person, judging the gas by your lamp's flame.
- **The Frame Budget**: Machine course: measuring where a frame's time goes.
- **Spoil**: On the core path. An archaeological dig against the road builders' deadline.
- **Two Voices**: Physics branch. A two-voice beeper music editor whose tunes later games play.
- **Salvage**: Physics branch. A salvage tug cuts wrecks into pieces it can tow.
- **Tilt**: Physics branch. Pinball in a back-room parlour, while the game is banned in your town.
- **Removals**: Speed branch. Furniture carried through isometric rooms and packed into a van.
- **Sighting**: On the core path. A naturalist sketches creatures found nowhere else, on a young volcanic island.
- **Riposte**: On the core path. A seventeenth-century fencer runs a school and duels rivals.
- **Survey**: Physics branch. A surveyor maps a wild valley by sighting summits.
- **Monsoon**: Minds branch. Rival merchant houses trade by dhow on the monsoon winds, across two linked Spectrums.
- **The 128K**: Machine course: 128K paging and AY music on interrupts.
- **Skyliner**: Speed branch. An escort fighter guards a 1930s airship from sky pirates.
- **The Gryphon**: Speed branch. The bouncer at an adventurers' tavern.
- **Alpine Post**: Speed branch. A postbus on Swiss mountain passes. Its closing chapter arranges the soundtrack for a TurboSound card or a Next.
- **Pothole**: On the core path. A caving club explores a cave system that is new on every trip.
- **Day Trippers**: Minds branch. A guide herds alien tourists, in disguise, around Earth.
- **Timing to the Cycle**: Metal branch. Machine course: contended memory and cycle-exact timing.
- **Clash**: Metal branch. A multicolour party demo about beating the Spectrum's colour limits, which loads with its own turbo loader.
- **Packing Data**: Machine course: text and level compression.
- **Tape**: Metal branch. Machine course: a turbo loader and multiload.
- **Free Trade**: On the core path. Capstone: an eighteenth-century smuggler on a coast of linked screens.

### Spectrum Next: NextBASIC

An independent entry for the Spectrum Next. The working map: no brief until Next programs can be run and checked and primary sources are in reference/.

Detail: [assembly/track.md#post-period-enhancements](assembly/track.md#post-period-enhancements)

```mermaid
flowchart TD
  next_basic_meet_nextbasic["Meet NextBASIC"]
  next_basic_hoard["Hoard (Next edition)"]
  next_basic_overdue["Overdue"]
  next_basic_sketchbook(["Sketchbook"])
  next_basic_river["River"]
  next_basic_the_exchange["The Exchange (Next edition)"]
  next_basic_meet_nextbasic -.-> next_basic_hoard
  next_basic_hoard -.-> next_basic_overdue
  next_basic_meet_nextbasic -.-> next_basic_overdue
  next_basic_hoard --> next_basic_sketchbook
  next_basic_meet_nextbasic -.-> next_basic_sketchbook
  next_basic_sketchbook --> next_basic_river
  next_basic_meet_nextbasic -.-> next_basic_river
  next_basic_river --> next_basic_the_exchange
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet NextBASIC | teaching | Proposal | Where the data lives |  | NextBASIC editing |
| Hoard (Next edition) | game | Proposal | Drawing the screen | Meet NextBASIC (derived) | Hardware sprites BASIC |
| Overdue | game | Proposal | Reading a world, Rules and their order | Hoard (Next edition) (derived), Meet NextBASIC (derived) | Tilemap BASIC, Procedures BASIC |
| Sketchbook | tool | Proposal | Drawing the screen, The system underneath | Hoard (Next edition), Meet NextBASIC (derived) | Layer 2 BASIC, Palettes BASIC, NextZXOS calls |
| River | game | Proposal | Where the data lives | Sketchbook, Meet NextBASIC (derived) | Memory banks BASIC |
| The Exchange (Next edition) | game | Proposal |  | River |  |

Notes:

- **Meet NextBASIC**: The NextBASIC entry: the editor and menus, integer variables, 28 MHz, and loading and saving on the SD card.
- **Hoard (Next edition)**: The dragon flies and grows as its hoard does, and a rival dragon can be a second player. A complete game of its own.
- **Overdue**: Apprentice wizards clear an enchanted library, for two to four players.
- **Sketchbook**: A paint, palette and sprite tool used with the mouse, whose art River and The Exchange use.
- **River**: You are a river, in a god game driven by the mouse.
- **The Exchange (Next edition)**: Capstone: cords as sprites you plug in with the mouse, a bigger town and saves on the SD card.

### Spectrum Next: Z80N assembly

Next hardware from assembly, with its own entry, Meet the Next. The working map: no brief until Next programs can be run and checked and primary sources are in reference/. Evidence so far: a SpecNext wiki snapshot in reference/ (contextual).

Detail: [assembly/track.md#post-period-enhancements](assembly/track.md#post-period-enhancements)

```mermaid
flowchart TD
  next_z80n_meet_the_next["Meet the Next"]
  next_z80n_thaw["Thaw"]
  next_z80n_rooftops["Rooftops"]
  next_z80n_big_memory[["Big Memory"]]
  next_z80n_skyliner["Skyliner (Next edition)"]
  next_z80n_lost_property["Lost Property"]
  next_z80n_free_trade["Free Trade (Next edition)"]
  next_z80n_meet_the_next -.-> next_z80n_thaw
  next_z80n_meet_the_next -.-> next_z80n_rooftops
  next_z80n_thaw -.-> next_z80n_rooftops
  next_z80n_meet_the_next -.-> next_z80n_big_memory
  next_z80n_meet_the_next -.-> next_z80n_skyliner
  next_z80n_big_memory -.-> next_z80n_lost_property
  next_z80n_big_memory -.-> next_z80n_free_trade
  next_z80n_thaw -.-> next_z80n_free_trade
```

| Production | Kind | Status | Branches | Follows | Introduces |
|---|---|---|---|---|---|
| Meet the Next | teaching | Proposal | Where the data lives, The system underneath |  | Z80 registers memory, Z80N instructions, Next registers |
| Thaw | game | Proposal | Drawing the screen, Reading a world | Meet the Next (derived) | Hardware sprites, Tilemap |
| Rooftops | game | Proposal | Drawing the screen | Meet the Next (derived), Thaw (derived) | Layer 2, Hardware scrolling, Clip windows, Layer priority |
| Big Memory | course | Proposal | Where the data lives, Time and coordination | Meet the Next (derived) | MMU paging, DMA |
| Skyliner (Next edition) | game | Proposal | Time and coordination, Sound | Meet the Next (derived) | Copper, Turbosound |
| Lost Property | game | Proposal | Sound | Big Memory (derived) | Sampled playback |
| Free Trade (Next edition) | game | Proposal | Reading a world, Beyond the machine | Big Memory (derived), Thaw (derived) | Streaming world data, NEX release |

Notes:

- **Meet the Next**: Z80 basics on the Next for readers who start there. A reader who finished Meet Assembly starts at the Z80N instructions.
- **Thaw**: Racing on a frozen lake whose cracks last from lap to lap, for one or two players.
- **Rooftops**: A messenger crossing 1900s Paris by rooftop. It fills the scrolling route-planning slot.
- **Big Memory**: Machine course: memory beyond 64K and fast copies.
- **Skyliner (Next edition)**: Cloud layers split by the copper and music on three AY chips. A complete game of its own.
- **Lost Property**: A railway lost-property clerk, in a mouse-driven adventure.
- **Free Trade (Next edition)**: Capstone: one continuous coast streamed from memory, shipped as a NEX file.

## Gaps in proposals

Techniques a proposal needs that no production introduces yet. Each is either taught by the proposal itself when it is designed, or waits for a production that fills the slot.

None.
