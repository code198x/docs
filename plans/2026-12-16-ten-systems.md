# A playable game on ten systems by April 2027

**Adopted on 21 December 2026.** By April 2027 we aim to have one playable game and a first session on each of ten systems. We will test the prototypes before committing to the full games.

## What counts as in

For each system:

1. **One original game that is good enough to show.** It plays on the website without the visitor finding any files, and can be downloaded for a real machine.
2. **A first session of about ten minutes:** open the game's code, change something, see it happen, keep it.

It does not mean a finished course on every system. The courses follow afterwards, built around the games.

## Playing without ROM files

Checked on 16 December 2026 in Emu198x's browser code.

| System | What makes it possible | Evidence | Still to do |
|---|---|---|---|
| ZX Spectrum | Amstrad's permission; the ROM is built in | Live on the site | Nothing |
| NES | Cartridges need no ROM | Live on the site | Nothing |
| Commodore 64 | Open ROMs, for assembly | Live on the site; the visitor still adds the files | Decide whether to bundle it |
| Amiga | AROS, for assembly | Live on the site; the visitor still adds the files | Decide whether to bundle it |
| Master System | Cartridges need no ROM | An existing sample drew its picture on the NTSC and PAL models | A converter for tile graphics |
| MSX | [C-BIOS](https://cbios.sourceforge.net), BSD licence, cartridges only | A test cartridge printed its message | Bundle C-BIOS |
| VIC-20 | A few bytes of our own start-up code, which jumps to the cartridge | A test cartridge drew the same picture, pixel for pixel, as on Commodore's ROMs | Put it in the player, clearly labelled as not Commodore's ROM |
| Atari ST | [EmuTOS](https://github.com/emutos/emutos), GPL version 2 | EmuTOS booted and its pointer followed the mouse | Add the ST to the website player; build bootable disks |
| Amstrad CPC | Permission from Amstrad and from LocoScript Software, both [posted in 1999](https://groups.google.com/g/comp.sys.amstrad.8bit/c/HtpBU2Bzv_U/m/HhNDSU3MksAJ), for unmodified ROMs on a non-profit basis | Read in full; LocoScript asks distributors to write for formal permission | Write; then bundle the ROMs with the notice Amstrad asks for; build tapes or disks |
| BBC Micro | Nothing yet | No permission found for MOS 1.20, BASIC II or the SAA5050's characters | Recordings on the page and a tape for real machines, unless permission comes |

A game for the VIC-20 or MSX must not call ROM routines that the free replacement lacks. Check each on the original ROMs as well.

## The games

| System | Game | State |
|---|---|---|
| ZX Spectrum | Meteor Storm | Published |
| NES | Pop-up | Brief and art board agreed |
| Amiga | Flock, the herding game | Plan agreed; the art and prototype can start |
| Commodore 64 | Starfield, rebuilt | Plan agreed; the art and prototype can start |
| BBC Micro | To be chosen | *Fairway* was dropped on 29 December after two prototypes |
| Master System | Full House: a ghost secretly saves a terrible play | Approved by the owner on 16 December 2026, with one scene built; brief agreed |
| MSX | To be chosen | [The Fifth Guest](../platforms/msx/games/the-fifth-guest/brief.md) was dropped on 29 December 2026: the owner played it twice and couldn't follow it. The replacement should lean less on the machine's sprite limit. |
| VIC-20 | The Last Biscuit: take it without being seen to want it | Chosen by the owner on 16 December 2026; needs its brief |
| Amstrad CPC | Naptime | One-street prototype approved and [brief agreed](../platforms/amstrad-cpc/games/naptime/brief.md) on 17 December. |
| Atari ST | Topple: a domino record attempt, with a cat | Chosen by the owner on 16 December 2026; needs its brief |

Flock's and Starfield's lessons wait for earlier games in their tracks. We will finish the two games first and teach them later.

Full House and Naptime have playable prototypes, and The Fifth Guest had one until it was dropped. The Last Biscuit and Topple still need to prove their ideas on screen.

## Order of work

1. **By 31 January, ten playable prototypes.** Play each one and replace any that fall flat with a smaller game.
2. **By 28 February, ten finished games** on the site, with screenshots and downloads.
3. **In March**, finish the first sessions, fix problems and test with people who have never used the site.

Tools come just ahead of the game that needs them: Master System tiles first, then the MSX and VIC-20 in the player, then CPC tapes or disks, then the ST.

## If time runs short

Drop systems in this order: Atari ST, VIC-20, Amstrad CPC, MSX, Master System. The first four and the BBC Micro are kept. A dropped system keeps whatever tools were built and comes back after April.

Keep the playtest queue to two or three games so each gets time for a fair trial.

## What waits

The Atari 2600 course, the Commodore 128 tree, The Business of Games, and renaming The Craft.
