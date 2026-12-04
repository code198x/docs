# Splash! — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Before that: Agreed specification, 1 December 2026. The owner chose the concept and its main rules one decision at a time: a duel between large animated characters, with quarterstaffs on a log over a river, a ladder of eight rivals plus a two-player mode, balance and wobble, AY sound taught here rather than in the rebuilt Meteor Storm, two inks split between the fighters, and the working title. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding. The owner chose the answer to one: a wobbling fighter can still block. The owner then agreed the brief. |
| **System / track** | ZX Spectrum / Z80 assembly (PasmoNext syntax) |
| **Position** | The fourth new game, after [Lamplight](../lamplight/brief.md). It teaches 128K paging and AY sound, which the rebuilt [Meteor Storm](../../../../plans/2026-12-01-meteor-storm-rebuild.md) then builds on. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 128K Spectrum, +2, +2A, +3 and the Pentagon. On a 48K it says it needs 128K and stops. Keyboard, Kempston or Sinclair joystick, for one or two players. Loads from tape. |
| **Implementation state** | Nothing built. Source will live in code-samples under `sinclair-zx-spectrum/assembly/splash/`; lessons in the website under `src/content/curriculum/sinclair-zx-spectrum/assembly/splash/`. |

## Experience and scope

It's the summer river fair, and the quarterstaff contest is on. Two fighters face each other on a log over the river, with bunting, stalls and a crowd on the bank behind. Every blow, block and shove shakes their footing. The loser is the one who goes in. The player works up a ladder of eight rivals, each with their own style, to face the fair's champion. Two players can also fight each other.

Moment to moment, the player reads the rival's stance and answers it: block high or low, strike where they're open, step in or out of reach, and shove when they're near the end of the log. Across a bout, they watch both balance meters. A fighter with empty balance wobbles, and the right rhythm saves them; another blow sends them in.

- **The fighters.** Large and smoothly animated, about 32 × 48 pixels, facing each other across the log. Each rival has their own look, animations and style.
- **Moves.** Direction and fire, relative to the way the fighter faces:

  | Input | Move | Input | Move |
  |---|---|---|---|
  | Fire + up | High strike | Up | High block |
  | Fire + forward | Middle strike | Back | Step back |
  | Fire + down | Low sweep | Down | Low block |
  | Fire + back | Shove | Forward | Step in |
  | Up + forward | Hop (clears a low sweep) | No input | Standing guard |

- **What stops what:**

  | Attack | Stopped by | Notes |
  |---|---|---|
  | High strike | High block | |
  | Middle strike | High block, low block or the standing guard | The blocker loses more balance than against a high or low strike. |
  | Low sweep | Low block, or a hop | |
  | Shove | Low block, braced | Short reach. A shove that misses or is braced against costs the shover balance. |

  Every strike has a recovery time in which the striker can't block.
- **Balance.**
  - Each fighter has a balance meter.
  - A strike that lands drains a lot of balance. A blocked strike drains a little from the blocker. A shove that lands drains balance and pushes the target back along the log.
  - Balance recovers slowly while a fighter isn't being hit.
  - A fighter who retreats or holds a block for more than a few seconds stops recovering, and the crowd jeers.
- **The wobble.**
  - At empty balance, a fighter wobbles, leaning left and right in a steady rhythm shown by their arms and a marker above their head.
  - Pushing the stick against the lean at the right moment, three times in a row, recovers part of the balance.
  - A wobbling fighter can still block. A blocked blow doesn't send them in, but it undoes one good push.
  - A blow that lands during the wobble, or three mistimed pushes, sends the fighter in.
  - Each computer rival's style table sets how often they recover, rising up the ladder.
- **The log's ends.** A shove that pushes a fighter past the end of the log sends them in, whatever their balance.
- **Bouts and matches.**
  - A splash ends a bout. A match is the best of three bouts.
  - A bout lasts at most 60 seconds. If time runs out, the fighter with more balance wins the bout. If balance is equal, the fighter who has won more bouts in the match wins it, then the one who landed more strikes, and only then is it replayed.
- **The ladder.** Eight rivals at the fair, each introduced by a short card:

  | Rival | Style |
  |---|---|
  | 1. The miller's lad | Cautious; blocks a lot, strikes rarely |
  | 2. The ferrywoman | Long reach; strikes from far away |
  | 3. The blacksmith | Heavy and slow; big shoves |
  | 4. The reed-cutter | Low sweeps |
  | 5. The shepherd | Hops and quick steps |
  | 6. The morris dancer | Fast, with feints |
  | 7. The bargee | Drives the player to the log's end |
  | 8. The champion | Uses everything, and blocks the strike the player has used most in their last eight |

  Names and styles are a first guess; the art board and playtest set them.
- **Two players.** Player 1 on the keyboard or a joystick, player 2 on the other; or both on the keyboard, at opposite ends. A match is the best of three, and the winner's portrait closes it.
- **Practice.** The title menu offers a bout against a practice dummy that never strikes back, for trying every move.
- **Losing and continuing.** Losing a match lets the player try that rival again, with the score back to what it was when the match began. There are three tries in a run; losing the fourth match ends the run.
- **Score.** Strikes that land score, a splash scores a bonus, and a quick win scores more. Two-player bouts don't score. The high score is kept until the machine is reset.
- **Rules for awkward moments:**
  - **Two strikes landing in the same frame:** both land, and both fighters lose balance.
  - **A strike and a block in the same frame:** the block wins.
  - **Both fighters wobbling:** both must recover, and the first blow decides.
  - **Both going in at once:** the bout is replayed.
  - **A mistimed push during the wobble** counts towards the three only once the lean has changed, so mashing can't burn all three at once.
  - **Fighters meeting:** they stop at contact distance and can't pass through or hop over each other.
  - **Between bouts:** positions, balance, wobble state, the timer and effects all reset.
  - **Between matches:** the next rival's bank is paged in and their state machine starts afresh. The random generator carries on rather than restarting, so no two matches play the same.
- **Feedback:**
  - A strike that lands shows a flash on the staff and a crack; a block, a clack.
  - The balance meters shake as they drain.
  - The wobble marker shows the rhythm, and each good push rings a rising note.
  - A splash throws up spray, the crowd cheers, and the bout's result appears.
- **Progress:** the status line shows both balance meters, bouts won, the bout timer, the score, the rival's name and the tries left.
- **Game flow:** a title screen with a menu (one or two players, practice, keys, joysticks, music on or off), the rival's card, the bout, the match result, the ladder between matches, pause, game over, and an ending in which the champion hands over the fair's prize.
- **Content scale:**
  - eight rivals and a two-player mode
  - a first run to the champion should take about 30 minutes
- **Finished-game promise:** all eight rivals with their own animations and styles, balance, the wobble, the log's ends, bouts and matches, the two-player mode, AY music and effects, the score and high score, the title menu, the ending, and a tape that loads every bank on a fresh 128K. Stage 27 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **The 48K.** Paging is the point. The game tells a 48K owner it needs a 128K.
  - **The shadow screen.** The rebuilt Meteor Storm teaches double buffering with the shadow screen. Splash! uses Lamplight's back buffer.
  - **Weapons other than the staff, and blood.** It's a fair contest; the worst that happens is a soaking.
- **Design risks:**
  - **One move that always wins.** Fighting games of the period often had one move the computer couldn't answer. Every attack, the shove included, has an answer in the table above, every block leaves something open, and the rivals use a fair random generator, so they can't be read by a fixed pattern. The playtest hunts for a dominant move.
  - **Mashing.** Pressing at random could win against early rivals. Strikes have a recovery time in which the striker can't block, so random strikes are punished.
  - **Paging and interrupts.** The AY player runs on the frame interrupt, and its music lives in a paged bank. If the interrupt arrives while the main program has another bank paged in, the player must page its own in and restore the old one. This is the classic 128K bug, and the lessons show it happening before they fix it.
  - **Contended banks differ by model.** On the 128K and +2, banks 1, 3, 5 and 7 are slowed by the display; on the +2A and +3, banks 4 to 7 are. Only banks 0 and 2 are uncontended on every model, so the code that runs every frame lives there. Frame and music data paged in from other banks is read in short bursts, and the budget is measured on both kinds of model.
  - **Two players on one keyboard.** Some key combinations can't be read together on the Spectrum's keyboard matrix. The two key sets are chosen so every combination both players need reads correctly, and the lessons show why.
  - **Large sprites.** Two 32 × 48 masked fighters, the staffs and the spray must fit the frame with the back buffer and dirty rectangles. The profile decides how many animation frames per second the fighters get.

### Nearest authored games

Inspected:
- the [Lamplight brief](../lamplight/brief.md), whose masked sprites, back buffer and profiling this game builds on
- the [Allotment brief](../allotment/brief.md), whose state machines drive the rivals
- the rebuilt [Meteor Storm plan](../../../../plans/2026-12-01-meteor-storm-rebuild.md), which builds on what this game teaches

How they compare:
- **Lamplight** moves one small character through detailed screens. Splash! keeps two large characters on one screen, so the art budget goes into animation instead.
- **Allotment's** pests follow paths. Splash!'s rivals read and answer the player.

Splash! is a one-on-one fighting game. The period's best known on the Spectrum is Melbourne House's The Way of the Exploding Fist (1985). English Software's Knight Games (1986, for the C64, Amstrad CPC and PC) included a quarterstaff fight on a log over a river as one of its eight events. Both scenes draw on the folk tale of Robin Hood and Little John meeting on a log bridge. Splash! is a whole game built around footing: balance, the wobble, the log's ends, rivals with their own styles, and a river fair. Its fighters, rivals, fair and music are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - the 128K's memory: eight 16 KB banks, one paged in at the top of memory at a time
  - the paging port, which can't be read back, so the program keeps a copy of what it last wrote
  - which banks are contended on which models
  - the AY sound chip: three tone channels, noise and envelopes, through its two ports
  - telling a 128K from a 48K at start-up
- **Programming:**
  - paging a bank in to read its data, and paging back
  - an interrupt handler that pages safely
  - an AY music player on the frame interrupt, and effects sharing the chip with the music
  - animation from frame tables, with frames mirrored at runtime so one set faces both ways
  - hit boxes and active frames per animation frame
  - a fair random generator for the rivals' choices
  - rivals' styles as tables that drive one state machine
  - reading two players' inputs at once
  - a tape loader that pages each bank in and loads it with the ROM's tape routine
- **Game design:**
  - a second resource beside hits: footing
  - a comeback mechanic with a skill test: the wobble
  - rivals as a ladder of styles, each teaching an answer the next one tests
  - two-player play

**Skill tree:** Splash! introduces `128k-paging`, `ay-music-on-interrupts`, `fair-random-generator` and `rom-routines`. The rebuilt Meteor Storm no longer introduces AY music; it reuses what Splash! teaches.

**Reinforced:** masked sprites, the back buffer, dirty rectangles and profiling from Lamplight; state machines, joysticks and menus from Allotment; the frame clock and decimal scores from Jarful.

**Starting point:** Lamplight. A reader arriving from another Z80 course needs masked sprites and a frame clock; the opening units restate each briefly.

**Connections that exist:**
- **Spectrum patterns:**
  - [masked sprites](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/masked-sprites/)
  - [bitmap mirror](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/bitmap-mirror/)
  - [animation timeline](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/rendering/animation-timeline/)
  - [attack hit window](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/attack-hit-window/)
  - [seeded random](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/seeded-random/)
  - [AY tone](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/audio/ay-tone/)
  - [AY envelopes and noise](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/audio/ay-envelopes-noise/)
  - [AY music](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/audio/ay-music/)
  - [music command stream](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/audio/music-command-stream/)
  - [profile a routine](https://code198x.com/patterns/sinclair-zx-spectrum/assembly/framework/profile-a-routine/)
- **Cross-platform patterns:**
  - [state machine](https://code198x.com/patterns/cross-platform/framework/state-machine/)
  - [LFSR random](https://code198x.com/patterns/cross-platform/framework/lfsr-random/)
  - [sprite animation](https://code198x.com/patterns/cross-platform/rendering/sprite-animation/)
- **Vault:**
  - [interrupt-driven music](https://code198x.com/vault/techniques/interrupt-driven-music/)
  - [Spectrum hardware ports](https://code198x.com/vault/reference/zx-spectrum-hardware-ports/)

**Authoring work, not yet written:**
- a pattern for 128K paging, with the interrupt-safe version
- a pattern for a tape loader that fills the banks
- a Vault entry on the 128K Spectrum's memory, if none exists by then
- a Vault entry on the one-on-one fighting game, once its history is sourced

**Neighbouring games:** Lamplight comes before. The rebuilt Meteor Storm follows: it adds the shadow screen to this game's paging, and themes for each place to its AY player.

## Target and tools

- **Runtime hardware:** a 128K, +2, +2A, +3 or Pentagon. Keyboard (redefinable), Kempston or Sinclair joystick.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect. Each unit runs as a 128K snapshot; the last stage builds the tape, with a block for each bank.
- **Graphics:** fighters, frames, masks, the fair and the loading screen are supplied as bytes with their PNG sources, converted with Build198x's image converter. Masks are made at build time.
- **Music:** original tunes, supplied as data for the game's own player, with their sources.
- **Emulator:** Emu198x-Spectrum's 128K, +2A and Pentagon models, with scripted input, audio capture and profiling by source range.
- **On the website:** each unit's program runs in the browser player on a 128K model.
- **Build time versus runtime:** art conversion and masks happen at build time; mirroring happens at runtime.

## Graphics, sound and content

- **Supplied assets:** eight rivals and the player's fighter, each with idle, step, strikes, blocks, shove, hop, wobble, fall and win frames; the fair backdrop, log, river and spray; the status panel; portraits for the rival cards; the title, ending and loading screens; three tunes and the sound effects. With their sources. The learner may replace any of them, within the budgets below.
- **Look:**
  - The fair above, detailed and coloured: bunting, stalls, a crowd that cheers. The river and log below.
  - A dark band where the fighters move. One fighter has white ink and the other yellow; when they're close, each cell takes the ink of the fighter whose centre is nearer, so the colour boundary runs between them.
  - Fighters are also told apart by costume and stance.
  - The art is drawn on Splash!'s own art board, original, and checked against well-known games before it's frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | One frame | Two masked fighters, staffs, spray and the crowd's animation, through the back buffer and dirty rectangles, plus the AY player and the game's logic. Profiled on the 128K and the +2A. |
  | Banks | One bank per two rivals' animation frames, a bank for music and effects, and the main program in the fixed banks. The bank map is a lesson's output and is checked every stage. |
  | Fighter frames | About 30 per fighter, each 32 × 48 with a mask, about 400 bytes; mirrored at runtime. |
- **Sound:**
  - AY music: a title tune, a bout tune on two channels, and a fanfare for the champion. Music can be turned off.
  - Effects on the third channel: staff crack, clack, shove, wobble notes, splash and crowd.
- **Accessibility:**
  - The fighters differ in ink, costume and stance.
  - The wobble's rhythm is shown and heard.
  - Moves are relative to facing, and the title menu shows them.
  - Keys are redefinable, and two joystick types are supported.
  - Music can be turned off.
  - Nothing flashes the whole screen.
- **Provenance:** all art, music, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The fair, the river and the log | Recap: drawing a detailed screen from tiles | Fair tiles, screen | Capture matches the art |
| 2 | On a 48K, a message; on a 128K, the fair | Telling a 128K from a 48K | Machine check | The 48K model shows the message; the 128K model shows the fair |
| 3 | A fighter drawn from data in bank 1 | The 128K's banks; the paging port and the copy of what was written to it | Paging routine, bank 1 data | Captures show the fighter; inspector shows the bank at the top of memory |
| 4 | The fighter faces either way | Mirroring a masked frame at runtime | Mirror table | Captures of both facings match |
| 5 | The fighter breathes and steps | Animation from frame tables; frame timing | Idle and step frames | Capture sequence shows the cycle at the set rate |
| 6 | Moves from direction and fire | Input relative to facing | Move table | Scripted inputs give every move facing each way |
| 7 | Strikes hit a practice dummy | Hit boxes and active frames per animation frame | Frame data | Scripted strikes hit only in active frames |
| 8 | Blocks stop strikes and shoves | A table of what stops what; recovery time after a strike | Block table | Every attack against every defence gives the table's outcome; a braced shove costs the shover |
| 9 | Balance drains and recovers | A meter driven by events; no recovery while stalling | Balance | Scripted sequences give the predicted balance; a long retreat stops recovery |
| 10 | The wobble, and recovering from it | A rhythm and timed input, with blocks still working | Wobble | Three timed pushes recover; three mistimed ones splash; a blocked blow undoes one push; mashing can't burn the three in one lean |
| 11 | The splash, and best of three | Bouts and matches; the bout timer and its tie-breaks; resetting between bouts | Splash frames, match rules | Scripted bouts end on a splash and on time, with each tie-break; a new bout starts from the same state every time |
| 12 | Shoves at the log's end | Position on the log | End rule | A shove past the end splashes whatever the balance |
| 13 | Colour split between the fighters | Attributes chosen by nearer centre | Colour pass | Captures with fighters close show the boundary between them |
| 14 | Two big fighters without flicker | Recap: back buffer, dirty rectangles and profiling | Buffer setup | The profile stays within the frame on the 128K and +2A |
| 15 | An interrupt handler that survives paging | Why the handler and its table live outside the paged bank; paging inside an interrupt and restoring | IM 2 handler | A scripted run that pages every frame shows the bug, then its fix |
| 16 | Sound effects on the AY | Tone, noise and envelopes through the AY's ports | Effect tables | Audio captures hold each effect |
| 17 | Music from a paged bank, on the interrupt | A music player on the interrupt; effects sharing the chip | Player, tunes in their own bank | Audio capture plays the tune while the game pages other banks |
| 18 | A computer rival | Recap: a state machine; reaction time; recovering from the wobble at set odds | Rival logic | Scripted bouts show the rival blocking, striking and recovering at its set rate |
| 19 | A rival that can't be read by pattern | A fair random generator | Generator | The same scripted bout gives different rival choices from different seeds, with the set odds |
| 20 | Eight rivals, each in their own style and frames | Styles as tables; each rival's frames in its bank | Rival tables, banks | Scripted matches against each rival show their style |
| 21 | The ladder and practice | Matches in order, rival cards, tries with the score restored; the champion's count of the player's strikes | Ladder, practice mode | A scripted run climbs the ladder, loses a try with the score restored, and the champion blocks a repeated strike more often |
| 22 | Two players | Reading two inputs at once; keys that can be read together | Second input | Scripted two-player bouts; every needed key combination reads correctly |
| 23 | Contended banks on every model | Which banks are slow on which model | Bank layout | The profile stays within the frame on the 128K, +2A and Pentagon |
| 24 | Score and high score | Recap: decimal scores | Score rules | Scripted bouts score the expected totals |
| 25 | Title menu, pause, game over and the ending | Recap: menus and game states | Game flow | Scripted games pass every state; music off silences only the music |
| 26 | Every bank filled by the tape | A loader that pages each bank and calls the ROM's tape routine | Loader, tape blocks | A fresh tape load on the 128K, +2A and Pentagon models fills every bank correctly |
| 27 | The finished game on tape | Recap: loading screen; snapshot versus tape | Tape build | A fresh load plays the ladder and two-player mode, continues and ends. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - every move facing each way, landing, blocked and missed
  - two strikes landing together, and a strike against a block in the same frame
  - the wobble recovered, failed by timing and failed by a blow
  - both fighters wobbling, and both going in at once
  - a shove past each end of the log
  - a bout ending on time with unequal and equal balance
  - losing a match, retrying with the score restored, and losing the run
  - a shove braced and a middle strike blocked by each defence
  - a wobbling fighter blocking a blow
  - a long retreat stopping balance recovery
  - fighters meeting at contact distance
- **Rivals:** each rival's choices match their style table over many scripted bouts, and no fixed input sequence beats any rival every time.
- **Paging:** the bank map at the last stage shows every bank's contents. A scripted run that pages every frame with music playing shows no corruption.
- **Models:** the finished tape loads and plays on the 128K, +2A and Pentagon models in Emu198x, and the profile stays within the frame on each.
- **Two players:** every key combination the two key sets need reads correctly.
- **Playtests:**
  - first against rivals 1 to 3, then the whole ladder, then two players
  - hunting for one move that always wins
  - checking that mashing loses to watching
  - checking that the wobble's rhythm is readable and fair
  - checking that each rival feels different
- **Sound:** checked by ear and from audio captures, with music on and off.
- **What would change this design:**
  - If the frame can't hold two fighters at a good animation rate, the fighters shrink to 24 × 40.
  - If a dominant move survives tuning, its recovery time grows.
- **Patterns to extract:** interrupt-safe paging, a tape loader that fills the banks, and colour split by nearer centre.
