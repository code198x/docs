# Curriculum synthesis: the idea ledger

Status: step 4 of 4 is under way. D1–D5 and the minor conflicts are decided and tested; step 4 writes them into the records. Nothing else here is agreed by being listed.

## Why

On 1 December 2026 two lines of thinking reached the same diagnosis by different routes. A lesson that has to serve two goals makes a weaker game, and the skill tree's dependencies had started to design the games.

- **The agreed records** answered with short checked courses between games, keeping games as the spine ([docs#367](https://github.com/code198x/docs/pull/367)).
- **A Claude Desktop session** answered with a wider restructure: games become projects and capstones, organised in machine-first skill trees with curated paths. Its notes are `restructure-design-notes.md` in the umbrella root, uncommitted.

This ledger lists every distinct idea from both, so the best of each can be kept without either document setting the shape. The steps:

1. **This ledger:** every idea, its source and a label.
2. **Root decisions:** settle the five choices most conflicts come from, one at a time.
3. **Test:** run the result against the Spectrum tree, a stress case, a machine from outside the US, UK and Japan, and the old system's failure modes.
4. **Write it in:** agreed ideas go into the records that own them; the rest go to candidates. The notes file is then retired.

## Sources

| Key | Source |
|---|---|
| **N** | The Desktop restructure notes, 1 December 2026 |
| **R** | The records on `main`: [PROJECT.md](../PROJECT.md), [curriculum.md](../specifications/curriculum.md), [skill-branches.toml](../specifications/skill-branches.toml), the four `skill-tree.toml` files, [game-studies.md](../specifications/game-studies.md), [pattern-library.md](../specifications/pattern-library.md), [vault.md](../specifications/vault.md), the [Spectrum tree plan](2026-11-30-spectrum-skill-tree.md), and umbrella decisions |
| **P** | The course decision and pilot plan in [docs#367](https://github.com/code198x/docs/pull/367), agreed but not merged |

## Labels

| Label | Meaning |
|---|---|
| **Same** | Already agreed, perhaps in other words. Keep whichever wording is clearer. |
| **Adds** | Agreed in principle; N adds a refinement worth keeping. |
| **Conflict** | N and R answer the same question differently. **D1–D5** marks the root decision that settles it; **minor** means it can be settled on its own. |
| **New** | Nothing in R answers it, and it fits R as it stands. |
| **Infra** | Needs something that does not exist: a backend, Studio198x, a new emulator core or a generator. |
| **Scope** | In Code198x's subject scope, but R explicitly does not schedule it now. |

The labels are my first reading. Any of them can be challenged.

## The root decisions

Most conflicts trace to five choices. Settling these settles the rows that cite them.

| | Question | N says | R or P says |
|---|---|---|---|
| **D1** | What is a track's spine? | Concept nodes; games return as projects and capstones | Games are the spine; courses sit between them (P) |
| **D2** | Is there an order? | Projects in any order; missing skills picked up just in time | A track ladders up; a game's programs contain only taught code; courses in any order the tree allows (R, P) |
| **D3** | What are branches named for? | Machine areas, crafts and tracks mixed: CPU, Display, Hardware helpers, Sound hardware, Art, Inside the Machine… | What programs do, never a machine's chips: fourteen family-wide branches (R) |
| **D4** | What platform does the curriculum run on? | Optional accounts, sync, leaderboards, aggregate analytics, LTI, classroom mode, self-hosting | A static site published on a date gate; course progress in the browser, no accounts (P) |
| **D5** | Can lessons depend on Studio198x? | Studio198x is the workbench for challenges, assets, music and compiler output | Studio198x is not started and gated on Asm198x maturity and a stable Emu198x debug surface ([studio198x-absorbs-forge198x.md](https://github.com/stevehill1981/198x/blob/main/decisions/studio198x-absorbs-forge198x.md) in the umbrella) |

## Decided

### D1: games stay the spine; paths are views over the tree

Decided by the owner on 2 December 2026, choosing option C of three. The others were games as the spine with courses only (A, as in P) and the skill graph as the spine with games as projects (B, as in N).

- **The track is unchanged from P.** Games ladder up, with machine, asset and design courses between them, and every course feeds a game.
- **The skill tree is the data underneath**, as it already is.
- **Paths are curated routes through the same tree**, such as artist, musician, producer and absolute beginner. They are defined once and need no accounts.
- **Prove-it challenges** are course checks with a different entry point, so experienced learners can skip a course they already know.

**Why.** The owner did not want to drop the games ladder, only to stop weak games being made to feed the curriculum. The ladder was never the problem. The problem was games designed to carry techniques.

**What this settles.** G2: no. S12: accepted as views. S7: accepted as a course-check variant. S9: accepted where each Meet course feeds a game. G6: unchanged.

**What it changes in the records (step 4).** [curriculum.md](../specifications/curriculum.md#skill-trees) says "Open slots are the work queue. Design new productions to fill slots". That rule is how games came to be designed to carry techniques. Proposed rewording: games are chosen for being good and bring in only what their play needs. Machinery slots are filled by courses. A slot with no good game and no course waits.

**When to look again.** At the pilot review (P, step 8), look for two signals:

1. Games are still being bent to serve the tree: a brief exists to teach a later game's technique, or techniques move between games for the tree's sake.
2. Courses go unused: "show me" on most stages, or courses skipped wholesale.

Either signal strengthens option B.

### D2: games assume courses first, earlier games only when play gains

Decided by the owner on 2 December 2026, choosing option C of three. The others were games building on earlier games (A, current practice) and every game standing alone (B, as in N).

- **A game names what it assumes, preferring courses.** Machinery comes from a course, not from whichever game happened to teach it first.
- **A game may build on an earlier game only for a reason of play,** such as extending the learner's own engine. Saving teaching is not a reason. The brief states the reason, so a reviewer can check it.
- **Any game can be started.** Its page lists what it assumes; missing courses are one link away, and prove-it skips what the learner already knows.
- **"Programs contain only taught code" stays.** Every line is taught in this game, in a course it names, or in an earlier game it names.

**Why.** It follows from D1: a game that exists to set up a later game is the same fault as a game that exists to feed the curriculum.

**What this settles.** G3: yes for most games. G4: a game's page lists what it assumes; marking each item lit or unlit waits for D4.

**What it changes in the records (step 4).** The "across games" paragraph in [curriculum.md](../specifications/curriculum.md#guided-development-and-multiple-entry-points), and an "assumes" line in the [brief template](../specifications/brief.md).

**Limit.** Until courses exist for the shared machinery, games will still lean on earlier games. The pilot review shows how far courses can carry it.

### D3: branches stay named for what programs do

Decided by the owner on 2 December 2026, choosing option A of three. The others were switching to N's list (B) and adding a machine-part tag to every technique (C).

- **The fourteen family-wide branches stay** as [skill-branches.toml](../specifications/skill-branches.toml) defines them.
- **N's list goes to existing homes.** Languages are tracks. Art, Music and Game design are course strands and Craft modules. Demos and Production are productions and the finishing-and-delivering practice. Inside the Machine is the machine track.
- **Each machine's hardware shape** ("Hardware helpers: none" on the Spectrum) goes in the system profile's capability fields and the machine briefing, written when that machine's turn comes. The profile's eight fields (processor, memory, display, sound, input, storage, expansion, firmware) already match N's machine parts closely.

**Why.** Branches named for what programs do let skills transfer across machines, which paths and prove-it rely on. A per-technique hardware tag would duplicate the system profile for a view nobody needs yet.

**More groupings later.** The owner expects more groupings may be added. Branches are one way to group techniques, not the only one. A further grouping, such as by machine part, can be added when a path or page needs it, without moving any technique off its branch.

**What this settles.** S3: unchanged. S4: no; each item goes to its home. Y4's per-system tables: system profile and machine briefing material.

### D4: the curriculum stays a static site

Decided by the owner on 2 December 2026, choosing option A, with option B kept available. The options were staying static (A), static plus one anonymous counter (B), and accounts with a backend (C).

- **Progress lives in the browser,** as `ProgressTracker.astro` already does for units and as P planned for course checks. All trees are on one site, so one browser's progress covers every machine.
- **Learners can export and import a progress file,** to move devices or show a teacher.
- **"Optimise this" compares against published reference figures** and the learner's own best, not a leaderboard.
- **No analytics, accounts, classroom dashboards or LTI** are built.

**Why.** The owner wants no hosting costs for a project that earns no income. A static site also keeps personal data on the learner's device, and is the easiest thing to self-host or run offline.

**B stays available, under a condition.** The pilot review (P, step 8) can call for an anonymous counter if watching a few readers is not enough to judge D1's signals. It may report only stage and outcome (passed, failed, "show me", skipped), with no identifier or cookie, and a public page listing what is collected. It is built only if it adds no hosting cost, and gets its own short decision first.

**C is ruled out until there is demand.** Revisit when a real school or university asks, and build for that request.

**What this settles.** S5, S7, G4, G12, T11 and S12: browser progress. A3: reference figures and a personal best. O3: not now; B is the door. O2: university packs are content packaging; LTI waits for a request. O11: the export file. Self-hosting and offline: served by the static build.

### D5: lessons depend on published packages, never on Studio198x

Decided by the owner on 2 December 2026, choosing option C of three. The others were lessons never depending on Studio198x, with the website building its own features (A), and lessons built around Studio198x (B, as in N).

- **A capability a lesson needs is built as a published family package first,** in the sibling that owns that work: an asset-limit check in Build198x, a playback view in Play198x, a debugger panel with Emu198x.
- **The website uses the package now; Studio198x uses the same package when it starts.** Lessons depend on packages, never on Studio198x.
- **A small check only one lesson will use can stay in the website.** The rule applies to capabilities that are reusable or that Studio198x would plainly want.
- **Studio198x's gates are unchanged.** It is recommended as an optional tool once it exists.

**Why.** It is how the website already works: its editor runs on `@asm198x/z80`, `@asm198x/mos6502`, `@emu198x/zx-spectrum`, `@emu198x/player`, `@lang198x/amos` and `@play198x/web`, and `build198x tiles` is being built Studio-ready with a library API. It follows Studio198x's own "thin consumer" rule, builds nothing twice, waits on no gate, and fits D4 because packages cost nothing to host.

**What this settles.** T2: no. B2, B5, L6 and A2: built as packages when a lesson first needs them; the beeper views (B5) still need an owner. P step 5 leans towards Build198x's converter packaged for the browser, though the pilot decides.

**What it changes in the records (step 4).** It binds siblings, so it goes into an umbrella decision as well as Code198x's records, linked from [studio198x-absorbs-forge198x.md](https://github.com/stevehill1981/198x/blob/main/decisions/studio198x-absorbs-forge198x.md).

### The minor conflicts

Decided by the owner on 2 December 2026.

| Row | Decision |
|---|---|
| **H3** | The records' evidence rule stays, with N's tone. Present limits as decisions made under constraint, and record documented mistakes plainly, without blame or sensation. "Never as failures of individuals" is dropped, because sometimes the evidence shows one. |
| **H6** | [game-studies.md](../specifications/game-studies.md)'s lines of enquiry stay. N's six parts become questions to consider, not a template. "Rebuild it" is added as an optional closing activity, in original code, where a technique suits it. |
| **L2** | Modern links only where they illuminate, each labelled "same mechanism" or "same principle" (L1). The records' "no repetitive relevance sidebar" stands. |
| **A10** | Two levels. Every checkpoint builds and passes its checks in CI, and so does every course's reference, alternative and wrong solution, as P step 4 plans. Full executable proofs stay where a claim is load-bearing, under [executable-curriculum-proofs.md](https://github.com/stevehill1981/198x/blob/main/decisions/executable-curriculum-proofs.md). |
| **T6** | "Every tool speaks MCP" is dropped as a claim. No new rule: Studio198x's "agent-native parity" covers it where it matters. |
| **T11** | No spellbook. The owner wants the Pattern Library to stay valuable to someone who has taken no course. The library is written for a reader who has taken no course; any personal view of learned techniques is optional and never changes what the library shows. |
| **Y5** | The owner intends to cover all of the roughly 160 catalogue systems eventually, and is happy for less familiar machines to come early, though they can be harder to start on. Region is not the ordering constraint; how practical a machine is to start on is: emulator support, a toolchain and primary sources. Machines from outside the US, UK and Japan can come early wherever they are practical. |
| **Y6** | The records stand: AMOS and Blitz are full peers of Amiga assembly, never stepping stones. |

### The tagline and the notes' new ideas

Decided on 2 December 2026:

- **Tagline:** Play · Learn · Build · Understand. Learn names the courses; Understand names the Vault and the history.
- **Rules, in the records:**
  - L7: open homebrew SDKs only, never leaked ones; stop where a console runs only signed code.
  - B11: every console track's first machine course is its development setup.
  - T10: a "suggest an improvement" link and contributor credit on Vault pages ([website#1470](https://github.com/code198x/website/issues/1470)).
  - Y7: shared chips and CPU families as cross-links between trees, as tree metadata ([#371](https://github.com/code198x/docs/issues/371)).
- **Variants of existing kinds, in the records:**
  - A4, A5, A7, H2: course checks can be reference look-ups, pattern choice, analysis, or trade-offs under a budget. Open-ended answers are compared with a worked answer and don't block the next stage.
  - G11: a brief may be a demake of an open-source game or one of our own, with a demake plan.
  - G13: a scripting VM is a game, such as a text-adventure engine with its own bytecode, when a brief wants one. Nothing is written until then.
  - H7: debugging courses may step through released demos and homebrew whose licence allows it. Comparing a recreation with an original stays with game studies and "Rebuild it".
- **Parked as issues:** workbooks, O1 ([#372](https://github.com/code198x/docs/issues/372)); showcases and jams, O10 ([#373](https://github.com/code198x/docs/issues/373)); materials that suit a learner's own AI assistant instead of a hosted tutor, T7 ([#374](https://github.com/code198x/docs/issues/374)); translation, B16 ([#375](https://github.com/code198x/docs/issues/375)); board models, H5 ([#376](https://github.com/code198x/docs/issues/376)).
- **NES:** Pop-up, Orchard, Rink and Fresh Coat stand on their own. Their tree notes and briefs no longer describe them as games before Dash.

## Step 3: tests

Run on 2 December 2026 against the records on `main`, Emu198x's `main`, and the website's packages. The owner chose the cases: the Spectrum tree, the Atari 2600 as the stress case, the Pentagon 128 as the machine from outside the US, UK and Japan, and the Panasonic FS-A1 (a Japan-only MSX2) as a Japanese machine.

**No case broke a root decision.** Every fault found is in a record, a brief, a tree field or a package, and each has a fix below.

| Case | Decisions | Faults |
|---|---|---|
| Spectrum tree | Hold | Two agreed briefs are written as feeders; browser progress is keyed by URL |
| Atari 2600 | Hold | The proposal predates courses; branches need a tie-break rule; one step needs a network service; no browser package; no tree |
| Pentagon 128 | Hold | The tree can't record which models a production runs on; the browser package is 48K-only; Emu198x defers the Pentagon; sources are community references |
| Panasonic FS-A1 | Hold | Japanese sources are held only as machine translations; the free firmware has no BASIC; no browser package; no tape or disk mastering |

### Spectrum tree

The tree validates: 148 techniques (55 open slots) and 34 productions.

- **Feeder briefs (D1, D2).** Lamplight's brief says it "teaches the drawing techniques the rebuilt Meteor Storm needs". Splash! "teaches 128K paging and AY sound, which the rebuilt Meteor Storm then builds on". P already plans to move that machinery into courses; the decisions and P agree.
- **Progress keyed by URL (D4).** `ProgressTracker.astro` stores ticks under each unit's path. URLs move during rewrites, and a tick records "unit done", not "technique learned". Progress that lights nodes across machines or drives prove-it needs the tree's stable technique ids.

### Atari 2600

`platforms/atari-2600/assembly/course-proposal.md` already has a "Meet the Atari 2600" opening and eight games in order. It predates courses, and the other session's branch carries no newer direction.

- **D1: holds.** Meet the Atari 2600 becomes the first course; kernels stay in games, where they shape play.
- **D2: holds, and suits the machine.** Each game hands its frame loop and positioning code to the next, and loads cartridge machinery (bank switching, NTSC and PAL, DPC, SaveKey) into game steps. Fix: a "racing the beam" course (frame structure, `WSYNC`, the VBLANK timer, horizontal positioning) that every game assumes, and machine courses for bank switching and regions. Every 2600 game rebuilds its own kernel anyway.
- **D3: holds, with a tie-break.** Most 2600 display work fits both *Drawing the screen* and *Time and coordination*. Fix: a technique sits on the branch for what the learner gains. A two-line kernel trades resolution for cycles, so it goes on *Time*; a mid-line playfield rewrite is about the picture, so it goes on *Drawing*.
- **D4: fault in the proposal.** Downhill rally's last step suggests a PlusROM build that submits times to a network service. Fix: drop it.
- **Distinct games.** The paddle target game may overlap Brick Bash. Compare what the player does before its brief.
- **A10: a strength.** The 2600 has no system ROM, so full proofs can run in public CI. The exception is the Supercharger's loader.
- **Packages (D5):** a 2600 browser emulator with machine state, a scanline count per frame and a trace of TIA writes (Emu198x); the 6502 assembler in the browser (Asm198x, already published); playfield and player graphics conversion and cartridge mastering (Build198x).
- **Missing:** no `skill-tree.toml` and no browser emulator package. (emu198x#2375, on missile copies, is already closed.)

### Pentagon 128

- **Variants as layers (G16): holds.** Jarful, Lamplight, the Meteor Storm rebuild and Eight by One already name the Pentagon. Fault: `skill-tree.toml` has no field for models, so "tested on the Pentagon" lives only in brief prose. Fix: a `models` list on productions, shown on the map.
- **Demos (D1): holds.** The demoscene culture fits demos beside games; as a layer, the Pentagon needs no games of its own.
- **D3: holds.** Uncontended timing sits on *Time and coordination*; TR-DOS and the Beta Disk on *Beyond the machine*.
- **Evidence: holds, with a gap.** Russian-language sources fit the rules. `reference/` has ZXPRESS pages and the rusfaq Pentagon FAQ (a community reference), but nothing from the designers and no schematics. Fix: get the schematics by hand; until then, mark Pentagon timing claims as single-source community references. Where the machine came from has homes: the Vault's `culture/spectrum-clones` entry and candidate VC-0184.
- **D4 and D5: fault.** `@emu198x/zx-spectrum` builds only the 48K Issue 3 (`crates/emu198x-spectrum-web/src/browser.rs`, line 99, on Emu198x `main`). **That also blocks P's paging course**, whose stages must pass on the 128K and +2A. Fix: Emu198x adds a model choice (128K, +2A, Pentagon) to the browser package.
- **Y5: practical natively, not yet in the browser.** `machine-pentagon-128` boots with local firmware, but Emu198x's [October catalogue decision](https://github.com/emu198x/emu198x/blob/main/knowledge/decisions/october-catalogue.md) defers the Pentagon and TR-DOS. Whether its firmware may be redistributed for a browser build is unchecked.

### Panasonic FS-A1

- **One tree for a standard: holds.** Emu198x already models MSX as a shared core with per-machine slot layouts. One MSX tree, with MSX2, MSX2+ and turbo R as layers and manufacturers as variants. Lessons use the BIOS and slot search, never one maker's slot layout. Open: the website catalogue splits MSX (tier `next`) and MSX2 (tier `planned`) into two systems.
- **D3: holds.** The slot system, BIOS calls, V9938 commands, the kana character set and the JIS keyboard all fit existing branches. Japanese text is a strong *Words and text* case.
- **Evidence: fault.** `reference/` holds the MSX Datapack only as machine translations, and their reliability marking is lost in the extracts. The MSX2 Technical Handbook is not held. Fix: record each citation's translation as original, human or machine; get the Japanese originals and the Technical Handbook before any MSX2 lesson cites BIOS behaviour. The evidence standard needs a line on translated sources.
- **D1 and D2: hold, with a firmware limit.** MSX-BASIC is an appropriate built-in BASIC, but the only freely licensed firmware, C-BIOS, has no BASIC. Assembly on a cartridge is the practical first browser track; an MSX-BASIC track needs firmware the visitor supplies.
- **D4 and D5: fault.** There is no MSX browser package. Fix: Emu198x publishes one with C-BIOS bundled (its BSD licence allows it) and machine state for checks.
- **Y5: partly practical.** Emulation is broad and tested. Cartridges need no mastering, but tape and disk releases wait for Build198x and Format198x work.

### The old system's failure modes

| Failure mode | Can it recur? | Guard |
|---|---|---|
| "Coming soon" sprawl | **Yes, through new views.** Paths, a game's "assumes" list and a genre catalogue could all show unagreed work. | Public views show only published and agreed productions. Open slots and proposals stay in the tree. |
| Games bent to feed the tree | **Present today** in the Lamplight and Splash! briefs. | D1's rewording of the slot rule and D2's "assumes" line. Add a review question to the brief template: would this game be worth making if no later game existed? |
| Lessons serving two goals | **No.** Courses carry machinery; game units recap it. | Watch for a course bent to one game; each course keeps its own running theme. |
| Code used before it's taught | **No.** D2 keeps the rule, and `skill_tree.py` already fails agreed work that doesn't follow what its techniques need. | Prove-it counts as taught. |
| Waiting on unbuilt tools | **Not on Studio198x** (D5), but the paging course waits on one Emu198x browser-package change. | An ordinary package issue under D5: [emu198x#2427](https://github.com/emu198x/emu198x/issues/2427). |
| Lost progress (new with D4) | **Yes**, while progress is keyed by URL. | Key course progress by technique id. |

### What step 3 adds to step 4

Record changes:

1. **curriculum.md:** the branch tie-break rule; public views show only published and agreed work.
2. **Evidence standard:** a line on translated sources, recording each citation's translation as original, human or machine.
3. **Skill trees:** a `models` list on productions. Course progress keyed by technique id, which goes in the course specification (P, step 1).
4. **Brief template:** the "assumes" line (D2) and the review question above.
5. **When their turn comes:** the 2600 proposal reworked around a racing-the-beam course, with no network step and a distinct paddle game; an MSX tree, after deciding whether MSX2 is a layer or its own catalogue system.

Emu198x issues, for the Emu198x session:

1. **Filed as [emu198x#2427](https://github.com/emu198x/emu198x/issues/2427):** a model choice in `@emu198x/zx-spectrum` (48K, 128K, +2A, and room for the Pentagon), the paging latches, reads of a named RAM bank, and AY state through `query`. This blocks P's paging course.
2. **Not needed:** machine state for the page. Published `@emu198x/zx-spectrum` 0.7.0 already has `readMemory`, `debugState`, `query` and `frameRgba`, and the website's Assemble-and-run component already uses them. P's step 3 is met for the 48K.
3. **Later, when their machines' turn comes:** browser packages for the 2600 (with a scanline count and TIA trace) and MSX (with C-BIOS).
4. **Emu198x's own decision:** bringing the Pentagon into its quality bar.

## Open pull requests and issues that feed in

Checked on 2 December 2026, after #367 merged.

### Pull requests

All four still merge cleanly with `main`.

| PR | Fits the decisions? | Note for step 4 |
|---|---|---|
| [#310](https://github.com/code198x/docs/pull/310) Eight by One, a multicolour demo | Yes: a demo beside the games, naming its models, the Pentagon among them | It edits [brief.md](../specifications/brief.md), as step 4 will (the "assumes" line). Merge #310 first, or rebase step 4 on it. Its Pentagon timing row is "to be sourced", the gap step 3 found; it is also the case for a `models` field. |
| [#324](https://github.com/code198x/docs/pull/324) a flooded-complex exploration game | The game, yes: it starts from play | Its "wider Spectrum lineup" section was superseded by the Spectrum tree on 30 November. Cut it before the brief is agreed. |
| [#317](https://github.com/code198x/docs/pull/317) cassette economics | Yes: a paper exercise (A8) for the business strand (B7) | It is the pilot for #278. |
| [#318](https://github.com/code198x/docs/pull/318) from paper to pixels | Yes: a paper exercise (A8) | It is the pilot for #277. It builds on Crates unit 7, which the agreed BASIC rewrite will change. Its links are pinned, so it still works; recheck it after the rewrite. |

### Issues

| Issue | Feeds | Note |
|---|---|---|
| [#10](https://github.com/code198x/docs/issues/10) curriculum discovery and the route-map decision | S12, G4 | Paths over the tree (D1) are a candidate answer to its open question, whether an interactive route map adds value. Its syllabus summaries meet G4's "assumes" list. |
| [#277](https://github.com/code198x/docs/issues/277) analogue-first design and connected learning journeys | S12, A8 | Its journeys are paths by another name; the absolute-beginner and non-programmer routes belong with it. It calls the promise "Learn. Build. Understand."; PROJECT.md says "Play · Build · Understand". Settle the wording in step 4. |
| [#278](https://github.com/code198x/docs/issues/278) The Business of Making Games | B7 | Already planned as an optional Craft strand. N adds publishing then and now, piracy and marketing; take those as candidate topics there, not a new branch. |
| [#279](https://github.com/code198x/docs/issues/279) the Coverage and Learning Map | S12, G4 | The coverage map reports what is taught; paths route through it. Paths must not become a second inventory. Its gap register already assigns G4 to #277, G5 to #278 and G6 to #117. |
| [#117](https://github.com/code198x/docs/issues/117) the Pattern Library, with families #138–#161 and about ninety per-machine children | T11, T12, Y5 | The library is already being built across about thirty machines, ahead of any track and independent of courses, as T11 asks. Its routines live in code-samples, so D5's package rule does not apply to them. |
| [#131](https://github.com/code198x/docs/issues/131) drawing patterns and Maths for Games | S5, L1 | Concept links between the library and the maths, in the spirit of concept nodes. |
| [#3](https://github.com/code198x/docs/issues/3) readiness for six machines | Y5 | Y5's practicality test in action. Its MSX row matches step 3: choose a concrete configuration and firmware first. The capture runner maps only the Spectrum, C64, NES and Amiga. |
| [#4](https://github.com/code198x/docs/issues/4), [#5](https://github.com/code198x/docs/issues/5), [#6](https://github.com/code198x/docs/issues/6) Vectrex and the 6809 machines | Y4, Y5, Y7 | #5 recommends the Dragon 32 first because it is the only 6809 machine Emu198x runs: Y5's rule. The 6809 family is a Y7 cross-link. |

After the synthesis, on 2 December 2026:

- #10 closed. Its skills-list work moved to [website#1471](https://github.com/code198x/website/issues/1471); paths answer the route-map question; the photographs were already done.
- #277 closed. Journeys became paths, the paper pilot is #318, the modern-connection work sits in Present-day relevance, and the no-AI-required principle moved to [#374](https://github.com/code198x/docs/issues/374). Its coverage gap (G4) moved to #318.
- #279 stays open. It should link to the skill trees instead of keeping a second inventory.
- #278 stays open, with piracy added as a candidate topic.
- #117, #131, #3 and #4–#6 are unaffected.

## The ledger

### Structure

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| S1 | The machine is the entry point, with a skill tree per machine | N, R | Same | `platforms/<system>/skill-tree.toml` |
| S2 | Trees are generated from linked data, not hand-built | N, R | Same | `scripts/skill_tree.py` renders each map |
| S3 | Generic branch names shared by every machine, machine-specific work beneath ("moving objects" is hardware sprites on the C64, software sprites on the Spectrum) | N, R | Same | The principle is agreed; the branch list is not (S4) |
| S4 | N's branch list: Meet, Languages, CPU, Display, Moving objects, Scrolling and raster, Hardware helpers, Sound hardware, Input, Timing, Memory and media, System software, Game systems, Art, Music, Game design, Production, Inside the Machine, Demos | N | Conflict D3 | Several entries are other things in R: Languages are tracks; Art, Music and Game design are course strands and Craft modules; Inside the Machine is the machine track; Demos are productions |
| S5 | Concept nodes, the same on every machine; complete one and it lights up in every tree | N | New | R's nearest are Foundations, Maths for Games and The Craft (language-neutral), and `shared_with` between tracks of one system. Lighting up across trees needs progress that crosses systems (D4) |
| S6 | Implementation nodes, machine-specific | N, R | Same | R's techniques |
| S7 | "Prove it" challenges to skip an implementation node known from another machine | N | New | Fits P's checked challenges and "a way past every check" |
| S8 | Prerequisites are guidance, not gates | N, R, P | Same | "Links help; they never lock" (R); "no one is blocked" (P) |
| S9 | A "Meet" module opens every branch (Meet Sprites, Meet Fixed-Point, Meet Matrix Algebra, Meet Game Design, Meet the Business of Games): what and why, one small win, where next | N, P | Adds | P makes Meet BASIC and Meet Assembly each track's first course. Extending the shape to branches is new; under P each must still feed a game |
| S10 | Teach within one machine per track; other machines appear as sidebars | N, R | Same | R: "explain what transfers and what changes" |
| S11 | Start shallow: fewer excellent nodes beat many thin ones | N, R | Same | R: "prefer a useful, bounded contribution over an unfinished branch" |
| S12 | Paths: curated routes over the shared graph (game programmer, artist, musician, producer, modern relevance, absolute beginner, university), so switching loses nothing | N | New | R's Play · Build · Understand invitations are the closest. C-first is L6 |
| S13 | One path definition generates the online route, the workbook and any university pack | N | New, Infra | Needs a generator; see A15–A16 |

### Games and other productions

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| G1 | Diagnosis: a lesson serving two goals makes average games | N, P | Same | P's evidence: masked sprites and AY moved between games; Lamplight existed to serve Meteor Storm |
| G2 | Games become projects and capstones rather than the spine | N | Conflict D1 | |
| G3 | Projects in any order, missing skills picked up just in time | N | Conflict D2 | R: a track ladders up; programs contain only taught code; across games, show exactly which files are reused |
| G4 | Each project page shows the nodes it draws on, lit or unlit | N | Adds | R derives what a production needs from prerequisites; lit or unlit needs progress (D4) |
| G5 | A genre catalogue per machine, including the gaps and the impossible-looking achievements | N, R | Adds | R: "as many genres as practical". The achievements suit game studies. R's "unagreed plans stay off the site" limits what a public catalogue shows |
| G6 | Capstones as "boss fights"; the strongest capstone is a game released for real | N, R | Adds | R: a track aims for a capstone. Real release is new |
| G7 | Demoscene: effects, undocumented behaviour, size-coding, demo craft, releasing at parties | N, R | Same | R: demos are finished productions beside games; Eight by One is proposed (docs#310). N's open question "where does the demoscene sit?" is answered |
| G8 | Each demo effect becomes a Pattern Library entry | N | Adds | |
| G9 | Demo reference effects double as Emu198x regression tests in CI | N | New | Binds Emu198x: an umbrella decision, filed with the Emu198x session |
| G10 | Porting: data ports and engine ports; port your own game, same CPU then cross-CPU | N, R | Adds | R's abstraction and portability progression; R also says "not an automatic porting programme" |
| G11 | Demaking: reimagine a modern game for old hardware, with an assessable demake plan; open-source or original games only | N | New | |
| G12 | Enhancement machines inherit from the parent tree (Next, MEGA65, Vampire) | N, R | Same | R has tracks `next-basic`, `next-z80n`, `mega65`, `vampire`; N adds that progress carries over (D4) |
| G13 | Scripting VMs: build a bytecode interpreter, port it, link to Lua, .NET and WebAssembly; Lang198x could supply the language | N | New | The Lang198x part binds a sibling |
| G14 | 128K as "with 128K" extensions on nodes, not a separate branch | N, R, P | Same | R folds post-period enhancements into classic productions; Splash! as a 48K game with 128K extras waits for the pilot |
| G15 | The capstone's release medium is a choice: tape, +3 disk, Interface 2 cartridge | N, R | Adds | R's finishing and delivering progression; Meteor Storm ends in a cold tape load |
| G16 | Variants are layers on one tree; nodes show which variants they are tested on | N, R | Same | R: a demo names the models it supports |

### Branches beyond code

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| B1 | Foundations and maths as shared concept nodes | N, R | Same | |
| B2 | Asset creation within each machine's real limits | N, R, P | Same | P's asset strand; the Studio198x part is D5 |
| B3 | Music and sound, including writing the players: drivers, arpeggios, samples on hardware not built for them | N, R | Same | R's Sound branch and Sound and Music Craft module |
| B4 | Sound hardware as three tiers: easy (SID, Paula), workable (AY), merely possible (beeper) | N | Adds | A framing, not a structure |
| B5 | Beeper music in four views: musical, machine, cost, live constraint | N | New, Infra | Needs Studio198x or Play198x (D5) |
| B6 | Game design, including "design under constraints" | N, R, P | Adds | R's Game Design module; P's design strand. The constraints angle is new |
| B7 | Production and the business of games: scoping, team roles, QA, publishing then and now, piracy, marketing, mastering | N, R | Adds | R covers scope, packaging and distribution as practices; docs#317 drafts a cassette economics pilot. Business as a strand is new |
| B8 | Compression: RLE, LZ, bit-packing, real packers, crunchers, with modern links | N, R | Same | R's data branch; "compression follows a demonstrated constraint" |
| B9 | Randomness: generators, hardware seeds, determinism, procedural worlds, designing with randomness | N, R | Same | R's randomness and reproducibility progression; N adds named hardware sources and the Elite case |
| B10 | How games were really developed: on the machine, cross-development, dev kits, asset pipelines, in-house tools, debugging without a debugger | N, R | Same | R's "Hardware configurations and cross-development" |
| B11 | Every console track opens with its development setup: then, homebrew now, the 198x toolchain, real hardware, other tools credited | N | New | |
| B12 | Input: keyboards, joysticks, paddles, light guns, mice | N, R | Same | R's Input branch lists exactly these |
| B13 | Connectivity in period: link cables, Econet, MIDI networking, Prestel and Micronet, QuantumLink, Meganet, XBAND | N, R | Adds | R's "Beyond the machine" branch; networking agreed as a branch with more than one production |
| B14 | Modern Wi-Fi modems as enhancement layers | N, R | Same | Post-period enhancements |
| B15 | Emu198x must emulate link cables, serial ports and modems for checks | N | Infra | Emu198x issues |
| B16 | Translating the curriculum | N, R | New | R: remove language barriers "where feasible"; no plan exists |

### Machines, people and history

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| H1 | Why each machine's limits exist, and the people behind them | N, R | Same | R's machine track and the Human engineering thread |
| H2 | Design-decision exercises: given this budget and these parts, what do you give up? | N | New | Suits the machine track or a machine course |
| H3 | Never about blame: present limits as decisions under constraint, "never as failures of individuals" | N, R | Conflict, minor | R already asks for care, but also says "preserve their mistakes" and "acknowledge documented wrongdoing proportionately". N's wording goes further than the evidence rules |
| H4 | Cite interviews and oral histories; invite the people involved | N, R | Same | Vault participant accounts; outreach |
| H5 | 3D models of the machines: clickable chips, live sync with Emu198x, layers of zoom, board revisions | N | New, Infra | Large; needs an Emu198x bus-activity surface |
| H6 | Case studies of classic games in a fixed six-part shape, ending in "rebuild it" | N, R | Conflict, minor | R's game-studies.md covers this, with lines of enquiry "not compulsory equal-length sections". "Rebuild it" Adds |
| H7 | Explore anything: disassemble a demo or homebrew release and step through it; compare a recreation with the learner's own copy of the original | N | New | Rights-sensitive; the curriculum never distributes commercial software |

### Modern links and later eras

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| L1 | Each modern link is labelled "same mechanism" or "same principle" | N | Adds | Enforces R's "explain the limits" |
| L2 | Every concept node carries modern links | N, R | Conflict, minor | R: "Do not add a repetitive relevance sidebar to every lesson" |
| L3 | The object-table to ECS story | N | Adds | A strong worked example of L1 |
| L4 | The long arc: PC era, nearly-modern consoles, GPUs | N, R | Scope | R's subject-scope exception allows it; R "does not schedule a modern-system track" |
| L5 | A DOS PC taster in the first release: Mode 13h, palette cycling, a raycaster | N | Infra, Scope | Emu198x has no x86 or VGA core |
| L6 | C-first path and mixed C and assembly projects, with a compiler output view | N, R | Scope | R: C "may become relevant later; not the present priority" |
| L7 | Open homebrew SDKs only, never leaked ones; stop where consoles need signed code | N | New | A sound rule whenever later consoles arrive |

### Assessment

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| A1 | Emulator-checked challenges: assertions on registers, memory or screen | N, P | Same | P: checks look at outcomes, not code |
| A2 | "Debug this" with Debug198x | N, R | Adds | R's testing and diagnosis progression |
| A3 | "Optimise this", with leaderboards | N | New, Infra | Leaderboards need a backend (D4). curriculum.md: no gamification "without an educational need" |
| A4 | "Work from the reference": find a register or read a timing table in the Vault | N | New | |
| A5 | "Which pattern fits?" | N | New | |
| A6 | Design tasks: spot the problem; design a level for a prebuilt engine | N, P | Adds | P's design strand, checked by scripted play |
| A7 | Analysis tasks: port analysis, demake plans | N | New | |
| A8 | Paper exercises: hand-tracing, number conversion, grid design | N, R | Same | R: shared units may produce a trace, diagram or paper experiment |
| A9 | Failed checks give hints through Asm198x and Debug198x, linking to the lesson | N | New | Binds siblings |
| A10 | Every lesson's reference solution tested in CI | N, R | Conflict, minor | R's [executable-curriculum-proofs.md](https://github.com/stevehill1981/198x/blob/main/decisions/executable-curriculum-proofs.md) rules out a proof for every unit; plain build checks already run per checkpoint. Settle which N means |
| A11 | Quizzes and knowledge checks | N, R | Same | curriculum.md "Checking understanding" |

### Toolchain, Vault and Pattern Library

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| T1 | Every family tool has a role in the learning path | N | Adds | |
| T2 | Studio198x as the learner's workbench | N | Conflict D5 | |
| T3 | Byte-identical disassemble-and-reassemble round trip in CI | N, R | Same | Asm198x already verifies by byte identity |
| T4 | Symbols and source maps carried through build, link and debug | N, R | Same | Debug198x v1 |
| T5 | Integrated on the surface, modular underneath: formats first, then tools, then the shell | N, R | Same | The Studio198x decision: a thin consumer |
| T6 | Every tool speaks MCP | N | Conflict, minor | Stated as fact. Emu198x and Cat198x do; the Asm198x, Build198x and Debug198x agent docs don't mention it. The Studio198x record's "agent-native parity" is the nearest rule |
| T7 | An AI tutor grounded in the real machine; using one is the learner's choice | N | New | Fits "open by design" |
| T8 | LSP and DAP adapters to reach VS Code | N, R | Same | Lang198x's LSP is future work; Studio198x's front end is open |
| T9 | Credit the tools that paved the way, with an "other tools" note wherever a 198x tool is used | N, R | Adds | Meet Assembly already supports an independent Pasmo route. Name each tool exactly |
| T10 | The Vault in our own words with citations; a visible "suggest an improvement" link; contributor credit | N, R | Adds | vault.md covers the evidence; the link and credit are new |
| T11 | The Pattern Library as a "spellbook" that fills as nodes complete | N | New | Gamification: needs a stated educational purpose (curriculum.md) and progress (D4) |
| T12 | One concept links its lesson, pattern, Vault page and challenge | N, R | Same | The Pattern Library's one-technique, many-implementations direction (approved 19 October 2026) |

### Audience, platform and outreach

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| O1 | Workbooks from the same content: a foundations volume and one per platform, answers at the back, QR links, free PDF and print on demand | N | New, Infra | N says readers have asked for them |
| O2 | University packs: outcomes, instructor notes, autograding, LTI, self-hosting | N | New, Infra | LTI and self-hosting are D4 |
| O3 | Analytics: aggregate per node, opt-in for more, minimum group sizes, short retention, a public list | N | Infra | D4 |
| O4 | Progress stored locally by default | N, P | Same | |
| O5 | Under-18s and the Children's Code | N, R | Same | N leaves it open; R answers it: children are equally welcome. What the Children's Code then requires is still open |
| O6 | Something visible or audible early, short loops, varied activity, stories, room to stretch | N, R, P | Same | R's Usborne-style approach; P's short stages |
| O7 | Each route opens with a playable version of where it leads | N | Adds | |
| O8 | No manipulative engagement: no streaks, guilt or scarcity | N, R | Same | curriculum.md: no time pressure; progress never depends on a score |
| O9 | A four-question checklist for every node: see or hear, one session, transfers, leads somewhere | N | Adds | |
| O10 | Showcases and game jams | N | New | |
| O11 | Classroom mode for schools, clubs and museums | N | Infra | D4 |
| O12 | Accessibility, including colour-independent asset tasks | N, R | Same | R and P's specification step |
| O13 | Authoring templates for node, challenge, Vault page and pattern | N, R | Adds | R has brief, unit and content-creation specifications; course and challenge templates are new |
| O14 | Licences: Creative Commons prose, MIT code | N, R | Same | CC BY 4.0 and MIT |

### Systems

| # | Idea | Src | Label | Notes |
|---|---|---|---|---|
| Y1 | The Spectrum gets the first full tree | N, R | Same | |
| Y2 | BASIC optional; assembly is a direct entry | N, R | Same | |
| Y3 | 48K timings by default | N, R | Same | |
| Y4 | Fifteen more early systems, each with a branch table | N, R | Scope | R has trees for the C64, Amiga and NES; the rest are candidates |
| Y5 | The list is all US, UK and Japanese mainstream machines | N | Conflict, minor | R: "coverage is worldwide". No socialist-bloc lane, no Thomson, no PC-88 or X68000; the TI-99/4A is missing though Machine198x models it |
| Y6 | AMOS and Blitz as "optional on-ramps" to Amiga assembly | N | Conflict, minor | R: AMOS and Blitz are peers of assembly, "never a stepping stone" |
| Y7 | CPU families and shared chips (AY, SN76489, 6845, TMS9918) as cross-links between trees | N | New | Could be tree metadata |
| Y8 | Arcade hardware deferred | N | Scope | |
| Y9 | Missing emulator functionality is a bug; the curriculum becomes Emu198x's prioritised backlog | N | New | Binds Emu198x: an umbrella decision |
| Y10 | Full cycle accuracy for every emulator | N, R | Same | Emu198x RULES.md already requires it |

## In the records, missing from the notes

A synthesis that started from N would lose these. Each stays unless a decision removes it.

- **Play · Build · Understand:** playing, investigating, art, sound and writing are full ways in, not routes to programming.
- **Physical games:** card, board and paper play are in scope.
- **Distinct games:** each new game is compared with existing ones for what the player does, and every new assembly game is original.
- **Finished-production standards** for games, demos, tools and apps, and the raised BASIC bar.
- **Open slots as the work queue:** new games are designed to fill the tree's open techniques, good games first.
- **The evidence standard:** precise citations, and claims, builds, emulator checks and hardware checks kept distinct.
- **Unagreed plans stay off the site.**
- **Executable proofs where a claim is load-bearing**, not on every unit.
- **The Craft modules:** Game Feel, Game AI, Game Data and Algorithms, and Graphics and Animation do not appear in N.

## Open questions in the notes that the records answer

- **Where the demoscene sits:** demos are productions beside games (G7).
- **Whether under-18s are an audience:** yes (O5).
- **How case studies handle rights:** game-studies.md sets the process; the UK quotation question is still worth a check before publishing (H6).

## Next

Step 4 is under way:

- [#370](https://github.com/code198x/docs/pull/370) writes D1–D5, the minor decisions and step 3's record fixes into `PROJECT.md`, `curriculum.md`, `brief.md`, `game-studies.md`, `pattern-library.md`, the Spectrum track page and four trees' notes.
- The umbrella decision `lesson-capabilities-ship-as-family-packages.md` (D5) is on the umbrella's `main`, linked from the Studio198x decision and the index.
- [emu198x#2427](https://github.com/emu198x/emu198x/issues/2427) asks for a model choice in the browser Spectrum.
- [#371](https://github.com/code198x/docs/issues/371) carries the tooling: a `models` list on productions, and course progress keyed by technique id.

#370 also carries the tagline, the new course-check kinds, the console setup and SDK rules, the demake rule and the NES wording.

Still open: retiring the notes file once #369 and #370 merge.
