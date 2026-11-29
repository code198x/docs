# Commodore 64 machine track — Meet the Machine briefing

**Status:** Proposal. Nothing here is agreed or authored. It answers the
owner's request to fill missing tracks on live systems. The C64 has
`basic` and `assembly` tracks but no `machine` track.

## What a machine track is

The [content factory plan](../../../plans/2026-11-06-content-factory.md)
defines a `machine` track as "the briefing every language track on that system
assumes". The only one today is the Spectrum's:

- catalogue: `website/src/content/modules/sinclair-zx-spectrum/machine.yaml`;
- unit list: `website/src/content/units/sinclair-zx-spectrum/machine/meet-the-machine.yaml`;
- lessons: `website/src/content/curriculum/sinclair-zx-spectrum/machine/meet-the-machine/`.

It is one module, `in-progress`, with five short code-free units in two
phases: "The machine" and "What it could not do". Its overview says: "A
briefing, not a course … You won't write a line of code here", and it feeds
both Spectrum language tracks.

The Spectrum catalogue's header comment points to a "machine/language split"
section in `specifications/curriculum.md`. That section does not exist. Write
it, or remove the pointer, as part of this work. It is the place to define what
every machine track owes the language tracks.

## Proposed module: Meet the Machine (C64)

This module has the same shape as the Spectrum's: short, code-free and
consequence-led. Each unit ends with what the limit means for the programs
the reader will write.

| # | Working title | What it covers | Consequence it sets up |
|---|---|---|---|
| 1 | A Machine From 1982 | What the C64 was, its price and where it sold, and who wrote for it | Why so much software, music and scene culture exists for it |
| 2 | The 6510 Inside It | A 6502 with an on-chip I/O port at addresses 0 and 1; about 1 MHz on PAL | Why memory banking exists, and what a cycle budget feels like |
| 3 | Three Chips That Do the Work | The VIC-II, SID and CIAs as separate workers the CPU instructs | Why C64 programming is mostly writing to chip registers |
| 4 | Characters, Colour RAM and Sprites | Text screen and colour map, eight hardware sprites, the raster beam | Why games mix character playfields and sprites, and why timing on the raster matters |
| 5 | Three Voices and a Filter | The SID's oscillators, ADSR and shared filter | Why C64 music sounds the way it does, and why the filter is a shared resource |
| 6 | 64K, and Where It Goes | ROMs over RAM, banking, "38911 BASIC bytes free", the VIC-II's 16K window | Why BASIC and assembly programs see different amounts of memory |
| 7 | The Drive Is a Computer Too | The 1541's own 6502, the serial bus and slow loading | Why fast loaders existed, and why saving takes time |

**Teaching boundaries.**
- Seven units against the Spectrum's five, because the C64 has more separate
  hardware to introduce.
- If the owner prefers parity, merge units 3 and 4, or move unit 7 to the
  Vault.
- Facts such as the launch date, the PAL clock, the bytes-free figure and the
  1541 details must be cited from manufacturer documentation (the
  *Commodore 64 Programmer's Reference Guide*, the VIC-II and SID datasheets)
  when the units are authored. None has been rechecked for this proposal.

## What it must not duplicate

Both C64 opening modules already teach parts of this hardware, through their
own languages. Unit lists were checked in
`website/src/content/units/commodore-64/{basic/meet-c64-basic,assembly/meet-the-machine}.yaml`:

| Machine-track unit | Overlapping language-track units | Proposed split |
|---|---|---|
| 4 Characters, Colour RAM and Sprites | BASIC 9 "The Screen Is Memory", 10 "Colour Lives Somewhere Else", 13 "A Shape That Moves"; assembly 5 "The Screen Is Memory", 6 "Colour Is a Separate Map" | The machine track explains what and why: separate maps, sprite limits, the beam. The language units keep how: `POKE` compared with `STA`, with one-line recalls and links back |
| 5 Three Voices and a Filter | BASIC 11 "The Machine Can Sing"; assembly 8 "The Machine Can Hear You" (and 15) | The machine track owns SID's architecture. The language units keep making a first sound |
| 6 64K, and Where It Goes | Not currently taught as a unit | New |
| 2 The 6510 Inside It | Assembly units 2–4 (registers, numbers, memory) | The machine track names the chip and its I/O port. Assembly keeps the instruction work |

**Meet the VIC-II.** C64 BASIC's planned teaching module **Meet the VIC-II**
(`coming-soon`: "charset, sprites and colour, reached by POKE and …") overlaps
unit 4 most. Keep it as the hands-on BASIC module, and have it open by
recalling the machine briefing instead of re-explaining the chip.

## Reconciliation needed

1. Add `website/src/content/modules/commodore-64/machine.yaml` and its units
   file, following the Spectrum's format.
2. Add a "Who it's for" paragraph that names both C64 tracks. Add links from
   Meet C64 BASIC and C64 assembly Meet the Machine overviews to the briefing
   as optional context, not a prerequisite. The charter's independent-entry
   rule applies.
3. **Naming clash.** C64 assembly's module 0 is also called "Meet the
   Machine", but it teaches assembly. Either rename the assembly module (for
   example "Meet Assembly", as on the Spectrum) or give the briefing a
   distinct title. Decide this before authoring, because URLs depend on it.
4. Trim overlapping explanations in the language units listed above only
   after the briefing is published, and record each change.
5. Write or remove the missing curriculum-spec section noted above.

## Verification

- Every hardware claim is cited and checked against the named source.
- Each published unit is rendered and checked for links back to the language
  tracks.
- A reader starting at either language track can continue without the
  briefing. Check this by reading the first three units of each track with the
  briefing unread.

## Open questions for the owner

- Seven units, or five to match the Spectrum.
- Which module gets renamed: the assembly "Meet the Machine" or the briefing.
- Whether the briefing should also cover the C64's place in the demo scene,
  or leave that to the Vault.
