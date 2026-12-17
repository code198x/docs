# The Vault

The Vault is our encyclopaedia of people, companies, systems, hardware, software, games, culture and related subjects within the [Code198x charter's scope](../PROJECT.md#scope-across-systems). It may follow games and computing across eras and physical or digital forms, with vintage computing retaining its current depth and delivery focus. It gives fuller context room to breathe while lessons retain enough explanation for the immediate task.

## Organisation

| Type | URL Pattern | Purpose |
|------|-------------|---------|
| People | `/vault/people/{slug}` | Programmers, artists, musicians, designers |
| Companies | `/vault/companies/{slug}` | Studios, publishers, hardware manufacturers |
| Groups | `/vault/groups/{slug}` | Scene collectives, demo groups, informal organisations |
| Games | `/vault/games/{slug}` | Notable games referenced in curriculum |
| Demos | `/vault/demos/{slug}` | Demo scene productions and digital art showcases |
| Genres | `/vault/genres/{slug}` | Game genres, subgenres, and design movements |
| Techniques | `/vault/techniques/{slug}` | Programming and graphics techniques (raster interrupts, FLD) |
| Design | `/vault/design/{slug}` | Game design and mechanics (permadeath, fog of war) |
| Technologies | `/vault/technologies/{slug}` | Formats, media, processes and copy protection (MOD, FMV, Copylock) |
| Reference | `/vault/reference/{slug}` | Reference sheets (PETSCII chart, Z80 instruction set) |
| Tools | `/vault/tools/{slug}` | Development tools: assemblers, compilers, game-creation kits, engines |
| Languages | `/vault/languages/{slug}` | Programming languages and dialects (Sinclair BASIC, AMOS, Logo) |
| Software | `/vault/software/{slug}` | Applications and system software (Deluxe Paint, ProTracker, GEOS) |
| Emulators | `/vault/emulators/{slug}` | Emulation software preserving vintage platforms |
| Hardware | `/vault/hardware/{slug}` | Chips and components (SID, VIC-II, PPU) |
| Systems | `/vault/systems/{slug}` | Platforms (C64, Spectrum, Amiga, NES) |
| Culture | `/vault/culture/{slug}` | Movements and cultural context |
| Events | `/vault/events/{slug}` | Demo parties, LAN events, conferences |
| Magazines | `/vault/magazines/{slug}` | Gaming press, computing magazines, fanzines |
| Books | `/vault/books/{slug}` | Books about gaming, programming, computing history |
| Phenomena | `/vault/phenomena/{slug}` | Cultural phenomena, industry events, defining moments |
| Distribution | `/vault/distribution/{slug}` | Software distribution methods (shareware, cover tapes) |
| Communities | `/vault/communities/{slug}` | Subcultures and communities (demo scene, modding) |


File a thing by what it is: a language goes in Languages even when it ships with an editor (AMOS, STOS); a program people made things with goes in Tools if it builds software (an assembler, The Quill, SCUMM) and in Software otherwise (a paint package, a tracker, an operating system); a physical feature goes in Hardware (the Rumble Pak); a design decision goes in Design (permadeath), a method a programmer applies in Techniques (sprite multiplexing), and a named format, medium or protection scheme in Technologies (the MOD format, Copylock); archives and services go in Communities or Distribution.

Use the existing category and canonical entry when one fits. A new entry should answer a useful question or support a meaningful curriculum connection, not merely increase a count.

## Game Studies

[Whole-game studies](game-studies.md#site-placement) initially live under the Vault at `/vault/studies/`, with their own index and article composition. They complement encyclopaedic game entries and link through to those entries, Craft explanations and other relevant material. They are a reading collection, not a new subject category or a requirement for every game entry.

The collection may move to an independent section later. Keep identities/content separate from current route ancestry and redirect published URLs if it moves. The initial placement leaves current delivery priorities and human review requirements intact.

## Presentation and discovery

The Vault contents page combines a magazine-style featured article, related reading, a complete subject directory and title search. Keep the paper background and dark reading text. Use verified captures and other evidence from the featured article for the feature itself. On narrow screens, the subject directory can fold away so the feature remains within easy reach.

The Vault opening represents computing’s connected history across people, institutions, machines, software and culture, across decades. No single machine, person or group stands for the whole. Its purpose is visual: a layered, full-bleed collage hints at connectivity through juxtaposition without spelling out relationships or mapping subjects. This is a scoped exception to the feature’s article-owned imagery requirement: the opening may use clearly identified original editorial illustration. Historical captures and photographs elsewhere retain their existing source and rights requirements. Include the wider history even where individual entries have not yet been written; do not invent article destinations or present illustration as archival evidence.

Features are explicitly curated. The featured article remains the authoritative entry, with its existing URL and title. Its contents-page headline, short introduction, images and captions may be written for that placement; related reading is deliberately selected. Replacing a feature should be an editorial task rather than a layout change. The website stores ordered selections in `src/data/vault-features.ts`. Each selection references an existing reviewed article and supplies a placement headline, deck, link text, article-owned images with alt text and captions, and ordered related article identifiers. `src/lib/vault-features.ts` resolves those references and rejects missing articles, unreviewed features, duplicate selections, unrelated imagery and incomplete image metadata at build time. The contents page uses the first selection; category pages use the first selection belonging to their category.

### Category colour

Use five shared colour families across the 23 subjects, rather than 23 independent colours. Category names remain the precise identifiers; colour is an additional browsing cue. Carry each subject's colour consistently through directory markers, category labels on article previews and article pages, search results and featured panels. A feature takes its article's category colour, not an independently chosen campaign colour.

| Colour family | Subjects | Label / marker ink | Panel / label background |
|---|---|---|---|
| Machine blue | Systems, Hardware, Emulators | `#305c8c` | `#d9e5f1` |
| Craft yellow | Techniques, Languages, Tools, Reference, Software, Technologies | `#705200` | `#f3d52e` |
| Play green | Classic Games, Genres, Design, Demos | `#306749` | `#dbe9d6` |
| People red | People, Companies & Studios, Groups, Distribution | `#a34436` | `#f0dacf` |
| Culture purple | Culture & Community, Magazines, Books, Events, Phenomena, Communities | `#70517f` | `#e7dded` |

These are Vault presentation colours, not new project or machine brand colours. Maintain one shared category-to-family mapping. New subjects require an explicit assignment. Preserve the Code198x wordmark and page-shell colours, and do not recolour captures. Check actual text/surface combinations at 4.5:1 or better and meaningful non-text markers at 3:1 or better. Names must remain readable and useful without colour.

The [family visual identity](../../../decisions/family-visual-identity.md#3-one-spot-ink-per-page-machine-first) permits this scoped Vault exception to its default one-spot-ink rule. The magazine rollout implements the contents, category and article templates with shared components and tokens. The presentation mapping lives in `src/lib/vault-colours.ts`, and its palette lives in `src/styles/site-tokens.css`. Category indices retain every entry and use native expandable summaries; article pages retain their prose, sources, figures, contents and review state.

## Entry contract

The website's `src/content.config.ts` is authoritative for accepted fields. Every entry requires `title`, `subtitle`, `summary`, `category`, `ai_generated` and `reviewed`; tags default to an empty array and platforms are optional. Use existing platform identifiers consistently.

Set provenance honestly. `ai_generated` records machine-written prose; `reviewed` records a person checking and signing off the claims. These are independent. Do not mark an entry reviewed because an automated check passed.

| Category | Start Field | End Field | Display Label | Example |
|----------|-------------|-----------|---------------|---------|
| People | `born` | `died` | Lived | `born: 1960` (alive) |
| Companies | `founded` | `ended` | Active | `founded: 1987`, `ended: 2001` |
| Groups | `founded` | `ended` | Active | `founded: 1987` (still active) |
| Games | `released` | — | Released | `released: 1993` |
| Demos | `released` | — | Released | `released: 1993` |
| Genres | `emerged` | `ended` | Era | `emerged: 1980` (ongoing) |
| Techniques | `originated` | `deprecated` | Used | `originated: 1980` (still used) |
| Design | `originated` | `deprecated` | Used | `originated: 1981` |
| Technologies | `originated` | `deprecated` | Used | `originated: 1987` |
| Reference | — | — | — | no dates |
| Tools | `released` | — | Released | `released: 1987` |
| Languages | `released` | — | Released | `released: 1980` |
| Software | `released` | — | Released | `released: 1985` |
| Emulators | `released` | — | Released | `released: 1997` |
| Culture | `emerged` | `ended` | Period | `emerged: 1985`, `ended: 1995` |
| Events | `emerged` | `ended` | Held | `emerged: 1992` (ongoing) |
| Magazines | `founded` | `ended` | Published | `founded: 1984`, `ended: 1992` |
| Books | `released` | — | Published | `released: 2003` |
| Phenomena | `emerged` | `ended` | Period | `emerged: 1983`, `ended: 1985` |
| Distribution | `emerged` | `ended` | Era | `emerged: 1980` (ongoing) |
| Communities | `emerged` | `ended` | Active | `emerged: 1985` (ongoing) |
| Hardware/Systems | `introduced` | `discontinued` | Produced | `introduced: 1982`, `discontinued: 1994` |


Dates must have evidence. Omit or use the schema's nullable field when unknown; do not invent a beginning or end to make a timeline neat.

`released` is the year of the earliest documented public availability: the first time the public could buy, download or watch the work. A later official date, a regional launch or a publisher's announcement belongs in the prose. *Diablo* was on sale on the American West Coast on 31 December 1996, and Blizzard's official date was 3 January 1997, so its entry says `released: 1996` and its prose gives both. When the evidence allows more than one year for any dated field, as an age reported in a single interview does for a birth year, leave the field unstated and give the range in the prose. Additional structured fields, including publishers and hardware relationships, must match the actual schema and distinguish an entity from its parent organisation.

### What other tools read

Each reviewed entry's page also describes itself in schema.org terms: what it is about, its dates and the sources it cites. `src/lib/vault-structured-data.ts` in the website builds this from the frontmatter, so writers have nothing extra to fill in.

A date is included only when `sources` names a source under that date's own field. `released: 1984` with evidence only under `context` leaves the year out. Notes and page numbers are never included.

### Lasting addresses

Other sites cite Vault articles by address, and each reviewed article shows readers how. When an entry changes category or slug, or is merged into another, keep its old address as a redirect in the same change: add it to `src/lib/vault-moved-redirects.mjs` in the website. Never give an old address to a different subject.

The "last changed" date in the citation line comes from Git. Writers don't set it.

## Writing and evidence

Start with what the subject is and why it matters here. Let the structure follow the material: short entries need not repeat a long template, and a complex subject may need several focused sections. Use useful images and sound where rights, provenance and technical quality allow. Captions explain what the reader can learn from them.

Cite checkable evidence next to substantive claims: title, author or organisation, edition/date, page or section, and a public link when available. Name original sources directly. Never expose private collections, local source paths or internal library identifiers in public content or repositories.

Distinguish documented facts, recollections, allegations, disputed accounts and interpretation. Do not invent motives, dialogue or convenient origin stories. Check claims of priority and credit collaborations. Treat harmful conduct honestly, proportionately and in age-appropriate language; neither technical achievement nor historical context excuses it. See [Writing voice](writing-voice.md).

A dispute, allegation, lawsuit or falling-out between named people or companies needs at least two independent sources. A single source is enough when it quotes the person making the claim directly. Present it as their words, attributed to them ("Bell wrote that…", "in Sinclair's words"), never as something the Vault itself asserts. One party's account retold in someone else's words is not enough: keep only what a second source confirms.

Let biographies develop through time: establish particular experiences, relationships, changed opinions and opportunities, and preserve complexity without inventing motives or treating one event as the explanation of a life. Investigate regional differences through specific communities, institutions and markets, with local evidence where practical. Trace movement and exchange as well as restrictions, and check what actually changed; neither a national character nor inevitable cultural homogeneity is an established explanation. The [study approach](game-studies.md#lives-constraints-and-place) supplies the related investigation questions, without imposing a fixed article template.

Vintage computing remains the present focus of depth, not a date boundary on an entry or its subject. Follow a person, company, machine or series through its relevant history as far as sources support. Earlier roots and subjects beginning after the early 2000s may have entries under the charter's scope and admission test, with the same evidence and review standard. This does not commission exhaustive coverage of another era.

Games outside video games can be subjects in their own right when they earn a useful, bounded entry. No immediate programming exercise or digital adaptation is required. Use an existing category where it fits; this scope does not create new categories or require a page for every referenced work. Cultural connections, including music and screen works, should explain a documented relationship rather than rest on resemblance or speculation.

An entry is about its subject, not about Code198x. Do not describe how the subject shapes the curriculum, calibrates a game, informs the project's voice or appears in a brief, and do not name a module whose place in the course is undecided. A plain link to a published lesson that uses the subject is fine; see [Connections and review](#connections-and-review).

Corrections belong in the corrected text. Git and the pull request explain the change; the reader does not need an editorial history appended to every entry.

### Participant accounts and source kinds

Choose `sources.kind` for the evidence being cited, not the website hosting it.
The website schema already provides these kinds:

- `interview`: a named participant answering an interviewer, including oral
  histories, email interviews and later interviews on community sites. Name the
  speaker and interviewer where known, and give the interview date when known.
- `recollection`: a participant's own account outside an interview, such as a
  memoir, personal retrospective or signed comment about events they took part
  in. Identify the speaker and when the account was recorded.
- `database`: a compiled catalogue, release record, credits list or chronology.
  A site called *Recollection* can contain a database; an interview hosted by a
  database site is still an interview.

For a retrospective interview, use `interview` and explain in the citation that
the speaker is recalling earlier events. The kind describes the source's form;
it does not establish that the account is accurate or contemporary. Do not use
the date of the remembered event as the date of the interview or recollection.
Leave unknown dates unstated.

Separate evidence with different authors or forms even when it shares a URL.
For example, a release record and a participant's later comment need separate
source items if both support the entry. A reporter's paraphrase or a catalogue
editor's summary is not the participant's direct testimony. A mirror retains
the original source kind; identify the original publication and the copy read,
including any translation or transcription limits.

Keep recollections attributed in the prose and in the visible Sources section.
Preserve uncertainty and disagreement, and seek independent evidence for claims
of priority, dates and credit. A community-hosted interview is not a database,
but neither is it independent confirmation of the speaker's claims. A kind
change does not constitute a factual review or change `reviewed` status. The
existing web-source fallback and attribution requirements still apply.

## Connections and review

Link selectively to related Vault entries, fuller conceptual explanations and lessons that use the subject. A technique entry gives context; a Pattern Library entry gives an adaptable implementation. Avoid reproducing either inside the other.

Make useful relationships discoverable through selective links, comparisons and curated reading paths. Integrate creative practice, collaboration, cultural exchange, access, discrimination and recognition into the history where evidence warrants them. Underrepresented people's contributions belong in the main account; no individual, machine or group should stand for the entire history. A link can supply optional depth without making every reader study the whole project.

[Whole-game studies](game-studies.md) investigate inspirations and cultural circumstances, and consider coverage for each named person and institution. Their research audits reuse existing entries and candidate identities, with useful missing subjects entering the single candidate backlog before commissioning.

Apply the charter's [admission test](../PROJECT.md#choosing-what-to-take-on) and the existing candidate-triage workflow before commissioning an entry. Independent historical value is legitimate, but a connection alone is not a writing commitment. Choose the smallest form that serves the reader, and keep candidates, agreed writing and reviewed publication distinct. Broader editorial coverage does not establish curriculum, emulator or assembler support.

Before publication check sources, dates, names, internal links, image rights and alt text, and the actual rendered page. Use the website's existing Vault validation scripts for schema, links, dates, source and imagery checks as applicable. Automated checks support editorial review; they cannot establish historical truth.

## Reviewing existing entries

Every existing entry was machine-written and is unreviewed. An unreviewed entry stays published with its "Not yet fact-checked" footer, but is excluded from search indexing and the sitemap until it is reviewed. Links to it keep working.

Review in batches of about fifty entries (the owner raised this from about ten on 8 October 2026, to finish the remaining entries in about ten pull requests), in priority order: the Spectrum and UK entries a CRASH! Live visitor meets first, then entries linked from published lessons, then the rest by category.

For each entry, an agent checks the frontmatter dates and every substantive claim. Evidence comes from period magazines, manuals and datasheets first, cited by publication, issue or edition, and page. A public web source is a fallback where no period source exists, and is marked as secondary. The agent corrects wrong claims, removes or qualifies unsupported ones, cites what it verified, and replaces any reference to a private collection with a statement about the public sources. It records each claim's verdict in an evidence report.

The review also makes the entry worth reading. Much of the machine-written prose is accurate but dry: generic summary, lists of facts and repeated conclusions. Rewrite it where it reads flat. Open with why the subject mattered and what is surprising about it; prefer concrete, sourced detail (figures, names, what a period magazine actually said, what the thing was like to use) to general statements; use active voice and varied sentences; tell the story the evidence supports. Engaging is not the same as hyped: no unsupported superlatives, aphorisms, rhetorical questions or punchline endings, and every added detail is verified and cited like any other claim.

Each batch is one pull request whose description carries the evidence report. The owner's approval of that pull request is the person's sign-off: the pull request sets `reviewed: true` on the entries it covers. An agent's check alone never sets it.

While reviewing, add any subject an entry mentions but the Vault lacks to [the structured candidate backlog](../vault-candidates.csv), with a stable ID, proposed category, reason and referring entries. Follow [the triage workflow](../vault-candidates.md): candidates start as `needs-triage` and do not create public stubs. Check existing coverage, scope and source leads before marking a subject `ready` and opening a website issue. Retain completed or covered records with their entry paths rather than deleting them. Issues track writing work; a candidate is not a commitment to publish an article.

Merge entries that duplicate each other, with redirects. Other cuts are a separate decision. Beginning after the early 2000s is not a reason to cut an entry.
