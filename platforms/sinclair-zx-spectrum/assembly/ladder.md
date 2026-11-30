# Spectrum assembly — the track and its techniques

**Status:** Meet Assembly, Meteor Storm and its extension are agreed and
published, as is the [direction for post-period enhancements](#post-period-enhancements).
The [replacement opening](opening.md) records the opening sequence. Every other
production is a proposal until it is agreed through a
[brief](../../../specifications/brief.md). Per the
[charter](../../../PROJECT.md#public-presentation-and-publishing), nothing
unagreed appears on the site.

The track's techniques live in the Spectrum [skill tree](../skill-tree.toml):
each sits on a family-wide [skill branch](../../../specifications/skill-branches.toml)
and names the techniques it builds on. The [curriculum map](../curriculum.md)
renders them. This page explains how the track grows from them.

## How the track grows

On 30 November 2026 the owner replaced this page's numbered ladder of 22
rungs with the skill tree. The ladder's techniques stay; its rung order and
genres do not. Most of its links between rungs were needed by nothing the rungs
taught, so the order hid the track's real shape: a few foundations that many
techniques need, and branches that readers can take in any order.

A technique that no production introduces yet is an **open slot**. New
productions are designed to fill slots, good games first: start with a game
worth playing that needs a group of open techniques, then check its
prerequisites in the tree. A proposal follows whatever teaches what it needs;
a prerequisite nothing teaches yet is reported as a gap, to be taught by the
proposal itself or by an earlier production.

Every step is a [finished game, not a tech demo](../../../PROJECT.md#entry-and-progression).
Sound, loaders and timing tricks enter the track inside a production that
needs them. The one exception is Meet Assembly, which is published as
exercises. Every new game is original: the suggested rebuilds of published
BASIC games were withdrawn. A rebuild needs its own agreed teaching purpose, as
the charter requires for any revisit.

Demos, tools and apps sit beside a game whose technique they need. Each is an
extra finished production that teaches something the games do not; it never
replaces a game.

Meteor Storm is published with one impact sound, a black border, a cyan HUD
and a white playfield. The [proposed extension](../games/meteor-storm/brief.md#proposed-extension)
adds the rest in new units after unit 24, so the published units keep their URLs.
The extension is agreed.

## Evidence

A technique marked **needs source** depends on general knowledge that must be
sourced into `198x/reference/` before a production that teaches it is agreed.
The map shows the mark beside each technique.

## Genres

The track still aims to cover as many genres as practical. The old ladder
suggested puzzle, fixed and scrolling shooters, run-and-gun, platform, maze,
text and arcade adventure, bat and ball, cue sports, a commentated sports game,
a board game against the computer, isometric exploration, a music-driven game,
beat-'em-up, strategy, racing, 3D combat, role-playing and trading. These are
starting points for choosing games, not slots. One-on-one fighting, pinball,
light-gun games and management simulation are not yet considered.

## Further directions

These directions sit beside the techniques in the tree. Each becomes
productions only through a brief.

- **Networking.** Interface 1's ZX Net joins Spectrums with a cable, and
  Spectranet adds modern networking. A turn-based card game suits a first
  networked production: little data per move, and a real reason for two
  machines to talk. **Rachel**, Steve's own card game, is one candidate. The
  direction can hold other networked games, demos, tools and apps. Evidence:
  Interface 1 reference.
- **Period peripherals.** The +3 disk controller, the Kempston and AMX mice,
  Currah µSpeech and SpecDrum. Evidence: peripherals references, partly.
- **Relatives.** The Pentagon's uncontended timing, and the Timex TC2048's
  extra screen modes. Evidence: Timex reference.
- **Games that ship their tools.** A game with its own construction kit: an
  on-machine level and sprite editor that players use. The deeper tools (an
  assembler, a small compiler, a replacement ROM) connect to Asm198x and
  Foundations rather than this track.
- **Across the Z80 family.** Porting a finished game to the Amstrad CPC
  and MSX, to learn portable engine design in assembly.

## Post-period enhancements

Teach enhancements when they change what a program can do. The following
coverage and sequence are agreed. Use a brief to settle each production's
design and verify its target configuration before developing lessons.

- **Storage and firmware.** Introduce SD storage with the first project whose
  output is worth keeping. Signwriter is the proposed vehicle for an optional
  DivMMC and esxDOS exercise that saves an editable sign, reopens it and
  exports it for another program. Explain the difference between launching a
  tape image and having a program load and save its own files. Compare the
  original +3 with the +3e to show what storage and firmware together can add.
  [DivMMC manual](https://vym.cz/download/zx/divmmc-sindikat-manual-en.pdf),
  [+3e documentation](https://www.worldofspectrum.net/zxplus3e/)
- **Graphics and sound.** Follow the classic screen lesson with a short
  ULAplus palette animation. Show the same scene with standard attributes and
  explain which screen-layout limits remain in standard screen mode. Develop
  a separate small sound production around an original tune whose arrangement
  makes the extra channels audible. [ULAplus specification](https://zxdesign.itch.io/ulaplus)
- **Networking.** Explore multiplayer once a networked production plays well
  and a two-machine configuration is verified. Compare with the period
  Interface 1 ZX Net. Start with a complete local Spectranet match, then handle
  interruption and resuming play. Teach how two machines track whose turn it
  is and agree on the current game state. Rachel is one candidate; the
  networking direction can hold others.
  [Spectranet manual](https://www.bytedelight.com/wp-content/uploads/2023/03/Spectranet-Manual.pdf)
- **Spectrum Next.** A full track of its own, alongside the classic routes:
  NextBASIC games from an independent entry, then Z80N assembly through
  hardware sprites, Layer 2, the tilemap, the copper, DMA and memory paging.
  A scrolling route-planning game is one candidate. The skill tree holds the
  first draft of both tracks' techniques. Explain the effect of hardware
  sprites, scrolling and display layers on both design and code.
  [NextBASIC](https://wiki.specnext.dev/NextBASIC),
  [Sprites](https://wiki.specnext.dev/Sprites),
  [Layer 2](https://wiki.specnext.dev/Layer_2)

Cover compatible recreations such as ZX-Uno in setup guidance and give their
distinct features a runnable activity where they change the programming task.
For each runnable lesson, record the tested machine or emulator and the
firmware or core version where relevant. Build and run each release, check the
behaviour it teaches and review the instructions through a Codex walkthrough.
[ZX-Uno documentation](https://uto.speccy.org/zxunofaq_en.html)

## Open questions

- **Meet Assembly.** It is published as exercises. Decide whether it should
  end in a small game of its own, so the whole track keeps the full-games rule.
- **Z80N entry.** The Z80N techniques build on Meet Assembly's Z80 basics.
  Decide whether the Next needs its own introduction for readers who start
  there.
- **Period references.** The historical comparisons implied by the genres are
  unchecked and must be sourced before any appears in public copy.
