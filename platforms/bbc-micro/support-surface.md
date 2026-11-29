# BBC Micro — support surface for a curriculum track

**Status:** Proposal and gap list, written 29 November 2026 alongside the
[BBC BASIC ladder](basic/ladder.md). It records what the family can already
do for the BBC Micro and what must be established before lesson development.
It does not change the system's `tier` or support flags. As the
[charter](../../PROJECT.md#scope-across-systems) asks, it names each support
surface separately: an emulator that boots the machine, a build route that
produces a runnable program, and curriculum coverage are different things.
"To verify" marks anything not yet checked against a primary source or a
native run.

## What exists today

| Surface | State | Source |
|---|---|---|
| Website system entry | `tier: next`, `emu198x: true`; `devReady` is absent, so no end-to-end build route is recorded | [`bbc-micro.yaml`](https://github.com/code198x/website/blob/main/src/content/systems/bbc-micro.yaml) |
| Emulator | Emu198x has a BBC Micro runtime with profiles and cassette tests. The pattern inventory treats these as starting sources, not proof that a given program runs | [Pattern Library inventory](../../audit/2026-10-19-pattern-library/README.md) |
| Native execution | A Model B caller using MOS `OSBYTE 19` ran natively in the game-loop slice. The Acorn examples were loaded by typing a generated numbered BASIC loader, not from a prepared tape or disc image | [Game loops](../../guides/game-loops.md) |
| Patterns | BBC BASIC patterns in six categories (AI, audio, framework, input, physics, rendering) and assembly patterns in four. The BASIC patterns use numbered lines and `GOSUB` | [BBC patterns](https://github.com/code198x/website/tree/main/src/content/patterns/bbc-micro) |
| Captures for studies | The Elite study's captures were made in jsbeeb with a B-DFS1.2 configuration, not in Emu198x | [Elite evidence](../../studies/elite/evidence.md) |
| Curriculum | None. No module catalogue, unit, brief or sample track exists for the BBC | `website/src/content/modules/` |

## Target configuration

**Proposed: BBC Micro Model B, MOS 1.20, BBC BASIC II, PAL, cassette.** The
exact versions in the Emu198x profile are to verify.

- **Model B, not Model A.** The ladder's graphics modes and 32K budget need
  the Model B. The Model A's 16K cannot hold MODE 1 or 2 screens beside a
  program (to verify against the User Guide).
- **BASIC II.** This is the commonly shipped version and includes `OPENUP` and
  `OSCLI` (to verify). BASIC IV belongs to the Master and stays a relative.
- **Cassette first.** A Model B without a disc filing system starts BASIC
  programs at `PAGE` &E00. Acorn DFS raises `PAGE` to &1900, about 2.8K less
  (to verify). That matters for Lookout's two screen buffers. The difference
  is itself a lesson, so disc can come in later as a contrast once its
  emulation and image building are qualified. Chime Box's files use `OPENOUT`
  and `BPUT#`, which work on tape and on disc.
- **Disc stays open.** Many schools used disc drives (to verify). If the
  owner prefers disc for convenience, the cost is the `PAGE` change above.

## What must be established before lesson development

1. **Build route.** `build198x basic` checks Sinclair BASIC listings against
   the machine's own `LIST` ([unit specification](../../specifications/unit.md)).
   BBC BASIC tokenising, its `LIST` spacing rules and the line-number form for
   `PROC`-heavy programs need the same treatment, or a recorded alternative
   (to verify what Build198x already supports).
2. **Media.** Build a UEF or CSW tape image, and possibly an SSD disc image,
   that a learner loads with `CHAIN""` (or `*RUN`). Qualify this in Emu198x
   rather than relying on a typed loader.
3. **Emulator qualification.** Name the profile (MOS and BASIC versions,
   PAL), and qualify keyboard scanning with negative `INKEY`, `*FX19` pacing,
   the four-channel sound generator with `ENVELOPE`, MODE 7 teletext
   rendering, and CRTC screen-start changes for double buffering.
   Lookout depends on the last one.
4. **Firmware for the browser player.** The Spectrum player waits on the
   `EMU198X_SPECTRUM_48K_ROM_B64` secret, and
   [launch readiness](../../launch-readiness.md) asks for other machines'
   firmware to be checked against permitted distribution. The BBC needs MOS
   1.20 and BASIC II ROM images. Questions:
   - Who holds the rights, and is redistribution in a public player permitted?
   - Will it use secrets named in the same way, for example
     `EMU198X_BBC_MOS120_ROM_B64` and `EMU198X_BBC_BASIC2_ROM_B64` (names
     illustrative)?
   - Without permission, what does a visitor see?
5. **The `devReady` bar.** When steps 1 to 3 produce a runnable artefact end
   to end, the owner can set `devReady: true` in the system entry. The ladder
   should not start before that.
6. **Period references.** Primary sources for every hardware and MOS claim
   the ladder makes: the User Guide and the Advanced User Guide (Vault candidate
   VC-3083, recorded as published), with the BBC BASIC Vault subject (VC-2369).

## The Acorn Electron

The Electron runs BBC BASIC II and a MOS with the same service calls, and the
game-loop slice ran the same MOS-facing executable on both. A shared API does
not make a shared track, though:

- **No MODE 7.** Signalman's teletext display does not exist on the Electron (to verify).
- **One sound channel.** Chime Box's chords and Signalman's layered warnings would not carry over (to verify).
- **Slower memory access in some modes.** The Electron's RAM arrangement slows
  programs in the larger modes (to verify), which changes the point where
  Piste needs assembly.

**Recommendation:** the BBC track does not claim the Electron. Fairway and
Tideline could later gain Electron notes or ports, with their own execution
records, as the game-loop slice did. A separate Electron track would need its
own teaching purpose.
