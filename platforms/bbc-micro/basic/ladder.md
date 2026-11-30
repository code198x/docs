# BBC Micro BASIC — technique ladder

**Status:** Proposal. The owner has chosen the BBC Micro as the next new
system to propose a track for. The sequence below is not agreed: under the
[content factory's track line](../../../plans/2026-11-06-content-factory.md),
the owner agrees a track's sequence before any brief or lesson work. Rungs are
then agreed one at a time, and an agreed rung may gain a
[brief](../../../specifications/brief.md). Genres and titles are suggestions,
not commissioned games. Per the [charter](../../../PROJECT.md#public-presentation-and-publishing),
nothing here appears on the site until it is agreed. What the family can
build, run and publish for the BBC today is recorded separately in
[support surface](../support-surface.md); no rung can start before those gaps close.

## Why the BBC Micro, and why BASIC

[Wider systems enter through a concrete teaching purpose](../../../PROJECT.md#scope-across-systems).
The BBC Micro's purpose here is its BASIC, which teaches things the four live
tracks cannot:

- **Structured BASIC.** Named procedures and functions (`DEF PROC`, `DEF FN`),
  `LOCAL` variables, `REPEAT…UNTIL` and integer variables (`A%`). Spectrum and
  C64 BASIC reach structure only through `GO SUB` and line numbers.
- **An assembler inside BASIC.** Assembly language sits between `[` and `]`
  inside a BASIC program. A reader can replace one slow procedure with machine
  code without leaving the language. That is the
  [bounded machine-code helper](../../sinclair-zx-spectrum/basic/performance-revisits.md)
  idea, built into the machine.
- **The MOS as a contract.** `VDU`, `*FX`/`OSBYTE`, `OSWORD`, `SOUND` and
  `ENVELOPE` are documented operating-system services rather than `POKE`
  addresses. The [game-loop record](../../../guides/game-loops.md) already
  treats MOS ownership as the BBC contrast to direct hardware ownership.
- **Screen modes as a memory budget.** Eight modes trade resolution and colour
  against RAM. MODE 7 teletext costs about 1K; MODE 2 costs about 20K (to verify
  exact figures against the User Guide). A program's mode choice decides how
  much program it can have.

## How to read it

The track [ladders up](../../../PROJECT.md#entry-and-progression): each rung
teaches the next technique a reader is ready for, through a production that
needs it. There are no fixed counts. Most readers stop somewhere on the
ladder; each production stands on its own. The capstone gathers the track.

Every rung is a [finished production, not a tech demo](../../../PROJECT.md#entry-and-progression):
a full game or, where one fits, a finished tool. BASIC games meet
[early-release polish](../../../PROJECT.md#what-makes-a-finished-game) (1982 to
1983 for this machine), not late-1980s polish. The one exception is rung 0, an
introduction in the shape of the published Spectrum and C64 on-ramps.

**Distinct** records the nearest existing game or retained proposal, checked
against every module catalogue in `website/src/content/modules/` and the
[Spectrum assembly track](../../sinclair-zx-spectrum/assembly/track.md) on
29 November 2026. **Evidence** records family material that already supports
the rung; "to verify" marks claims not yet checked against a primary source or
a native run.

## The ladder

| Rung | Production | Genre | New technique | Distinct from | Evidence |
|---|---|---|---|---|---|
| 0 | *Meet BBC BASIC* | exercises | Immediate mode, then programs; `PROC`/`FN`, `LOCAL`, `REPEAT…UNTIL`, integer variables; `MODE`, `VDU`, `GET`/`INKEY` | Meet BASIC (Spectrum) and Meet C64 BASIC teach unstructured BASIC | BBC BASIC input and framework patterns exist (line-numbered) |
| 1 | **Fairway** | golf | Graphics coordinates and `MOVE`/`DRAW`/`PLOT`; a trajectory from angle, power and wind with `SIN`/`COS`; physics in `FN` | No golf anywhere; Volley and Touchdown are real-time, Fairway is turn-based aim-and-commit | [aimed-projectile](https://github.com/code198x/website/blob/main/src/content/patterns/bbc-micro/basic/physics/aimed-projectile.mdx) pattern (to verify fit) |
| 2 | **Tideline** | fishing | Real-time animation over a scene with `GCOL` exclusive-or plotting and user-defined characters (`VDU 23`); frame pacing with `*FX19`; several keys at once with negative `INKEY` | No fishing; Bright Spark and Volley are real-time but redraw on a plain background | [MOS game loop](https://github.com/code198x/website/blob/main/src/content/patterns/bbc-micro/assembly/framework/mos-game-loop.mdx) (assembly); `INKEY` scanning to verify |
| 3 | **Chime Box** | tool: tune and effect maker | `SOUND` and `ENVELOPE`, and how they map to `OSWORD` calls (to verify); a documented file format written and read with `OPENOUT`/`BPUT#`/`OPENIN`/`BGET#` | No track has a tool; C64 SID Symphony and Soundsmith are games | [logical-envelope](https://github.com/code198x/website/blob/main/src/content/patterns/bbc-micro/basic/audio/logical-envelope.mdx) pattern is a logical model, not the MOS `ENVELOPE` |
| 4 | **Signalman** | real-time railway signalling | MODE 7 teletext: control codes that occupy screen cells, block graphics, a 1K screen that frees memory for simulation; many trains served by an event queue; Chime Box's chimes and warnings | Yearfall is turn-based settlement management; no signalling or dispatch game anywhere | [event-queue](https://github.com/code198x/website/blob/main/src/content/patterns/bbc-micro/basic/framework/event-queue.mdx) pattern; teletext to verify |
| 5 | **Piste** | downhill slalom | The inline assembler: `[ OPT ]`, `P%`, two-pass assembly, `CALL` and `USR`, passing values through `A%`/`X%`/`Y%`. One routine (drawing each new slope row) replaces one profiled `PROC` | No skiing or slalom; scrolling shooters and racers scroll for other reasons | Asm198x 6502 support exists; hardware-scroll approach to verify |
| 6 | **Lookout** (capstone) | first-person fire-watch | 3D view of a wireframe landscape: basis axes, rotation matrices and perspective projection from [Maths for Games](../../../specifications/maths-for-games.md#matrices-coordinate-spaces-and-3d); bearings to triangulate a fire; dispatching crews in real time; an assembler line drawer and two alternating screen buffers | Spectrum rung 18 proposes filled 3D combat; Elite is space trading and combat. Lookout is observation and dispatch: no shooting | [Elite study](../../../studies/elite/study.md) for period context; double-buffering by CRTC start address to verify |

### Why this order

1. **Meet BBC BASIC** gives the vocabulary every later rung assumes. It should
   teach procedures from the start rather than retrofitting structure later.
2. **Fairway** is turn-based, so a reader can draw, aim and compute without
   any timing. Trigonometry arrives where a picture explains it.
3. **Tideline** adds time: things move while the player acts. Exclusive-or
   plotting is the BBC's answer to drawing without hardware sprites. Casting
   reuses Fairway's trajectory, so only the real-time part is new.
4. **Chime Box** needs menus and real-time key handling (from Tideline) but
   no new graphics. Its saved files give rungs 4 to 6 sound without each game
   reinventing it, as the [charter asks of tools](../../../PROJECT.md#what-makes-a-finished-tool).
5. **Signalman** changes the display model completely. MODE 7 frees memory
   for the largest simulation yet. It is the first rung where many things
   happen at once, so it introduces the event queue.
6. **Piste** is the first rung BASIC cannot carry at full speed. The reader
   measures it, then replaces one procedure with assembly. Everything else
   stays in BASIC.
7. **Lookout** gathers the track: structured BASIC, trigonometry, real-time
   input, Chime Box sound, an event queue for fires and crews, and assembly
   where it pays.

Each rung introduces the techniques its game needs; within it,
[a unit introduces one new idea](../../../PROJECT.md#entry-and-progression).

## Genre coverage

The ladder covers golf, fishing, a music tool, real-time management, skiing
and first-person 3D observation. None of these is placed in any current track
or on the Spectrum assembly ladder. Bat-and-ball, maze chase, shooters,
platformers, falling blocks and racers are left out on purpose: each already
appears in several tracks.

## Branches beyond the ladder

Branches start after the capstone. Each is its own direction, not a rung.

- **Econet.** Classroom networks linked BBC Micros. A turn-based game for two
  or more stations has a real reason to send small messages. Emulator support
  is unknown (to verify).
- **The second processor.** The Tube lets BASIC run on a 6502 second processor
  while the host machine handles input and output. This is the charter's
  [expansion case](../../../PROJECT.md#hardware-configurations-and-cross-development):
  what moves to the other side of the Tube, and what bottleneck remains.
- **Sideways ROMs.** Package a finished tool, such as Chime Box, as a sideways
  ROM with its own star command. The tool becomes part of the machine.
- **Speech.** The optional speech upgrade (to verify its model and its
  emulation) adds spoken output to Signalman or Lookout.
- **Relatives.** The BBC Master's shadow RAM removes the screen-memory
  squeeze. A short revisit could show what Lookout gains. The Acorn Electron
  is discussed in [support surface](../support-surface.md#the-acorn-electron).

## Relationship to existing BBC patterns

The [BBC Micro BASIC patterns](https://github.com/code198x/website/tree/main/src/content/patterns/bbc-micro/basic)
use numbered lines and `GOSUB` so they can be compared directly with C64 and
Spectrum versions. A track built on `PROC`/`FN` would read differently. Either
the track explains how to call a numbered-line routine from structured code,
or selected patterns gain structured companions. This is an owner decision;
see below.

## Open questions

- **Agree the sequence.** Which rungs, in which order, and whether Lookout is
  the right capstone. Perimeter, a wireframe defence shooter, was the first
  sketch. It was replaced because it would sit beside Spectrum rung 18's 3D
  combat.
- **Meet BBC BASIC.** As with Spectrum Meet Assembly, decide whether the
  introduction ends in a small game of its own.
- **Configuration.** Tape-first on a Model B is proposed in
  [support surface](../support-surface.md#target-configuration). Confirm it, or
  choose disc.
- **Pattern style.** Keep numbered-line patterns and teach the bridge, or
  author structured companions for the patterns the track uses.
- **An assembly track.** This ladder brings assembly in through BASIC. Whether
  the BBC later gets a separate assembly track is not proposed here.
