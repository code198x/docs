# Signwriter — Spectrum BASIC screen and character designer

**Status:** Superseded on 4 December 2026 by the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum game, tool and demo. Kept as a record; a replaced game can return later on its merits. Graph Paper takes its place in the BASIC track. Before that: agreed by the owner on 1 December 2026, with the optional SD
storage stage below. Nothing is prototyped or executed yet. The next step is a
native prototype, not lesson authoring. It answers the owner's request to add
finished tools to existing tracks; it is the last production of the Spectrum
BASIC track.

**Kind:** Tool ([finished-tool bar](../../../../PROJECT.md#what-makes-a-finished-tool)).
**Track:** ZX Spectrum BASIC.
**Target:** Stock 48K PAL ZX Spectrum, Sinclair BASIC, keyboard and tape.

Implementation state was established from
`website/src/content/modules/sinclair-zx-spectrum/basic.yaml` (published games
and navigation groups) and the
[BASIC polish audit](../../../../audit/2026-09-basic-polish/REPORT.md).
No source exists yet.

## Experience and scope

Signwriter lets someone draw a full Spectrum screen and design a set of
user-defined graphics (UDGs) on the machine, then save both to tape. Those
files become loading screens and drawn titles for games, including the
published BASIC games. The name comes from the trade of painting shop signs
and title boards: careful lettering and pictures made by hand.

The recurring activity is to move a cursor, choose an action with one key, and
see the screen change immediately. Two modes share one session:

- **Picture mode.** The screen itself is the document. Plot and erase pixels,
  draw lines from a marked point, draw circles, stamp text and UDGs, and paint
  PAPER, INK, BRIGHT and FLASH one 8×8 cell at a time. Because colour belongs
  to cells, the designer meets attribute clash directly and learns to compose
  around it.
- **Character mode.** Edit any of the 21 UDGs (A to U) on an enlarged 8×8
  grid. Each change shows at real size beside the grid. A designed UDG can be
  stamped into the picture.

**Finished-tool bar.** Someone who has never seen the source can make and
reload a real loading screen and UDG set using the instructions alone. It
saves and reloads its own work without loss. Destructive actions such as
clearing, loading over unsaved work and redefining a whole UDG ask for
confirmation. Every save is followed by `VERIFY`, so a bad recording is caught
before the designer moves on. That matches what was normal for a published
utility of 1982–83.

**Documented formats.** The tool uses the machine's own formats, documented in
its instructions:

- a picture is a `SCREEN$` file: 6,912 bytes from address 16384 (a 6,144-byte
  bitmap followed by 768 attribute bytes);
- a UDG set is a `CODE` file of 168 bytes saved from `USR "a"` (21 characters
  of 8 bytes each).

The instructions show how to load each file into a reader's own program. These
figures are standard Sinclair manual facts; the manual chapters to cite are
still to be confirmed.

**The status line.** The upper 22 rows are the picture area. The lower two rows
hold the prompt and status, following the Spectrum's own screen split. The
saved file still contains the full display. The instructions explain that a
loading screen's bottom rows may be overwritten by tape messages during
loading. Whether the `Bytes:` header message lands on the picture when a game
loads it, and how a loader avoids that, is still to verify natively.

**Deliberate exclusions.**
- No flood fill. In BASIC it is slow and its worst case is unpredictable, so
  attribute painting does the area-colour work.
- No full undo history.
- No compression, no 128K features and no microdrive support.

**Optional SD storage.** A final, optional stage runs the same tool on a
Spectrum with a DivMMC interface running esxDOS. The designer saves a sign to
the SD card, reopens it, and exports the picture as a file another program can
load. The stage explains the difference between launching a tape image from an
SD card and a program that loads and saves its own files. Tape stays the main
target: every earlier stage works without the interface. The esxDOS commands a
BASIC program uses for this are to be confirmed from the
[DivMMC manual](https://vym.cz/download/zx/divmmc-sindikat-manual-en.pdf) and
the esxDOS documentation before the stage is written.

**Design risks.**
- *Cursor visibility without damaging the picture.* The proposed method
  remembers the attribute of the cell under the cursor and restores it with
  FLASH toggling, and uses `OVER 1` for pixel cursors so they erase
  themselves. This needs a native trial.
- *Line speed in BASIC.* `DRAW` is a ROM routine, so this is probably
  acceptable. Measure it in the prototype.
- *Undo.* One-step undo is attractive but hard to do honestly in BASIC. The
  prototype should test whether an `OVER 1` redraw undo is reliable for lines
  and stamps. If it is not, say plainly that saving is the checkpoint.

## Placement and adoption

Signwriter gets a new navigation group, **Making tools**, after Hidden worlds.
It is an independent entry: it uses `PLOT`, `DRAW`, `CIRCLE`, `ATTR`, `POKE`,
`USR "a"` and tape commands, each explained locally when first needed.
Readers who have done Touchdown (which uses UDGs) or Night Patrol (which uses
authored byte rows) will recognise parts. Neither game is a prerequisite.

The polish audit's cross-cutting gaps include "drawn titles, and loading
screens", and `work.md` names Volley, Brick Bash and Sonar as the weakest
games. They adopt Signwriter's output first. Each adoption is a new unit after
that game's published units, with the game's own verification rerun. Agree
each game's polish scope (sound, best results and so on) separately. This
brief commissions only the picture work:

| Game | Uses | Notes |
|---|---|---|
| Volley | Loading screen; a UDG ball and bat | The audit lists "a UDG ball" as a gap |
| Brick Bash | Loading screen; brick and bat UDGs | Coordinate with the separately queued row-1 overlap fix |
| Sonar | Loading screen; sea-grid and probe UDGs | The title screen could draw the grid from the same UDG set |

Each adopted game's tape becomes picture, UDG code, then program. One unit
teaches the loader line (`LOAD "" SCREEN$`, then `LOAD "" CODE`) and why the
game must not repeat it when the player replays with R. Whether the program is
its own loader or a separate loader comes first is a design decision for the
first adoption unit.

## Distinctness

No production in any track is a tool. The nearest existing work:

- **C64 BASIC Glyph** (`coming-soon`): "Redefine the font and build a world
  from it". That is a game built on a redefined character set; Signwriter is a
  general editor whose files other programs load.
- **Crates:** a level editor is listed as a possible later revisit in the
  [performance-revisit proposal](../../basic/performance-revisits.md), not as
  agreed work.
- **Touchdown and Night Patrol:** both use authored character data typed as
  `DATA` byte rows. Signwriter replaces hand-calculated bytes with drawing,
  which is a different activity for the reader.

## Learning and connections

**Introduces:**
- the display file and attribute file as memory, through `SCREEN$` and `ATTR`;
- UDG memory and `USR "a"`;
- saving and verifying binary files;
- confirmation before destructive actions;
- the idea that a tool's file format is a contract other programs rely on;
- optionally, saving and reopening files on a DivMMC with esxDOS.

**Reinforces:** cell-based colour (attribute clash), single-key menus and
state machines (picture mode compared with character mode).

**Connections:**
- [Graphics and audio](../../../../specifications/graphics-and-audio.md) for
  asset creation;
- [Data, memory and tools](../../../../specifications/experiments/data-memory-tools.md)
  for representations and validation;
- the Spectrum machine track unit "Two Colours Per Square";
- the Vault entries
  [UDG](https://code198x.com/vault/techniques/udg/) and
  [attribute-aware design](https://code198x.com/vault/techniques/attribute-aware-design/).

A Vault entry or From the Metal article on period loading screens would help.
Record that as a candidate rather than linking it.

## Target and tools

- **Runtime:** stock 48K PAL Spectrum with keyboard and tape. Nothing else is
  needed. The optional last stage adds a DivMMC with esxDOS and an SD card.
- **Development and checking:** Emu198x enters the maintained listing through
  ROM keyword keys, saves it, saves pictures and UDG files, then loads them in
  a fresh process. This follows the
  [Yearfall execution route](../yearfall/brief.md#target-controls-and-presentation).
- **Source location:** `code-samples/sinclair-zx-spectrum/basic/signwriter/`
  (proposed).

## Runnable development sequence (outline)

| Stage | Playable or inspectable result | New idea | Check |
|---|---|---|---|
| 1 | A cursor moves over the picture area and plots pixels | Screen coordinates and `PLOT` compared with `PRINT AT` rows | The cursor never leaves the picture rows; the plotted pixels persist |
| 2 | A non-destructive cursor | `OVER 1` and saving and restoring one cell's attribute | Moving across a drawing leaves it byte-identical (compare saved screens) |
| 3 | Lines and circles from a marked point | `DRAW` relative coordinates, `CIRCLE` | Edge and off-screen cases are refused with a message rather than crashing on "Integer out of range" |
| 4 | Painting cells | The attribute byte; INK/PAPER/BRIGHT/FLASH | Painting changes attributes only; the bitmap is unchanged |
| 5 | Save, verify and reload a picture | `SAVE … SCREEN$`, `VERIFY`, `LOAD … SCREEN$` | Round trip in a fresh emulator process is byte-identical |
| 6 | Character mode | `USR "a"`, bytes as rows, `BIN` | Editing UDG A changes exactly 8 bytes |
| 7 | Stamp UDGs and text into the picture | Combining the two modes | Stamps respect the current attributes |
| 8 | Save and reload the UDG set | `SAVE … CODE USR "a",168` | Byte-identical round trip |
| 9 | Confirmations and instructions screen | Protecting work | Each destructive key needs confirmation; Break and error recovery are documented |
| 10 | **Finished tool** | Instructions and a worked example picture | A tester makes a screen from the instructions alone |
| 11 | Optional: save to SD | esxDOS file commands from BASIC; tape image compared with a program's own files | Save, reopen and export round trip byte-identical on Emu198x's DivMMC with a host SD image; firmware provisioning to verify |
| 12+ | Adoption units in Volley, Brick Bash and Sonar | Loaders and replay | Each game's existing checks still pass |

Counts are indicative. Lesson boundaries come after an accepted prototype.

## Verification and finishing

**Checks:**
- byte-identical round trips for pictures and UDGs;
- the non-destructive cursor over a dense test picture;
- refusal of out-of-range lines;
- confirmation paths, including cancelling each one;
- `VERIFY` failure handling, simulated by a damaged tape image;
- Break during a save.

**Human trial:** a tester who has not seen the source makes a loading screen
for one game from the instructions alone. Record the help they needed.

**Open questions for the owner:**
- the name;
- whether one-step undo is required for the finished-tool bar;
- whether a picture should reserve the bottom two rows;
- whether adoption units sit in each game's module or under Signwriter.
