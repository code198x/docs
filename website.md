# Website and publishing workflow

This guide connects curriculum authoring to the implementation. The [website repository](https://github.com/code198x/website) owns schemas, components, routes, package versions and deployment. The [code-samples repository](https://github.com/code198x/code-samples) owns executable sources, assets, Makefiles and capture recipes. Read their current files before changing a workflow; this guide is not another status board.

## Content and navigation

System material follows **system → track → module → unit**; shared material follows **section → module → unit**. A module may be a game, teaching module or interval, and a game may span several modules. Bare slugs identify content; ordered catalogue arrays establish sequence.

| Website location | Responsibility |
|---|---|
| `src/content.config.ts` | Collection schemas and accepted metadata |
| `src/content/systems/` | System identity and distinct availability/tool capabilities |
| `src/content/modules/` | Ordered module catalogues, groups and route relationships |
| `src/content/units/` | Unit metadata and availability |
| `src/content/curriculum/` | Authored MDX: module indexes, `unit-NN.mdx` and getting-started pages |
| `src/content/vault/`, `src/content/patterns/` | Encyclopaedic entries and reusable techniques |
| `src/lib/modules.ts` and route helpers | Lookups, counts and derived navigation |

Catalogue status, authored pages, downloadable sources, successful builds and observed execution answer different questions. Do not infer one from another or keep duplicate prose completion totals. `requires` and `suggests` express useful knowledge and routes, not attendance checks.

When a revised game or module ships, update the system and track landing pages in the same release as its catalogue, module index and entry lesson. Check the recommended starting point, independent-entry wording, target configuration, tools, shared-subject links and every availability claim. Derive module lists and counts from authored content where possible; do not leave fixed game quotas or future lineups in introductory copy. For the Spectrum, this includes both the Sinclair BASIC and Z80 Assembly landing pages.

Module indexes can opt into the plain House UI overview with `presentation: house`. Its starting link and grouped lesson list come from the canonical units collection; keep the current catalogue and published lesson identities intact while replacements are being developed. Review the module’s actual content before applying the layout elsewhere.

Unit-page frontmatter currently requires a title and numeric `game` and `unit` fields. Other collections have their own schemas; inspect them instead of maintaining duplicate templates. Layout, neighbours and counts are derived by the website.

Shared routes use `/foundations/{module}/unit-NN/` and `/craft/{module}/unit-NN/`; system lessons use `/systems/{system}/{track}/{module}/unit-NN/`. A course is a module of kind `course`, in the track's ordered catalogue between the games it feeds. Each checked stage has a page of its own, addressed by its stable stage id rather than a number: `/systems/{system}/{track}/{course}/{stage}/`, or `/systems/{system}/{track}/{course}/{arc}/{stage}/` where an opening module groups its stages into project arcs. The course's index lists its arcs and stages, shows the learner's progress, and offers the test-out route. The owner decided this on 8 December 2026; the [course specification](specifications/course.md#where-a-course-lives) gives the details. The Vault uses `/vault/{category}/{slug}/`; patterns use `/patterns/{system}/{track}/{category}/{slug}/`, with cross-platform entries omitting the track. Route code remains authoritative. Preserve published redirects when moving content.

A link should explain why it helps. Keep the essential explanation local and offer deeper shared concepts, context or patterns as useful connections. System badges do not establish emulator, assembler or curriculum support interchangeably.

## Editorial updates

Review these publishing targets as part of substantial curriculum, tool and website work:

| Destination | Reader benefit | Evidence to include |
|---|---|---|
| **What’s New** (`/updates/`) | Find a useful addition or change and where to try it | What is available, who it helps, a working link and any relevant scope limit |
| **From the Metal** (`/from-the-metal/`) | Understand a programming choice through concrete machine behaviour | A focused question, sourced explanation or reproducible example, trade-offs and limits of modern comparisons |
| **Field Notes** (`/field-notes/`) | Follow the investigation behind the work | What prompted it, what was tried, observations, uncertainty and what the evidence changed |

Inspect existing posts and collection schemas before drafting. Add a What’s New entry for a meaningful reader-facing release; consider a longer essay or development account when the work supports one. Small corrections can remain edits. Do not manufacture discoveries, personal experiences or a publication cadence to fill a feed. First-person accounts must reflect the author’s actual experience.

Prepare updates alongside the work, but do not describe an unmerged preview or proposed curriculum as released. Use the existing draft and publication-date controls; verify the page, destination links and feed before publication. Preserve original dates when correcting older posts. RSS can trigger Discord announcements after deployment, so publishing an entry is also a distribution decision; follow the announcement workflow below.

Track landing pages use the House UI’s plain headings, readable prose and shared page alignment. Explain entry choices and useful connections in ordinary text and links; do not reintroduce “Where you are” panels, numbered curriculum-stage labels or heavy bordered prerequisite cards. Keep a clear starting link and distinguish available lessons from developing plans.

Graphical material should earn its place: show a real result, explain a representation or help compare choices. Verify capture provenance and permissions, give explanatory illustrations accurate captions, reserve media dimensions and provide useful text alternatives. Do not present an illustrative mock-up as executed game output. Keep existing public URLs when changing display labels; provide redirects if a route genuinely needs to move.

## Code and artefacts

Include maintained executable listings through `CodeFromFile`. Source paths generally follow `{system}/{track}/{module}/unit-NN/`. Check the component’s language detection when adding a dialect. Pseudocode and labelled schematic fragments can remain in MDX.

Keep meaningful intermediate states using the sample repository’s existing `steps/` convention where appropriate. Follow [the unit guidance on showing changes](specifications/unit.md#showing-changes): explicit editing instructions and ordinary code in introductory lessons, with complete short checkpoints; diffs are optional comparisons after their notation has been explained. There is no fixed line quota. Explain supplied routines and assets before readers depend on them; provide their contracts and provenance.

The website’s `scripts/build-artefacts.sh` builds and stages downloads. Source Makefiles and capture manifests specify individual builds. Record tool versions and target configuration when reporting validation. Keep reproducible source in Git and publish generated outputs through the build path; remove existing tracked binaries only after verifying equivalent builds and downloads.

The versions of Asm198x and Build198x that build the samples are in the website's `scripts/sample-tools/Cargo.toml`. The code samples' checks build everything with the same script and versions, so a sample that needs a newer tool waits for that file to move. Dependabot opens a pull request for each release. It merges itself if no published program changes; otherwise its comment lists the programs that do, and a person decides.

`AssembleAndRun` supplies the Spectrum assembly loop with the family tools. `NesAssembleAndRun` supplies an editable ca65-dialect NES example, compiling with Asm198x's 6502 WASM build and running the resulting cartridge in the shared Emu198x player. Both read maintained source from code-samples. Cartridge downloads from the NES editor assemble its current text; errors retain the running program and identify the source line. Units that provide their own player declare `inlinePlayer: true` to omit the generic end-of-lesson launcher. Browser components complement local build instructions and downloads; they do not establish support for another language or system.

## Capture and execution

The manifest-driven runner is [code-samples/_capture/capture.py](https://github.com/code198x/code-samples/blob/main/_capture/capture.py). Its help, implementation and checked-in manifests define supported machines, source formats, timeline actions, binary resolution and output paths. Use that contract rather than a second table of emulator capabilities or hard-coded author-specific paths.

A manifest names the target, source program, output location and sequence of waits, inputs and captures. Keep it and any expanded script with the sample so the result can be reproduced. Frame counts depend on the selected model and video standard. Distinguish cold boot, tape loading, snapshots, direct injection and state-changing setup writes. Identify shortcuts used to reach a test state; do not present them as ordinary playthroughs.

Check the required assembler, emulator, converters, firmware and recording tools before promising a capture. Configure dependencies through the tools’ current options. View images, watch video and listen to sound; a successful script proves neither appearance nor feel. Record what was observed, the source revision, machine configuration and limitations.

## Sources and system facts

This repository specifies teaching and game design. It does not maintain another hardware encyclopaedia, language manual, emulator roadmap or tool-support matrix. Check facts against original manuals, datasheets and other appropriate evidence; check implementation capabilities in the project that owns them. Cite original publications or useful public pages in published material, with precise locators. Do not expose private collection paths.

Useful contextual entries belong in the public Vault; reusable implementations belong in the Pattern Library. Neither replaces evidence for a hardware claim. Name stock, expanded and successor configurations explicitly. Development hosts and transfer tools do not silently change the target.

## Rendering and design

Use the website’s current Astro/MDX rendering path, Sätteri integration and theme-aware highlighting; inspect the package manifest, lockfile and highlighting plugin before changing them. Follow existing family tokens and components rather than the retired HTML mock-ups. Nebula Sans serves interface, headings and reading text; Fira Sans Condensed supplies the magazine mastheads, and JetBrains Mono serves code and metadata. Use the shared `PageMasthead`, `PageHeader`, `SourceDrawer` and `VaultFeature` components where they fit. Code198x additions to the family tokens live in `src/styles/site-tokens.css`; category and feature configuration live in the website rather than duplicated page CSS.

Use one outer page frame with consistent page gutters. Navigation has equal padding on all edges; mastheads can run full bleed. Browsing grids use the available width, while reading text keeps a comfortable line length. Centre lesson captures and homepage screenshots within their allotted space, preserving native pixel scales. Wider layouts can use contents columns or supplementary figures. Check alignment at narrow, ordinary desktop and wide desktop widths.

Maintain readable contrast, keyboard focus, narrow-screen layouts and reduced-motion support. Keep decorative motifs away from essential information. Native-image decoding uses Play198x WebAssembly: follow `scripts/build-wasm.mjs` and the website README for its workspace and generated-decoder requirements.

Contributor data for the colophon comes from `scripts/build-colophon.mjs`; updates are reviewed source changes, not network lookups during rendering. Curate tools and typeface credits and do not rank people by commit totals.

Possible teaching components belong in [current work](work.md#website-components) until a lesson demonstrates the need. Existing components and their tests establish what is available.

## Validation

Run checks locally from the owning repository. `npm run check` runs unit,
content and prepared-player/assembler checks. `npm run check:release` adds
announcement regressions, a production build, browser PNG-decode,
player/accessibility tests and offline built-site links. Its preparation and
required tools are in the website README. The wider `npm run test:e2e` and
full-site accessibility sweep remain separate local checks. Report skipped or
blocked checks accurately.

`npm run build` generates the site, marks redirects and indexes search; it
runs no test suite. GitHub CI is a quick content smoke check, without sibling
Rust builds or browsers. Pages builds the assets and site and publishes it;
local checks establish release evidence. The owner decides which unresolved
findings to accept for a release.

For visual or interactive changes, inspect affected pages at narrow and wide widths, in both themes where relevant, and check keyboard use and alternatives to colour or sound cues. Existing accessibility baselines record known findings; do not expand them to conceal a regression. Use targeted checks during work and required checks before publication. Prose linting is advisory; editorial judgement remains necessary.

## Hosting and analytics

GitHub Pages hosts the site and the existing GitHub Actions workflow deploys it.
Cloudflare proxies the four apex A records, four apex AAAA records and the `www`
CNAME. TLS uses Full (strict); the GitHub origin must retain a valid certificate.
The `www` hostname redirects to `https://code198x.com/`. Mail records remain
DNS-only.

Cloudflare Web Analytics automatically injects its beacon into proxied pages.
Collection includes UK/EU visitors (`lite: false`). Do not add a second beacon
to the Astro layouts. View visitor metrics in Cloudflare Web Analytics; HTTP
traffic analytics also include requests that do not execute JavaScript.

On 13 October 2026, live checks verified HTTPS through Cloudflare, the `www`
redirect, stylesheet, JavaScript and image delivery. A Chromium visit received
one beacon and its collection request to `/cdn-cgi/rum` returned HTTP 204.
This verifies collection delivery, not the dashboard's reporting delay.

If proxying causes delivery failures, return those nine website records to
DNS-only without changing their targets. Automatic beacon injection then stops.
Keep the GitHub Pages deployment workflow in place; moving hosting requires a
separate decision.

## Discord announcements

The Pages workflow compares the deployed and newly built RSS feeds using `scripts/discord-new-items.py`, then prepares messages with `scripts/discord-payloads.py`. Posting happens only after successful deployment. Release and optional aggregate webhooks are secrets; identical targets are deduplicated, and missing secrets cause a notice without posting.

Preserve absolute feed URLs and resolve relative ones against the site origin. The payload builder validates the origin, shortens fields, and batches against both ten embeds and the combined 6,000-character limit, counting UTF-16 code units conservatively. See [Discord’s embed limits](https://docs.discord.com/developers/resources/message#embed-limits). Five messages remain the per-deployment ceiling; omitted items produce a warning.

Run offline regressions with `python3 -m unittest discover -s scripts -p 'test_discord_*.py'`. The `new-items` artifact retains the full item list and prepared messages for seven days. An offline test proves request construction, not delivery.

This is a feed difference, not a delivery ledger. Later deployments do not replay failed posts. Inspect delivery in each channel before recovery because a partially successful retry can duplicate messages. Old workflow reruns still use old code; use the corrected builder with the retained item list for an authorised recovery. Never expose webhook URLs in source or logs.

## Meet Assembly browser lessons

Meet Assembly uses the published `@emu198x/zx-spectrum` 0.4.0 package. Production
builds need no `SPECTRUM_WEB_PACKAGE` override. The optional override remains for
local API trials. Inspectors and debugger controls use actual emulator state;
replays identify captured execution and incomplete traces. Verify the eight-lesson
route and the installed registry package before publishing a changed browser API.
See the [implementation record](platforms/sinclair-zx-spectrum/assembly/meet-assembly-opening.md).

## Editable BASIC browser lessons

`BasicAndRun.astro` is approved for normal builds. It is on the BASIC first-session page, the Build page, two Sonar lessons and Locksmith. The installed 0.4.0 package supplies its APIs; `SPECTRUM_WEB_PACKAGE` is only
needed to try further unpublished emulator changes. See
the [trial record](platforms/sinclair-zx-spectrum/basic/browser-trial.md) for scope,
execution evidence, keyboard behaviour, remaining limits and repeatable checks.
