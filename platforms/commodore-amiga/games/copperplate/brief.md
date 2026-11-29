# Copperplate — Amiga assembly 40K intro

**Status:** Proposal. Nothing here is agreed, prototyped or executed. It
answers the owner's request to add finished demos to existing tracks. It
proposes that the Amiga assembly catalogue's interval module
**How the Copper Works** (`copper-dma`, `kind: interval`, `coming-soon`, no
authored units) becomes a finished demo, as the
[charter requires of a track step](../../../../PROJECT.md#entry-and-progression).
No existing Amiga decision covers that module. The searched sources were
`platforms/commodore-amiga/`, the `audit/2026-10-amiga-*` reports and the
[audio progression](../../../../specifications/experiments/audio-progression.md).
None of them mentions it.

**Kind:** Demo ([finished-demo bar](../../../../PROJECT.md#what-makes-a-finished-demo)).
**Track:** Commodore Amiga assembly.
**Format:** 40K intro: a self-contained executable no larger than the
competition limit.
**Target:** PAL Amiga 500, OCS, Kickstart 1.3, 512K Chip RAM. This matches
[Flock's](../flock/brief.md) "OCS/A500 period hardware". Confirm the exact
named configuration against Flock's maintained sample before prototyping.

## Why this format

The Vault's [size-coding entry](https://code198x.com/vault/techniques/size-coding/)
records that Assembly '93 ran a separate Amiga 40K intro competition. That
makes 40K a sourced, period Amiga format rather than an invented limit. It is
also a gentler first demo than 4K. There is room for a small font, a logo and
short generated samples. The limit still forces content to be generated
rather than stored, which is the format's lesson.

The exact byte limit is still to verify: 40,960 or 40,000 bytes, and whether
it applies to the file or the loaded image. Check it against the rules of the
party chosen as the model, and state it in the brief before prototyping. A 4K
version is a possible later revisit, not part of this proposal.

## Experience and scope

Copperplate runs for about two minutes, from a black screen to a closing
message, then returns cleanly to the CLI or Workbench it was started from.
Three scenes share one soundtrack:

1. **The list.** Copper colour bars rise and settle into a gradient sky. The
   Copper list is built by code at startup, not stored. This scene carries the
   interval's original teaching: WAIT and MOVE, colour by scanline, and the
   Copper list as a program the display runs.
2. **The logo.** A two-bitplane logo is drawn by the CPU from compact data.
   Per-line `BPLCON1` writes from the Copper make it ripple. This is a
   Copper-only horizontal shift, so no hardware scrolling is involved, and
   Wanderer keeps that rung.
3. **The message.** Greetings and credits are typed into a bitplane by the CPU
   from an 8×8 font, over sine-moving sprite "lanterns" reused from Flock's
   sprite knowledge.

The soundtrack is a short looping tune on Paula. Its instrument waveforms are
generated at startup (square, saw and noise tables), and it is sequenced with
the phrase-player ideas from Flock units 17 and 18. It does not pre-empt
Onslaught's tracker-format or MOD-replay work.

**Finished-demo bar:**
- Watchable start to end, with deliberate pacing and scene transitions timed
  to the music.
- Runs to its end on the named model.
- Fits the limit.
- Exits cleanly.

The demo names its supported model. Behaviour on other models (A1200, fast
RAM, NTSC) is reported only after it has been checked.

**Clean exit.** The work queue keeps "Loading recovery and OS return" until "a
real loader or environment-return requirement exists", and notes that
"Flock's halt loop is not a Workbench exit". A party-style executable started
from the CLI is such a requirement. Copperplate is where the track first takes
over the system and restores it. Treat this as the module's second teaching
thread and agree it explicitly.

**Deliberate exclusions:**
- no executable packer or cruncher in the first version (licences and tool
  availability unchecked);
- no AGA;
- no hardware scrolling;
- no Blitter-heavy effects beyond what Exodus or Shatter Point already teach;
- no MOD replay.

## Placement and distinctness

Copperplate replaces the `copper-dma` interval at its current position, after
Shatter Point and before Signal. Shatter Point already introduces "Copper
splits and gradients" and "Paula sample audio". Copperplate reuses both and
adds generated Copper lists, per-line register effects, generated waveforms,
demo pacing and system takeover.

If the owner prefers the interval to stay a short teaching module, Copperplate
could follow it instead. The charter, though, says "a tech demo, a narrow
exploration of one technique, is not a step".

**Distinctness:**
- No finished demo exists in any track; this would be the first.
- Shatter Point is a game.
- The interval's own tagline ("watch it paint the screen, one scanline at a
  time") describes a tech demo that this proposal upgrades.

## Learning and connections

**Introduces:**
- generated Copper lists;
- per-line `BPLCON1` writes;
- runtime generation of waveform and sine tables;
- a timeline or script for scene changes driven by the music clock;
- system takeover and restore;
- measuring an executable against a byte budget.

**Reinforces:** sprites (Flock), Copper splits and Paula samples
(Shatter Point), the phrase sequencer (Flock units 17 and 18).

**Connections:**
- the Vault entries
  [Copper](https://code198x.com/vault/hardware/copper/),
  [Paula](https://code198x.com/vault/hardware/paula/) and
  [size coding](https://code198x.com/vault/techniques/size-coding/);
- the [timing and interrupts](../../../../specifications/experiments/timing-and-interrupts.md)
  work, for music-clock scheduling.

## Target and tools

- **Runtime:** named A500 configuration, started from CLI or Workbench.
- **Development:** the Amiga track's existing route. Flock's brief records
  vasm, and current lessons reference Asm198x; confirm the current build
  command. Emu198x runs it.
- **Size check:** the build reports the executable size against the stated
  limit, and verification fails if it is over.
- **Source location:** `code-samples/commodore-amiga/assembly/copperplate/`
  (proposed).

## Runnable development sequence (outline)

| Stage | Watchable result | New idea | Check |
|---|---|---|---|
| 1 | One Copper colour change mid-screen | WAIT and MOVE by hand | Colour changes at the predicted line |
| 2 | Bars generated by a loop | Building a Copper list in code | Same output as a hand-written list for a known case |
| 3 | Animated bars into a gradient | Rewriting the list per frame, double-buffered | No tearing across 500 frames |
| 4 | Logo ripple | Per-line `BPLCON1` | The logo's pixel offsets match a sine table |
| 5 | Text writer and lanterns | CPU font plotting; sprites revisited | Text completes; sprite positions follow the table |
| 6 | Generated instruments and tune | Waveform generation; phrase player | Listening check; note starts match the documented countdown |
| 7 | Timeline | Scene script on the music clock | Scene changes land on the intended bars |
| 8 | Takeover and restore | Saving and restoring system state | Returns to a working CLI; repeated runs succeed |
| 9 | **Finished demo** | Budget and packaging | Under the byte limit; complete watch-through on the named model |

## Verification and finishing

**Checks:**
- size gate;
- complete-run capture on the named model;
- repeated launch and exit from the CLI;
- listening check;
- frame stability across the whole run;
- an explicit record of which other models were or were not tried.

**Human review:** a scener-style watch for pacing and finish, recorded
separately from the technical checks.

**Open questions for the owner:**
- 40K or a different size category;
- which party's rules define the limit;
- whether replacing the interval is acceptable;
- whether system takeover and restore belongs here or in a later module.
