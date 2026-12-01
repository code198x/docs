# Rebuild Flock: a herding game with an Amiga-class look

Status: in discussion. Decision 1 is agreed; the rest are open and are settled one at a time with the owner.

## Why

Flock is the Amiga assembly course's first game. A visual review on 1 December 2026 found two problems:

- **The look is far below the machine.** The playfield is 2 bitplanes (4 colours, `flock.asm:1582`) in flat horizontal bands, with small sprites. It reads as an early console game, not an Amiga game. The assembly bar is to go as far as the machine reasonably allows.
- **It reads as *Frogger*.** Five pens along the top, a stream, a road and a safe verge give *Frogger*'s layout, and the brief names *Frogger* as its ancestor. The core action, timing gaps to cross horizontal lanes, produces that layout however the scene is redrawn. It also repeats Quickstep's action on the Spectrum, against the charter's preference for distinct games.

The [July 2026 design review](../platforms/commodore-amiga/games/flock/design-stress-2026-07-05.md) also found that the river, Arc 2's main mechanic, can be skipped entirely by crossing on the footbridge and walking along the hedge row.

The owner has chosen to move away from the *Frogger* layout and to change the core action. Every lesson will be rewritten.

## Fixed by Flock's place in the course

These come from Flock's role as the first Amiga game and aren't reopened by the rebuild:

- **Teaching role:** hardware sprites (define, position, steer, animate) and hardware collision, before the Blitter, which is the next game's subject.
- **A static background** set up once: no Blitter and no scrolling.
- **OCS on an A500**, joystick control.

## Decisions

1. **Core action.** *Agreed 2026-12-01:* Flock becomes a **herding game**. The player is the sheepdog. Sheep move away from the dog, and the player drives the flock through gates into the fold, around dry-stone walls, past a stream and away from a fox. The view is top-down over an irregular field, not horizontal bands. This changes the action, not only the art, so the game no longer reads as *Frogger* and no longer duplicates Quickstep. Herding has period precedent without one dominant look, for example *One Man and His Droid* (Mastertronic, 1985).
2. **How a level is won and lost.** *Agreed 2026-12-01:* pen at least a set number of the flock, the field's quota, before the clock runs out. A sheep lost to the fox or the stream is gone for that field. Missing the quota or the clock costs one of three tries, and the game ends when they run out. Each sheep penned beyond the quota, and the time left, add to the score. Both kinds of loss can be forced, so scripted runs can prove them.
3. **How the sheep behave.** *Agreed 2026-12-01:* flee and flock. Each sheep moves away from the dog when it's within a radius, faster the closer the dog is. Sheep also drift towards the flock's centre and keep a little apart, so the flock moves as a group, and a careless dog can split it. When nothing disturbs them, sheep graze with a deterministic drift, so scripted runs repeat exactly. The rules arrive a unit at a time, with links to the Craft's Game AI and Maths for Games modules.
4. **What hardware collision does,** and what a map of the field does instead. *Agreed 2026-12-01:* the map moves things and hardware collision reports events. The reason is in the hardware: `CLXDAT` reports collisions per sprite pair (0+1, 2+3, 4+5, 6+7), can't say which sprite in a pair hit, and reports an overlap only after it has happened (*Amiga Hardware Reference Manual*, Appendix A, `CLXCON` and `CLXDAT`). A sheep must stop *before* it walks into a wall, so movement checks a map of the field: cells for wall, gate, stream and fold. Hardware collision catches the events: the fox reaching a pair of sheep, and a pair touching water through `CLXCON`'s bitplane match. A short software check then names which sheep in the pair it was. The water match makes the palette a lesson: every water colour must share a bit pattern. The course teaches both methods and why each fits its job.
5. **The cast and the sprite budget.** *Agreed 2026-12-01:* a fox, the dog and six sheep, using all 8 hardware sprites at 3 colours each, with no sprite reuse. Six sheep are enough to flock, to split, and to lose a few against a quota.

   | Sprite | Actor | Collision |
   |---|---|---|
   | 0 | Fox | on its own (`ENSP1` clear) |
   | 1 | Dog | none: the sheep react to its distance, not to contact |
   | 2, 3 | Sheep 1 and 2 | one pair (`ENSP3` set) |
   | 4, 5 | Sheep 3 and 4 | one pair (`ENSP5` set) |
   | 6, 7 | Sheep 5 and 6 | one pair (`ENSP7` set) |

   Each pair shares three colour registers (`COLOR17`–`19` for sprites 0 and 1, and so on), so the dog and the fox share a palette, as does each pair of sheep. The art must work inside that. A black sheep comes as a pair, or from a Copper colour change on the lines it occupies.
6. **Graphics.** *Agreed 2026-12-01:*
   - **A 16-colour background:** 4 low-res bitplanes, a static picture set up once. It keeps `COLOR00`–`15` to itself, and the sprites keep `COLOR16`–`31`. With 5 planes the background's upper 16 colours would be the sprite palettes, a trade too hard for a first Amiga game. Copper colour changes can stretch the palette further.
   - **The palette carries the collision rule:** every water colour shares one bit pattern, so `CLXCON` can match it (decision 4).
   - **The lessons supply the art,** as for Dash: PNG sources plus converted bitplane, sprite and palette data, so every learner reaches a game that looks finished. The lessons explain how the art was made and converted and how to swap in your own, and one early unit still writes a sprite's bytes by hand.
   - **Conversion uses Build198x `image`.** It already writes Amiga IFF/ILBM screens. Hardware sprites (two bitplanes in the control-word layout, per-pair palettes) need a new target, filed as a Build198x issue before any lesson depends on it.
7. **Fields.** *Agreed 2026-12-01:* six single-screen fields, each adding one idea, then combining them:
   1. an open field and the fold
   2. dry-stone walls to steer the flock round
   3. a narrow gate
   4. the stream, with a ford or a bridge
   5. the fox
   6. everything together

   Quotas and clocks tighten as the fields go on. The course closes with a **design-your-own-field** unit: learners draw a small PNG with one pixel per map cell and one colour per cell type (grass, wall, gate, water, fold). Build198x converts it to field data, and they herd sheep in the field they made.

   This has a consequence for the art. A learner's field has no hand-painted picture, so the game must build each background from its map at the start of the field, copying cell graphics into the bitplanes with the CPU (no Blitter). The supplied fields are built the same way, which also saves memory: six full 16-colour screens would be about 240 KB. Step 3 must show that a cell-built field still looks like a place, not a grid, using cell variants and placed details.
8. **Sound.** *Agreed 2026-12-01:* sampled effects, with music as tones. Short samples give the bark, the baa, the fox and the splash: the Amiga's signature sound, and simple to play, since Paula only needs the data's address, its length and a period. The title and fold-filled jingles stay as synthesised tones. Sampled music instruments remain a later game's subject. Every sample is our own recording or clearly licensed, with its provenance kept beside the source.
9. **Region.** *Agreed 2026-12-01:* detect and adapt. At start-up the game counts the lines in a frame (312 on PAL, 262 on NTSC) and picks speed, clock and sound-period tables to match, so both play the same. Play fits in 200 lines so it works on NTSC; the extra PAL lines hold the status bar and border. A faster check through `VPOSR`'s chip-ID bits counts only if a primary source confirms it on every OCS Agnus. Earlier listings target PAL, the A500's usual configuration in Emu198x, and the unit after the clock teaches detection, as in Dash.
10. **Unit addresses:** where each of today's 18 units redirects. Open.

## Carried over from the July design review

- **F-river, a mechanic you can skip.** The rebuild must make every hazard's route part of play. A level design stress test runs before lessons are written.
- **No loss script.** Flock shipped without capture scripts for its loss path. The rebuild ships scripted runs for winning and for each way of losing.
