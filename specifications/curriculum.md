# Curriculum design

Apply [Project purpose and direction](../PROJECT.md). This specification assigns teaching responsibilities; it does not assert that every subject below has been written or commit to a new navigation structure.

## Participation, games and scope

Apply the charter's Play · Learn · Build · Understand invitations without imposing an order. A reader may play, inspect, predict, change a rule, create an asset, investigate evidence or build a program. Offer a clear, worthwhile activity and enough explanation to continue from the reader's actual starting point. Programming is one route into the work; other creative and investigative contributions have value in their own right.

Games from any era and physical games can provide activities and comparisons within the charter's scope. Card, board or paper play can make rules, state, probability, strategy and interaction tangible. Keep such an activity worthwhile on its own terms; a computer implementation is optional unless it is the agreed purpose. In comparisons, distinguish shared game rules from the controls, presentation, capabilities and costs of each medium or machine.

Choose work through the charter's [admission test](../PROJECT.md#choosing-what-to-take-on). Broader scope does not change current track priorities, commission new era or language coverage, require every game to be ported, or imply support from another family tool. Existing guided programming sequences, executable intermediate stages and finished-game standards remain in force for system-building work.

## Shared subjects

The [Craft coverage map](craft-coverage.md) records module responsibilities, agreed
direction and planned coverage. [Maths for Games](maths-for-games.md) defines
the broader mathematical coverage and recurring fixed-point applications.

### Foundations

Teach programming concepts in [pseudocode](pseudocode.md), supported by diagrams, trace tables and concrete examples. Distinguish understanding sequence, variables, decisions, repetition and decomposition from learning a language's syntax.

The rewritten material includes lists, named jobs and parameters, debugging, binary and hexadecimal, bit operations, floating- and fixed-point representation, truth tables, gates, and source-to-execution explanations. Use the actual lesson bodies to judge what they teach. Do not assume their existence makes them a prerequisite.

Basic collections and tracing belong here. Further data-structure and algorithm teaching should grow from game problems rather than enlarging the beginner on-ramp indefinitely.

### Maths for Games

Maths for Games currently sits within The Craft. Develop geometry, trigonometry, vectors, matrix algebra, coordinate spaces, 3D projection, curves, surfaces, motion, probability and numerical methods through concrete game problems. Explain the mathematical relationships as well as their applications; fixed-point calculation is a recurring practical thread. Readers should be able to arrive when they need a tool, without completing a separate prerequisite course.

Dice Roller belongs here as a probability experiment, rather than in the Spectrum BASIC game sequence. Its five lessons build the runnable experiment in Sinclair BASIC while teaching counts, shares and sample size. Keep the target and setup explicit; other maths topics need not precede it. Preserve the existing lesson links when moving its pages.

Explain the useful model before its optimisation. Fixed-point accumulators, lookup tables, root-free distance comparisons and approximation are applications, not the whole subject. Costs depend on language, CPU and workload. A direct pursuer is not an obstacle-solving pathfinder.

Foundations explains what a representation means; Maths for Games explains how it helps solve a game problem; system lessons implement it within a measured budget.

### The Craft

The Craft supplies developed, language-neutral explanations of game-making decisions. Language-neutral does not mean code-free: runnable programs and inspectable real code can make a choice concrete. Explain essentials in plain language and pseudocode so knowledge of the host language is not an entry requirement. Label the language and target; distinguish browser demonstrations from native-machine implementations and performance evidence. Keep runnable sources in code-samples and include maintained routines rather than illustrative copies. Paper, counters and diagrams remain useful experiments. Organise coherent sequences around questions, not a new top-level module for every item:

- Rules, state, goals, actions and consequences; decisions and trade-offs.
- The program loop (input, update, output) and the player's recurring activity (observe, decide, act, interpret feedback).
- Space, movement, collision and boundaries as design choices.
- Turn-based and real-time play; time, rhythm, pacing and pressure.
- Controls, responsiveness, forgiveness and game feel.
- Visual and audio feedback, readability and anticipation.
- Challenge, learning, difficulty, failure and retrying.
- Resources, scarcity, rewards and scoring.
- Opponents, interacting systems, uncertainty, predictability and fairness.
- Levels, encounters, progression, prototyping, playtesting and deliberate iteration.

A system lesson must still explain its immediate design decision. A link supplies depth or alternatives, not missing instructions.

### Game AI

Game AI is agreed as a separate module within The Craft. Name the subject early: behaviour and decision-making for game entities. Machine learning is not a prerequisite.

Progress from patterns, patrols, pursuit, escape and reactions to states and transitions, perception, limited knowledge, memory, navigation, obstacle avoidance, pathfinding, priorities, weighted choices, controlled randomness and coordination.

The Craft explains behavioural intent and player experience. Maths supplies relevant tools; Foundations supplies programming concepts; system tracks build the behaviour. An opponent can be interesting because it warns, hesitates, makes mistakes or behaves predictably. Strongest possible play is not the universal goal.

### Data structures and algorithms

Give these deliberate coverage. Develop game-specific representation and algorithm work in the agreed Game Data and Algorithms module within The Craft, building on Foundations' lists and structure. It is a module home, not a separate prerequisite course.

Use enemies, bullets and pickups to compare arrays, records, collections, fixed pools and allocation. Use levels to compare grids, tile maps and sparse representations. Use nearby-object queries for searching and spatial partitioning; routes for graphs, queues, breadth-first search and later heuristics; events and undo for queues, stacks and histories; storage for encoding, compression and space–time trade-offs.

Start with what data represents and how much work an operation performs. Trace examples and count operations at different scales. Introduce complexity notation when it clarifies that experience. Compare plausible solutions and their costs on the relevant language and machine.

### Graphics, sound effects and music

Asset creation is taught, not merely supplied. [Graphics and audio](graphics-and-audio.md) covers creating assets, preparing them for a machine and integrating them into a game. Keep shared artistic principles connected to the target's actual facilities.

## Practices across the games

The [recurring progression map](recurring-progressions.md) develops representation
and tools; scheduling and ownership; memory and bandwidth; experimental method;
simulation and responsiveness; perception and feedback; abstraction and portability;
and headroom and graceful degradation through existing projects. It distinguishes
existing coverage, explanation gaps, exercise gaps and topic gaps, with prerequisites
and observable outcomes. These threads do not create new standalone modules. The
[data, memory and tools progression](experiments/data-memory-tools.md) develops
asset authoring, stored and runtime representations through small inspectable
formats, converters and validators; compression follows a demonstrated constraint.

Plan recurring opportunities for:

- Debugging through reproduction, hypotheses, state inspection, tracing and reduced examples.
- Testing boundaries, unusual input, regressions and game-rule correctness.
- Profiling through observe → measure → explain → targeted change → measure again. Build from game-visible problems to period techniques, verified emulator tools and optional modern host profiling. Keep guest cycles separate from host cost; preserve correctness and state the trade-offs. The [profiling progression](experiments/profiling-progression.md) maps staged exercises to existing games.
- Timing and measured budgets: distinguish display, simulation, musical updates and audio generation. Explain the work an update performs before using interrupts to schedule it; include handler overhead, latency and controlled deadline failures. The [focused timing plan](experiments/timing-and-interrupts.md) maps this into the existing system lessons.
- Decomposition, data representation and managing growing programs.
- Saving work, version control, source and asset organisation, reproducible builds and conversion.
- Instructions, controls, readable information, pause behaviour and alternatives to colour-only or sound-only cues.
- Scope, polish, credits, provenance, permissions, packaging, distribution and feedback.
- Multiplayer, beginning with shared-screen play where suitable.
- Narrative, dialogue, environmental storytelling and character expressed through behaviour.

The [synthesis and transfer progression](experiments/synthesis-and-transfer.md) selects occasional project milestones for complete action traces, unfamiliar faults, independent variations and cross-game comparisons. Use the actual architecture, graduated hints and observable explanations; avoid a separate assessment layer on every lesson.

The [finishing and delivering progression](experiments/finishing-and-delivering.md) grows from a saved toy and handover note to reproducible machine-specific packages. Separate required acceptance criteria from optional improvements, preserve matching source and output, and distinguish build, emulator, hardware and playtest evidence.

The [working with existing code progression](experiments/working-with-existing-code.md) revisits earlier projects: establish a build/run baseline, explain the implementation, predict a bounded change and verify it. Distinguish behavioural changes from refactoring, including timing, memory and hardware contracts; use saved checkpoints and proportionate version control.

The [randomness and reproducibility progression](experiments/randomness-and-reproducibility.md) connects random choices to distribution, constraints and game fairness. Repeatable diagnosis requires initial state, inputs, update order and random-call order as well as a seed; replay follows a demonstrated need.

The [state, lifecycle and recovery progression](experiments/state-lifecycle-and-recovery.md) develops explicit initialisation, valid transitions, entry/exit work, pause/restart, interacting states and failure recovery. Name object, level, session and application lifetimes; repeated transition checks must establish which state resets and which survives.

The [abstraction and portability progression](experiments/abstraction-and-portability.md) starts with direct implementations and introduces contracts when repetition, responsibility, another implementation or a testing boundary makes them useful. Compare shared rules with machine-specific capabilities, costs and completion semantics; useful duplication can be clearer than premature generalisation.

The [timing and player feedback progression](experiments/timing-and-player-feedback.md) distinguishes display, input, simulation, animation, musical updates and sound generation through existing games. Compare what a player can understand as well as what the program computes; preserve visual alternatives to sound and colour, and introduce scheduling complexity only for a demonstrated need.

The [testing and diagnosis progression](experiments/testing-and-diagnosis.md) develops expected versus actual behaviour, reliable reproduction, falsifiable hypotheses, predictions, controlled observations, interpretation and regression checks. Use isolated faults and meaningful boundary cases; successful output or agreement with an emulator is evidence, not complete proof.

The [scheduling, ownership and headroom progression](experiments/scheduling-ownership-headroom.md) starts with sequential work, then develops resource ownership, priorities, safe handoffs, bounded work and deliberate overload policies. Preserve essential simulation and feedback; explain any degraded behaviour as a design choice.

These are coverage responsibilities, not a checklist every game or machine must exhaust.

## Guided development and multiple entry points

A module groups a coherent learning experience; it may teach concepts, build a production (a game, demo or tool) or revisit one. A unit develops a focused idea through meaningful, inspectable stages. Shared units may produce a trace, diagram or paper experiment; system-building units produce runnable results.

There are no universal unit durations, fixed code-diff limits or required counts. Keep changes small enough to explain, and split overloaded stages. A richer game can introduce several techniques across an understandable sequence.

For each arrival, state the knowledge used and explain enough to proceed. Within a game, continue from the preceding runnable state. Across games, show exactly which files and ideas are reused and where to obtain and understand them. Independent entry does not mean unexplained starter engines.

A game assumes courses before earlier games, so it can be started from anywhere its courses can. It builds on an earlier game's code only for a reason of play, such as extending the learner's own engine; its brief states the reason, so a reviewer can check it. Every line of a game's program is taught in that game, in a course it names or in an earlier game it names.

Teach a naive approach before an upgrade when experiencing its limitation makes the upgrade meaningful. Do not manufacture failure or repeat a detour solely to satisfy a formula. Restructuring can itself be a lesson when its purpose and effects are visible.

Offer optional experiments after guided work. Every finished game ends with a "Make it yours" page of ideas to build on it ([brief](brief.md#make-it-yours)). Do not introduce pass/fail gates, hints-and-restores systems or gamification without an educational need. Production verification is separate from learner assessment.

## Checking understanding

Consider short quizzes and other checks within units and at useful points across a module. Their purpose is to let readers try an idea, explain their reasoning and recognise what needs another look. Choose the form and placement for that purpose; there is no required quiz count or end-of-unit template.

Mix prediction, tracing, explanation, diagnosis and small changes to a worked example. A question can revisit an earlier concept in a new game context without assuming the reader attended its original lesson. Supply enough context to attempt it and link to a fuller explanation where useful.

Multiple-choice questions can expose a specific misconception, but recognition alone is not the whole of understanding. Include opportunities to produce an answer, explain a choice or run an experiment. For design and asset questions, several answers may be defensible; discuss the trade-offs rather than inventing a single correct preference.

A course check need not be a program. Other forms suit some skills:

- **Work from the reference:** find a register, a timing or a memory address in the Vault or a primary source, and use it.
- **Which pattern fits:** choose between Pattern Library entries for a stated job, and say why.
- **What would you give up:** given a budget of memory, time, colours or parts, decide what to cut.
- **Analysis:** plan a port or a demake, saying what carries over, what changes and what is lost.

Where an answer can be checked by script, check it. Where several answers are defensible, the learner compares theirs with a worked answer and its criteria, and the stage still opens.

A debugging course can step through a released demo or homebrew program in the debugger where its licence or author allows. The curriculum never distributes commercial software.

Keep feedback explanatory, available without penalty and useful to parents or teachers discussing the work. Readers can pause, retry or continue. Do not make progress depend on a score, add time pressure by default, or turn optional checks into a compulsory examination. See [Unit guidance](unit.md#questions-and-feedback) for authoring examples.

## The machine/language split

Each system may have a **machine briefing**: a short teaching module about what the machine is, what it could not do and why that shaped everything written for it. It lives in the system's `machine` track. Every language track on that system links to it, and none requires it. A language track still explains locally what it uses; the briefing gives the wider picture once, so that tracks do not each retell it.

A briefing teaches machine facts without teaching a language. Where a language lesson needs the same fact, it recalls it briefly and links to the briefing. The Spectrum's five-unit briefing is the first; the [C64 proposal](../platforms/commodore-64/machine/proposal.md) follows its pattern.

## Skill trees

Each system's curriculum is recorded as one skill tree in `platforms/<system>/skill-tree.toml`, rendered as that system's curriculum map by `scripts/skill_tree.py`. The tree replaces separate lineup lists: catalogue slots, ladders and proposal tables are views of it or are retired.

A tree opens with a `[system]` table. It holds the system's `name`, a `short` name for prose, and the date the owner `agreed` its shape. Without an agreed date, the map is marked as a draft. Words a technique id should print in capitals, such as `ppu` or `aga`, go in the tree's `[system.acronyms]` table. Words every system shares, such as `cpu` or `dma`, live in the script, and a tree's entry wins on conflict. The machine models productions can run on go in `[system.models]`, each id with its label, such as `pentagon-128 = "Pentagon 128"`. `python scripts/skill_tree.py` checks every system's tree, and `--system <folder>` checks one.

**Techniques form the tree.** A technique is one thing a reader learns to do, such as masked sprites or a two-word parser. It belongs to one track, sits on one [skill branch](skill-branches.toml) and names the techniques it builds on. A foundation that two tracks both teach, such as Z80 registers and memory in Spectrum assembly and Z80N, is shared with the other track (`shared_with`); either track's entry can introduce it, and a reader who learned it from either is ready for what builds on it.

**Skill branches are shared by every system.** They are named for what programs do, not for any machine's chips, so a reader's skills in, say, *Sound* or *Numbers* grow across games, tracks and systems. The website's threads name branches. Add a branch only when a technique on some system fits none of the existing ones, and record why in the pull request.

When a technique fits two branches, put it on the branch for what the learner gains. On the Atari 2600, a two-line kernel trades vertical resolution for time, so it sits on *Time and coordination*; rewriting the playfield mid-line is about the picture, so it sits on *Drawing the screen*.

Branches are one way to group techniques. Others, such as grouping by the part of the machine a technique uses, can be added as views when a path or page needs them, without moving a technique off its branch. A machine's hardware shape, such as having no hardware sprites, belongs in its [system profile](system-profile.md) and machine briefing rather than in the branches.

**Productions introduce techniques.** A game, course, demo, tool, app or teaching module lists the techniques it introduces, and may list the `models` it runs on. A course must introduce at least one technique, and a published or agreed course must be followed by a published or agreed production it feeds; a proposed course that feeds nothing yet is listed as waiting. Where a technique is taught by a course and a game equally far along, a proposal's derived link goes to the course ([course specification](course.md)). What it needs, and which productions it follows, come from those techniques' prerequisites. Published and agreed productions must follow what they need through real links; the website's `suggests` edges are those links, and the tree must match them. A proposal's links are derived, and a prerequisite nothing teaches yet is reported as a gap.

**Open slots show what is untaught; they do not commission games.** A technique no production introduces yet is an open slot. Choose a game because it is worth playing, and let it introduce only what its play needs. Supporting machinery in an open slot goes to a course. A slot with no good game and no course waits. Before agreeing a brief, ask whether the game would be worth making if no later game existed. Demos, tools and apps sit beside a game whose technique they need.

**Links help; they never lock.** Every track keeps independent entry. A production's links say what helps before it, not what a reader must have finished.

## Paths

A path is a curated route through a system's skill tree for a kind of reader, such as an artist, a musician, a producer or an absolute beginner. It is a view over the tree, not a separate curriculum: it selects and orders the tree's games and courses, and adds nothing of its own. Paths share progress, so changing path loses nothing. An artist's path runs mostly through asset and design courses, and its work still lands in a game.

A path is defined once and needs no account to follow. Like every public view of the tree, it shows only published and agreed work.

## Progress and checks

The website stays static, with no hosting costs.

- **Progress lives in the learner's browser.** Course progress is keyed by the tree's stable technique ids, not by page addresses, so it survives lessons moving. Learners can export their progress to a file and import it on another device, or show it to a teacher.
- **Checks never need a server.** An optimisation challenge compares the learner's result with a published reference figure and their own best, not with a leaderboard.
- **No accounts, analytics, leaderboards, classroom dashboards or LTI.** An anonymous count of check outcomes may be added only if it adds no hosting cost and has its own agreed decision first; it records a stage and its outcome, with no identifier or cookie, and a public page lists what it collects. Accounts and LTI wait until a real school or university asks.

Every checkpoint builds and passes its checks in CI. Every course check is tested with its reference solution, a different correct solution and at least one wrong one, and must fail on the wrong one. Full executable proofs stay where a claim is load-bearing, as the family's [executable curriculum proofs](../../../decisions/executable-curriculum-proofs.md) decision sets out.

A capability a lesson needs, such as an asset-limit check, a playback view or a debugger panel, is built as a published family package in the sibling that owns that work. The website uses the package now, and Studio198x uses the same one when it starts; lessons never depend on Studio198x itself. A small check that only one lesson will ever use can stay in the website. The family's [lesson capabilities](../../../decisions/lesson-capabilities-ship-as-family-packages.md) decision holds this rule.

## Choosing system projects

Use [the game brief](brief.md) to compare appeal, teaching value and suitability. Retain, reshape or replace existing ideas on those grounds. Assembly is independent of BASIC; it need not port every BASIC game.

Follow the charter's default of distinct games across tracks and systems. Compare
the proposed playing experience with authored games and retained proposals,
keeping their status explicit. Shared variables, loops, movement or data structures
do not make two games duplicates; compare what the player does and why. Record
close overlaps and choose another project unless a deliberate revisit is
explicitly agreed for its teaching value. Keep the opening approachable rather
than adding systems solely to make a familiar game appear different.

Choose projects that reveal each system's character. Compare language design, CPU architecture, memory, graphics, sound, input, storage, timing and bandwidth, and the circumstances behind those choices. Explain what transfers and what changes without assuming the Spectrum came first or portraying another machine as deficient.

State the target configuration and development workflow for every game. Read existing model and successor-machine decisions before changing scope. A modern host, emulator or transfer device does not silently change what a stock target can do.

## Connections

A useful link explains why to follow it: “The Foundations unit on binary numbers explores how these eight bits represent the row.” Avoid “you will remember”. Supply enough context locally to continue.

Lessons guide building; shared subjects develop concepts; the Vault gives fuller context; patterns make techniques reusable. Link in both directions where useful. Do not duplicate canonical explanations or turn the lesson into a list of compulsory excursions.

Connect the people, creative practices and circumstances behind an idea where they illuminate the activity. Explain relevant collaboration, cultural exchange, access and recognition with evidence. A sound, rule, image or historical question can provide a useful entry point; do not require prior coding to follow every connection. Related reading is optional depth, and a lesson must still work without taking every excursion.

## Pattern Library breadth and progression

The [Pattern Library](pattern-library.md) covers low-level operations as well as larger reusable techniques: keyboard and joystick/controller reading, basic sound and graphics, timing, data and memory work, progressing to more complex behaviours and systems. Readers can look up a small job independently or follow useful onward steps. Game studies are one source of examples, not an admission requirement. Preserve direct machine/language routes while prototyping shared technique identities with linked implementations; the detailed schema and navigation remain for review. The Craft teaches intent and judgement, the library supplies adaptable mechanics, and system tracks put them to work in games. Current delivery priorities are unchanged.
