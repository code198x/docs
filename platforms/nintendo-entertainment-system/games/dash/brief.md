# Dash — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026, then moved mid-track the same day; needs reworking. The [skill tree](../../curriculum.md) places the rebuild after simpler new games, as the movement and scrolling showcase. Its sequence below still assumes it's the first game. Today's 17-unit Dash stays published as the opening game until the new games replace it. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | The NES course's first game |
| **Target** | NES or Famicom, NTSC or PAL (detected at start-up); one standard controller; NROM cartridge (32 KB program, 8 KB tile data, vertical mirroring) |
| **Decisions and build order** | [Rebuild plan](../../../../plans/2026-12-01-dash-rebuild.md) |
| **Target look** | [Art board](art-board/README.md) |
| **Implementation state** | Source in code-samples under `nintendo-entertainment-system/assembly/dash/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/dash/`. Until step 8 of the plan, both hold the current 17-unit game. |

## Experience and scope

Dash is a **cross-country race**. The runner sprints right through five stages: a meadow, a forest, a village, a coast and a night run. Each stage ends at a finish banner, and a clock runs throughout. Moment to moment, the player reads the ground ahead, decides when to sprint and when to ease off, times jumps over hurdles and gaps, and avoids rolling barrels. Across a stage, the clock pulls them forward. Tokens on riskier lines tempt them off the safe route. A leftover-time bonus rewards a clean run.

- **Feedback:**
  - Movement builds up and runs down, with a skid when changing direction.
  - Collecting a token sparkles and shows "+1".
  - A hit flashes the runner.
  - Every event has a sound, and the banner flutters as the runner nears it.
- **Failure and retry:**
  - A hazard or running out of time costs one of three lives.
  - The runner restarts at the stage start, or at a checkpoint if the stage needs one.
  - Five tokens give a life.
  - Game over offers to continue from the stage reached, with the score reset.
  - An assist option on the title screen gives a longer clock and more lives.
- **Content scale:** five stages, starting at 3, 4, 5, 6 and 6 screens. Lengths are settled after the stage-1 playtest. The owner has asked to consider longer stages, and any stage past about six screens gets a checkpoint. A first stage should take about a minute. The stage-1 playtest measures how long a full run would take.
- **Finished-game promise:** the title screen, all five stages with their palettes, the finish, game over and continue, pause, both regions, and music. Stage 34 of the sequence fulfils it. Stage 35, designing your own stage, extends it.
- **Deliberate exclusions:**
  - scrolling backwards
  - enemies that chase
  - two players
  - saving progress (NROM has no battery RAM)
  - any mapper beyond NROM
  - expansion sound

  Each belongs to a later NES game.
- **Design risks:**
  - the 256-tile budget once scrolling art and the theme are final
  - the timing of the sprite-0 split
  - a course of about 35 units staying one concept per unit
  - stage lengths that test patience rather than skill

  The plan's stage-1 slice and playtest address each of these before the rest is built.

### Nearest authored games

Inspected: the briefs for [Flock](../../../commodore-amiga/games/flock/brief.md) (Amiga assembly) and [Dropzone](../../../commodore-64/games/dropzone/brief.md) (C64 BASIC); the [BBC Micro BASIC ladder](../../../bbc-micro/basic/ladder.md), which leaves platformers out because another track covers them; the [July 2026 design review](design-stress-2026-07-05.md) of the current Dash; and the published Meteor Storm course on the Spectrum.

- **Flock:** steers a character past moving hazards. Its screen is fixed, and it deliberately leaves scrolling out.
- **Dropzone:** shares gravity and landing, but as a single-screen lander.
- **Meteor Storm:** shares dodging under time pressure, with no ground to run on.
- **None** of these is a scrolling platformer. Dash is the family's platformer, and its race and clock give it a goal distinct from collecting or surviving.

The rebuild is a deliberate revisit of the current Dash, with an agreed teaching purpose:
- teach the NES as it was used late in its life
- carry learners to a game that looks and feels finished
- fix the July review's open findings: hazards you could sit out on a ledge (F1), a score that breaks after nine (F2), and a hidden coin (F4)

The theme was chosen so that the look doesn't echo *Super Mario Bros.*: a race to a finish banner, not a flagpole, brick blocks and coins.

## Learning and connections

**Introduced:**
- **Programming:**
  - fixed-point arithmetic for position and speed
  - a game loop driven by the NMI interrupt
  - state machines for the title, playing, paused and game-over screens
  - stage data from tables and object placement from level data
  - decimal counting for the score and clock
- **Hardware:**
  - the NROM cartridge and the iNES header
  - palettes and the two bitplanes of a tile
  - sprites in OAM and DMA, and a character built from six sprites
  - the nametable, 16×16 blocks and the attribute table
  - the scroll register, and drawing columns ahead of the camera
  - the sprite-0 split, and the time available in vertical blank
  - NTSC and PAL timing, and APU sound
- **Game design:**
  - acceleration, sprint, jumps whose height follows the press, edge grace and early-press buffering
  - stage pacing and a difficulty curve
  - readability across palettes
  - risk and reward in token placement
- **Assets:** tiles, palettes and the 16×16 attribute grid, converted from PNG.
- **Tools:** breakpoints and watching variables with Debug198x symbols in Emu198x.

**Reinforced:** controller reading, sound effects and the tune sequencer from today's Dash, collision against tiles, and lives and score.

**Starting point:** the first unit assumes no NES knowledge, only the 6502 assembly the track opens with. A reader arriving from another system's course can start at unit 1. Each unit restates what it builds on.

**Connections that exist:**
- **Craft:** [Game Feel](https://code198x.com/craft/game-feel/), whose units on acceleration and on jumping and forgiveness match units 5–11. [Maths for Games](https://code198x.com/craft/maths-for-games/), for velocity, gravity and fixed point.
- **NES patterns:**
  - [multi-sprite OAM](https://code198x.com/patterns/nintendo-nes/assembly/rendering/multi-sprite-oam/)
  - [sprite-zero split](https://code198x.com/patterns/nintendo-nes/assembly/rendering/sprite-zero-split/)
  - [nametable scrolling](https://code198x.com/patterns/nintendo-nes/assembly/rendering/nametable-scrolling/)
  - [column feeding](https://code198x.com/patterns/nintendo-nes/assembly/rendering/column-feeding/)
  - [camera dead zone](https://code198x.com/patterns/nintendo-nes/assembly/physics/camera-deadzone/)
  - [fractional position](https://code198x.com/patterns/nintendo-nes/assembly/physics/fractional-position/)
  - [bounded acceleration](https://code198x.com/patterns/nintendo-nes/assembly/physics/bounded-acceleration/)
  - [jump windows](https://code198x.com/patterns/nintendo-nes/assembly/physics/jump-windows/)
  - [palette loading](https://code198x.com/patterns/nintendo-nes/assembly/rendering/palette-loading/)
  - [animation timeline](https://code198x.com/patterns/nintendo-nes/assembly/rendering/animation-timeline/)
  - [decimal format](https://code198x.com/patterns/nintendo-nes/assembly/framework/decimal-format/)
  - [pause clock](https://code198x.com/patterns/nintendo-nes/assembly/framework/pause-clock/)
  - [checkpoint state](https://code198x.com/patterns/nintendo-nes/assembly/framework/checkpoint-state/)
  - [NMI game loop](https://code198x.com/patterns/nintendo-nes/assembly/framework/nmi-game-loop/)
  - [controller reading](https://code198x.com/patterns/nintendo-nes/assembly/input/controller-reading/)
  - [sound effects](https://code198x.com/patterns/nintendo-nes/assembly/audio/sound-effects/)
- **Vault:**
  - [PPU](https://code198x.com/vault/hardware/ppu/), including the sprite 0 hit
  - [APU](https://code198x.com/vault/hardware/apu/)
  - [cartridge](https://code198x.com/vault/hardware/cartridge/)
  - [hardware scroll](https://code198x.com/vault/techniques/hardware-scroll/)
  - [tile graphics](https://code198x.com/vault/techniques/tile-graphics/)
  - [tile collision](https://code198x.com/vault/techniques/tile-collision/)
  - [sprite flicker](https://code198x.com/vault/techniques/sprite-flicker/)
  - [NESdev](https://code198x.com/vault/communities/nesdev/)

**Authoring work, not yet written:**
- a Vault entry on NROM
- patterns for detecting NTSC or PAL, for animating background cells inside a scrolling view, and for converting a stage from a PNG

**Neighbouring games:** Dash is the first NES game. It hands the next one a reason to reach for a bigger cartridge: the 256-tile limit it works within. That later game isn't agreed yet.

## Target and tools

- **Runtime hardware:** an NES or Famicom, NTSC or PAL, with a standard controller. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, vertical mirroring, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file and Debug198x symbols.
- **Graphics:** a new NES target for Build198x `image` ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)). It converts PNGs to tiles, palettes, screens and stage data, and refuses anything that breaks a limit. It must land before any lesson depends on it.
- **Emulator:** Emu198x-NES in NTSC and PAL modes, with scripted capture runs for evidence. A second accurate emulator, and a flash cartridge on real hardware where available, check the sprite-0 split and timing.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** graphics conversion and level data happen at build time. Region detection, column drawing and all animation happen at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply all the art: PNG sources and the converted data. Each unit explains how it was made and converted, and how to replace it. The lessons suggest alternatives: any pixel editor with Build198x, a dedicated NES tile editor, or bytes written by hand. Unit 2 hand-writes one tile so the bytes stay explained.
- **Look:** the [art board](art-board/README.md) sets the drawing style: bold outlines, flat colour with small repeating patterns, and repetition you can see. The subjects change for the race theme, for example hurdles, hay bales, rolling barrels and a finish banner. A 16×24 runner, built from six sprites.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | Shared by every screen, every animation frame and all text. The art board uses 251, before the switch to reusable 16×16 blocks. |
  | 256 sprite tiles | |
  | 64 sprites, 8 per scanline | |
  | Four background and four sprite palettes | One palette per 16×16 area. |
  | Vertical-blank time | Shared by column drawing, animation and palette changes. |
- **Animation:**
  - **Sprites:** a six-frame run, rolling hazards, spinning tokens, a sparkle, a "+1", dust and a hurt flash.
  - **Background:** the finish banner first, then flowers and bunting, coast water, and night lamps, as the budgets allow.
- **Sound:** jump, land, collect, hurt, the finish, an extra life, and pause. Each stage opens with a short phrase, and music and the ending carry over the current unit 17 tune sequencer. Pausing silences the game.
- **Accessibility:**
  - Hazards read by shape as well as colour in every palette.
  - The hurt flash stays within photosensitivity guidance.
  - The assist option is on the title screen.
  - The browser player's keyboard and touch controls are checked for a long scrolling game.
- **Provenance:** all art, sound and code are original and made for Code198x. The art is checked for originality against well-known games before it's frozen.

## Runnable development sequence

Every stage builds and runs. Units follow the order of the plan. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | A coloured screen from a working cartridge | The NROM header, reset and palettes | Header, reset routine, palette table | Emu198x shows the backdrop colour; build passes |
| 2 | One three-colour tile on screen | Two bitplanes give each pixel two bits | One hand-written tile | Capture shows three colours plus the backdrop |
| 3 | The 16×24 runner standing still | Six sprites as one character; OAM and DMA | Runner tiles from PNG, OAM buffer | Capture matches the art; six OAM entries |
| 4 | The runner moves left and right | Reading the controller; new press versus held | Input routine | Scripted input moves the runner a set distance |
| 5 | Movement speeds up and slows down, with a skid | Fixed-point speed | Speed and position variables | Scripted run records the expected speed curve |
| 6 | Holding B sprints | A second top speed | Sprint constant | Same input with B covers more ground |
| 7 | The runner animates while moving | A frame timer and a six-frame cycle | Animation table | Clip shows the cycle; stands still when idle |
| 8 | The runner jumps | Velocity and gravity | Vertical speed | Scripted jump peaks at the expected height |
| 9 | The jump inspected in Emu198x | Breakpoints, watching variables, Debug198x symbols | Symbols build option | Breakpoint stops at the jump's peak |
| 10 | A longer press jumps higher | Cutting the rise when A is released | Jump rule | Short and long presses peak at different heights |
| 11 | Forgiving jumps | Edge grace and early-press buffering | Grace and buffer timers | Scripted late and early presses both jump |
| 12 | Jump and land sounds | APU pulse channel effects | Sound effects | Audio capture holds both sounds |
| 13 | A screen of scenery behind the runner | Nametable, 16×16 blocks, attributes | Block set, first screen | Capture matches the art within palette limits |
| 14 | The runner stands on the ground | Solid blocks, size constants, checks at both feet | Collision routine | Runner lands on ground and ledge in scripted runs |
| 15 | Walls block the runner | Sideways collision | Wall checks | Runner stops at the wall; jumps over it |
| 16 | The view follows the runner across two screens | The scroll register and a camera | Camera variables | Clip shows smooth scrolling; no tearing |
| 17 | A long stage | Drawing columns off-screen from level data | Stage 1 data | Scripted run reaches the end of the data; columns correct in captures |
| 18 | A fixed status bar | The sprite-0 split | Status bar, split code | Bar stays still while scrolling, on NTSC and PAL |
| 19 | A stage clock | Decimal countdown, time bonus, timeout | Clock routine | Clock reaches zero in the scripted time; life lost |
| 20 | The same speed on NTSC and PAL | Detecting the region; timing tables | Region tables | Stage times match within a frame per second in both modes |
| 21 | Tokens to collect | Objects from level data; sparkle and "+1" | Token sprites and placement | Collection raises the score past 99 correctly |
| 22 | Collect sound | A second effect, sharing the channel | Sound data | Audio capture holds the sound |
| 23 | A rolling hazard | Animated obstacle, damage, hurt flash | Hazard sprites and logic | Scripted contact costs a life; flash shown |
| 24 | Blocks that hurt | Block properties | Hazard blocks | Landing on one costs a life |
| 25 | Three lives and extra lives | Lives state; five tokens give a life | Lives routine | Scripted losses end the game; five tokens add a life |
| 26 | A finish line | Ending a stage; animating background cells | Banner and animation list | Reaching the banner ends the stage; banner animates |
| 27 | Checkpoints, if stages pass about six screens | A restart point | Checkpoint state | Losing a life restarts at the checkpoint |
| 28 | Five stages | Stage tables and a palette per stage | Stage data 2–5, palettes | Scripted runs finish every stage |
| 29 | Pause | A paused state | Pause handling | Start freezes play and the clock; resumes cleanly |
| 30 | A title screen | Drawing a separate screen; the logo | Title art | Capture matches; Start begins the game |
| 31 | An assist option | A setting that changes rules | Assist flag | Assist run has a longer clock and more lives |
| 32 | Game over and continue | Ending and restarting state | Game-over screen | Continue resumes at the stage reached, with the score reset |
| 33 | Polish | Dust and extra animated scenery, as budgets allow | Effects | Tile and vertical-blank budgets still hold |
| **34** | **The finished game** | Music and the ending | Tunes, ending | Full scripted play from title to ending in both regions |
| 35 | A stage you designed | Converting a PNG to stage data | Learner's PNG | Learner's stage loads and plays |

## Verification and finishing

- **Rules and boundaries:**
  - Landing on ground, ledges and walls.
  - Hazards at every height, including ledges, so nothing can be sat out (F1).
  - The clock reaching zero.
  - Scores past 99 (F2).
  - Every token reachable by a route the player can read (F4).
- **Input:**
  - A held A doesn't repeat jumps.
  - Grace and buffer windows behave at their edges.
  - Pause works in every state.
- **Complete play cycle:** scripted Emu198x runs from the title to the ending, with and without assist, on NTSC and PAL timing. Stage times match within a frame per second across regions.
- **Machine limits,** measured in Emu198x:
  - sprites per scanline
  - vertical-blank time used
  - tile counts
- **Human playtests:** stage 1 played by a beginner, a child and a teacher, and the first lessons tried in draft by a beginner, before the levels freeze. Notes and resulting changes are recorded beside this brief.
- **Look and listen:** screenshots don't prove timing, so the movement, scrolling and animation units are checked by clip and by ear.
- **What would change the recommendation:**
  - If the tile budget can't hold the race theme with scrolling art, simplify the scenery before reaching for a mapper.
  - If the sprite-0 split proves unreliable, fall back to a status bar made of sprites.
  - If the playtests show the course is too long, merge the movement units.
- **Packaging:**
  - The `.nes` file for every unit, playable in the browser.
  - Controls shown on the title screen and in every lesson.
  - Credits in the ending.
- **Pattern Library:** new patterns link back to this game.
