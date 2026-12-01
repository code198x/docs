# Lamplight — design stress pass, 1 December 2026

Against the [brief](brief.md) as drafted on 1 December 2026, before any prototype. The pass looks for ways a player can break the design, not for matters of taste.

## Findings

### BREAKS

**B1. Lighting in taps.**
- **Scenario:** releasing fire keeps the lighting progress. A cat passes under a lamp every few seconds. The player taps fire for a fraction of a second between passes, ten times over, and never stands exposed for long.
- **What breaks:** the brief's central verb was meant to cost safety, so the player commits to a second of standing still. Taps remove the commitment. The intended held breath never happens, and lamps under patrols become chores.
- **Current answer:** none. Keeping progress was meant to be kind.
- **Direction:** raising and lowering the pole takes time of its own, and progress falls back while the pole is down.

### BLEEDS

**L1. Patience always wins.**
- **Scenario:** there's no clock. Lit lamps stay lit after a lost life, and continues are unlimited with full lives. A player who waits for every patrol's safe window, and spends lives when they misjudge, always reaches the end. The game can't be lost, only slowed.
- **Why it matters:** the owner chose not to have a failure clock, and this pass respects that. But with no pressure at all, minute twenty is a waiting game.
- **Current answer:** score resets on continue, which matters only to high-score players.
- **Direction:** a bonus for each screen's speed, which rewards pace without failing anyone, and a limited number of continues.

**L2. Weather against jump reach.**
- **Scenario:** a jump that clears a gap by the margin in still air falls short when a headwind gust arrives mid-jump. The brief checks every jump's reach "with a margin", but not against the worst push.
- **Current answer:** none for weather.
- **Direction:** the reach check includes the strongest push on that screen, and a gust can't begin while the lamplighter is in the air.

**L3. Respawning into weather.**
- **Scenario:** after a lost life, the grace time stops hazards touching the lamplighter, but falls still kill. If a screen's entry is in the path of wind or smoke, the push can carry a respawning lamplighter off a ledge during the grace time. That's Dash's respawn cascade, by gravity.
- **Current answer:** the grace time, which doesn't cover pushes.
- **Direction:** pushes don't act during the grace time, or every entry stands where no push reaches.

**L4. Pushed while frozen.**
- **Scenario:** the lamplighter can't move while lighting. Smoke or wind pushes them off the ledge mid-light. The player wanted to step back and couldn't, so the death feels like the game's fault.
- **Current answer:** "being pushed off a ledge counts as a fall", which states the result but not whether it's fair.
- **Direction:** a push stops the lighting and frees movement at once, or no lamp's lighting spot is in reach of a push.

### BLEMISHES

**M1. What a restart resets.** The brief doesn't list it. It should be explicit:
- *After a lost life:* every hazard back at its start, including slates that slid and pigeons that flew; the grace timer; the back buffer and dirty-rectangle list rebuilt from the scenery copy; lit lamps and their attributes kept. Whether partial lighting progress is kept also needs stating.
- *After a continue:* the street's lamps unlit and its attributes back to dusk.

This is Flock's ghost-hearts kind of hole.

**M2. The fall limit is taught by death.** The safe height is shown only after the first fatal fall. *Direction:* a landing close to the limit makes the lamplighter stagger, so the limit is felt before it kills.

**M3. Gulls' aim.** The brief doesn't say whether a gull swoops at the lamplighter or along a fixed line. Aimed swoops in a narrow gutter may be undodgeable. *Direction:* state the rule, and check every gull against the space around its targets.

**M4. Lighting never changes.** The same verb, done the same way, fills twenty screens. The hazards change, but lighting doesn't. *Direction:* make light matter to play. For example, some ledges are dark until a nearby lamp is lit, so the order of lighting changes the route.

**M5. Controls while lighting.** Can a jump cancel lighting? How long does lowering the pole take? Can the player turn round while the pole is up? *Direction:* state each.

## Closed holes

- **Same-frame events:** a hazard beats lighting, and the last lamp lit as a hazard arrives still counts, with the exit staying open.
- **A cascade from creatures:** the grace time after a lost life (L3 aside).
- **Unfair lamps:** every lamp must have a safe window, checked by scripted runs.
- **Unreadable scenery:** consistent drawing rules for what's solid, set on the art board and playtested.
- **Pause abuse:** pausing while lighting keeps the state as it was. Pause can't be used to dodge anything.
- **Slopes:** standing on a slope doesn't slide, so there's no creeping death.
- **Hazards out of nowhere:** each hazard warns before it moves (M3 aside).

## Open questions for the prototype and playtest

- Do eight masked sprites, restored and copied by dirty rectangles, fit a 48K frame?
- Does pre-shifting fit in memory, or does the lamplighter shift at runtime?
- Does a variable-height fixed-point jump feel good at 50 Hz?
- Can players read solid edges in dense art at first sight?
- Is about 25 minutes right for a first run?

## Gating

**Before the prototype (Stage 2):** B1, L2, L3, L4, M1 and M5. Each needs a stated rule in the brief, not a playtest.

**Before the brief is agreed, but not blocking the prototype:** L1, M2, M3 and M4.

**Playtest:** the open questions above.

## The brief's answers

The brief was revised the same day, and it now states a rule for every finding:
- **B1:** the owner chose this answer. Raising and lowering the pole take a quarter of a second each, the player is frozen throughout, and progress drains while the pole is down, so taps never light a lamp.
- **L1:** the owner chose a countdown bonus on each screen and three continues.
- **L2:** gusts can't begin mid-jump, and the reach check uses each screen's strongest push.
- **L3:** smoke and wind don't push during the grace time.
- **L4:** a push stops lighting at once and frees movement.
- **M1:** the brief lists what a lost life and a continue each reset. A lost life clears partial lighting.
- **M2:** a landing close to the fall limit makes the lamplighter stagger.
- **M3:** gulls swoop along fixed lines, marked by a shadow, and each line leaves room to step aside.
- **M4:** the owner chose this answer. From Harbour Row, lighting a lamp reveals hidden ledges, so the order of lighting shapes the route.
- **M5:** while the pole is up or coming down, the lamplighter can't move, turn or jump.

Hidden ledges and the new lighting timings haven't been stressed yet. A second pass against the prototype should attack them first.
