# Meteor Storm — layer map

**Status:** Proposal, 9 December 2026, for the owner to check. Under decision 7 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md) Meteor Storm returns as the first Spectrum assembly game, built in layers. This page says what the layers are. The owner approved the game's new look and scoring by playing a [prototype](https://github.com/code198x/code-samples/tree/main/sinclair-zx-spectrum/assembly/meteor-storm/art-prototype) on 9 December 2026; the section [Where the new look is taught](#where-the-new-look-is-taught) is my proposal for fitting it into the layers. No lesson or checked program has changed yet.

## The problem it answers

Meteor Storm is published, with 36 units, and the owner accepted the game after native play. The owner leaned towards retiring it "only because there was a lot to learn before it became practical". The unit list bears that out:

- Units 1 to 8 are groundwork: byte shifts, pixel addresses, an interrupt and a frame clock.
- The first meteor arrives in unit 9, and the first hit in unit 10.
- One production introduces seven techniques.

## The shape

Move the groundwork into two short courses that each end with something on screen. Then build the game in layers. Each layer ends with a small finished game, so a reader can stop after any of them.

This follows the [charter](../../../../PROJECT.md#what-makes-a-finished-game): courses teach machinery, and a showcase game is built gradually.

| Step | Kind | Today's units | Technique | Ends with |
|---|---|---|---|---|
| [Meet Assembly](../../assembly/meet-assembly.md), revised | Teaching | — | Registers, screen bytes, keys, the ROM's frame clock | A shape moving on O and P |
| [A sprite the Spectrum can show](../../courses/sprites/brief.md) | Asset course | — | Sprite bytes | The ship's bytes |
| A sprite at any pixel | New course | 1–5 | `pixel-sprites` | The ship gliding a pixel at a time across a field of stars |
| **Layer 1: Dodge** | Game | 9–11, reworked | `collision` | One rock to dodge, with a win and a loss |
| Your own frame clock | New course | 6–8 | `frame-clock` | The same game, paced by its own clock |
| **Layer 2: Storm** | Game | 12–15, and two more | `object-pools` | A storm of rocks in three sizes, a track that shows how far you are, and no score yet |
| **Layer 3: Score and the clock** | Game | 16–19, and two more | Scores in digits | Points for every rock passed, stars to collect and a time to beat, in our own letters and a framed panel |
| **Layer 4: Boost and records** | Game | 20–23 | `drawing-budgets` | The game the owner approved by play |
| **Layer 5: Sound** | Game | 24–27 | `beeper-effects` | Every event heard, and the ship breaking apart |
| **Layer 6: Voyage** | Game | 28–33 | — | Storms chained into a journey that gets harder |
| **Layer 7: Finish** | Game | 34–36 | `loading-screen` | A title that plays itself, a loading screen, a tape to share |

A reader meets something to dodge after five groundwork units, where today it takes eight. Layers 1 to 4 build the game the owner approved. Layers 5 to 7 are today's later units, in their present order.

## Where the new look is taught

The approved prototype added nine things to the finished layer-4 game. Each goes where the reader first has what it needs, so most fold into a unit that exists. Four need a unit of their own.

| Piece | Where | Why there | Cost |
|---|---|---|---|
| Starfield | Sprite course, units 3 and 5 | Unit 3 finds a pixel's address, and a star is the first use of it. Unit 5 draws by flipping pixels, and a star that survives the ship passing shows why. | Folds in |
| Rocks in three sizes, each with its own hit box | Layer 2, new unit after 14 | Sizes need a kind in each object's record (unit 12) and in the course table (unit 14). | **New unit** |
| The progress track | Layer 2, unit 14 | A storm with an end needs a way to see the end coming. It also gives layer 2 something on screen besides rocks. | Folds in |
| Colour bands | Layer 2, new closing unit | Bands are attribute painting, which Meet Assembly teaches. Today they arrive in layer 6. | **Moved forward** from layer 6 |
| Points for each rock passed | Layer 3, unit 16 | The simplest scoring event is a rock leaving the screen. It comes before stars, so the score exists before there is something to collect. | Reworks units 16 and 17 |
| Our own font | Layer 3, new unit opening the layer | Layer 3 is where the screen fills with readings, so the letters start to matter. Layer 1 stays three units. The owner said on 9 December 2026 that the font could move or take its own unit. | **New unit** |
| The framed panel | Layer 3, new unit after 19 | Its three readings are score, time and, from layer 4, speed. It is attribute colour and ruled lines. | **New unit** |
| The boost flame | Layer 4, unit 20 | A second ship picture, and the rule that you erase with the picture you drew. | Folds in |
| The title's large name, and no key strip | Layer 4, unit 23 | Unit 23 already lays out the title's instructions. | Folds in |

That makes the first slice 27 units, where today the same ground takes 23: eight in the two courses, three in layer 1, six in layer 2, six in layer 3 and four in layer 4.

Three consequences:

- **Every checked program changes.** The look starts in the sprite course, so all 23 programs for the slice are rebuilt and checked again, and four are new.
- **The course is dealt again.** Each rock gets a size from a fixed seed, as the prototype does, and the safe route is found again with each size's hit box.
- **The slice is built beside the published units.** The owner decided on 9 December 2026 to build beside and replace once we are done. The 36 published units stay live and untouched until then, so no reader sees the game change look between layers. Layers 5 to 7 take the new look before the replacement.

## What the slice feeds

The owner asked on 9 December 2026 that the techniques the slice teaches also reach the Vault and the Pattern Library, and anywhere else on the site they belong. The charter gives each a job: a lesson is where a reader first learns a technique, a Pattern Library entry is where they look up an implementation to adapt, and a Vault entry surveys the approaches and their history.

Much of it exists. The Vault's [collision detection](https://code198x.com/vault/techniques/collision-detection) entry already compares bounding boxes, circles, pixel-perfect tests and each machine's hardware collision. So the work is three things: link each unit to its entries, link the entries back to the unit, and fill the gaps.

This table matches by entry name only. I have not yet read each entry against the game's code.

| The slice teaches | Vault | Pattern Library (Spectrum assembly) | Gap |
|---|---|---|---|
| Pixel addresses | Screen memory | Bitmap addressing | — |
| Pre-shifted sprites, drawn by flipping pixels | Sprites | Pre-shifted sprites; Sprite lifecycle; Masked sprites | Whether flip-drawing has its own entry, set against masking |
| A private interrupt and frame clock | Vsync; Game loop | Game loop on HALT | **Your own interrupt on the Spectrum** |
| A hit against a near miss | Collision detection; Hitboxes | Rectangle overlap; Pixel-mask collision | **A hit box for each kind of object, from a table** |
| Object records and a pool | Object pooling | Object pool; Sprite lifecycle | — |
| A course as data | — | Spawn timeline | — |
| Score and time in digits | — | Decimal format; Score counter; Numeric display | Elapsed time in seconds and hundredths |
| Draw once, update twice | Frameskipping and interpolation | Profile a routine | **A fixed update rate with one draw** |
| Best time and score | — | High-score insertion | — |
| A starfield | — | — | **Starfield** |
| Colour bands | Attribute-aware design; Colour clash | Attribute writing; Attribute clash | **Colour by position** |
| Our own font, and a large name | UDG | Bitmap text; Character printing; Custom glyphs (cross-platform) | — |
| A panel and a progress track | — | — | **Status panel and progress bar** |

Each gap is a candidate, not a commitment. A Pattern Library entry needs the evidence its [specification](../../../../specifications/pattern-library.md) asks for.

For "elsewhere on the site", I see two places. Each unit's close should link to its Vault and Pattern Library entries. And a technique with several approaches, as collision has, should have one page a reader reaches from any of them. The Vault's entry is that page for collision today. Whether the site needs something more than the Vault entry for this is the owner's call.

## What already exists

- All 36 units are published.
- Twenty-three checked programs cover units 1 to 23, one for each stage, each a complete program holding only the systems taught so far. The [checkpoint record](checkpoints.md) lists them.
- The accepted [prototype](prototype.md) is the end of layer 4.

Before the new look, the work was regrouping. With it, every program in the slice is rebuilt, though each lesson's subject stays the same.

## What is new work

- **An ending for each layer.** Today's units run on without a pause. Each layer needs a close that makes its game feel finished: a result, a way to play again and its "Make it yours" ideas. I have not checked each stage's program against that, and some may already have it.
- **An opening for each layer** that says what the reader has and what comes next, so a reader can arrive at a layer directly.
- **Layer 1 on the ROM's clock.** The owner agreed on 9 December 2026 to teach the frame clock after layer 1. The three programs for units 9 to 11 are reworked to pace themselves with the clock Meet Assembly teaches, and the clock course then gives the reader's own game its own interrupt.
- **Meteors in three sizes,** each with its own hit box, as the owner decided on 9 December 2026. The prototype deals a size to each rock of the existing course, and the owner approved it by play. I propose layer 2 teaches it.
- **Points for progress.** Every rock that falls past the ship scores 10, so a lost flight scores for how far it got. The owner agreed this on 9 December 2026 and approved it by play. Rock points stay flat under boost: the layer-4 score is one byte, and a boosted flight already reaches 2,000 of its 2,550.
- **The two courses' frames.** Units 1 to 5 and 6 to 8 become courses under the [course specification](../../../../specifications/course.md), with checked stages.
- **Addresses.** Every published unit address must still resolve after the regrouping.
- **The tree.** One production becomes two courses and seven layers.

## The four tests

Decision 4 of the lineup plan says a returning game is judged against the four tests like any new concept. The case:

| Test | Meteor Storm |
|---|---|
| A premise, described without naming another game | Pilot a small ship through a meteor storm to clear space |
| Two systems compete for the player's attention | Dodging against collecting stars, and boost, which trades reaction time for score |
| Something changes over a session | The storm builds to a final passage; from layer 6 the storms chain and harden |
| The Spectrum does something the game needs | Pixel movement, which the machine has no hardware for and the program must do itself |

This is my reading. The judgement is the owner's.

## Open questions

- **Does the prototype's check prove enough?** It proves a safe route exists. It does not prove each hit box matches its picture. The slice's checks should fly a near miss and a graze for each size.
- **The look.** A visual review on 1 December 2026 found an empty black playfield, an unframed status area, a plain font and one small meteor shape. The owner chose on 9 December 2026 to give the 48K game an art pass. The owner approved the [art board](art-board/README.md), and then a playable prototype of it, on 9 December 2026. [Where the new look is taught](#where-the-new-look-is-taught) proposes a place for each piece. The owner has not yet agreed it.
- **Sound: settled on 9 December 2026.** Layer 5 keeps beeper effects, taught inside the game. The proposed Beeper Sounds course narrows to the title tune.
- **The first slice: settled on 9 December 2026.** It stops at layer 4, the game the owner accepted. Layers 5 to 7 stay published as they are until the slice has been read.
- **Garage Door.** It followed the first game and claimed the frame clock, drawing budgets and a loading screen, which Meteor Storm teaches. The owner said on 9 December 2026 that it has not yet proven its worth. Its place waits on a played prototype.
- **Starlings.** It was to introduce object pools, which layer 2 teaches. It keeps formations and fixed-point motion.
