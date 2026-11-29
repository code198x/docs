# NES / Famicom Family BASIC — feasibility note

**Status:** Feasibility note. **This is not a lineup proposal.** It records
why a Family BASIC track might be worth having and what must be established
before anyone proposes one. No games, units or modules are suggested here.

## What Family BASIC is

Family BASIC is a BASIC cartridge for Nintendo's Famicom, sold with a
keyboard. What the project's sources already establish:

- **Release date and memory.** The Vault entry
  [battery backup](https://code198x.com/vault/hardware/battery-backup/) cites
  NESdev's *Cartridge and mappers' history*. That page dates Family BASIC to
  21 June 1984 and says it "provides 2 KiB of battery-backed PRG RAM" for the
  user's programs, making it the first Famicom cartridge to keep RAM through a
  power cycle.
- **Tape storage.** The Vault entries
  [*Excitebike*](https://code198x.com/vault/games/excitebike/) and
  [*Wrecking Crew*](https://code198x.com/vault/games/wrecking-crew/) cite
  *Retro Gamer* and NESdev's *Family BASIC Data Recorder* page. Those sources
  describe the Famicom Data Recorder, a tape deck sold for Family BASIC, which
  some games also used to save player-made tracks and stages. NESdev links it
  to the Sharp MZ tape format.
- **Bundle contents.** The Vault entry on the NES system cites *Retro Gamer*
  issue 16 ("The Family Computer") for Family BASIC's existence and context.

Still to verify against checkable sources before any proposal:

- the BASIC's origin (Hudson Soft and Sharp involvement);
- which versions exist, and how they differ in commands and memory;
- the keyboard model number;
- how much RAM programs can use;
- which hardware features (sprites, background, sound) the BASIC exposes,
  and how;
- whether it was sold outside Japan.

## Teaching purpose

- **A first-language entrance for the NES.** Today the NES has only an
  assembly track. The charter says "Use BASIC … where the machine provides an
  appropriate environment". Family BASIC is such an environment, though only
  with a peripheral. Whether a cartridge-plus-keyboard configuration counts as
  "the machine providing" it is an owner decision.
- **Configurations.** It is a concrete case for the charter's rule that
  original configurations are starting points: a games console turned into a
  home computer by a cartridge, a keyboard and a tape deck. Each expansion
  changes what the machine can do and what it still cannot.
- **Japanese context.** It brings Japanese home-computing culture into the
  curriculum. The Vault entry on Subor already mentions a later Subor BASIC
  cartridge that reused programs from Nintendo's own BASIC. Whether the Hudson
  Soft entry covers Family BASIC is still to check.

## Support-surface questions

Each of these must be answered with evidence before a lineup is proposed. The
charter asks us to "name the support surface precisely".

| Question | Why it matters | Current evidence |
|---|---|---|
| Does Emu198x emulate the Famicom keyboard? | No keyboard, no BASIC | None found in docs or website |
| Does Emu198x run the Family BASIC cartridge, including its mapper and battery-backed RAM? | The cartridge is the language | None found. The NES system page records `emu198x: true` for the NES core, which does not prove this |
| Can programs be stored and reloaded, through the data recorder or the battery RAM, in emulation and in a reproducible test? | Readers must keep their work | None found |
| Can Build198x tokenise and inject Family BASIC listings for verification? | Every published BASIC lesson is execution-checked | None found in docs or website; the Build198x `basic` verb plan lives in the Build198x repository and was not checked |
| Can we legally supply the cartridge ROM, or must readers provide their own? | Affects whether lessons can run in the browser | Not checked; compare with the Spectrum ROM secret arrangement in `work.md` |
| Is there an NTSC/Japanese-model question? | Family BASIC targets the Famicom; the NES track targets NTSC NES | Not checked |

## Recommendation

Do not propose games or a module sequence yet. If the owner wants this
pursued, the next bounded piece of work is:

1. a support-surface probe: boot the cartridge in Emu198x with keyboard input,
   enter and run a three-line program, then save and reload it;
2. a sourced Vault entry on Family BASIC itself.

Only after both succeed should a track proposal be drafted through the content
factory's Track line.
