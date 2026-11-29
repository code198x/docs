# Bandstand — C64 assembly music tracker

**Status:** Proposal. Nothing here is agreed, prototyped or executed. It
answers the owner's request to add finished tools to existing tracks. No C64
tool exists in either track today. If it is agreed, the next steps are to
reconcile it with the [audio progression](../../../../specifications/experiments/audio-progression.md)
and then build a native prototype.

**Kind:** Tool ([finished-tool bar](../../../../PROJECT.md#what-makes-a-finished-tool)).
**Track:** Commodore 64 assembly.
**Target:** PAL C64 with a named SID model, joystick-free keyboard control, 1541
disk. The audio progression already names "PAL C64 with a named SID model" as
the first configuration; choose the model (6581 or 8580) before prototyping.

Implementation state was established from
`website/src/content/modules/commodore-64/assembly.yaml`. Starfield is
`complete`; Hornet, SID Symphony, Catacombs and Maelstrom are `coming-soon`.
Neither SID Symphony nor this tool has authored units.

## Experience and scope

Bandstand is a small tracker for writing three-voice SID music on the machine.
A tracker shows music as numbered rows scrolling down the screen, one column
per voice, with an order list that chains patterns into a song. The reader
can:

- type notes into rows;
- set durations and rests;
- choose an instrument per note;
- edit instruments (waveform, pulse width, ADSR);
- arrange patterns in an order list;
- play from the cursor, the pattern or the whole song;
- save and load songs on disk.

Songs made in Bandstand are the music that SID Symphony, Catacombs and
Maelstrom play. That makes the tool's purpose visible: the next games use what
the reader made.

**Finished-tool bar.** Someone can write and save a short song using the
on-screen help and a printed-style instruction page, without the author. The
tool:

- reloads that song identically;
- refuses to save or play data that breaks its format contract (below) rather
  than corrupting it;
- confirms before clearing a pattern or loading over unsaved work;
- reports disk errors in words instead of hanging.

It meets the standard of a period music editor for its scope. It is not a
general SID-file player and makes no claim to compatibility with commercial
tracker formats.

**Deliberate exclusions.**
- No filter sweeps, sync or ring-modulation editing in the first version.
  These are later instrument studies listed under SID Symphony in the audio
  progression.
- No digi samples, no multispeed playback and no import or export of other
  formats.

## Format contract

The song format extends the explanatory contract in the
[tune sequencer pattern](https://code198x.com/patterns/cross-platform/audio/tune-sequencer/),
as corrected by R4e and recorded in the
[sequencer contract review](../../../../specifications/experiments/audio-progression.md#sequencer-contract-review):

- **Row kinds.** Each row has a named kind: NOTE, REST, LOOP or STOP. NOTE and
  REST rows carry a positive whole-number duration in player intervals.
- **Two terminators.** LOOP and STOP are distinct. The order list must end in
  exactly one of them.
- **Countdown order.** The countdown order is stated in the file
  documentation, so a reader can trace starts exactly as the pattern's
  exercise does.
- **Added on top of the pattern contract:**
  - patterns: fixed-length row blocks per voice;
  - an order list;
  - an instrument table: waveform, pulse width and ADSR bytes.

**Validation.** The tool validates the cases the R4e host model already
exercises and rejects each with a message:

- LOOP-only data;
- an empty table;
- a zero duration;
- an excessive duration;
- a missing ending.

The review notes that the built-in game players "retain their compact
trusted-data assumptions". Bandstand is where loaded-data validation becomes
real work, because the data is now user-authored.

The tool and the SID Symphony player must share one documented byte layout. If
SID Symphony is briefed first, Bandstand adopts its layout. Otherwise
SID Symphony's brief adopts this one.

## Placement and distinctness

**Placement.** Insert Bandstand as a new module between Hornet and
SID Symphony. SID Symphony stays a game: "a music player ticking under a
running game". It loads a Bandstand song instead of hand-typed data. Catacombs
("music under play") and Maelstrom reuse songs. The audio progression's
suggestion that SID Symphony covers "arrangement/player" with "two patterns
and an order" splits cleanly: Bandstand covers arrangement and editing, and
SID Symphony covers interrupt playback under a game.

**Distinctness.**
- No production in any track is a music tool.
- **C64 BASIC Soundsmith** (`coming-soon`, "Three voices and a tune that plays
  under the game") and **Bleeper** (`complete`) are games, not editors.
- **Amiga Onslaught** proposes a small educational tracker *format*, not an
  editor.

If both are agreed, Onslaught's and Bandstand's formats should be compared
explicitly rather than unified by default. Paula sample instruments and SID
oscillator instruments need different fields.

## Learning and connections

**Introduces:**
- text-mode editor architecture (cursor, fields, modes);
- note-to-frequency tables for the named PAL clock;
- instrument data as register images;
- a player on a stable raster interrupt that keeps editing responsive;
- KERNAL disk save and load with error reporting;
- validation of a file format;
- confirmation before destructive edits.

**Reinforces:** Starfield unit 17's sequencer and title-to-game voice handover,
and SID register ownership. The audio progression's rule applies: one routine
owns register writes, and the editor posts requests.

**Reconciliation needed.** Deephold is "a large adventure that remembers — disk
I/O and a save system". Bandstand would introduce whole-file KERNAL save and
load earlier. Deephold then keeps structured save systems: sequential or
relative files and partial updates. Record this in both briefs.

**Connections:**
- the Vault entries [SID chip](https://code198x.com/vault/hardware/sid-chip/)
  and [tracker music](https://code198x.com/vault/culture/tracker-music/);
- the planned Sound and Music module in The Craft, for arrangement
  vocabulary.

## Target and tools

- **Runtime:** stock PAL C64, named SID model, 1541 drive.
- **Development:** the C64 track's existing assembler route. Lessons reference
  ACME syntax built through Asm198x; confirm the current build command before
  prototyping. Emu198x runs it.
- **Listening:** listening checks happen on the named SID model in emulation,
  then on hardware where available. Record which is which.
- **Source location:** `code-samples/commodore-64/assembly/bandstand/`
  (proposed).

## Runnable development sequence (outline)

| Stage | Result | New idea | Check |
|---|---|---|---|
| 1 | Edit one pattern of one voice as hex rows | Screen fields and a cursor | Typing round-trips through memory |
| 2 | Play the pattern | Frequency table, gate on and off, interrupt tick | Event-start trace matches the documented countdown |
| 3 | Three voices | Per-voice state on one clock | Mute each voice; the others stay in time |
| 4 | Instruments | Register images, ADSR, waveform, pulse width | Listening comparison on the named SID |
| 5 | Order list and song playback | Patterns compared with order | LOOP compared with STOP endings behave as documented |
| 6 | Validation | The format contract | All seven R4e host cases are rejected or accepted correctly |
| 7 | Disk save and load | KERNAL file routines, error channel | Byte-identical reload; a missing disk gives a message |
| 8 | **Finished tool** | Help page and instructions | A tester writes and reloads a song unaided |

## Verification and finishing

**Checks:**
- host-model validation cases;
- byte-identical disk round trips;
- note-start traces against the contract;
- editor responsiveness while playing (measure the interrupt cost; report the
  worst case observed, not a bound);
- listening on the named SID model.

**Human trial:** someone composes a 16-bar loop from the instructions alone.

**Open questions for the owner:**
- the SID model;
- whether the tool or SID Symphony owns the byte layout;
- whether a period-style printed manual page is part of the finish.
