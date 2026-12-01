# Pop-up — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Proposal, 1 December 2026. The concept was chosen by the owner the same day; the brief awaits review. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | The first of four new games before [Dash, rebuilt](../dash/brief.md), following Meet the Machine. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | NES or Famicom, NTSC (PAL runs, slower; see exclusions); one standard controller; NROM cartridge (32 KB program, 8 KB tile data) |
| **Implementation state** | Nothing built. Source will live in code-samples under `nintendo-entertainment-system/assembly/pop-up/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/pop-up/`. |

## Experience and scope

Critters pop out of six holes in a vegetable patch, and the player bonks them before they duck back down. The holes are laid out like the controller: four in a cross on the left for the D-pad, and two on the right for B and A. Each button bonks its own hole. Moment to moment, the player watches for the next critter, reaches for the matching button, and decides whether a critter that has been up a while is still worth chasing. A round is ten bonks. Each round brings critters up faster and for less time.

- **Feedback:**
  - A critter peeks before it pops up fully, so the eye has a moment to find it.
  - A bonk shows a star and a dizzy critter, with a sound.
  - Every hole has its own pop-up note, rising from the bottom of the cross to A, so sound points the player at the right hole.
  - A bonk on an empty hole is a whiff: a dull sound, and the mallet needs a moment before it can swing again.
  - A critter that ducks away untouched is a miss, with its own sound.
- **Progress:** three rows of pips drawn on the field: ten for bonks in this round, five for misses, and eight for rounds.
- **Failure and retry:** five misses ends the game. Start plays again from round 1.
- **Ending:** clearing round 8 wins, with a short tune and a garden full of dizzy critters. Start plays again.
- **Content scale:** eight rounds. A winning game should take about three minutes, so a lost game is quick to retry.
- **Finished-game promise:** the field, six holes, all eight rounds, misses and game over, the win, and sound for every event. Stage 16 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **A score in digits.** The pips carry progress; the next game teaches decimal counting and text.
  - **A title screen and pause.** The next game teaches game states. Pop-up has only "playing" and "finished", held in one flag.
  - **Animation cycles.** A critter changes look between peeking, up and dizzy, but nothing loops. The third game teaches animation.
  - **Equal speed on PAL.** Timings are counted in frames and tuned on NTSC. On a PAL console the game runs about a sixth slower, which is still playable. Dash, rebuilt, teaches detecting the region and adapting.
  - **Two players, and drawing your own art.** Graphics conversion arrives in the third game. Until then the lessons supply converted art.
- **Design risks:**
  - **Mashing.** Pressing every button at once would bonk anything that appears. The whiff pause is the answer, and the playtest checks that mashing loses to watching.
  - **Sprite limits.** The middle row holds four holes. Pop-up allows at most three critters up at once, so a row never needs more than eight sprites, the bonk star included.
  - **Fairness.** Two critters on opposite sides at speed may be unreachable. The playtest sets the round timings, and each round's table can widen the gap between pops.
  - **A first game that feels small.** The look, the sound and the speed-up must carry it. The art board is checked against the 1982–83 polish bar before lessons are written.

### Nearest authored games

Inspected:
- the brief for [Reflex](../../../commodore-64/games/reflex/brief.md), a C64 BASIC design pending review
- the [Dash brief](../dash/brief.md) and today's published Dash
- the published Meteor Storm course on the Spectrum

How they compare:
- **Reflex** times one reaction to one signal. Pop-up asks where as well as when, across six targets at once, with a round structure and an ending.
- **Dash and Meteor Storm** move a character around the screen. In Pop-up nothing moves under the player's control. The controller itself is the map.

Pop-up belongs to the whack-a-mole genre. Its critters, garden and hole layout are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - sprites in OAM, a buffer copied by DMA every frame, and a 16×16 critter built from four sprites at fixed places
  - the nametable, 16×16 blocks, and the attribute table's one palette per 16×16 area
  - changing background tiles during vertical blank, for the pips
  - APU pulse-channel sound effects, and a short tune played from a table
- **Programming:**
  - a new press as distinct from a held button, from this frame's and last frame's controller bytes
  - per-hole timers counted in frames
  - tables that set each round's timings
  - a pseudo-random sequence from a shift register, once a fixed pattern proves too easy to learn
- **Game design:**
  - telegraphing with a peek and a note
  - a cost for wild input
  - a difficulty curve in eight steps
  - a winnable ending

**Reinforced:** the cartridge header, reset and palettes, the frame heartbeat, controller reading, indexed loops, subroutines, bit operations and 16-bit pointers, all from Meet the Machine.

**Starting point:** Meet the Machine's eighteen units. A reader arriving from another system's 6502 course can start at unit 1, which restates the cartridge and the frame heartbeat.

**Connections that exist:**
- **Craft:** [Game Feel](https://code198x.com/craft/game-feel/), unit 1, "Respond to input", for the bonk's immediate feedback. [Maths for Games](https://code198x.com/craft/maths-for-games/), units 1–4, for what a random sequence should look like.
- **NES patterns:**
  - [controller reading](https://code198x.com/patterns/nintendo-nes/assembly/input/controller-reading/)
  - [multi-sprite OAM](https://code198x.com/patterns/nintendo-nes/assembly/rendering/multi-sprite-oam/)
  - [tile map](https://code198x.com/patterns/nintendo-nes/assembly/rendering/tile-map/)
  - [palette loading](https://code198x.com/patterns/nintendo-nes/assembly/rendering/palette-loading/)
  - [NMI game loop](https://code198x.com/patterns/nintendo-nes/assembly/framework/nmi-game-loop/)
  - [action cooldown](https://code198x.com/patterns/nintendo-nes/assembly/framework/action-cooldown/)
  - [seeded random](https://code198x.com/patterns/nintendo-nes/assembly/framework/seeded-random/)
  - [sound effects](https://code198x.com/patterns/nintendo-nes/assembly/audio/sound-effects/)
  - [square wave](https://code198x.com/patterns/nintendo-nes/assembly/audio/square-wave/)
- **Cross-platform pattern:** [edge detection](https://code198x.com/patterns/cross-platform/input/edge-detection/).
- **Vault:**
  - [PPU](https://code198x.com/vault/hardware/ppu/)
  - [APU](https://code198x.com/vault/hardware/apu/)
  - [cartridge](https://code198x.com/vault/hardware/cartridge/)
  - [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/)
  - [random numbers](https://code198x.com/vault/techniques/random-numbers/)

**Authoring work, not yet written:**
- a Vault entry on the NES controller
- a Vault entry on the whack-a-mole genre, once its history is sourced

**Neighbouring games:** Meet the Machine comes before. The second new game follows, adding moving objects that collide, a score in digits, and a title screen. Pop-up hands it a reason for each: the pips stop at ten, and the game starts the instant it's switched on.

## Target and tools

- **Runtime hardware:** an NES or Famicom with a standard controller. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file.
- **Graphics:** supplied as converted tile, screen and palette data, included with `.incbin`. Each unit says what the bytes are; the third game teaches making them. The supplied data is produced by the Build198x NES tiles converter ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)) once it lands.
- **Emulator:** Emu198x-NES, with scripted input and capture runs for evidence.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** art conversion happens at build time. Everything else, including pips and the random sequence, happens at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the field, the critters, the star and the pips, with their PNG sources. The learner may replace any of them, within the budgets below; the lessons explain how once graphics conversion is taught.
- **Look:** the Dash [art board](../dash/art-board/README.md) sets the drawing style: bold outlines, flat colour, small repeating patterns. A vegetable patch with soil mounds for holes, each labelled with its button: an arrow, B or A. The critters are designed on Pop-up's own art board, original and checked against well-known games before they're frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | The field, button labels and pips. Far below the limit; no text font is needed yet. |
  | 256 sprite tiles | Critter peeking, up and dizzy; the star. |
  | 64 sprites, 8 per scanline | At most three critters up at once, four sprites each, plus a four-sprite star. |
  | Four background and four sprite palettes | One palette per 16×16 area: the soil, the leaves, the labels and the pips. |
  | Vertical-blank time | Pip updates only: a few tiles a frame. |
- **Sound:** six pop-up notes, bonk, whiff, miss, round clear, game over, and a short win tune. All on the two pulse channels; triangle and noise wait for later games.
- **Accessibility:**
  - Each hole is marked by its button label as well as its position.
  - Each hole has its own note, so a critter can be found by ear.
  - The star never flashes the screen.
  - The browser player's keyboard and touch layouts are checked so six buttons are comfortable together.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | A cartridge showing the garden's backdrop colour | Recap: the header, reset and palettes | Header, reset, palette table | Emu198x shows the backdrop colour; build passes |
| 2 | The vegetable patch fills the screen | The nametable, drawn from a table with a 16-bit pointer | Field screen data | Capture matches the art |
| 3 | Soil, leaves and labels in their own colours | The attribute table: one palette per 16×16 area | Attribute data, background palettes | Capture shows each area in its palette |
| 4 | One critter sits in the top hole | OAM, the buffer, and DMA each frame; four sprites make one critter | OAM buffer, critter tiles | Capture shows the critter; four OAM entries |
| 5 | The critter appears in any of the six holes | A table of hole positions | Hole table | Scripted runs place it in each hole |
| 6 | Pressing Up bonks a critter in the top hole | Recap: reading the controller; checking the matching hole | Bonk check, dizzy tiles | Scripted press turns the critter dizzy |
| 7 | Holding Up no longer bonks every critter that appears | A new press versus a held button | Previous-frame byte, edge mask | Scripted hold bonks once only |
| 8 | Critters come and go on their own | Per-hole timers in frames: peek, up, duck | Hole timers | Unbonked critters duck after the set time |
| 9 | All six buttons bonk their own holes | Indexing by button bit; up to three critters at once | Button-to-hole table | Scripted presses on each button bonk each hole |
| 10 | Pressing on an empty hole costs a moment | A cooldown timer | Whiff timer | Mashing scripted input bonks fewer than aimed input |
| 11 | Every event has a sound | APU pulse-channel effects, one note per hole | Sound tables | Audio capture holds each sound |
| 12 | Bonks and misses fill rows of pips | Changing background tiles during vertical blank | Pip routine | Captures show the pips matching scripted events |
| 13 | Rounds speed up | Timing tables per round | Round table, round pips | Scripted rounds show shorter up-times |
| 14 | The critters stop following a learnable pattern | A shift-register random sequence, seeded by the frame count | Random routine | Two runs with different start frames differ; no hole starves over 1,000 pops |
| 15 | Five misses ends the game; Start plays again | A flag for playing and finished | Finished flag | Scripted misses end play; Start resets every counter |
| 16 | Clearing round 8 wins, with a tune | A tune played from a table of notes | Win tune | Scripted perfect run reaches the win; audio capture holds the tune. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover a bonk on every hole, a whiff, a miss, a held button across a pop-up, two buttons pressed in the same frame, and three critters up at once.
- **Boundaries:** the fifth miss ends the game; the tenth bonk ends the round; the win follows round 8, never round 9.
- **Retry:** after game over and after the win, Start clears the pips, the round and the timers. A scripted second game matches a first.
- **Sprite limits:** a capture of the busiest moment shows no missing sprites.
- **Randomness:** a long scripted run counts pops per hole and checks that none is starved.
- **Playtests:** first with the round timings, then with the whole game, checking that mashing loses to watching and that round 8 is hard but reachable.
- **Sound and timing:** checked by ear and from audio captures, not screenshots.
- **What would change this design:** if mashing still wins after tuning the whiff pause, or if six buttons prove uncomfortable in the browser player, the layout drops to the D-pad's four holes and A becomes a bonus button.
- **Patterns to extract:** pips drawn during vertical blank, and per-slot timers in frames.
