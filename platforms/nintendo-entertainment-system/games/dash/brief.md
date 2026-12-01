# Dash — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026, reworked the same day for its place mid-track. The [skill tree](../../curriculum.md) places it fifth, after Pop-up, Orchard, Rink and Fresh Coat, as the movement and scrolling showcase. It introduces seven techniques and recaps the rest. The owner added a rival runner with the room that freed, and agreed the rework the same day. Today's 17-unit Dash stays published until the rebuild replaces it at the same address. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | The fifth game of the NES assembly track, after [Fresh Coat](../fresh-coat/brief.md) |
| **Target** | NES or Famicom, NTSC or PAL (detected at start-up); one standard controller; NROM cartridge (32 KB program, 8 KB tile data, vertical mirroring) |
| **Decisions and build order** | [Rebuild plan](../../../../plans/2026-12-01-dash-rebuild.md) |
| **Target look** | [Art board](art-board/README.md) |
| **Implementation state** | Source in code-samples under `nintendo-entertainment-system/assembly/dash/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/dash/`. Until step 8 of the plan, both hold the current 17-unit game. |

## Experience and scope

Dash is a **cross-country race**. The runner sprints right through five stages: a meadow, a forest, a village, a coast and a night run. Each stage ends at a finish banner, and a clock runs throughout. Moment to moment, the player reads the ground ahead, decides when to sprint and when to ease off, times jumps over hurdles and gaps, and avoids rolling barrels. Across a stage, the clock pulls them forward. Tokens on riskier lines tempt them off the safe route. A leftover-time bonus rewards a clean run.

- **The rival:**
  - every stage has a computer rival, drawn in its own palette, who runs a set route from a table of waypoints
  - the rival never touches the runner or the hazards; it only sets the pace
  - a progress strip in the status bar shows both runners' places, so the rival is readable even off screen
  - finishing ahead earns a bonus; losing to the rival costs nothing
  - a lost life restarts both runners together, from the stage start or the checkpoint
  - the assist option slows the rival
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
- **Finished-game promise:** the title screen, all five stages with their palettes and rivals, the finish, game over and continue, pause, both regions, and music. Stage 26 of the sequence fulfils it. Stage 27, designing your own stage, extends it.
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
  - a rival route that stays beatable but close on every stage, in both regions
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
  - running with momentum on the ground, a sprint, and a skid
  - jumps whose height follows the press, with grace after an edge and an early press buffered
  - a camera, and feeding columns into the nametable ahead of it
  - stage data converted from a PNG
  - a rival driven by waypoints, moved smoothly between them
- **Hardware:**
  - the scroll register and two nametables
  - the sprite-0 split for a fixed status bar
  - a palette for each stage
  - animating background cells inside a scrolling view
- **Game design:**
  - stage pacing and a difficulty curve
  - risk and reward in token placement and sprinting
  - a rival that sets the pace without touching the player
- **Assets:** a stage drawn as a PNG, one pixel per 16×16 block.

**Reinforced:** from the four games before: sprites, the screen and attributes, button edges, sound effects and tunes, tile text and decimal numbers, box collision, object slots, game states, a six-sprite character with animation, fixed-point and signed numbers, speed constants for each region, graphics conversion, tile collision and tile properties, and debugging with symbols, which the camera, column feeding and the split use where bugs are likely.

**Starting point:** Fresh Coat. Dash opens by recapping its runner on solid ground, then changes how it moves. A reader arriving from elsewhere needs a multi-sprite character, fixed point and tile collision; the first two units restate them.

**Connections that exist:**
- **Craft:** [Game Feel](https://code198x.com/craft/game-feel/), whose units on acceleration and on jumping and forgiveness match stages 3–7. [Maths for Games](https://code198x.com/craft/maths-for-games/), for velocity, gravity and fixed point.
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

**Neighbouring games:** [Fresh Coat](../fresh-coat/brief.md) comes before. Its committed jump, single screens and one walking speed are what Dash's movement and scrolling answer. Dash hands the next game a reason to reach for a bigger cartridge: the 256-tile limit it works within. That later game isn't agreed yet.

## Target and tools

- **Runtime hardware:** an NES or Famicom, NTSC or PAL, with a standard controller. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, vertical mirroring, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file and Debug198x symbols.
- **Graphics:** a new NES target for Build198x `image` ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)). It converts PNGs to tiles, palettes, screens and stage data, and refuses anything that breaks a limit. It must land before any lesson depends on it.
- **Emulator:** Emu198x-NES in NTSC and PAL modes, with scripted capture runs for evidence. A second accurate emulator, and a flash cartridge on real hardware where available, check the sprite-0 split and timing.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** graphics conversion and level data happen at build time. Region detection, column drawing and all animation happen at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply all the art: PNG sources and the converted data. Each unit explains how it was made and converted, and how to replace it. The lessons suggest alternatives: any pixel editor with Build198x, a dedicated NES tile editor, or bytes written by hand. Learners met the conversion in Rink; Dash adds converting whole stages.
- **Look:** the [art board](art-board/README.md) sets the drawing style: bold outlines, flat colour with small repeating patterns, and repetition you can see. The subjects change for the race theme, for example hurdles, hay bales, rolling barrels and a finish banner. A 16×24 runner, built from six sprites.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | Shared by every screen, every animation frame and all text. The art board uses 251, before the switch to reusable 16×16 blocks. |
  | 256 sprite tiles | |
  | 64 sprites, 8 per scanline | The runner and the rival are two sprites wide each and often share rows. A rolling hazard is two more, leaving two for tokens and effects. Stage design keeps every row within eight; an effect that would make a ninth waits a frame. |
  | Four background and four sprite palettes | One palette per 16×16 area. Sprites: the runner, the rival, hazards, and tokens with effects. |
  | Vertical-blank time | Shared by column drawing, animation and palette changes. |
- **Animation:**
  - **Sprites:** a six-frame run, rolling hazards, spinning tokens, a sparkle, a "+1", dust and a hurt flash.
  - **Background:** the finish banner first, then flowers and bunting, coast water, and night lamps, as the budgets allow.
- **Sound:** jump, land, collect, hurt, the finish, an extra life, and pause. Each stage opens with a short phrase, and music and the ending use the tunes-from-tables approach Pop-up teaches. Pausing silences the game.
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
| 1 | The runner standing at the start of stage 1 | Recap: a six-sprite character from Rink, a screen of 16×16 blocks, palettes | Runner, first screen | Capture matches the art |
| 2 | The runner walks and jumps as Fresh Coat's painter did | Recap: tile collision and a fixed jump; why it feels stiff for a race | Movement, collision | Scripted walk and jump land on the ground and ledge |
| 3 | Speed builds up and runs down, with a skid | Running with momentum on the ground: acceleration, friction and turning | Run constants | A scripted run traces the expected speed curve; reversing skids |
| 4 | Holding B sprints | A second top speed | Sprint constant | The same input with B covers more ground |
| 5 | The runner animates with its speed | Recap: animation timed by speed, with a skid frame | Run cycle | A clip shows the cycle quicken; standing still stops it |
| 6 | A longer press jumps higher | Cutting the rise when A is released | Jump rule | Short and long presses peak at different heights |
| 7 | Forgiving jumps | Grace after leaving an edge; an early press counted on landing | Grace and buffer timers | Scripted late and early presses both jump |
| 8 | Jump and land sounds | Recap: sound effects | Sounds | Audio capture holds both |
| 9 | The view follows the runner across two screens | The scroll register, a camera, two nametables | Camera | A clip shows smooth scrolling with no tearing |
| 10 | A long stage | Drawing columns off-screen as the camera moves | Column feeder | A scripted run reaches the end; columns correct in captures |
| 11 | Stage 1 drawn as a PNG | Stage data: converting a stage picture with Build198x, one pixel per block | Stage 1 PNG, converted data | The converted stage plays the same as the hand-built one |
| 12 | A fixed status bar | The sprite-0 split | Status bar, split | The bar stays still while scrolling, on NTSC and PAL |
| 13 | A stage clock | Recap: a decimal countdown; seconds per region from Rink's constants | Clock | The clock reaches zero in the scripted time on both regions; a life is lost |
| 14 | Tokens to collect | Recap: objects placed from stage data, in slots; the sparkle and "+1" | Token sprites, placement | Collection scores past 99 correctly |
| 15 | A rolling hazard | Recap: box collision; a hurt flash | Hazard | Scripted contact costs a life; the flash is shown |
| 16 | Blocks that hurt | Recap: tile properties | Hazard blocks | Landing on one costs a life |
| 17 | Lives, and an extra life for five tokens | Recap: lives | Lives | Scripted losses end the game; five tokens add a life |
| 18 | A finish line | Animating background cells in a scrolling view | Banner, animation list | Reaching the banner ends the stage; the banner animates |
| 19 | A rival runs the stage | A character driven by a table of waypoints, moved smoothly between them | Rival tiles, waypoint tables | The rival's finishing time matches its table on both regions |
| 20 | The race shows in the status bar | A progress strip: both runners' places along the stage; a bonus for beating the rival | Progress strip | The strip tracks both runners; finishing first pays the bonus once |
| 21 | Checkpoints, if stages pass about six screens | A restart point | Checkpoint state | Losing a life restarts at the checkpoint, with the rival held back to match |
| 22 | Five stages | Stage tables and a palette for each stage | Stage data 2–5, palettes | Scripted runs finish every stage |
| 23 | A title screen, assist option and pause | Recap: game states; a setting that changes the rules | Title, assist flag, pause | Assist gives a longer clock, more lives and a slower rival; pause freezes everything |
| 24 | Game over and continue | Recap: ending and restarting state | Game-over screen | Continue resumes at the stage reached, with the score reset |
| 25 | Polish | Dust, and more animated scenery as the budgets allow | Effects | Tile and vertical-blank budgets still hold |
| **26** | **The finished game** | Music and the ending | Tunes, ending | Full scripted play from title to ending in both regions |
| 27 | A stage you designed | Recap: converting a stage PNG; designing a fair stage | Learner's PNG | The learner's stage loads and plays |

## Verification and finishing

- **Rules and boundaries:**
  - Landing on ground, ledges and walls.
  - Hazards at every height, including ledges, so nothing can be sat out (F1).
  - The clock reaching zero.
  - Scores past 99 (F2).
  - Every token reachable by a route the player can read (F4).
  - The rival finishes each stage at its table's time in both regions, beatable by a reference run with a clear margin, and restarts with the runner after a lost life.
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
