# Replace the Spectrum lineup

Status: agreed 2026-12-04; amended 2026-12-07 (decision 5), 2026-12-08 (decision 6) and 2026-12-09 (decision 7, which replaces decision 6). Steps 1 to 3 are done. Next: the owner's check of Meteor Storm's [layer map](../platforms/sinclair-zx-spectrum/games/meteor-storm/layers.md), then step 4, a rough prototype of Garage Door.

## Why

On 4 December 2026 the owner and Claude designed the Spectrum's four tracks again from nothing: Sinclair BASIC, Z80 assembly, NextBASIC and Z80N assembly. The design treated every current game, published or agreed, as if it didn't exist.

Each new game passed four tests:
- It starts from a premise, a situation and a role for the player, and can be described without naming an existing game.
- Two systems compete for the player's attention.
- Something changes over a session or a campaign.
- The Spectrum does something the game needs.

The set was then reworked for variety of tone, setting and players. A script checked every track against the [skill tree](../platforms/sinclair-zx-spectrum/curriculum.md). Every technique comes after the ones it builds on, none is taught twice, and the only gaps are the open techniques listed below.

The owner chose to replace the current lineup with these tracks, rather than run them alongside it or pick from them.

## What is replaced

Every Spectrum game, tool and demo in the tree:

- **Sinclair BASIC:** the fifteen published games, from Bright Spark to Night Patrol, and Signwriter. The [nine-game rewrite](2026-12-01-spectrum-basic-rewrite.md) is superseded.
- **Z80 assembly:** Meteor Storm and its [rebuild](2026-12-01-meteor-storm-rebuild.md), Jarful, Lamplight, Splash!, Allotment, Flooded complex, the beeper music editor, the enhanced sound production, the networked turn-based game and the Eight by One demo.
- **Spectrum Next:** the NextBASIC entry game and the scrolling route-planning game. Both are candidate slots that the new tracks fill.

## What stays

- **The skill tree's techniques and branches.** The new tracks were designed against them. A few new techniques are proposed below.
- **The course model and its pilot.** The agreed sprite course ("A sprite the Spectrum can show") becomes the asset course the first assembly game assumes, and "Animating a sprite" becomes its follow-on. The courses go on being built as planned. Only the games they feed change.
- **The opening modules.** Meet BASIC and Meet Assembly stay as the tracks' openings. Each is rewritten so that it sets up exactly what its track's first game needs.
- **Meet the Machine and the Sinclair BASIC reference lessons.**
- **The Next gate.** No Next brief is written until Next programs can be run and checked and primary sources for the hardware are in `reference/`.
- **Published games stay live until their replacements ship.** Each then retires with redirects by topic, as the [BASIC rewrite](2026-12-01-spectrum-basic-rewrite.md#redirects) agreed. Nothing leaves the site before a game replaces it.

## The new tracks

One line per production. Each game's full concept moves into its brief when that brief is written.

### Z80 assembly

The core path is the set of games the rest of the tree builds on. The tree chose eight of the nine core games. Sighting adds the Minds branch, so the core path reaches every branch that has a technique taught in it.

| # | Production | Path | Premise |
|---|---|---|---|
| 1 | Garage Door | core | A tennis ball against chalk targets on a garage door, with the house windows just above. |
| 2 | Starlings | core | A bird scarer drives a murmuration off a ripening field. |
| 3 | Outer Hull | core | Spacewalk repairs on a spinning station, with tethers you place yourself. |
| 4 | Firedamp | core | A mine rescue in first person, judging the gas by your lamp's flame. |
| 5 | Spoil | core | An archaeological dig against the road builders' deadline. |
| 6 | Salvage | Physics | A salvage tug cuts wrecks into pieces it can tow. |
| 7 | Tilt | Physics | Pinball in a back-room parlour, while the game is banned in your town. |
| 8 | Removals | Speed | Furniture carried through isometric rooms and packed into a van. |
| 9 | Sighting | core | A naturalist sketches creatures found nowhere else, on a young volcanic island. |
| 10 | Riposte | core | A seventeenth-century fencer runs a school and duels rivals. |
| 11 | Survey | Physics | A surveyor maps a wild valley by sighting summits. |
| 12 | Monsoon | Minds | Rival merchant houses trade by dhow on the monsoon winds, across two linked Spectrums. |
| 13 | Skyliner | Speed | An escort fighter guards a 1930s airship from sky pirates. |
| 14 | The Gryphon | Speed | The bouncer at an adventurers' tavern. |
| 15 | Alpine Post | Speed | A postbus on Swiss mountain passes. |
| 16 | Pothole | core | A caving club explores a cave system that is new on every trip. |
| 17 | Day Trippers | Minds | A guide herds alien tourists, in disguise, around Earth. |
| 18 | Free Trade | core, capstone | An eighteenth-century smuggler on a coast of linked screens. |

Also in the track:
- **Two Voices:** a beeper music editor, beside Tilt.
- **Clash:** a multicolour party demo.

Between the games are courses:
- **Machine courses:** fixed-point numbers, random numbers, the frame budget, the 128K, packing data, two machines, timing to the cycle, and tape.
- **Asset courses:** sprites, animation and beeper sound.
- **Design courses:** level design and readable opponents.

The branches are Physics, Speed, Minds, and Metal, which holds the timing course, the tape course and Clash. Each branch starts from the core path, and none needs another branch.

Techniques left open: filled 3D, the two-word parser, line clears and sampled sound.

### Sinclair BASIC

| # | Production | Premise |
|---|---|---|
| 1 | Jam Jar | A jam jar of firefly light, filled before dark so a little sister scared of the dark can sleep. Replaces Hoard (decision 5). |
| 2 | Two Moons | A settler gathers crystal shells on tidal flats that two moons pull at once. |
| 3 | Wire | Two telegraph companies race to wire up towns. For two players. |
| — | Graph Paper | A character and loading-screen designer, used for the art from Snow Day on. |
| 4 | Snow Day | A turn-based snowball battle between two school gangs. |
| 5 | Gully | Captaining a street cricket side through a Mumbai summer holiday. |
| 6 | Stop Press | A hand compositor sets falling type before the presses roll. |
| 7 | Lamplighter | Lighting a district's gas lamps before dark, while urchins blow them out. |
| 8 | Fete | A village fete for up to four players: running stalls and competing in events. |
| 9 | Tafl | A Norse siege board game, played through a saga against rival jarls. |
| 10 | Tea Race | A text adventure aboard a tea clipper racing home from China. |
| 11 | Great Fire | A city's fire chief, inspired by London in 1666. Needs the 128K. |
| 12 | Changes | Learning to ring church bells. Uses the 128K's AY chip. |
| 13 | Ten Lines | A first game rebuilt in ten lines, as today's ten-line competitions require. Was Hoard; which game it rebuilds is open (decision 5). |
| 14 | The Exchange | Capstone: a night switchboard operator in 1952 overhears a plot. Needs the 128K. |

Between the games are courses:
- **Asset courses:** characters and sound effects.
- **Machine courses:** keeping data, colour as data, reading the keyboard, BASIC at speed, and the 128K.
- **Design courses:** fair play, opponents, and words on screen.

All of the tree's Sinclair BASIC techniques are taught except two: rotating vector art, and calling machine code, which is left out on purpose. Graph Paper's closing chapter saves to an SD card on a DivMMC or a Next.

### NextBASIC and Z80N assembly

**NextBASIC** has four games and a tool:
- Hoard, a Next edition (open: Hoard left the classic track under decision 5)
- Overdue: apprentice wizards clearing an enchanted library, for two to four players
- Sketchbook, a mouse paint, palette and sprite tool
- River: you are a river, in a god game
- The Exchange, a Next edition, as the capstone

**Z80N assembly** has five games:
- Thaw: racing on a frozen lake whose cracks last from lap to lap
- Rooftops: a messenger crossing 1900s Paris by rooftop
- Skyliner, a Next edition
- Lost Property: a railway lost-property clerk, in a mouse-driven adventure
- Free Trade, a Next edition, as the capstone

Together they teach every Next technique in the tree. A Next edition shares a premise with a classic game, but it's a complete game of its own and needs nothing from the classic version.

### Proposed for the tree

These techniques aren't in the tree yet, and the new tracks teach them:
- reading keyboard rows with `IN`
- AY sound through `OUT` from BASIC
- the 128K RAM disk
- timing with `FRAMES`
- a typed-command parser and lookahead in BASIC
- reading the mouse

## Decisions

1. **Replace the lineup.** *Agreed 2026-12-04.*
2. **Published games stay until replaced.** Agreed already for the BASIC rewrite, and carried over.
3. **The first games are Garage Door, then Hoard.** *Agreed 2026-12-04.*
   - They begin the two classic tracks, so the replacement shows first where learners arrive.
   - Garage Door is the root of the assembly tree: 17 productions build on what it teaches. Every later BASIC game builds on Hoard's loop.
   - Both are small, so a full game at the new bar can be proved quickly.
   - Garage Door goes first because the agreed sprite course already feeds it. It replaces Meteor Storm as the first assembly game, and Hoard replaces Bright Spark as the first BASIC game.
4. **A replaced game can come back.** *Agreed 2026-12-04.* Meteor Storm in particular may still be a good game. A replaced game can return later on its merits, judged against the four tests like any new concept, and placed where the tree allows.

5. **Jam Jar replaces Hoard as the first BASIC game.** *Decided by the owner 2026-12-07*, amending decision 3 for the BASIC track. Garage Door remained the first assembly game until decision 6.
   - Jam Jar recovers ideas from the superseded Jarful in Sinclair BASIC. Its [prototype](../platforms/sinclair-zx-spectrum/games/jam-jar/prototype.md) was revised twice after native play and accepted: "This plays well enough"; the owner reached night 6.
   - Hoard was then [prototyped](../platforms/sinclair-zx-spectrum/games/hoard/prototype.md) to the same standard so the two could be compared by play. After native play the owner judged that it "just isn't a good game. Jam Jar is better." Hoard leaves the classic BASIC track; like any replaced game it can return on its merits.
   - Its [brief](../platforms/sinclair-zx-spectrum/games/jam-jar/brief.md) was agreed by the owner on 2026-12-08, after two design stress passes and native play of prototype 3d: "Let's keep this one."
   - It came out of a fresh design for Meet BASIC ([proposal](../platforms/sinclair-zx-spectrum/basic/meet-basic-fresh.md), not yet agreed), which sets up Jam Jar as the first game.
   - **Open:** where Hoard's four tree techniques go (BASIC game loop, keyboard polling, map collision, and score and retry); which game Ten Lines rebuilds; whether the NextBASIC track keeps a Hoard Next edition; and the tree's dependency check, which must be rerun once those are settled.

6. **Orchard replaces Garage Door as the first assembly game.** *Replaced by decision 7 on 2026-12-09.* *Decided by the owner 2026-12-08*, amending decision 3 for the assembly track. Decision 5, on the BASIC track's first game, is recorded separately.
   - Garage Door proved too large to come first: its brief has a seven-day week, a cat and dusk, assumes a sound course that is still a proposal, and takes over the frame interrupt. It stays on the core path and follows Orchard.
   - Orchard reuses the design the NES track agreed on 1 December 2026, cut down to what a first game needs. Its [brief](../platforms/sinclair-zx-spectrum/games/orchard/brief.md) is a proposal.
   - Orchard needs only Meet Assembly and the sprite course, and teaches pixel sprites and collision, which Garage Door no longer introduces. Between them they are the root of the assembly tree.
   - Meet Assembly is revised to lead into Orchard, not rewritten.

7. **Meteor Storm returns as the first assembly game, built in layers. Orchard is dropped.** *Decided by the owner 2026-12-09*, replacing decision 6 and using decision 4.
   - Orchard's brief went through three drafts and three stress passes without making "when to bank" a real choice. The owner then played a [prototype](../platforms/sinclair-zx-spectrum/games/orchard/prototype.md) of its second round: "the bigger problem here is that the game just isn't very interesting". It leaves the Spectrum track. The NES track's Orchard is a different, fuller design and is not affected.
   - Meteor Storm was accepted after native play and is still published. The owner had leaned towards retiring it "only because there was a lot to learn before it became practical": its first meteor arrives in the ninth lesson.
   - The answer is to layer it. The groundwork moves into short courses that each end with something on screen, and the game is built in layers that are each a small finished game. The [layer map](../platforms/sinclair-zx-spectrum/games/meteor-storm/layers.md) is a proposal for the owner to check.
   - Decision 4 says a returning game is judged against the four tests. The layer map sets out the case; the owner's check of it is that judgement.
   - **Garage Door is unproven.** The owner, 2026-12-09: it "has not yet proven its worth". Its brief stays agreed for now, but it keeps its place only if a prototype is played and liked.
   - **A rough prototype comes before a brief.** An hour's play of Orchard settled what three stress passes could not. Step 4 below changes to match.
   - **Settled on 2026-12-09:** the owner approved a new look by playing a prototype of it, with rocks in three sizes that each have their own hit box, and 10 points for each rock passed. The frame clock is taught after layer 1. Layer 5 keeps beeper effects. The first slice stops at layer 4.
   - **Open:** where the layers teach the new look; and how the tree splits Meteor Storm's one production into courses and layers, with which techniques.

## Work, in order

Good games first: each game's play is prototyped and played natively before its lessons are designed.

1. **Agree this plan.** Done 2026-12-04.
2. **Record the replacement.** Done 2026-12-04 (docs#385).
   - Rewrite the Spectrum passages of `PROJECT.md`.
   - Mark the superseded plans and briefs as superseded, each with a status line pointing here.
   - Replace the tree's productions. Published ones stay published and are marked as retiring. New ones are proposals.
   - *Verify:* `scripts/skill_tree.py --write` passes, the dependency check passes for every track, and no current document still calls a replaced production agreed.
3. **Garage Door's brief**, to the [game-brief guidance](../specifications/brief.md), then a design stress pass and the owner's agreement. Done 2026-12-04: two stress passes, and the [brief](../platforms/sinclair-zx-spectrum/games/garage-door/brief.md) agreed for now.
4. **Garage Door's prototype**, in code-samples, built with Asm198x. Since decision 7 this is a rough prototype to judge the play, and it comes before any more work on the brief.
   - *Verify:* scripted Emu198x runs reach its win and loss states, and the owner accepts it after native play.
5. **The first BASIC game's brief, stress pass and prototype**, the same way. Prototypes of Jam Jar and Hoard were played on 2026-12-07 and Jam Jar chosen (decision 5); its brief and stress pass remain.
   - *Verify:* the listing matches what the Spectrum's `LIST` prints, round-tripped by Build198x, and contains only taught code.
6. **Meet Assembly and Meet BASIC rewrite briefs.** Each sets up exactly what its track's first game needs.
7. **Lessons, publication and redirects**, one game at a time.
   - *Verify:* `npm run check:release` passes in the website, and every retired address resolves.
8. **The remaining games** follow the core path first, then the branches.

## Risks

- **Losing loved material.** Sixteen published games and their lessons, including Meteor Storm's 36 lessons, will retire. Each needs a redirect and a replacement in place before it goes.
- **Scope.** The classic tracks hold 32 games, plus tools, a demo and courses. The core path and one game at a time keep the work bounded.
- **The course pilot is mid-build.** The sprite course must keep feeding a game the track has. Garage Door going first keeps it fed.
- **Concepts aren't proven.** Every premise still needs its central decisions playtested. A game that fails in play is reworked or cut, and the tree check is rerun.
