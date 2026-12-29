# Current work

This file holds bounded next work and proposals. [PROJECT.md](PROJECT.md) owns agreed direction; source files, catalogues and Git establish implementation state. The linked specifications and evidence records own the detail of finished work. Remove an item when it is done; do not keep a second status history here.

## Proposal: a Spacewar-inspired curriculum game

Consider one or more original two-player space-duel implementations, informed by [the Spacewar study](studies/spacewar/study.md) and its home-computer comparisons. The owner explicitly wants this considered; it is not an agreed lineup, assigned system, promised release or instruction to begin building. Keep the current delivery queue intact.

Evaluate where rotation, thrust/velocity, inherited projectile motion, wrapping, object lifetimes, collisions and optional gravity make a coherent progression. Start with a playable small duel and add meaningful rules in working stages. Separate implementations are worthwhile only where language, input or display constraints reveal different useful solutions. The eventual scope could be a full game; it is not restricted to isolated demonstrations. Conversely, other studies may yield just a bounded example or no implementation.

Use original code, graphics, sound, wording and presentation. Check reuse licences and the intended title/branding before commissioning the build; neither historical influence nor attribution grants permission. Record the teaching purpose, target, rights decisions and finish bar in the relevant game brief before admitting it to a track.

## Proposal: expand existing tracks, then a BBC Micro BASIC track

On 16 December 2026 the owner moved the BBC Micro's first three steps ahead of the rest of this list; they are in [Do next](#do-next). The other items are proposals awaiting agreement under the content factory's track and production gates, and do not change the current delivery queue.

1. **Existing systems** ([index](platforms/README.md#track-expansion-proposals)): the Bandstand tool, the Copperplate intro, a C64 `machine` briefing and a Family BASIC feasibility note. Copperplate would supply the real OS-return requirement that the "Loading recovery and OS return" item below waits for.
2. **Lineup overlap** ([review](audit/2026-11-lineup-overlap/REPORT.md)): agree or reject each recommended change to a coming-soon slot. The Spectrum's coming-soon slots are retired under the [Spectrum skill tree](platforms/sinclair-zx-spectrum/curriculum.md), so the review's Spectrum recommendations lapse. Golf belongs to the BBC Micro's *Fairway* (owner, 16 December 2026), so the AMOS *Bounce Back* slot needs a different game.
3. **The rest of the BBC Micro ladder** ([ladder](platforms/bbc-micro/basic/ladder.md#the-ladder)): the four steps after *Tideline*, including whether *Lookout* is the capstone.

## Rebuild Dash with late-era art and scrolling levels

The owner agreed the [plan](plans/2026-12-01-dash-rebuild.md) and its ten decisions on 1 December 2026. The [brief](platforms/nintendo-entertainment-system/games/dash/brief.md) records the game. Dash becomes a cross-country race on NROM: scrolling stages that grow from three screens to six, a finish banner against a stage clock, and a 16×24 runner with late-era movement. It adds a sprite-0 status bar, NTSC and PAL adaptation, five stage palettes, a title screen, and animation in both sprites and background. The course grows to about 35 units, and every lesson is rewritten. It adds a debugging unit, an assist option, and a closing unit where learners design their own stage. A polished stage 1, playtested with real people, comes before the rest of the game, and stage lengths are settled from that playtest. The [art board](platforms/nintendo-entertainment-system/games/dash/art-board/README.md) shows the target look running within the cartridge's limits.

- [ ] **Reworked for mid-track (1 December 2026).** Dash, rebuilt is fifth on the [NES skill tree](platforms/nintendo-entertainment-system/curriculum.md), after Pop-up, Orchard, Rink and Fresh Coat. The plan and brief now give it seven techniques of its own, a rival runner on every stage, and about 27 units. Old Dash addresses redirect across the earlier games when the rebuild replaces today's Dash.
- [ ] **Pop-up, the first new game (1 December 2026).** The [brief](platforms/nintendo-entertainment-system/games/pop-up/brief.md) is agreed. Next comes its art board, which decides whether the finale critter stays, then a prototype of rounds 1–4 for the first playtest. Three more new games follow before Dash, rebuilt. Game 2, [Orchard](platforms/nintendo-entertainment-system/games/orchard/brief.md), was agreed the same day: a catching game with banking, a title screen and two players. Game 3, [Rink](platforms/nintendo-entertainment-system/games/rink/brief.md), was agreed the same day: a skating time trial with momentum, medals and a race; its conversion units wait for build198x#136. Game 4, [Fresh Coat](platforms/nintendo-entertainment-system/games/fresh-coat/brief.md), was agreed the same day: a single-screen painting platformer with tile collision, jumps, ladders and a debugging unit. All four games before Dash, rebuilt are now agreed; reworking Dash's plan and brief for its place after them is next.
- [ ] **Step 2:** an NES tile converter for Build198x ([build198x#136](https://github.com/build198x/build198x/issues/136)), the tool learners use to make the graphics. It's needed whichever game comes first.
- [ ] **Steps 3–8:** as the plan sets out. The queued items R4e, C09c and C09e fold into the rebuild.

## Rebuild Flock as a herding game

The owner agreed the [plan](plans/2026-12-01-flock-rebuild.md) and its ten decisions on 1 December 2026, after a visual review found Flock far below the Amiga's bar and reading as *Frogger*. Flock becomes a herding game: the player is the sheepdog, driving a flock of about twelve sheep through gates into the fold, past dry-stone walls, a stream and a fox. Each of six single-screen fields has a quota to pen before the clock runs out, with three tries. The same day the owner moved Flock out of the first-game slot, so its limits come from the game rather than from being first. In the [Amiga skill tree](plans/2026-12-01-amiga-skill-tree.md) it sits mid-track as the sprite showcase: it introduces flocking, sprite reuse, an attached 15-colour dog and colour cycling, and earlier new games teach the motion, Blitter, Copper, sample, tracker and hardware-collision techniques it uses. It takes a late-era look: a living field with colour cycling and a palette per field, richer characters and effects, a title picture and a tracker title tune. Today's Flock stays published as the opening game until a new first game replaces it. The course is about 30 units, and every lesson is rewritten. A herding prototype of field 1, playtested with real people, comes before the rest of the game.

- [ ] **Step 1:** rewrite the Flock `brief.md` and `per-unit-plan.md` for the herding game.
- [ ] **Step 2:** a Build198x `image` target for Amiga hardware sprites, and a converter from a field PNG to map data.
- [ ] **Steps 3–5:** the art board, the herding prototype and its playtest stand alone, so they can run now.
- [ ] **Steps 6–10:** wait for the earlier games Flock builds on. The queued item R4e's Flock half folds into the rebuild.

## Rebuild the C64 curriculum on its skill tree

The owner agreed the [C64 skill tree](plans/2026-12-01-c64-skill-tree.md) on 1 December 2026. Starfield gets a late-era look and moves to where its techniques are taught, as Flock did. The C64 BASIC course is rewritten, as the Spectrum's was, because its eight published games are 19 to 50 lines long; the rewrite aims at the raised BASIC bar, the best pure-BASIC games of the mid-to-late 1980s. The old coming-soon titles retire.

- [ ] **Rebuild Starfield** to its [agreed plan](plans/2026-12-01-starfield-rebuild.md): constellations that hunt the player's column and fill a sky chart. Steps 1 to 5 (brief, Build198x C64 sprite and character-set target, art board, prototype, playtest) can run now; the full game waits for the earlier games it builds on.
- [ ] **Rewrite the C64 BASIC course** to its [agreed plan](plans/2026-12-01-c64-basic-rewrite.md): a rewritten Meet C64 BASIC and eight games (Darts, Penalty shoot-out, Artillery duel, Fishing, Pipeline, Trader, Lift operator, Rhythm). Start with Rhythm's feasibility prototype; Reflex and Quizmaster retire. Give each stage of the rewritten Meet C64 BASIC a clear finish a check can test; its checked stages arrive with the BASIC checker ([course pilot](plans/2026-12-01-course-pilot.md), step 4b), and the rewrite doesn't wait for it.
- [ ] **A Commodore 128 skill tree,** as its own system, agreed in principle on 1 December 2026.

## Test the showcase shape with one Spectrum slice

The owner agreed on 8 December 2026 to test showcases, small teaching games and courses with one finished slice before the rest of the Spectrum lineup or the other systems' rebuilds follow ([PROJECT.md](PROJECT.md#current-work-and-authority)). The items below under "Pilot courses" and "Replace the Spectrum lineup" that belong to the slice come first.

- [ ] **Languages course** in Foundations, One Job, Four Ways: machine code, assembly, BASIC, FORTH, AMOS, Blitz and C. The [brief](foundations/courses/languages/brief.md) is a proposal awaiting agreement; one course serves every system, shown on the Spectrum. From Source to Silicon stays as the longer explanation it links to.
- [ ] **Meet Assembly,** revised, not rewritten (agreed 8 December 2026): add a lesson on ROM routines, trim lesson 1 to a recap of the languages course, add checked stages, and lead into Meteor Storm.
- [ ] **A sprite the Spectrum can show,** the asset course, to be re-evaluated along the way.
- [ ] **Meteor Storm in layers,** in place of Orchard, which the owner dropped after play on 9 December 2026. The [layer map](platforms/sinclair-zx-spectrum/games/meteor-storm/layers.md) is a proposal awaiting the owner's check. Next: agree it, then split the tree's one production into its courses and layers.
- [ ] **Animating a sprite,** the second course.
- [ ] **Outer Hull,** the showcase: brief and art board first. A working choice.
- [ ] **Owner playtest** of the whole slice, then decide the shape.

## Rename the shared subjects

"The Craft" is retired in favour of Game Design and Art and Sound, and The Business of Games is a new subject ([PROJECT.md](PROJECT.md#a-connected-curriculum)).

- [ ] Bring the specifications that still say "The Craft" into line, starting with the [coverage map](specifications/craft-coverage.md) and [curriculum design](specifications/curriculum.md).
- [ ] Plan the website change: navigation, the `craft` addresses and their redirects.
- [ ] **Give the shared subjects a skill tree.** The skill-tree script reads only `platforms/<system>/skill-tree.toml` and has no links between trees. It needs a home for the shared tree, edges from a system's tree into it, and the website's reader to match. Start the tree with the languages course alone; add each existing module when it next gains checked stages, not all at once.
- [ ] Brief The Business of Games: how games were made and sold, and finishing and releasing your own.

## Proposal: show what changes between systems

The owner suggested on 8 December 2026 that progress record which system a technique was learned on. A learner who arrives at a technique they have passed on another system could then be shown what differs here. The course patterns already hold that comparison in their "what changes by machine" columns, and shared technique ids say which ideas are the same. It is a proposal: nothing is designed or agreed. It must keep progress in the learner's browser, and exported progress files must still load.

## Pilot courses on the Spectrum

The owner agreed on 1 December 2026 that games are the spine of a track and short courses sit between them, in three strands: machine, asset and design. Every stage of a course ends in a challenge checked in the browser ([PROJECT.md](PROJECT.md#entry-and-progression)). The Spectrum pilots two courses before they spread.

- [ ] **Pilot courses** to the [agreed plan](plans/2026-12-01-course-pilot.md): a course specification, courses in the skill tree, machine state for the page, checked challenges, asset checks, then a 128K paging course and a sprite course, and a pilot review. Step 1, the specification, can start now.

## Replace the Spectrum lineup

On 4 December 2026 the owner agreed the [lineup plan](plans/2026-12-04-spectrum-lineup-replacement.md): every Spectrum game, tool and demo is replaced by four tracks designed from nothing, recorded in the [Spectrum skill tree](platforms/sinclair-zx-spectrum/curriculum.md). It supersedes the BASIC rewrite, the Meteor Storm rebuild and the briefs for Jarful, Lamplight, Splash!, Allotment, the flooded complex and Signwriter. The published games stay until the games that replace them ship.

- [ ] **Garage Door,** unproven (the owner, 9 December 2026): it keeps its place after Meteor Storm only if a prototype is played and liked. Build a rough native prototype before any more work on its brief to its [brief](platforms/sinclair-zx-spectrum/games/garage-door/brief.md), agreed for now on 4 December 2026, then a stress pass against it that attacks soft and hard shots, the fixed serves and the one-week arc first (plan step 4).
- [ ] **Hoard,** the first BASIC game: the same, once Garage Door's prototype is under way (plan step 5).
- [x] **Meet BASIC:** the [course](platforms/sinclair-zx-spectrum/courses/meet-basic/brief.md) that leads into Jam Jar was published on 17 December 2026 (plan step 6).
- [ ] **Rewrite the Meet Assembly brief** to lead into the new first game (plan step 6).

## Proposal for an Atari 2600 assembly course

The owner agreed the direction in principle: Meet the Atari 2600 followed by eight games, with advanced display and cartridge techniques taught inside the games. The [course proposal](platforms/atari-2600/assembly/course-proposal.md) sets out the checkpoint sequence, target configurations and tool verification. The first bounded delivery proposed there is the gate game and the introductory build-and-run path. Review the introduction and game brief before commissioning that delivery.

## Do next

1. **ZX Spectrum.** Focus near-term curriculum delivery on the Spectrum. Start with the [BASIC first session](guides/first-session/README.md). Use a Codex walkthrough of the published instructions to check that the activity is easy to find and that the steps to run, change, save and reopen the program work as written. Record the configuration and any reproducible issues, then fix confirmed blockers. The assembly entry through Meet Assembly and Meteor Storm is the other Spectrum route to verify; both stay published until their replacements ship.
2. **BBC Micro BASIC.** Agreed for now on 16 December 2026: *Meet BBC BASIC*, then a first full game, then the fishing game *Tideline*, all loading from tape on a Model B. The first game was to be *Fairway*, which was dropped on 29 December 2026 after two prototypes; its replacement isn't chosen. Aim to have the course and that game live by the end of February 2027; *Tideline* follows if there is time.
   - [x] Build a BBC BASIC listing into a tape with `build198x basic` ([support surface](platforms/bbc-micro/support-surface.md#what-must-be-established-before-lesson-development)).
   - [x] Agree the *Meet BBC BASIC* [brief](platforms/bbc-micro/courses/meet-bbc-basic/brief.md) (16 December 2026).
   - [x] Build and publish the course (28 December 2026).
   - [x] Agree the *Fairway* [brief](platforms/bbc-micro/games/fairway/brief.md) (28 December 2026).
   - [x] Prototype *Fairway* and play it. Dropped: [why](platforms/bbc-micro/games/fairway/brief.md#why-it-was-dropped).
   - [ ] Play two or three rough one-screen ideas, choose one, then write its brief and build it (February).
3. **The Vault.** The [September 2026 content audit](audit/2026-09-content-audit/REPORT.md) found no Vault entry reviewed and a sample of checked claims wrong one time in six (H1). The owner chose the review process in [the Vault specification](specifications/vault.md#reviewing-existing-entries): batches of about fifty since 8 October 2026 (about ten before), one pull request each, owner approval as sign-off, and unreviewed entries kept out of search engines. The review backlog is cleared: on 30 November 2026, 1,623 of the 1,626 entries on website `main` are reviewed. Three await review: the new `culture/hidden-figures` draft and the Spacewar entries `games/space-war-apple-ii` and `games/star-control`. Work has moved to writing entries from the candidates list, under the Vault line of the [content factory plan](plans/2026-11-06-content-factory.md); new entries arrive unreviewed and go through the same batch sign-off. The owner signs off a batch by approving it in conversation, since GitHub does not let the owner approve their own PRs; stacked batches merge together with `gh stack merge <top-pr> --rebase`. Each PR lists the entries it queues for the next batch, and each batch adds its reviewers' candidates to the candidates list. [Candidates](vault-candidates.md) lists missing entries. See [Vault editorial work](#vault-editorial-work).
4. **Release acceptance after styling.** Use [website release readiness](launch-readiness.md) as the single checklist for browser/player checks, Spectrum delivery evidence, editorial review and deployment. Confirm the configured ROM and deployed artefacts; earlier dependency and tooling notes here are superseded by the actual build checks. The player inspector remains separate future work.
5. **Content audit follow-ups.** H4, M4, M5 and L3–L8 are fixed (website #519–#523), and every Spectrum lesson now builds with `asm198x --dialect pasmo --cpu z80 --tapbas` (#524). The Vault findings stay with item 3.
6. **Decisions the audit left with the owner.** Whether to publish the eleven What's New drafts for released work (publishing posts to Discord), and whether C64 BASIC keeps its "reflex" and "quizmaster" games, whose names were retired from Spectrum BASIC. Partly settled on 1 December 2026: Quizmaster retires with the old C64 lineup, and the [C64 BASIC rewrite](plans/2026-12-01-c64-skill-tree.md) decides Reflex. The 71 Vault entries and 10 timeline events from 2005 onwards are decided: a post-2005 subject stays when it bears directly on the covered period, and each is judged against the [Vault specification](specifications/vault.md#writing-and-evidence) as it comes up for review.

## Curriculum implementation queue

The C and R numbers group related progression work; each checkbox is an independently reviewable delivery. The linked specifications own teaching detail and hold the evidence for the deliveries already accepted. Work on one item at a time, and do not treat approval to continue as approval to publish or to change the game lineup.

### Review what was published without its recorded review

The progression additions (C01–C04, C06–C09d and R2–R4e) were published with website PR #449 on 23 September 2026 at the owner's request, together with the four Game Feel controls-and-response lessons. Several had not completed the review their records call for:

- [ ] **R4e:** review the tune-sequencer pattern's contracts against the Flock 17/18, Starfield 17 and Dash 17 players ([evidence](specifications/experiments/audio-progression.md#sequencer-contract-review)).
- [ ] **C09c:** review Dash unit 17's complete-request companion ([evidence](../code-samples/nintendo-entertainment-system/assembly/dash/unit-17/handoff/README.md)).
- [ ] **R5 — Game Feel:** review the four controls-and-response lessons before adding more Game Feel content ([coverage map](specifications/craft-coverage.md)).
- [ ] **Learner trials:** most accepted C-series exercises record a pending learner trial. For a new exercise form, ask: can someone identify the relevant state, choose an observation and explain one changed case with the available hints? Record help needed and revise confusing wording.

### Open deliveries

- [ ] **Audio acceptance:** inspect the four maintained audio patterns in the browser and listen to their output on the named configurations. Native execution evidence is recorded in the [audio reconciliation](audit/2026-10-10-audio-evidence.md); it does not replace these checks.

- [ ] **C05 — Meteor Storm: measure, overload and repair one drawing path.** Build the unit 20 profiling companion around its existing counters and `verification/checkpoints.py` (baseline, bounded extra render work, diagnosis, repair), preserving collision, simulation, course events, random-call order and input schedule. Meteor Storm retires once the [new lineup](plans/2026-12-04-spectrum-lineup-replacement.md) replaces it, so close this item or carry its idea into the new assembly track's speed path. Plans: [profiling](specifications/experiments/profiling-progression.md), [headroom](specifications/experiments/scheduling-ownership-headroom.md).
- [ ] **C09e — Dash: connect collection to feedback.** Trace the input/state/audio/PPU path; compare muted collection with an isolated, bounded delayed cue. Preserve score and collision events. Plan: [feedback](specifications/experiments/timing-and-player-feedback.md).
- [ ] **C10a — Dice Roller: demonstrate mapping bias.** Enumerate remainder mapping, compare a correctly specified rejection mapping, then inspect short samples; state the different source domains for a uniform byte and a non-zero LFSR. No statistics framework. Plan: [randomness](specifications/experiments/randomness-and-reproducibility.md).
- [ ] **C11a — Port one input rule between Spectrum and NES.** Two isolated newly-pressed-action fixtures sharing one logical input/state table; test hardware readers separately from injected input, including reset while held and release/repress. Keep two understandable implementations. Plan: [abstraction and portability](specifications/experiments/abstraction-and-portability.md).

### How a delivery is done

Before editing a runnable item, record its exact baseline source and revision, target/model/region, tool versions, build/load route and recovery copy in the project's verification notes. Choose the placement deliberately: replace an explanation, add a short inline exercise, create a linked optional companion or revisit later. For timing work, measure the unchanged workload first, then name the boundary, workload and acceptable result. Record maximum observed costs as observations, not bounds.

At review, inspect the rendered exercise and ask for a prediction before revealing the answer. Check rendered length, hint ordering, keyboard-accessible reveals, backward links and the optional/essential boundary. Record static and build checks separately from native observation, listening and any learner trial.

### Keep for later, with a trigger

- **Later audio engines and advanced hardware:** AY/IM 2, SID Symphony, Thunder Run and Onslaught extensions follow a reviewed game brief. MIDI and PC sound remain explicit future coverage.
- **Replay and procedural layouts:** only when a reproducible failure or agreed mechanic justifies them and input/reset/update contracts are stable.
- **Loading recovery and OS return:** when a real loader or environment-return requirement exists. Flock's halt loop is not a Workbench exit.
- **Host profiling, compression and broad pipelines:** require a measured bottleneck or storage constraint.
- **BASIC performance revisits:** stay deferred until the owner resumes [that thread](platforms/sinclair-zx-spectrum/basic/performance-revisits.md); the progression companions do not resume it.

## Audio and performance

Audio work is part of the queue above: C05 and C09e. The [audio evidence reconciliation](audit/2026-10-10-audio-evidence.md) records the completed C03a repairs and triangle fix; browser acceptance and listening remain separate checks. The [audio direction](specifications/graphics-and-audio.md) and [four-system progression](specifications/experiments/audio-progression.md) own scope and teaching detail. Do not keep a separate audio to-do list.

## Spectrum sequences

The first Spectrum BASIC rewrite is complete and published; the catalogue in `website/src/content/modules/sinclair-zx-spectrum/basic.yaml` records its games and grouping. Those games stay published until the [new lineup](plans/2026-12-04-spectrum-lineup-replacement.md) replaces them. The [remaining-course review](platforms/sinclair-zx-spectrum/basic/course-review.md)'s old recommendations are not the current backlog.

### Next output

Every Spectrum track now grows from the [Spectrum skill tree](platforms/sinclair-zx-spectrum/curriculum.md), under the [lineup plan](plans/2026-12-04-spectrum-lineup-replacement.md); see "Replace the Spectrum lineup" above. Garage Door, then Hoard, are agreed as the first games. Every other new production is a proposal until its own brief is agreed. The assembly [track page](platforms/sinclair-zx-spectrum/assembly/track.md) names the core path and its branches.

The Spectrum Next tracks stay as a map in the tree: NextBASIC, and Z80N assembly, which a reader enters from Meet Assembly or from its own entry, Meet the Next. No Next brief is written until Next programs can be run and checked (Emu198x has no Next machine) and primary sources for the hardware are in `reference/`.

Later, render the tree on the site from published productions only.

## Technique pages that show their workings

The owner agreed on 9 December 2026 to build three things alongside the Spectrum slice, starting now: generated links between technique pages and the lessons that teach them, a collision page that runs several tests on one live scene, and a switch that draws a running game's workings. The [brief](plans/2026-12-09-technique-pages.md) says what each is, what is checked and what is not. It also records two gaps on custom fonts. Font packs would live in a new [resources section](plans/2026-12-09-resources-section.md), which is a proposal the owner has not yet agreed. Nothing is built.

## Website components

Component names refer to the website's `src/components/`; their props and tests are authoritative. Use existing components before proposing new interfaces.

| Teaching need | Existing components | Use and limits |
|---|---|---|
| Explain code and changes | `CodeFromFile`, `CodeDiff`, `Output` | Real sources and focused changes; pseudocode stays distinct from executable code |
| Trace values and decisions | `TraceTable`, `FlowDiagram`, `TruthTable`, `LogicCircuit` | `TraceTable` is a static table, not an interpreter |
| Inspect representation | `MemoryMap`, `RegisterBits`, `SpriteGrid`, `SpectrumBitmapLayout` | Name assumptions; the bitmap component is Spectrum-specific |
| Draw and examine graphics | `SpriteEditor`, `Figure`, `NativeImage` | Check format and export support before promising an asset workflow |
| Hear or see an outcome | `AudioClip`, `VideoPlayer`, `FieldVideo` | Pair media with captions and alternatives |
| Run or edit target code | `AssembleAndRun`, `BasicAndRun`, `NesAssembleAndRun`, `RunIt`, `PlayerStage`, `Emulator` | Each has its own machine and language contract; a browser player does not establish curriculum support |
| Ask and explain | `Question`, plain details/summary | Visible prompt with a native disclosure; no scoring engine is needed |
| Find a route or set up | `CurriculumPosition`, `UnitSteps` | Support independent entry; no completion gates |

Possible additions, in order of demonstrated need:

1. **Target and build information:** a consistent table naming runtime machine, model, memory, extensions, input and host tools, factored into a `TargetConfiguration` component only if it repeats.
2. **Steppable traces:** a bounded enhancement showing state changes while keeping a printable `TraceTable`. A pseudocode interpreter is a separate proposal.
3. **Spatial and behavioural experiments:** use existing grids first; build an interactive grid only when a worked game needs to vary obstacles, tie-breaking or perception.
4. **Asset comparisons:** reuse image and audio primitives; extend conversion tools only around an agreed target format.

A wider editable-BASIC retrofit beyond Meet BASIC and Sonar is separate scope.

Any addition must keep the essential explanation readable without the interaction, and provide keyboard operation, visible focus, labelled controls, 44-pixel touch targets, narrow-screen layouts, reduced-motion support and reserved media dimensions. A visualisation names what it models and omits; a hand-authored trace is not execution evidence.

## Vault editorial work

The [content audit](audit/2026-09-content-audit/REPORT.md) sets the Vault's agenda (H1, H6, M1–M3, M8, M9, M12, L6, L7):

- **Accuracy (H1):** the existing entries have been reviewed; new entries still start unreviewed. Set `reviewed: true` only when a person has checked the claims.
- **Private-collection wording (H6, M2, M3):** 207 rendered pages refer to "this library" or "held here", and frontmatter names local paths. Rewrite as statements about public sources; keep uncertainty, drop edit history.
- **Citations (M1):** the template renders only date citations, so most frontmatter sources are invisible, and 69% of entries cite nothing.
- **Consistency (M9, M12, L6, L7):** hype superlatives, synonymous platform identifiers, unverified manufacturer dates and stale entries.

When unreviewed entries build up again, batches choose the ones other Vault entries link to most, after any entries a batch queues. Re-rank before each batch: count the `/vault/` links to each entry whose frontmatter still says `reviewed: false`.

Open questions the reviews raised: which Paula channels are left and right (the manual contradicts itself; emu198x#1514 asks for a real-hardware recording), and whether technical claims belong in frontmatter `sources` keys or only in `<Sources>` (entries currently do both).

Two earlier investigations remain useful:

- Resolve entity mentions in Fast Facts and body prose to the correct existing entry, matching in context so that namesakes do not acquire each other's credits.
- Identify missing entries from real curriculum and Vault links, prioritising entries that help an actual lesson. [Vault candidates](vault-candidates.md) lists them with the entries that should link to each.

For game playtesting, work from the current program and its brief: held and tapped inputs, buffered actions, repeated title/retry cycles, readable feedback, audio timing and difficulty. Distinguish scripted correctness from human playtesting.

## Website editorial follow-through

Review About, the systems directory and the three editorial hubs with the homepage during the House UI review; the [preview design](https://github.com/code198x/website/blob/main/docs/superpowers/specs/2026-09-21-house-ui-preview-design.md) is a draft awaiting approval. Prepare a What's New entry when the House UI is ready to release. Try a small explanatory illustration before any site-wide visual treatment.

## Released source code to mine

Vault reviews keep turning up period games and tools whose original source has since been published. Each is a chance for lessons to read real period code rather than a reconstruction. Check each licence before quoting code on the site; the Vault entry named in brackets gives the details and sources.

- **Level 9:** Mike Austin's archive release of the A-code games and tools, December 2025 (`companies/level-9`).
- **Infocom:** Microsoft's MIT-licence release of the *Zork I–III* source, 20 November 2025 (`companies/infocom`).
- **Mainframe Zork:** the 1977 and 1978 MDL source from MIT's backup tapes, published by MIT Libraries on GitHub (MITDDC) under MIT No Attribution (`games/zork`).
- **Magnetic Scrolls:** the recovered game sources behind the Strand Games remasters (`companies/magnetic-scrolls`).
- **Elite:** Ian Bell's publication of sources for several versions in 2024, and Mark Moxon's annotated 6502 source (`games/elite`, `people/ian-bell`).
- **DAAD:** Aventuras AD's adventure system, released into the public domain and maintained today (`people/tim-gilberts`).
- **BRender:** Argonaut's 3D library, open-sourced in 2022 (`companies/argonaut`).
- **SimCity:** the original code, released under GPL v3 as *Micropolis* in January 2008 (`games/sim-city`).
- **Rogue:** BSD-licensed source (`genres/roguelike`, `techniques/procedural-generation`).
- **Alien Breed 3D II:** Team17 gave away the complete source of *The Killing Grounds* on *Amiga Format*'s cover CD, issue 95, March 1997; no licence stated (`games/alien-breed`, `companies/team17`).
- **ProTracker:** no original source, but Olav Sørensen's ProTracker 2.3F rebuilt from a disassembly of 2.3D and his C clone are BSD 3-Clause, and Frank Wille's 2.3B play routine is public domain on Aminet (`tools/protracker`).
- **Second Reality:** Future Crew's 1993 PC demo, full source and data published by Mika Tuomi (Trug) on 1 August 2013 under the Unlicense; mostly x86 assembly and C, some Pascal (`demos/second-reality`).
- **farbrausch:** the group's tools released on GitHub (farbrausch/fr_public) in April 2012: Werkkzeug3 with the source data for *debris.*, *theta* and *.kkrieger*, Werkkzeug4/Altona, kkrunchy, the V2 synthesiser and more; BSD or public domain per project (`groups/farbrausch`).
- **Elevated:** RGBA and TBC's 2009 4K intro, full source published on scene.org in 2016 under CC BY-NC-SA 3.0; rgba's Epopeia demo engine on GitHub under MIT since 2019 (`demos/elevated`, `groups/rgba`).
- **Crinkler:** the 4K/1K intro linker-compressor by Blueberry and Mentor, open-sourced under zlib in July 2020 (`techniques/size-coding`, `techniques/compression`).
- **Insert No Coins:** Razor 1911's 2010 Windows 64K intro, source on GitHub (razordemo/Insert-No-Coins); no licence file, so ask before reusing (`groups/razor-1911`).
- **Doom:** id's engine source released in December 1997 for non-profit use (later relicensed under the GPL), plus the doombsp map builder in May 1994 (`games/doom`, `communities/modding`).
- **Quake:** *WinQuake*, *GLQuake* and *QuakeWorld* released under the GPL by id on 21 December 1999 (github.com/id-Software/Quake) (`games/quake`).
- **Microsoft BASIC for 6502:** version 1.1 (1976–78), the ancestor of Commodore PET BASIC V2, released under MIT on 3 September 2025 (microsoft/BASIC-M6502); it assembles for the PET, Apple II, KIM-1 and Ohio Scientific machines (`companies/microsoft`).
- **Defender:** Williams' 6809 source, published on GitHub by historicalsource on 8 January 2021; no licence stated (`games/defender`).
- **Atari coin-op (Ed Logg):** historicalsource published the 6502 source of *Asteroids*, the cocktail version and *Asteroids Deluxe*, and Logg's *Super Breakout*, *Video Pinball*, *Centipede* and *Millipede* (October 2021), plus the Atari 7800 *Asteroids* (April 2019); no licence stated (`games/asteroids`, `people/ed-logg`).
- **Robotron: 2084:** Vid Kidz's 6809 source, published on GitHub by historicalsource (historicalsource/robotron) in 2021; no licence stated (`games/robotron-2084`).
- **Impulse Tracker:** Jeffrey Lim's source, published in 2014 under BSD 3-Clause (jthlim/impulse-tracker) (`culture/tracker-music`).
- **Command & Conquer:** EA's source for *Tiberian Dawn*, *Red Alert*, *Renegade* and *Generals*/*Zero Hour*, published on GitHub on 27 February 2025 under GPL v3 with additional terms, for preservation (it does not build as published); earlier, in May 2020, the *Remastered Collection*'s two game libraries and map editor (`games/command-and-conquer`, `games/red-alert`).
- **MS-DOS:** versions 1.25 and 2.0 (2014, 2018) and 4.00 (25 April 2024, MIT, with IBM) (`companies/microsoft`).
- **Galaksija:** Voja Antonić's commented ROM A listing (version 28, January 1984), the ROM images and the ROM B listing, in the public mejs/galaksija repository on GitHub; no licence stated. A Z80 machine whose CPU draws the video in its interrupt routine (`systems/galaksija`).
- **RISC OS 5:** relicensed under Apache 2.0 in October 2018 (by RISC OS Developments with RISC OS Open; OSnews; see `companies/acorn-computers`). Later than the Archimedes-era Arthur and RISC OS 2, which were not released (`systems/acorn-archimedes`).
- **Prince of Persia:** Jordan Mechner's Apple II 6502 source, published on GitHub (jmechner/Prince-of-Persia-Apple-II) in April 2012 after the disks were recovered; no standard licence stated, so check before quoting (`games/prince-of-persia` when reviewed).
- **Colossal Cave Adventure:** Crowther's March 1977 Fortran files, recovered in 2005 from Don Woods's Stanford account and published by Dennis Jerz (no licence stated); and Adventure 2.5 (1995), released under BSD 2-clause in 2017 with Woods's permission as Open Adventure (`games/colossal-cave-adventure`).
- **MUCOM88:** Yuzo Koshiro's 1987 PC-8801 music tool and driver, source on GitHub (onitama/mucom88) since December 2018 under CC BY-NC-SA 4.0 (`games/streets-of-rage`).
- **Design Design:** Simon Brattel's Z80 sources for *Halls of the Things*, *Dark Star*, *Forbidden Planet*, *Tank Busters* and others, Graham Stafford's for *2112*, *Kat Trap*, *Nosferatu* and more, and a free PC Zeus assembler, at desdes.com (updated May 2025); "all rights reserved", so ask before reusing (`companies/design-design`).
- **Logo:** early Logo sources (BBN's PDP-10 Logo; MIT's CLOGO, LLOGO, 11LOGO and APLOGO) in the PDP-10 ITS archive on GitHub (`tools/logo-language`).
- **ZZT:** Tim Sweeney's own June 1991 development source (Turbo Pascal, close to ZZT 3.0), released as "The Almost of ZZT" by Adrian Siekierka on 28 January 2023 under MIT with Epic's permission; also "The Reconstruction of ZZT" (March 2020, MIT, with Sweeney's permission), a decompilation that builds an identical 3.2 executable (`tools/zzt`).

## Shared subjects

The seven modules agreed under the former Craft name are Maths for Games, Game Feel, Game AI, Game Design, Game Data and Algorithms, Graphics and Animation, and Sound and Music; the [coverage map](specifications/craft-coverage.md) owns their responsibilities. Maths for Games has eleven published lessons, and Game Feel four published lessons awaiting review (R5). After that review, Game Design then Game AI are the next shared-subject priorities. Other modules have agreed homes, not authored sequences.
