# Pop-up — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026. The owner chose the concept and asked for it to be pushed further: critter types, a score and high score, a chain multiplier, tune rounds, a finale critter and overtime. Two [design stress passes](design-stress-2026-12-01.md) followed, and the brief answers every finding they marked as blocking the prototype; the rest wait for the playtest. The owner moved region detection into Pop-up the same day, so every game from the first adapts to NTSC, PAL and Dendy-style consoles. It then became the closing stage, after the finished game, to keep the first game gentle. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | After Meet the Machine and before [Orchard](../orchard/brief.md). It stands on its own; the [skill tree](../../curriculum.md) recommends the order. |
| **Target** | NES, Famicom or a Dendy-style clone, NTSC or 50 Hz (detected at start-up); one standard controller; NROM cartridge (32 KB program, 8 KB tile data) |
| **Implementation state** | Nothing built. Source will live in code-samples under `nintendo-entertainment-system/assembly/pop-up/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/pop-up/`. |

## Experience and scope

Critters pop out of six holes in a vegetable patch, and the player bonks them before they duck back down. The holes are laid out like the controller: four in a cross on the left for the D-pad, and two on the right for B and A. Each button bonks its own hole. Each hole also has its own note, so the patch is an instrument as well as a target.

Moment to moment, the player watches for the next critter and reaches for its button. They also judge what they see:
- a gold critter is worth chasing across the pad
- a helmeted one needs a second bonk
- a friendly one must be left alone

Across a game, the chain multiplier pulls them towards riskier, faster play. The tune rounds ask them to listen as well as look. Round 8 ends with a finale critter, and overtime then runs for score until the misses run out.

- **Critters.** Each type arrives in a round of its own, and later rounds mix them:

  | Critter | First round | Rule |
  |---|---|---|
  | Plain | 1 | One bonk. |
  | Gold | 3 | Up only briefly; worth five times as much. |
  | Helmeted | 5 | The first bonk knocks the helmet off; the second counts. |
  | Friendly | 7 | Never bonk it. A bonk costs a miss and breaks the chain. Letting it duck is free. |

- **Score and chain:**
  - Every bonk scores, multiplied by the chain.
  - The chain rises by one every five bonks in a row, up to ×4. A miss, a whiff or a bonked friendly resets it to ×1.
  - The score, the chain and the high score are shown in digits. The high score lasts until the console is switched off.
- **Rounds:**
  - A round is ten bonks; friendly critters don't count.
  - Each round's pops come from its own table, faster each round.
  - Patterns are fixed, so practice pays, as in an arcade game you learn.
- **Tune rounds.** After rounds 2, 4 and 6:
  - Critters pop in time with a short tune, and each bonk plays its hole's note, so bonking along plays the tune.
  - A tune round can't be lost, and misses don't count against the player.
  - Every bonk scores, and a perfect tune earns a large bonus.
  - The three tunes are original and use only the six hole notes.
- **Finale.**
  - Round 8 ends with a big critter that burrows from hole to hole and sends plain and friendly decoys up while it moves.
  - It takes three bonks, and each bonk speeds it up.
  - Like any critter, a hop that ducks untouched is a miss, so the finale always ends.
  - Its shortest time up is never shorter than round 8's plain critters', which the playtest proves reachable between the two farthest holes.
  - It's drawn at the hole positions from the same table as the other critters, with a larger fixed shape. The third game makes characters built from many sprites general.
  - It stays. The owner approved it on the [art board](art-board/README.md) on 16 December 2026.
- **Overtime.**
  - After the finale, play continues with no round limit, until the fifth miss.
  - The round tables repeat, mirrored left to right, and each pass is faster than the last, so overtime always ends.
  - The score stops at 999,999 rather than wrapping.
- **Rules for awkward moments:**
  - **Several new presses in one frame:** if any of them whiffs, none of that frame's bonks count, and the whiff pause starts. Pressing everything at once never pays.
  - **A peeking critter:** it can be bonked. The peek starts the window rather than standing before it, and the critter's type already shows.
  - **A dizzy critter:** presses on it are ignored.
  - **A helmeted critter:** knocking the helmet off scores nothing and counts towards nothing. If it ducks before the second bonk, that's a miss.
  - **Order within a frame:** presses are read before critters duck, so a press in a critter's last frame still lands.
  - **Tune rounds:** the chain is frozen. Bonks score at the chain as it stood, and nothing there raises or resets it.
  - **A perfect tune round** gives back one miss, up to the full five.
  - **The whiff pause shows:** the six button labels dim until the mallet can swing again.
  - **Round tables loop** until the round ends, so a round can't run out of critters.
  - **When a round, a tune round or the finale ends,** critters still up duck without counting as misses. If the tenth bonk and a fifth miss land in the same frame, the bonk counts first.
  - **Starting:** after the console is switched on, and after Start, nothing pops until the count-in on the hole notes has finished.
  - **Before round 7,** a short message warns that friendly critters must be left alone.
- **Feedback:**
  - A critter peeks before it pops up fully.
  - A bonk shows a star, a dizzy critter and the points scored.
  - A whiff makes a dull sound, and the button labels dim while the mallet recovers.
  - A miss has its own sound, and the chain counter drops back visibly.
- **Progress:** pips on the field show the bonks in this round and the misses left.
- **Failure and retry:**
  - Five misses ends the game, in any round or in overtime.
  - Start plays again from round 1, keeping the high score.
- **Content scale:**
  - eight rounds, three tune rounds, the finale and overtime
  - a run to the finale should take about six minutes; overtime is open-ended
- **Finished-game promise:** all eight rounds with every critter type, the three tune rounds, the finale, overtime, score, chain and high score, game over, and sound for every event. Stage 23 of the sequence fulfils it. Stage 24 then makes the finished game right for 50 Hz consoles, so learners meet frame timing only once the whole game works.
- **Deliberate exclusions:**
  - **A title screen and pause.** The next game teaches game states. Pop-up has only "playing" and "finished", held in one flag, and begins with a count-in instead.
  - **Random pops.** The next game teaches random numbers, where moving objects need them. Pop-up's fixed patterns are a design choice in themselves: rounds you can learn and master.
  - **Animation cycles.** A critter changes look between peeking, up and dizzy, but nothing loops. The third game teaches animation.
  - **Smooth movement on 50 Hz consoles.** Nothing in Pop-up moves smoothly, so a catch-up update keeps its timing exact without juddering. Rink teaches speed constants for each region, for games with smooth movement.
  - **Two players, and drawing your own art.** Graphics conversion arrives in the third game. Until then the lessons supply converted art.
- **Design risks:**
  - **Mashing.** Pressing every button would bonk anything that appears. Several things punish it:
    - a chord of every button in one frame bonks nothing
    - the whiff pause
    - the chain reset
    - the friendly critter

    The playtest checks that mashing scores far less than watching.
  - **Sprite limits.**
    - The middle row holds four holes. At most three critters are up at once, so a row needs at most eight sprites, the bonk star included.
    - The finale critter is four sprites wide. While it's up, at most one decoy shares its row.
  - **Fairness.** Two critters on opposite sides at speed may be unreachable. The playtest sets each round's table, and the tables can widen the gap between pops.
  - **Overtime that is memorised.** Fixed tables, mirrored, may become rote for the best players. Rising speed ends every run, so the high score still measures skill. Random overtime is a natural exercise once the next game teaches random numbers.
  - **A finale that teaches early.** The big critter is drawn the way game 3 teaches in general. The art board shows it as a fixed shape at each hole, so it needs no free movement.
  - **Tune rounds that feel unfair.** A tune's rhythm may be faster than its pops can be reached. The tunes are written for the hole layout and playtested.

### Nearest authored games

Inspected:
- the brief for [Reflex](../../../commodore-64/games/reflex/brief.md), a C64 BASIC design pending review
- the [Dash brief](../dash/brief.md) and today's published Dash
- the published Meteor Storm course on the Spectrum

How they compare:
- **Reflex** times one reaction to one signal. Pop-up asks where as well as when, and whether to strike at all, across six targets, with a score, rounds and an ending.
- **Dash and Meteor Storm** move a character around the screen. In Pop-up nothing moves under the player's control. The controller itself is the map.

Pop-up belongs to the whack-a-mole genre. Its critters, garden, hole layout, tune rounds and finale are original.

## Learning and connections

**Introduced:**
- **Hardware:**
  - sprites in OAM, a buffer copied by DMA every frame, and a 16×16 critter built from four sprites at fixed places
  - the nametable, 16×16 blocks, and the attribute table's one palette per 16×16 area
  - changing background tiles during vertical blank, for pips, digits and the chain counter
  - APU pulse-channel sound effects, and tunes played from a table
- **Programming:**
  - a new press as distinct from a held button, from this frame's and last frame's controller bytes
  - per-hole timers counted in frames
  - tables that drive behaviour: hole positions, critter types, each round's pops and each tune
  - printing digits from font tiles
  - counting in decimal, one digit per byte, for the score and high score
  - a multiplier applied by repeated adding
  - telling an NTSC console from a PAL or Dendy-style one at start-up, by counting how long a frame takes
  - keeping a 60-updates-a-second game at full speed on a 50 Hz console, by running the update twice every fifth frame
  - a second table of note pitches, because a PAL console's slower clock flattens every note
- **Game design:**
  - telegraphing with a peek and a note
  - a cost for wild input
  - risk and reward in the chain
  - a difficulty curve in eight steps, with breathers between
  - a climax, and an open-ended mode for mastery

**Reinforced:** the cartridge header, reset and palettes, the frame heartbeat, controller reading, indexed loops, subroutines, carrying between bytes and 16-bit pointers, all from Meet the Machine.

**Starting point:** Meet the Machine's eighteen units. A reader arriving from another system's 6502 course can start at unit 1, which restates the cartridge and the frame heartbeat.

**Connections that exist:**
- **Craft:** [Game Feel](https://code198x.com/craft/game-feel/), unit 1, "Respond to input", for the bonk's immediate feedback.
- **NES patterns:**
  - [controller reading](https://code198x.com/patterns/nintendo-nes/assembly/input/controller-reading/)
  - [multi-sprite OAM](https://code198x.com/patterns/nintendo-nes/assembly/rendering/multi-sprite-oam/)
  - [tile map](https://code198x.com/patterns/nintendo-nes/assembly/rendering/tile-map/)
  - [palette loading](https://code198x.com/patterns/nintendo-nes/assembly/rendering/palette-loading/)
  - [NMI game loop](https://code198x.com/patterns/nintendo-nes/assembly/framework/nmi-game-loop/)
  - [action cooldown](https://code198x.com/patterns/nintendo-nes/assembly/framework/action-cooldown/)
  - [score counter](https://code198x.com/patterns/nintendo-nes/assembly/framework/score-counter/)
  - [decimal format](https://code198x.com/patterns/nintendo-nes/assembly/framework/decimal-format/)
  - [sound effects](https://code198x.com/patterns/nintendo-nes/assembly/audio/sound-effects/)
  - [square wave](https://code198x.com/patterns/nintendo-nes/assembly/audio/square-wave/)
  - [music command stream](https://code198x.com/patterns/nintendo-nes/assembly/audio/music-command-stream/)
- **Cross-platform pattern:** [edge detection](https://code198x.com/patterns/cross-platform/input/edge-detection/).
- **Vault:**
  - [PPU](https://code198x.com/vault/hardware/ppu/)
  - [APU](https://code198x.com/vault/hardware/apu/)
  - [cartridge](https://code198x.com/vault/hardware/cartridge/)
  - [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/)

**Authoring work, not yet written:**
- a Vault entry on the NES controller
- a Vault entry on the whack-a-mole genre, once its history is sourced
- patterns for a chain multiplier, and for pops driven by a tune

**Neighbouring games:** Meet the Machine comes before. [Orchard](../orchard/brief.md) follows, with moving objects that collide, random numbers and a title screen, none of which Pop-up's play needs. Its overtime repeats, it has nowhere to choose how to play, and its critters never leave their holes. The second game's title screen should also offer what early Famicom arcade-style games commonly did, and Pop-up doesn't: a two-player alternating mode and a choice of game.

## Target and tools

- **Runtime hardware:** an NES or Famicom with a standard controller. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file.
- **Graphics:** supplied as converted tile, screen and palette data, included with `.incbin`. Each unit says what the bytes are; the third game teaches making them. The supplied data is produced by the Build198x NES tiles converter ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)) once it lands.
- **Emulator:** Emu198x-NES, with scripted input and capture runs for evidence.
- **On the website:** each unit's program runs in the browser player.
- **Build time versus runtime:** art conversion happens at build time. Everything else happens at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the field, the critters, the star, the pips and the font, with their PNG sources. The learner may replace any of them, within the budgets below; the lessons explain how once graphics conversion is taught.
- **Look:** the Dash [art board](../dash/art-board/README.md) sets the drawing style: bold outlines, flat colour, small repeating patterns. A vegetable patch with soil mounds for holes, each labelled with its button: an arrow, B or A. The critters, including the four types and the finale critter, are designed on Pop-up's own [art board](art-board/README.md), approved on 16 December 2026. They're original, read apart by shape as well as colour, and are checked against well-known games before they're frozen.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | The field, button labels, pips, digits and a short font for messages. Far below the limit. |
  | 256 sprite tiles | Four critter types in peeking, up and dizzy; the helmet; the finale critter; the star; points. |
  | 64 sprites, 8 per scanline | At most three critters up at once, four sprites each, plus a four-sprite star. The finale critter allows one decoy on its row. |
  | Four background and four sprite palettes | One background palette per 16×16 area: the soil, the leaves, the labels, and the digits and pips. Sprites share the four sprite palettes; the friendly critter's must differ from the plain critter's. |
  | Vertical-blank time | Digits, pips and the chain counter: a handful of tiles a frame, queued and capped. |
- **Sound:** six hole notes, bonk, helmet knock, whiff, miss, chain up, round clear, game over, and the three tunes. All on the two pulse channels; triangle and noise wait for later games.
- **Accessibility:**
  - Each hole is marked by its button label as well as its position.
  - Each hole has its own note, so a critter can be found by ear.
  - Critter types differ in shape, not only colour.
  - The star never flashes the screen.
  - The browser player's keyboard and touch layouts are checked so six buttons are comfortable together.
- **Provenance:** all art, sound, tunes and code are original and made for Code198x.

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
| 10 | Pressing on an empty hole costs a moment | A cooldown timer; a whiff cancels the whole frame; presses read before critters duck | Whiff timer | A scripted chord of every button bonks nothing; a press in a critter's last frame lands; mashing bonks fewer than aimed input |
| 11 | Every event has a sound | APU pulse-channel effects, one note per hole | Sound tables | Audio capture holds each sound |
| 12 | Bonks and misses fill rows of pips; the labels dim during the whiff pause | Changing background tiles during vertical blank | Pip routine, update queue, dim label tiles | Captures show the pips matching scripted events, and the labels dimmed for exactly the pause |
| 13 | A score appears on the field | Printing a number with font tiles | Font tiles, digit routine | Capture shows the digits in place |
| 14 | The score counts correctly past 9, 99 and 999 | Decimal digits, one per byte, with a carry between them | Score routine | Scripted bonks reach 1,000 and the digits match |
| 15 | Eight rounds, each faster | Each round's pops from its own looping table; clearing the holes between rounds | Round tables | Scripted rounds show shorter up-times; a slow scripted round loops its table; nothing left up counts as a miss |
| 16 | Gold, helmeted and friendly critters | Critter types from a table of rules | Type table, new tiles | Scripted runs check each type's rule |
| 17 | Bonks in a row raise a chain up to ×4 | A multiplier by repeated adding; resetting it | Chain counter | Scripted chains score ×1 to ×4; a whiff resets it |
| 18 | The best score is kept between games | Comparing decimal numbers digit by digit | High score | A lower score leaves it; a higher one replaces it |
| 19 | Five misses ends the game; Start plays again after a count-in | A flag for playing and finished | Finished flag, count-in | Scripted misses end play; Start resets all but the high score; nothing pops during the count-in |
| 20 | Tune rounds after rounds 2, 4 and 6 | One table drives both the pops and the notes | Tune tables | A scripted perfect tune scores the bonus and gives back a miss; the chain is unchanged after it; audio capture plays the tune |
| 21 | The finale critter ends round 8 | A critter with its own rules, built from more sprites at the hole positions | Finale tiles and table | Three scripted bonks end it; untouched hops count as misses; its fastest hop stays reachable; busiest capture shows no missing sprites |
| 22 | The win: a tune and a garden of dizzy critters | Ending a run | Win sequence | Scripted run to the finale reaches the win |
| 23 | Overtime runs until the fifth miss | Repeating tables, mirrored by a lookup and faster each pass; a score that stops at its top | Mirror table, overtime speed | Scripted overtime mirrors each pass, speeds up, and ends on the fifth miss; a score near 999,999 stops there. **Fulfils the finished-game promise.** |
| 24 | The finished game, right for European and Dendy-style consoles | Timing one frame at start-up to tell the regions apart; a catch-up update every fifth frame at 50 Hz; a pitch table per clock | Region check, catch-up, pitch tables | Round timings and tune lengths match within a frame a second in Emu198x's NTSC and PAL modes; notes match pitch in audio captures |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a bonk on every hole
  - every critter type
  - a whiff
  - a miss
  - a held button across a pop-up
  - a press on a peeking critter and on a dizzy one
  - a helmet knocked off and the critter left to duck
  - a press in a critter's last frame
  - two buttons pressed in the same frame, with and without a whiff among them
  - three critters up at once
  - a round slow enough to loop its table
  - critters still up when a round, a tune round and the finale end
  - the tenth bonk and a fifth miss in the same frame
- **Score:** chains at every step score the expected totals, and the digits roll over 9, 99, 999 and 9,999 correctly. The score stops at 999,999. The high score survives Start. Reset clears it, and the lessons say so.
- **Boundaries:**
  - The fifth miss ends the game.
  - The tenth bonk ends a round.
  - A tune round never ends the game.
  - The finale ends on its third bonk.
- **Retry:** after game over, Start clears everything except the high score. A scripted second game matches a first.
- **Sprite limits:** captures of the busiest moments, a full middle row and the finale, show no missing sprites.
- **Playtests:**
  - first with rounds 1–4, then with the whole game
  - checking that mashing scores far less than watching
  - checking that each critter type is readable at speed
  - checking that every tune can be played perfectly
  - checking that the finale is hard but reachable
- **Sound and timing:** checked by ear and from audio captures, not screenshots, in both NTSC and PAL modes.
- **Regions:** the region check is run in Emu198x's NTSC and PAL modes, and on real hardware where available. Its frame-length thresholds come from the NES timing syntheses in the family's reference library.
- **What would change this design:**
  - If mashing still pays after tuning, the whiff pause grows and friendly critters arrive earlier.
  - If six buttons are uncomfortable in the browser player, the layout drops to the D-pad's four holes, and B and A become tune-round buttons only.
- **Patterns to extract:** pips and digits drawn from an update queue during vertical blank, per-slot timers in frames, a chain multiplier, and pops driven by a tune.
