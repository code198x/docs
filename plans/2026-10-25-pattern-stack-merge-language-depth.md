# Merge the Pattern Library stacks and deepen AMOS, Blitz and FORTH

The user authorises review and ordered merge of the outstanding Pattern Library stacks, samples first, then fresh website CI and website merge once green. Reconcile the related issues, then implement a bounded tranche in AMOS, Blitz and Jupiter Ace FORTH. This supersedes the overnight no-merge restriction for these reviewed stacks. The overnight automation remains paused.

## Scope and inventory

Read current bindings and preserve unrelated primary edits. Inventory captured207 source and207 matching website PRs, from samples193/website996 through samples401/website1217. Exclude unrelated website CSS1218 and dependency PRs969/970. Verify the chains by actual base/head branches and exact SHAs, not PR-number arithmetic. Save every original head, reviewed delta, evidence path and complete check/workflow state.

## Source review and merge

1. Fetch source/site branch objects without checking out or resetting the primary workspaces. Inspect each PR delta against its declared original base, existing manual/native evidence, helper contracts, meaningful error/repair and validation tests. Reuse cumulative retained gates where unchanged; fix bugs before adding ports. Run appropriate independent source gates in a clean task worktree if required.
2. Write an explicit review ledger. For each approved PR, require its exact reviewed head, all applicable checks and workflows completed successfully (intentional skips allowed), and mergeable status. Check workflow runs as well as statusCheckRollup: queued workflows may have no jobs yet.
3. Merge sources in dependency order by rebase only with an exact-head guard. Ensure the target is main after the parent merges. No admin override, auto-merge, force push, disabled hook/test, blanket approval or merge into an old parent branch. Re-read GitHub MERGED state and the resulting main commit/tree. If the main-targeted diff or head changes, review the change rather than accepting stale evidence.

## Website review and merge

4. Complete the matching source chain before website publication. Inspect website/source pin pairs, maintained listings, captures, links, routes and resource/cost claims. Retarget a site PR to main only after its parent is merged. Trigger fresh existing non-deploy CI/browser workflows on the reviewed head against samples main, using their supported dispatch/context. Never rerun a stack-only event and present it as main-targeted verification.
5. Require fresh complete CI and local checks where the existing workflow does not cover the publishing contract. Use pinned build tools, complete artefact/native identity, full site tests and unchanged type baseline, production build, targeted desktop/phone checks and live checks after publication. Merge original PRs in order with exact-head guards. Preserve existing deployment gates and do not manually trigger announcements or unrelated messaging.
6. Confirm related machine/language child issues close through their actual delivered source/site pair. Reconcile any still-open delivered children with concrete paths, PRs and verification. Keep capability parents open where scope remains; do not close issues merely because titles resemble a new routine.

## Language depth tranche

7. Inventory merged AMOS, Blitz and FORTH lessons/samples and choose useful existing-contract ports. Start with bounded object ownership and session pause/restart state if still genuine gaps. Reuse native runtime setup and prior map/deadline proofs; no invented stock BASIC support or shared universal API. Preserve AMOS integer arrays, Blitz compiled/runtime contracts and Ace cell/stack/RAM limits.
8. Before coding, write exact topic/source/page files and native normal/custom/wrong/repaired/boundary checks to a project plan. Keep usable routines central, explicit inclusion/init/calls/state/resources, customisation, error symptoms/minimal fixes, measured sizes and relevant Maths/Craft links. Verify actual original runtimes/emulator output, full state/load identity, failing evidence controls, pinned publication and desktop/phone pages. Push separate source/site PRs through normal hooks, attach each, and stop before merging these new ports unless the session authorises their merge.

## Completion and cleanup

Track task worktrees, downloaded tools, build caches and processes. Retain all new commits in verified remote refs/recovery bundles; inspect tracked/untracked/ignored data before normal worktree removal. Preserve unique evidence in this output folder. Do not revive the matrix preview or archive the chat. Report actual merged counts, CI/deployment state, issue reconciliation and new port PRs with any material limitations.

## Event-queue source-order CI repair

Repair source321’s twelve C64/Spectrum/BBC caller listings by sorting unchanged numbered lines. Verify pinned lint fails before and passes after; all sorted combined sources and generated programs must stay byte-identical. Refresh only changed source hashes, retain native packets/captures/costs, and update paired site1133 pins. Keep failed321..329 blocked, replay affected heads with exact leases and require fresh review and complete CI. Detailed task evidence and checklist: outputs/pattern-stack-merge-2026-10-25/event-queue-order-repair-plan.md in the task workspace.

# Correct the Spectrum keyboard ghosting explanation

Original website1002 extends Keyboard Reading, whose existing ghosting section incorrectly says three keys in one half-row cause ambiguity and two keys alone can create a phantom. The passive 8x5 wiring in Sinclair Service Manual section1.8/p14 instead permits a phantom through three closed corners of a rectangle. Correct only that section of src/content/patterns/sinclair-zx-spectrum/assembly/input/keyboard-reading.mdx on the retained task-owned prose branch. Explain Q+P+O can also read W, that same-half-row triples alone do not cause this phantom, and that QAOP/Space still requires checking actual chords. Link primary wiring source; describe the ghost as inference from the circuit, not a new native observation.

Verify independent row/column connectivity model over all single/two-key combinations, all same-half-row triples, all three-corner rectangles, and named Q/P/O->W example. Include a broken direct-switch-only observer negative control. Confirm sole article paragraph replacement/full remainder byte equality; source includes/captures/cost/native evidence unchanged. Normal commit/hooks/push verified archive; register website1002 repair, later exact-head/full publishing/browser/CI still required. No new runtime claim or website PR merge now.

# Correct the recorded NES deadline interval

The original source205 README and site1011 article say216 ticks/72updates. Their exact pinned original native results and checker-derived trace agree185/72 (fast34/34). The checker computes clock and update differences and validates the ratio; this is a prose error, not an execution failure.

Change only216ticks->185ticks in nintendo-entertainment-system/patterns/assembly/framework/turn-deadline/README.md. Preserve code/native records/captures/resources. Verify the trace-derived arithmetic through the existing complete test_nes_deadlines suite and exact tree delta; normal commit/hooks/push verified archive. Source205 is already merged: queue this documentation correction at the next unmerged repaired source321 window, alongside its existing listing repair, without rewriting main/history. Update only the matching number and source/evidence links in site1011 article to the verified correction archive; exact article-remainder proof/normalcommit/archive/map. Keep all future exacthead/freshCI/browser/publishing gates and do not merge a pending layer.

# Correct the Amiga countdown entry-point name

The original source206 README and site1012 article instruct readers to call deadline_renew, but the maintained m68000 helper exports deadline_start and the actual policy uses deadline_start. The routine named in prose does not exist. Replace only that API name in the README/article, preserve program/evidence/captures/resources, and bind article source/evidence links to the correction archive. Full retained Amiga deadline tests and negative controls must pass; verify exact prose/pin-only tree deltas, normalcommits/hooks/push/positivearchives. Source206alreadymerged: queue README correction at next unmerged source321 window alongside existing archived repairs; no main rewrite. Later exacthead/fullfreshCI and website publishing/browser checks remain required.

# Match the C64 ROM-font PRG size to its retained file

Source207 README/site1013 claim780bytes including load address. The repaired original native record stores778fullPRGbytes starting0108 and776loadedpayloadbytes; original native refresh/repaired Make outputs were already independently matched. Correct only780->778inREADME/article, bind site evidence link to correction archive. Keep executable/evidence/captures/other costs unchanged. Verify exactheader+payloadextent/wholePRGhash fromrecord, full retained five-test suite including two Make failure regressions (alreadyPASS thisheartbeat), exact prose/pin-only deltas, normalcommit/hooks/push/positivearchives. Source207alreadymerged: queue READMEoverlay at nextunmergedsource321 withoutmainrewrite. Futureheadreview/freshCI/publishing/browser still required.
