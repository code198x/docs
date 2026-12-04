# Game brief

A brief is the reviewable specification for a guided game project on any system or language track, including BASIC. Apply [the charter](../PROJECT.md) and [curriculum design](curriculum.md). Historical ancestors and commercial comparisons are optional evidence, not admission requirements.

Store a brief at `platforms/<system>/games/<slug>/brief.md`, or `demos/<slug>` or `tools/<slug>` for a demo or a tool, which follow the same sections where they apply (see [What makes a finished demo](../PROJECT.md#what-makes-a-finished-demo)). Use a stable identity rather than a numbered game slot. Record **status** (proposal, agreed specification, or existing design pending reconciliation), target configuration, language, and the source/catalogue locations used to establish implementation state.

## Experience and scope

Describe the central mechanic, the player's recurring activity, decisions and feedback. Explain why it is enjoyable to build and play, why it suits the target and language, and what makes the finished project complete. Name content scale, ending or repeatable cycle, and intended session length where useful. Choose failure and retry behaviour for this game rather than requiring a losing state. Explain how consequences, feedback and progress support its intended experience, including recovery where relevant. Identify deliberate exclusions and design risks.

Compare the player's actions, decisions and goal with the nearest authored games
and retained proposals across systems and tracks. Cite the material inspected and
distinguish its status. Prefer a distinct game; a new title, setting or language
is insufficient. For a deliberate revisit, record the explicitly agreed teaching
purpose. Do not increase the beginner's teaching load solely to avoid overlap.

A game may be a demake: a modern game reimagined for an older machine. Demake only an open-source game or one of Code198x's own, and add a demake plan saying what the original does, what the target cannot do, and what the demake keeps, changes or drops.

A small BASIC game need not be commercially saleable. Selected ambitious projects may state a higher target. Scope must justify itself through experience and teaching rather than feature parity with another game.

## Learning and connections

State what the project introduces, reinforces and briefly recalls across programming, maths, game design, assets and hardware. Identify knowledge used without requiring attendance at particular lessons. Explain how a reader arriving from elsewhere can understand the starting point.

Add an **assumes** line naming the courses the game builds on, and any earlier game. For an earlier game, give the reason of play, such as extending the learner's own engine; saving teaching is not a reason. Answer one question before the brief is agreed: would this game be worth making if no later game existed? A brief that exists to set up another game, or to fill the skill tree, has not passed it ([curriculum design](curriculum.md#skill-trees)).

Connect to Foundations, Maths for Games, The Craft, existing patterns and Vault entries selectively. Record missing entries as authoring work; do not link to pages that do not exist. Explain the relationship to preceding, following or revisited games and useful contrasts with other systems.

## Target and tools

Separate the development host and tools from required runtime hardware. Name model, memory, display standard, input, storage and any peripheral or expansion. For an extension, state what it provides, how the original machine communicates with it, which constraint changes and which bottleneck remains.

Specify source organisation, assembler or language environment, asset converters, built output, emulator or hardware checks, and transfer or loading method. Verify tool access before promising execution. Identify build-time work versus runtime work. Explain cross-development explicitly.

## Graphics, sound and content

Describe what the learner creates, how it is represented and prepared, and why it supports play. Cover readability, animation timing, sound design, composition or arrangement as appropriate. State palette, storage, channel and timing budgets only when established for the target.

Name deliberate silence and resource priorities. Explain how levels, encounters, instructions, controls, accessibility and narrative develop alongside code. Record asset provenance, permissions and credits.

## Runnable development sequence

For each stage record:

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|

Build through meaningful states. Necessary files generally come from preceding work; document any supplied dependency and how it is taught. A stage can be incomplete while the game grows. Mark the stage that fulfils the finished-game promise and any later revisit explicitly.

Avoid hidden engines, wholesale unexplained rewrites, fixed unit counts and arbitrary technique quotas. Use a naive version and upgrade where the experienced limitation teaches something useful.

## Verification and finishing

Define observable checks for rules, boundaries, unusual or held input, reset/retry, win/loss where applicable, and the complete play cycle. Plan representative end-to-end runs and human playtesting. Check visuals and listen to audio; a screenshot cannot prove timing or input behaviour.

Record exact target and tool configurations, execution results, limitations and unverified claims. Include regressions for faults discovered during development. Name what would change the design recommendation.

Plan packaging, instructions, credits, permissions and feedback.

## Make it yours

List three to six ideas the reader can build after the finished game, on their own, with no guidance and no checks ([charter](../PROJECT.md#what-makes-a-finished-game)). For each, record:

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|

Prefer ideas that change play over ideas that only add content. Mix sizes, from an afternoon's change to a project of its own. Use only techniques the reader has met by the end of the game, or name the later course or game that teaches the one missing; never link to a production that isn't agreed. The course's last page presents the list. Identify techniques worth extracting into the Pattern Library, with links back to their complete game. Follow [the content workflow](content-creation-workflow.md) before claiming completion.
