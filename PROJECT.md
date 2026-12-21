# Code198x: purpose and direction

> Play · Learn · Build · Understand

Code198x is a comprehensive, game-focused project for exploring computing, creativity and their human history. People can enter through playing, learning, making or investigating, and follow the connections between them. Its curriculum develops the knowledge and judgement to create things of their own. Play, learn, build and understand are independent invitations, not a compulsory sequence.

Vintage computers give us environments small enough to understand how the pieces work together: how a variable is represented, how a loop executes, how pictures and sound become data, and how a program communicates with hardware. You can understand the machine and use that understanding to make things.

We explain both how and why. Opening an abstraction should also explain why people built it, what it makes easier and what it costs. Readers should become comfortable moving between levels of detail and choosing the right one for a task. That understanding should remain useful when they return to modern hardware, languages and tools.

The purpose is understanding, creation, investigation and informed choice. Historical practice provides evidence and possibilities; it does not require us to reproduce old games or stop at original hardware configurations.

## Audience and voice

Code198x is for everyone, regardless of age, background, identity or experience. Children, adults, parents, teachers, beginners and experienced practitioners are equally welcome. Playing, investigating, designing, making art or sound, writing and contributing evidence are worthwhile ways to participate. Becoming a programmer or producing an original project is not a condition of belonging.

Assume intelligence, not prior knowledge. Explain prerequisites and unfamiliar terms, retain depth for experienced readers and avoid childish language or assumed prior attendance. Work to remove barriers involving disability, cost, equipment, language and cultural familiarity. Use accessible presentation, affordable routes and alternative formats where feasible. State actual requirements and available alternatives honestly; an inclusive purpose is not proof that every activity is already accessible on every device.

The early layers take an Usborne-style approach: approachable, concrete, economical and inviting. Technical depth can grow without changing that respect for the reader. Use British English and “program” for computer software. The detailed editorial standard is [Writing voice](specifications/writing-voice.md).

## Scope across systems

Code198x may explore games and their connections to computing across all eras, including their earlier roots and present-day practice. This is the explicit Code198x exception to the shared period boundary. It overrides the 1960s-through-early-2000s subject boundary for Code198x because useful game, creative and historical connections cross it. The shared period and support responsibilities of other family projects remain unchanged.

Vintage systems remain our strongest teaching base and current delivery focus, with the 1970s and 1980s at the centre of that work. Broader subject scope does not schedule a modern-system track, promise every port or change the current work below. Coverage is worldwide. Cultural, geographic, commercial, state-supported, socialist-bloc, kit, DIY and hobbyist-import contexts can explain different engineering choices and experiences.

Physical games, including card, board and paper games, may belong when they offer a worthwhile game experience or illuminate rules, design, probability, interaction or implementation. An activity need not end in code. Comparisons between physical and digital versions or between machines should explain what transfers and what changes. This admits purposeful work, not an obligation to catalogue every game or form of play.

Consider period, cultural and geographic coverage, support surface, form factor and role, and distribution or political-economic context when choosing a subject. A home computer, console, handheld, kit or workstation need not teach the same things.

Name the support surface precisely. Curriculum coverage, an emulator that boots a variant, and an assembler that supports its CPU are different capabilities. A system's presence in the Vault or systems directory does not prove any of them.

The Spectrum is our first re-specification focus, not the destination every learner should choose or the template other systems must follow. C64, Amiga and NES tracks already provide other approaches. Wider systems enter through a concrete teaching purpose, not through a requirement to duplicate every existing game or language route.

The aim is to reach every system in the catalogue in time. Systems come in the order they are practical to start on: an emulator that runs them, a toolchain and primary sources. Region is not the ordering rule, and machines from outside the best-known markets can come early wherever they are practical.

**Systems are covered at different depths.** Every catalogue system can have a Vault entry and Pattern Library probes. Some also gain a machine briefing and an opening course. A few gain a full skill tree with games. A system starts at the depth that is practical and can go deeper later; no depth is a ceiling. The shared subjects serve every depth, and an assembly course for a processor is written once and shared by the systems that use it.

Use BASIC or FORTH where the machine provides an appropriate environment. Where it does not, begin with assembly. C and C++ may become relevant later; they are not the present track-development priority.

## Choosing what to take on

Curiosity suggests connections; editorial judgement decides their scope and priority. Before taking on a subject, establish:

- What worthwhile question or experience it serves, and for whom.
- Why it belongs in this game-focused project and how it connects with existing work or an agreed direction.
- Whether it needs a separate article, activity, comparison, paragraph or link; reuse existing coverage where it serves the reader.
- What evidence, permissions, work and maintenance its proposed scope requires, and whether we can finish it responsibly.
- Whether it is a candidate, agreed work or something actually available.

Independent historical and cultural value is legitimate; a subject need not support an immediate programming exercise. A connection alone does not create a commitment, and agreeing a subject does not commission every possible implementation. Keep candidates for later consideration without public stubs or promises. Prefer a useful, bounded contribution over an unfinished branch. The family's When to Stop Pulling remains the stopping rule.

## A connected curriculum

- **Lessons** guide readers through making things in meaningful stages.
- **Foundations** develops language-neutral programming concepts in pseudocode, including representation and reasoning about execution. It also explains how the languages we teach or plan differ: machine code, assembly, BASIC, FORTH, AMOS, Blitz and, later, C. It covers what each is, what the machine does with it and how to choose between them.
- **Maths for Games** develops mathematical tools through game problems, without becoming an upfront prerequisite course.
- **Game Design** develops rules, goals, choices, game feel, opponent behaviour and practical game-making judgement in a language-neutral way. It can use runnable programs and inspectable real code; the explanation must remain approachable without prior knowledge of the demonstration language.
- **Art and Sound** teaches how to make graphics, animation, sound effects and music before any machine's limits apply: silhouette, contrast, movement, rhythm and melody.
- **The Business of Games** explains how games were made and sold, including publishers, budgets, teams, magazines and distribution, and how to finish and release a game of your own. Selling a game today is outside its scope.
- **System tracks** implement those ideas in concrete languages, tools and hardware.
- **Courses** sit between a track's games and teach one skill each, with every stage checked in the browser. They're where a learner first learns a technique; the Pattern Library is where they look it up later, and a game's units apply it. See "How a track is shaped".
- **The Vault** supplies encyclopaedic historical, cultural and technical context.
- **The Pattern Library** supplies concrete techniques readers can adapt, with their assumptions and trade-offs. Reusable probes expand incrementally across all 30 currently registered Emu198x machines, with eventual coverage of every catalogue system. This does not commission complete tracks or change the four core delivery priorities. Separate turn progression, optional clocks/deadlines, input acceptance and presentation so readers can combine them for their game.

[Whole-game studies](specifications/game-studies.md) bring these responsibilities together through close investigation of games, their inspirations, cultural circumstances and the people and institutions around them. Their initial home is Game Studies within the Vault, with the option of becoming an independent section later.

Foundations, Maths for Games, Game Design, Art and Sound, and The Business of Games are the **shared subjects**. They need no particular machine, and each is written once for every system. They share one skill tree of their own, on the same skill branches as the systems' trees, and each system's tree links into it. That gives their courses a place to record progress, and lets a path for a beginner or an artist run through them. "The Craft" was the earlier name for Game Design and Art and Sound together; we retired it on 8 December 2026 because a reader looking for how to draw a sprite would not guess it. Pages and addresses published under that name stay until the website is reorganised.

These are responsibilities, not a mandate to create a top-level module for every subject. [Curriculum design](specifications/curriculum.md) places the shared subjects and explains progression. Existing navigation and authored content are evidence of implementation, not limits on the intended coverage.

## Public presentation and publishing

Approved page composition, content width, gutters and vertical spacing are part
of the design contract. Shared layouts own these values. New pages reuse an
existing layout; deliberate variants are explicit and documented. Changes to
shared layout styles must compare affected approved page families before and
after, at narrow and wide widths. Technical checks alone do not approve a visual
change.

Every public page uses the same centred 1264px outer frame and responsive
gutters. The header, breadcrumbs, page-title bands and footer align to that
frame. Narrower reading columns, figures and grids sit inside it. Individual
pages must not choose a different outer width or gutter. This replaces the
previous permission for per-page bounded or full-width frame variants; shared
layouts must enforce the same frame in development and production.

The website should make its purpose and routes clear to a first-time visitor. Prefer familiar, descriptive navigation labels over invented names. Use “Systems” for the machine directory. Editorial series may have distinctive names, but their introductions and links should explain what readers will find. Review names in context rather than renaming every resource at once.

Use graphical touches to illuminate the subject: verified game captures, readable diagrams, asset studies and small visual experiments. Each should show something worth noticing or making. Preserve the House UI’s clear typography, accessible contrast and space for reading; avoid adding generic retro decoration to every page.

The Vault uses a magazine-style contents page with curated featured reading, a complete subject directory and title search. Five shared colour families identify related subjects through labelled markers and featured panels. The [Vault specification](specifications/vault.md#presentation-and-discovery) defines this scoped extension to the family visual identity.

Keep the About page centred on the promise, audience and learning approach. Distinguish current material from intended coverage, explain independent entry points and describe verification honestly. Personal history supports the mission without replacing it.

**Unagreed plans stay off the site.** A catalogue entry for a game that is not agreed is an internal note. The website shows finished games and agreed next games only; it does not list proposals as coming soon. The same applies to every view of the skill tree: paths, maps and a game's list of what it assumes show published and agreed work, and open slots stay internal.

**The website stays static, with no hosting costs.** The project earns no income. Learners' progress stays in their own browser, and they can export it to move devices or show a teacher. There are no accounts, analytics, leaderboards or classroom dashboards. [Curriculum design](specifications/curriculum.md#progress-and-checks) sets out what this means for courses.

Publishing includes the curriculum and its supporting editorial pages. Consider **What’s New**, **From the Metal** and **Field Notes** whenever substantial work produces something useful to share. Choose the format to suit the evidence and reader benefit; not every change needs three articles. [Website and publishing workflow](website.md#editorial-updates) defines their responsibilities.

## Entry and progression

Readers may enter from another Code198x system, another language or outside experience. Spectrum BASIC requires neither Foundations nor assembly. Spectrum assembly requires neither BASIC nor Foundations. Shared subjects support readers when relevant.

**Paths** are curated routes through a system's skill tree for different readers, such as an artist, a musician or an absolute beginner. They share the tree's games and courses, so changing path loses nothing. [Curriculum design](specifications/curriculum.md#paths) defines them.

Distinguish knowledge an example uses from lessons someone must have attended. Explain enough locally to continue, briefly recall a concept and offer a useful link for depth. Avoid both unexplained jumps and repeated full courses inside each track.

Within a game, provide a guided development sequence. Readers are not expected to invent independent projects as a condition of learning. Programs grow understandably; necessary files generally come from preceding work. Explain any supplied code and how it fits before readers must depend on it.

**How a track is shaped.** These are defaults, applied with judgement:

- **A track ladders up.** Order games so each builds on what learners already know and gives them a reason to learn the next technique. The order is a recommendation, not a gate: any game can be started, and its page lists what it assumes.
- **Games are the spine; courses sit between them.** Every game, demo, tool or app is a finished production. A demo, tool or app sits beside a game whose technique it needs, as an extra finished production that teaches something the games do not, and a tool is a step only when it is finished as a tool in its own right. Between the productions, a track has short courses in three strands:
  - **machine courses:** techniques the hardware needs
  - **asset courses:** graphics and sound within the machine's limits
  - **design courses:** the craft of making a game good

  A course has a few stages. Each stage is a short explanation and a challenge the learner completes in the browser, and the challenge is checked before the next stage opens. Machine challenges are checked against machine state, asset challenges against the machine's limits, and design challenges by scripted play. A course may have a light running theme of its own, and can be taken in any order the skill tree allows. Each stage offers a way past a check the learner can't meet, and a learner who already has the skill can take a course's checks directly and skip it once they pass. Every course feeds a game, demo or tool the track already has or has agreed, so courses never outgrow the games. A course ends in a checked skill. A tech demo, meaning a narrow showpiece of one technique, is still not a step, and a course never replaces a game. A track's opening teaching module, such as Meet BASIC or Meet Assembly, is the first course of its track and gains checked stages like any other; Game Design and Foundations hold the first design and general courses. Each opening course assumes the Foundations course on how languages differ and recaps it briefly, so a newcomer meets it first and an experienced reader can pass its checks and move on. The owner agreed courses on 1 December 2026, to be piloted on the Spectrum before they spread to other tracks ([pilot plan](plans/2026-12-01-course-pilot.md); draft [course specification](specifications/course.md)).
- **A few games are showcases; the rest are small.** A showcase is a polished game that makes a visitor want to look closer, and it carries the high visual bar. Its page shows the techniques it uses and where each is taught, so the skill tree is the route from wanting to make it to being able to. Learners still build the showcase themselves, gradually: courses and small teaching games lead up to it. A teaching game must be enjoyable and clear, and need not be a showpiece. This is how we expect tracks to work, and one Spectrum slice tests it first (see [Current work](#current-work-and-authority)).
- **Assets are taught in three places.** Art and Sound teaches how to create them, once for every system. A system's asset courses teach how to prepare them for that machine: its palette, sprites and channels, and how a drawing or tune becomes bytes. Each game's units teach how to integrate them: readability in play, and frame and channel budgets. The [graphics and audio specification](specifications/graphics-and-audio.md) owns the detail.
- **A track covers as many genres as practical.** For demos, the scene's own formats play the part of genres, from size-limited intros to full demos; for tools, the kind of tool does, such as an editor, a music tracker or a game maker. Where two productions could teach the same technique, prefer the genre, format or kind the track has not yet covered.
- **A track aims for a capstone:** one larger game that brings together what the track taught. It is an aim for the track's shape, not a reserved slot or a promised release.
- **A game introduces the techniques its play needs, or assumes them from a course; a unit introduces one new idea where it can.** Techniques that give play its shape, such as sprites, collision, the frame clock and scrolling, arrive in games, where play gives them a reason. Supporting machinery, such as paging, sound drivers, tape loaders, fixed-point numbers, random generators and profiling, can live in courses. A game names the courses it assumes and recaps each briefly where it uses it. A game assumes courses before earlier games. It builds on an earlier game's code only when that makes the new game better to play, such as extending the learner's own engine, and its brief says why; saving teaching is not a reason. No game exists to set up another game or to fill the skill tree. A game has no quota of techniques: it brings in the group its play depends on, and no technique it does not need. Its units take them one at a time. A unit that needs two new ideas is usually two units.
- **AMOS and Blitz are peers of Amiga assembly.** They are full tracks in their own right, never a stepping stone to assembly.

## What makes a finished game

**Good games are the priority.** Across Code198x, start with a game worth playing. Playtest the decisions and feedback at its heart before expanding it into a lesson sequence. Give each technique a purpose in the game. If it weakens play, rethink how it is used or save it for a later game where it fits.

A game should be complete, enjoyable, readable, responsive and deliberately finished for its agreed scope. BASIC games aim at the best pure-BASIC games of the machine's mid-to-late 1980s: full games with custom characters or sprites throughout, sound effects, and real progression. Most use no music: on the Spectrum, `BEEP` and the 128K's `PLAY` stop the program while they sound, so pure-BASIC music only fits moments when nothing moves. A game's brief may agree music for a title, an interlude or an ending. By default they use no machine-code helpers, so the BASIC tracks stay beginner entry points. Calling machine code from BASIC is a technique in each system's skill tree: a later BASIC game may teach it, agreed through that game's brief, and like every listing it contains only taught code. Otherwise a game that needs more speed than BASIC gives belongs in an assembly track. The owner raised this bar on 1 December 2026 from the machines' early releases (1982 to 1983). A published BASIC game can keep growing when it has more to give. A single room, a small puzzle or a short session can fulfil a worthwhile promise.

Choose failure and retry behaviour to suit each game. A reachable losing state is not compulsory: puzzles, creative games and exploration projects can provide meaningful decisions and satisfying outcomes without one. Where failure serves the experience, explain its purpose, consequences and recovery. This principle does not automatically remove failure mechanics from existing designs.

Assembly, AMOS and Blitz games go as far as they reasonably can. AMOS and Blitz take the assembly bar, not the BASIC one: both languages produced commercial-quality games. Each gains the sound, colour, presentation and depth its machine allows, as long as a reader can still follow every step. Their scope serves the experience and the teaching, not a commercial price tier or feature census.

**Every finished game ends with "Make it yours".** It offers three to six ideas the reader can build after the finished game, on their own, with no guidance and no checks: a second player, a practice mode, an editor for the game's own levels, a title tune, another input or a later machine's sound. Each idea says what it adds to play and which techniques the reader already has that it uses. Where it needs a technique not yet taught, it names the later course or game that teaches it, so the skill tree also shows the reader where to come back. These ideas are suggestions, not taught chapters; [post-period enhancements](#hardware-configurations-and-cross-development) stay taught chapters of their own. A game's brief lists its ideas, and the course's last page presents them. Published games gain the section when their courses are next rewritten.

Programming, design, graphics, sound and finishing develop together. Appropriate treatment matters more than equal quantities: deliberate silence or a small visual vocabulary can be a design choice. Runnable intermediate stages can be incomplete; a claimed finished game must fulfil its stated scope.

Audio has equal standing with graphics, input and game logic. Develop it progressively throughout the games, with deeper musical, creative, hardware and playback investigations connected to timing and profiling using period techniques and modern tools. The [graphics and audio specification](specifications/graphics-and-audio.md#agreed-audio-and-performance-direction) owns this direction and its coverage audit. Current implementation covers ZX Spectrum, Commodore 64, NES and Amiga. MIDI, PC speaker, AdLib/OPL synthesis, Sound Blaster/sample playback and external MIDI modules are explicit future coverage; MIDI separates performance instructions from sound generation. This future direction does not expand current implementation scope.

There are no fixed game counts, unit counts or universal language progressions. Historical games can inspire, explain or provide comparisons; a canonical ancestor is not a condition for a new teaching project.

Choose distinct games within a system by default. Compare the player's actions, decisions and goal with existing games and proposals before recommending a new project; changing the title, artwork or language alone does not make it distinct. Revisit a game on the same system only when explicitly agreed for a stated teaching purpose, such as comparing implementations or exploring a new constraint. Across systems, a teaching game's design may be reused with new code, and the comparison should show what transfers and what changes. A showcase may be reused too, though a showcase that plays to what its own machine is known for is preferable. Programming concepts can recur through different games. Distinctness must not force a beginner into a more difficult project. Apply this to new choices and reviews; it does not automatically retire existing games.

The basis of a [Spectrum performance-revisit thread](platforms/sinclair-zx-spectrum/basic/performance-revisits.md) is agreed: extend existing BASIC games until a chosen experience exposes measurable limits. The initial BASIC rewrite is complete and published. This thread remains deferred until the owner chooses to resume it. Compare algorithm and representation changes, bounded machine-code helpers and full assembly implementations where evidence warrants them. Specific experiments and ports remain proposals; neither deeper games nor completion of BASIC implies a compulsory move to assembly.

## What makes a finished demo

A demo should be complete, deliberate and watchable from start to end. Its effects, music, graphics and pacing belong together, and it runs to its end on the models it names. It meets the standard of a party release in its format: a finished production, not a single effect on a loop. Name the models a demo supports, because its timing may hold on one model and fail on another.

## What makes a finished tool

A tool should let someone make something real with it on the machine, without help from its author. It saves and reloads its own work without loss, in a format the tool documents, and handles mistakes without destroying that work. It comes with enough instruction to use it, and meets the standard of a published utility of its era for its kind, such as a sprite editor, a music tracker or a game maker. Prefer tools whose output a later production in the track uses: an editor whose sprites appear in the next game shows why the tool exists.

## What makes a finished app

An app is used for its own sake rather than to make something else: a music player, a database, a terminal, a calculator or a two-machine chat. It does its job reliably on the machine it names, keeps any data the user gives it, handles mistakes without losing that data, and comes with enough instruction to use it. It meets the standard of a published program of its era for its kind. Choose an app when its job teaches something a game would not.

## Threads to keep visible

**Representation and approximation:** numbers, text, images and sound as data; precision, rounding, overflow and sampling.

**Time and coordination:** the CPU, display, sound and peripherals operate on different schedules. Their deadlines and communication shape programs.

**Interfaces and contracts:** routines, asset formats, build tools and devices agree on what data means. Make those agreements visible.

**Experimental reasoning:** predict, observe, explain discrepancies and revise the model. Code, documentation, hardware variants and emulators can all contain surprises or faults.

**Human engineering:** people made these systems under real constraints. Preserve their mistakes, compromises, collaboration and ingenuity without inventing motives or convenient origin stories.

**Creative practice:** rules, interaction, visual design, sound, music and writing shape what a game feels like. Connect their creation to implementation without treating them as decoration added after programming.

**People, access and recognition:** collaboration, cultural exchange, education, economic conditions, discrimination and recognition shape who can participate and whose work is remembered. Credit contributions within the main history, including underrepresented people and places; preserve uncertainty and avoid single-hero stories.

Make these connections useful through local explanation, selective links, comparisons and occasional reading paths. Each connection should help the reader notice, understand or do something. No lesson must cover every thread, and no new top-level section follows automatically.

## Present-day relevance

Make specific connections where they illuminate the work: algorithm costs and responsiveness; representation, allocation and data movement; frame and audio deadlines; input latency; bandwidth and buffering; shared-resource scheduling; asset size and decoding; interrupts and asynchronous events; cross-development and deployment targets; debugging and measurement.

Explain the limits. Fewer instructions do not automatically mean less energy, smaller code need not run faster, and an optimisation for one architecture may hurt another. Connect efficiency to what it enables: richer behaviour, smooth animation, better sound, predictable response or opportunities to save energy. Do not add a repetitive relevance sidebar to every lesson.

Say what kind of connection each one is: the **same mechanism** surviving, such as fixed-point arithmetic in embedded systems, or the **same principle** reappearing in a new form, such as racing the beam and today's frame deadlines.

## Hardware configurations and cross-development

Separate the host used to develop a game from the target required to run it. Explain source, built output, asset conversion, assembly, emulation and transfer. Build-time convenience does not add runtime hardware capabilities.

Teach development on the target, historical cross-development and the modern workflow when relevant. Historical examples must be specific and sourced, including hobbyist and professional practice where evidence permits; workflows evolved during a machine's lifetime.

Every console track's first machine course is its development setup: how games for it were made at the time, how homebrew is made now, the family's own toolchain, and running the result on real hardware. Other tools are credited where learners might prefer them. Use only open homebrew SDKs and documentation, never leaked official SDKs. Where a console runs only signed code, the curriculum stops at what it can run without defeating that.

Original configurations are useful starting points, not permanent limits. For an expansion or modern peripheral, specify what it provides, what the original machine still does, how they communicate, which constraint changes and where the new bottleneck appears. Keep stock, expanded and successor-machine claims distinct.

The Spectrum curriculum includes post-period enhancements. Expand classic Spectrum projects where new capabilities change what readers can make, and develop a full Spectrum Next track: NextBASIC and Z80N assembly, each with its own entry. No Next brief is written until Next programs can be run and checked and primary sources for the hardware are in `reference/`. The [Spectrum enhancement direction](platforms/sinclair-zx-spectrum/assembly/track.md#post-period-enhancements) sets out the coverage and sequence.

## Evidence and responsible history

Check technical and historical claims against reliable sources, preferring primary evidence where appropriate. Identify the original publication, author, edition, issue, page, section or other precise locator so a claim can be checked. Public material, including open-source repositories, must cite the original source or relevant public pages, not private research locations or unavailable local collections. When a source is a translation, say whether it is the original, a human translation or a machine translation, and check the original before resting a claim on the translation's wording.

Distinguish proposed design, source-checked claims, code that builds, behaviour checked by execution and behaviour checked only in a named emulator or hardware configuration. Tool or repository existence is not evidence that an execution integration is available.

For people and organisations, distinguish established facts, recollections, disputed accounts, allegations and interpretation. Do not invent dialogue, motives or anecdotes. Acknowledge documented wrongdoing proportionately without sensationalising it or treating technical achievement as an excuse. Present a machine's limits as decisions people made under real constraints of cost, time and technology, and record documented mistakes plainly, without blame. Use age-appropriate language without concealing relevant facts. Avoid unsupported “first”, “invented by” and single-author origin stories.

Biographical and regional context belongs in that understanding. Follow people as they change through their lives and establish how particular experiences affected their opportunities or work without inventing a psychological explanation. Investigate specific places and routes of cultural exchange; shared nationality does not make people alike, and wider exchange does not automatically erase differences. The [game-study approach](specifications/game-studies.md#lives-constraints-and-place) applies this to people, constraints and the circumstances of making and playing games. Current principles and delivery priorities remain intact.

## Licensing

Original Code198x prose is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0), permitting reuse and adaptation, including commercial reuse, with the required attribution and notices. [LICENSE.md](LICENSE.md) defines the scope and exclusions. Executable code, media, marks, inherited material and third-party works retain their separate terms; the maintained code-samples repository uses MIT. New original prose contributions use CC BY 4.0 unless another arrangement is explicitly agreed and recorded.

## Current work and authority

The [April 2027 roadmap](plans/2026-12-16-ten-systems.md), adopted on 21 December 2026, sets our next delivery target. Each of ten systems gets a playable game and a short first session. The roadmap sets the playtest dates and the order for reducing scope if time runs short. Full courses can follow later.

**The Spectrum curriculum** is recorded in the [Spectrum skill tree](platforms/sinclair-zx-spectrum/skill-tree.toml), rendered as the [curriculum map](platforms/sinclair-zx-spectrum/curriculum.md). Techniques, not numbered rungs, form the tree. Each sits on one of the family-wide [skill branches](specifications/skill-branches.toml), which every system's tree shares, and names the techniques it builds on. A technique nothing introduces yet is an open slot. Supporting machinery goes to courses, and every new game is original. The tracks are the machine briefing, which every track links to and none requires; Sinclair BASIC; Z80 assembly; and the Spectrum Next, in NextBASIC and Z80N. Post-period enhancements join classic productions.

On 4 December 2026 the owner replaced every Spectrum game, tool and demo with four tracks designed from nothing, under the [lineup plan](plans/2026-12-04-spectrum-lineup-replacement.md). Each new game starts from a premise with two competing systems and an arc, and the tree checks its order. The plan supersedes the [BASIC rewrite](plans/2026-12-01-spectrum-basic-rewrite.md), the [Meteor Storm rebuild](plans/2026-12-01-meteor-storm-rebuild.md) and the agreed briefs for Jarful, Lamplight, Splash!, Allotment and Signwriter. The fifteen published BASIC games and Meteor Storm stay published until the games that replace them ship, then retire with redirects. A replaced game can return later on its merits. Meet BASIC and Meet Assembly stay as the openings and lead into their tracks' first new games. On the assembly track that is Orchard. Meet Assembly is revised, not rewritten, as the owner agreed on 8 December 2026: its eight published lessons already teach most of what a first game needs. On 8 December 2026 the owner chose Orchard, a small catching game whose design is reused from the NES track, as the first assembly game in place of Garage Door, which is too large to come first and now follows it. The assembly track's core path is Orchard, Garage Door, Starlings, Outer Hull, Firedamp, Spoil, Sighting, Riposte, Pothole and Free Trade.

The user agreed to broaden Maths for Games around geometry, trigonometry, vector and matrix algebra, 3D, curves and surfaces, alongside probability and recurring fixed-point practice. Game AI is agreed as its own module within Game Design. The [coverage map](specifications/craft-coverage.md) records boundaries and additional module proposals; the [maths specification](specifications/maths-for-games.md) owns detailed coverage. The agreed modules keep their responsibilities under the new subject names: Game Feel, Game Design, Game AI, and Game Data and Algorithms sit in Game Design; Graphics and Animation, and Sound and Music, sit in Art and Sound; Maths for Games stands on its own. The Business of Games is agreed as a subject with no modules yet. Their overviews distinguish authored lessons, local prototypes and planned coverage; module approval does not establish lesson availability. Gloaming, The Long Night and Shadowkeep are retired.

**The first test of this shape is one Spectrum slice,** agreed on 8 December 2026: the Foundations course on how languages differ, Meet Assembly revised to assume it, the sprite asset course, a small teaching game, the Animating a sprite course, and Outer Hull as the showcase. The teaching game was to be Orchard; the owner played its prototype on 9 December 2026, found it uninteresting and dropped it. Meteor Storm, built in layers, takes its place. Outer Hull is a working choice, and the asset course and Meet Assembly may change along the way. The owner plays the slice as a reader would, and that playtest decides whether showcases, small teaching games and courses are the right shape before the rest of the lineup or the other systems' rebuilds follow it.

Continue shared-subject development. Each published Spectrum game's brief, lesson brief and implementation record, in the [games folder](platforms/sinclair-zx-spectrum/games/), keeps the evidence of what it is and how it was approved.

The website catalogues, lesson files, sample sources and Git establish what exists. A plan is not an implementation, a catalogue entry is not execution proof, and a future subject is not an authored module. The four system on-ramps Code198x launched with are where the curriculum started, not a boundary on its purpose.

This charter is the current Code198x direction under the family [Principles](PRINCIPLES.md). Specifications explain how to apply it. When intent changes, edit the relevant current document and explain why in the pull request; do not maintain a competing policy or a chain of amendment banners. Git preserves prior decisions. Narrow technical specifications and game briefs must identify their status and cannot silently override this charter.

The user selected [Dice Roller](platforms/sinclair-zx-spectrum/games/dice-roller/brief.md), the final unchanged published BASIC project, for a compact probability experiment. Its live native prototype and [five-stage teaching sequence](platforms/sinclair-zx-spectrum/games/dice-roller/lesson-brief.md) are approved. Its five lessons are published as the opening probability experiment in Maths for Games. The Spectrum program and 35 native execution groups are unchanged; production, browser, accessibility and live checks pass. Former lesson URLs redirect to the new Maths pages.

The user-approved [editable BASIC browser integrations](platforms/sinclair-zx-spectrum/basic/browser-trial.md) are published in the BASIC first session and Sonar with no build flag. They use the browser API released with Meet Assembly. Meet BASIC is now a [course](platforms/sinclair-zx-spectrum/courses/meet-basic/brief.md) whose stages have their own checked editor. A retrofit of the BASIC games remains a separate decision.

## Meet Assembly publication

[Meet Assembly](https://code198x.com/systems/sinclair-zx-spectrum/assembly/meet-assembly/)
is published as the recommended Spectrum assembly starting point. All eight
lessons are user-approved. Seven runnable checkpoints and two deliberate fault
cases support the browser experiments and the independent Asm198x/Pasmo route.
The published `@emu198x/zx-spectrum` 0.4.0 package supplies direct ROM-backed
launch, actual memory inspection, bounded recordings and debugger controls.

The [implementation record](platforms/sinclair-zx-spectrum/assembly/meet-assembly-opening.md)
owns release evidence. All eighteen native tape loads, the production build,
interactive browser checks and live publication checks pass. Existing lesson URLs
remain available. The [original Meteor Storm website release](https://github.com/code198x/website/pull/442)
on 21 September 2026 reported 24 published lessons and 19 runnable programs.
Its [implementation record](platforms/sinclair-zx-spectrum/games/meteor-storm/lessons.md)
retains the dated user approval and publication evidence. The current
36-lesson course ends with [a release and cold tape-load lesson](https://code198x.com/systems/sinclair-zx-spectrum/assembly/meteor-storm/unit-36/)
that adds no new game code. The earlier release evidence does not qualify all
36 lessons. The reviewed BASIC editor integrations are published; broader
browser coverage and further shared-subject work remain separate.

The release published as The Craft in [website PR #445](https://github.com/code198x/website/pull/445)
is published and live-verified: six aiming lessons, refreshed Maths and Craft
overviews, the Game Feel movement playground, and editable BASIC in the reviewed
Meet BASIC and Sonar lessons. The remaining modules of Game Design and Art and Sound are planned homes;
Game Feel's four focused controls-and-response lessons are authored locally and await review; the [coverage map](specifications/craft-coverage.md) records their scope.
