# Lineup overlap review

**Status:** proposal for owner review. Nothing here changes a lineup, retires a game or commissions work.

**Date:** 29 November 2026

## Scope and method

This review compares every module in the nine track catalogues in `website/src/content/modules/` (Spectrum BASIC, assembly and machine; C64 BASIC and assembly; Amiga assembly, AMOS and Blitz; NES assembly). It also covers the [Spectrum assembly ladder](../../platforms/sinclair-zx-spectrum/assembly/track.md) proposal and the briefs under [platforms](../../platforms/README.md).

The catalogues hold 147 modules: 30 complete games, 104 coming-soon games, 12 teaching modules and one interval.

It applies two charter rules from [PROJECT.md](../../PROJECT.md#what-makes-a-finished-game):

- **Choose distinct games across tracks.** Compare the player's actions, decisions and goal, not the title, setting or language.
- **Existing games are not retired automatically.** Complete games are therefore out of scope. Only coming-soon slots and ladder proposals are candidates for change.

Each coming-soon slot exists to teach a technique, because [a track ladders up](../../PROJECT.md#entry-and-progression). Every recommendation keeps that technique and changes only the game that carries it.

Recommendations use four verdicts:

- **keep:** leave the slot as it is.
- **differentiate:** keep the genre but change what the player does.
- **swap:** move the technique into another genre.
- **rename:** keep the slot but change a name that collides with another game.

The swap targets are genres no track covers yet. Each target is used once, so the fix does not create new clusters. Pinball and light-gun games are listed as "not yet placed" on the Spectrum assembly ladder, and its branches include a card game. Those collisions are noted below.

The AMOS catalogue entries are inherited. The [AMOS course brief](../../platforms/commodore-amiga/amos/course-brief.md) and [opening comparison](../../platforms/commodore-amiga/amos/opening-candidates.md) already propose a replacement route, and they take precedence over the AMOS rows below. The same goes for the Spectrum assembly catalogue, whose later slots predate the ladder.

## Site visibility

**Finding: unagreed coming-soon modules are not shown on track pages.** Each track index filters its modules to those with at least one available unit before rendering:

- `website/src/pages/systems/commodore-64/assembly/index.astro:12`
- `website/src/pages/systems/commodore-64/basic/index.astro:11`
- `website/src/pages/systems/nintendo-entertainment-system/assembly/index.astro:12`
- `website/src/pages/systems/commodore-amiga/assembly/index.astro:12`
- `website/src/pages/systems/commodore-amiga/amos/index.astro:11`
- `website/src/pages/systems/commodore-amiga/blitz/index.astro:11`
- `website/src/pages/systems/sinclair-zx-spectrum/assembly/index.astro:13`
- `website/src/pages/systems/sinclair-zx-spectrum/basic/index.astro:9`

`TrackGames.astro:79` also treats a module with no published units as coming-soon and renders it without a link. The catalogue route builds no pages (`website/src/pages/catalogue/[...slug].astro:8`).

The only non-complete module with available units is the Spectrum `machine` track's Meet the Machine (in progress, five units), which is deliberately published. Taglines and names of coming-soon modules still sit in public source, so renames are cheap now but should happen before any of them publishes.

## Clusters

### Bat and ball (7 entries; 1 complete, 6 coming-soon)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Spectrum BASIC | Brick Bash | complete | Catch, choose the return angle, clear the wall |
| Spectrum assembly | Ricochet (ladder rung 8) | coming-soon | Pre-shifted motion, pixel-perfect bounces; ladder: speed and frame budget |
| C64 BASIC | Bouncer | coming-soon | Hardware sprite collision from BASIC |
| C64 assembly | Brick Basher | coming-soon | Reflection angles, power-ups on a character playfield |
| Amiga assembly | Shatter Point | coming-soon | Copper splits, first Paula samples |
| AMOS | Bounce Back | coming-soon | `SCREEN SWAP` double-buffering, music bed |
| NES assembly | Fracture Point | coming-soon | The 16×16 attribute colour grid |

Volley (Spectrum BASIC, complete) is a court rally rather than a brick wall. It is related but not counted.

Each slot carries a distinct technique, but six tracks reaching for the same game to carry it is the clearest duplication in the catalogue.

| Slot | Verdict | Proposal |
|---|---|---|
| Ricochet | keep | Rung 8 of the ladder; reconcile its catalogue tagline with the ladder's speed focus |
| Bouncer | swap | **Shooting gallery** with a joystick crosshair: sprite-to-sprite collision is the whole game |
| Brick Basher | swap | **Pinball**: reflection angles, collision normals from the character playfield, table features in place of power-ups. Pinball is unplaced on the Spectrum ladder; choose one home |
| Shatter Point | swap | **Rhythm action**: Copper-split lanes and Paula sample triggers carry both techniques |
| Bounce Back | swap | **Not golf:** the owner gave golf to the BBC Micro on 16 December 2026, so this slot needs another game with one smooth ball, flicker-free redraw and a music bed (subject to the AMOS course brief) |
| Fracture Point | swap | **Tile-matching**: each 16×16 piece takes one attribute palette, so the grid is the rules |

### Maze chase (7 entries, all coming-soon)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Spectrum BASIC | The Hungry Maze | coming-soon | Being hunted, then turning the tables |
| Spectrum assembly | Nibble Run (ladder rung 5) | coming-soon | Chase AI, power-up states; ladder: pathfinding, state machines |
| C64 BASIC | Nibbler | coming-soon | Hunt and be hunted in a maze |
| C64 assembly | Maze Raider | coming-soon | Redefined charset, tile collision, chase AI |
| Amiga assembly | Gobble | coming-soon | Blitter tiles, ghosts with personalities |
| AMOS | Warren | coming-soon | Linked screens, Banks, `PASTE BOB`, chase AI |
| NES assembly | Pellet Panic | coming-soon | Pursue-and-flee AI on a tile grid |

The technique is genuinely needed on each system: enemy behaviour on a grid. The game the player experiences is the same seven times.

| Slot | Verdict | Proposal |
|---|---|---|
| The Hungry Maze | keep | No longer commissioned BASIC work ([work.md](../../work.md#spectrum-sequences)); duplicates rung 5 if revived |
| Nibble Run | keep | The ladder's AI rung |
| Nibbler | swap | **Tower defence**: enemies follow paths, and wave pacing suits BASIC speed |
| Maze Raider | keep | C64 assembly's tile-and-AI rung |
| Gobble | swap | **Team sport** (football or ice hockey): Blitter-tile pitch, players with roles in place of ghost personalities |
| Warren | differentiate | Reverse the roles: the player pursues and must corner, not flee |
| Pellet Panic | keep | NES's AI rung |

### Pseudo-3D racer (5 entries; plus 2 top-down racers)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| C64 assembly | Raster Rider | coming-soon | Per-scanline raster effects, a bending road |
| C64 BASIC | Trackside | coming-soon | A road that rushes toward you |
| Amiga assembly | Highway | coming-soon | Copper road rendering, sprite scaling |
| NES assembly | Tarmac Terror | coming-soon | IRQ scanline tricks for road and horizon |
| Spectrum assembly ladder | rung 17 | proposal | Pseudo-3D road, table-driven scaling |
| Blitz | Tarmac | coming-soon | Top-down racer on hardware scrolling |
| Blitz | Slipstream | coming-soon | Capstone multi-layer racer/action game |

| Slot | Verdict | Proposal |
|---|---|---|
| Raster Rider | swap | **Into-the-screen shooter**: the same per-line scroll and scaling, with a different player goal |
| Trackside | swap | **First-person maze**: perspective drawn in characters, which BASIC can manage |
| Highway | keep | The Copper is the canonical road machine |
| Tarmac Terror | keep, rename | Avoid confusion with Blitz Tarmac |
| Tarmac | keep | Blitz's racer |
| Slipstream | differentiate | Two racers in one seven-game track; make the capstone something other than a race |

### Falling blocks (5 entries)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Spectrum BASIC | Blockstorm | coming-soon | "Faster than BASIC should allow" |
| Spectrum assembly ladder | rung 2 | proposal | Rotation tables, line clears, fair randomness |
| C64 BASIC | Cascade | coming-soon | Blocks fall, settle and clear |
| AMOS | Block Drop | coming-soon | Optional bonus beyond the capstone |
| NES assembly | Gridlock | coming-soon | Big game logic with no mapper |

| Slot | Verdict | Proposal |
|---|---|---|
| Blockstorm | keep | Uncommissioned; it and rung 2 should not both proceed on the Spectrum |
| Cascade | swap | **Card game** (patience): arrays, shuffling, rule checking. The Spectrum ladder's card-game branch is assembly on another system, so the overlap is acceptable but should be noted in the brief |
| Block Drop | drop | Optional bonus after the capstone; four other falling-block entries exist |
| NES Gridlock | keep, rename | NES's only puzzle; the name is used three times |

### Beat-'em-up and fighting (5 entries)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| C64 BASIC | Clash | coming-soon | Two fighters, frame by frame |
| C64 assembly | Knuckle | coming-soon | Two-fighter beat-'em-up (breadth) |
| Amiga assembly | Brawler | coming-soon | Y-depth sorting, large Blitter objects |
| NES assembly | Pavement Justice | coming-soon | Melee combos, many enemies, depth-sorted |
| Spectrum assembly ladder | rung 14 | proposal | 128K paging for animation sets, AY music |

| Slot | Verdict | Proposal |
|---|---|---|
| Clash | keep | C64's one-on-one fighter |
| Knuckle | drop | A breadth slot duplicating Clash on the same system |
| Brawler | keep | Large-object Blitter work |
| Pavement Justice | differentiate | Centre it on the NES's eight-sprites-per-line limit and flicker management, not depth sorting |

### Scrolling shooters (13 entries)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| C64 assembly | Velocity, Hornet, Maelstrom, Strata | coming-soon | Scrolling; multiplexing; integration; parallax (breadth) |
| Amiga assembly | Onslaught, Parallax | coming-soon | MOD replay and bullet patterns; dual playfield and a boss |
| Blitz | Flashpoint, Star Drift, Skyfire | coming-soon | Many objects; sprites over a Copper split; dual-playfield parallax |
| NES assembly | Thunder Run, Ion Trail | coming-soon | APU soundtrack; infinite column-fed scrolling |
| Spectrum assembly | Skyhawk, Starfall | coming-soon | Masked sprites and software scrolling; AY music and bullet patterns |

Shooters are a legitimate home for scrolling and multiplexing, but the Amiga alone has five across two tracks. Blitz Skyfire and Amiga Parallax teach the same dual-playfield technique through the same genre.

| Slot | Verdict | Proposal |
|---|---|---|
| Strata | drop | C64 assembly already has three scrolling action slots |
| Star Drift | swap | **Diving or fishing** game: Copper sky/sea split and dual playfields, with sprites as sea life. This absorbs Skyfire's technique |
| Skyfire | drop | Its technique moves to Star Drift |
| Ion Trail | swap | **Endless runner**: column-fed scrolling without a second NES shooter |
| Others | keep | Each carries its track's scrolling, sound or integration rung |

### Single-screen platformers (8 entries)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| C64 assembly | Platform Panic | coming-soon | Gravity, jumps, sprite-to-background collision |
| NES assembly | Crate Escape | coming-soon | Metasprites, animated jumping character |
| Amiga assembly | Ascent | coming-soon | Jump physics, Blitter cookie-cut enemies |
| AMOS | Crate Stack | coming-soon | Bobs under gravity, levels from data |
| Spectrum assembly | Deepdelve (ladder rung 4) | coming-soon | Tile-map collision, jump physics |
| Spectrum BASIC | Rooftops, Stonefall, Deepworks | coming-soon | Running and jumping; hand-laid caverns |

Jump physics is a reasonable rung on every system, so one platformer per track is fine.

| Slot | Verdict | Proposal |
|---|---|---|
| Crate Escape, Crate Stack | keep, rename | Both collide with Spectrum Crates (complete) |
| Rooftops, Stonefall, Deepworks | no verdict | Uncommissioned Spectrum BASIC entries; three platformers is a question for any future BASIC review |
| Others | keep | One per track |

### Flip-screen dungeons and arcade-adventures (10 entries)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Spectrum assembly | Shadowkeep | complete | Room-by-room keep, patrolling Wardens |
| Spectrum assembly | Wyrmhold; ladder rung 7 | coming-soon | Large world, inventory, save |
| Spectrum BASIC | Dungeons of Dorin I and II | coming-soon | Generated dungeon; combat, items, persistence |
| C64 assembly | Catacombs, Deephold | coming-soon | Large scrolling dungeon; disk save |
| C64 BASIC | Dungeon | coming-soon | Generated dungeon, carried items |
| Amiga assembly | Crypt | coming-soon | Room structures, Copper transitions, state |
| AMOS | Dungeon Doors | coming-soon | Flip-screen world that remembers, save/load |
| NES assembly | Crypt Crawler | coming-soon | Rooms, keys, doors, persistent state |

| Slot | Verdict | Proposal |
|---|---|---|
| Amiga Crypt | differentiate, rename | A non-combat puzzle-adventure keeps rooms and state without a fourth dungeon crawl |
| Dungeon Doors | swap | **Management game with a save** (a shop or farm): the save/load and data techniques, a different player goal |
| C64 BASIC Dungeon | differentiate | Overlaps Dorin's generation; lead on carrying and inventory, not generation |
| Crypt Crawler, Catacombs, Deephold, Wyrmhold | keep | Each carries a state, scrolling or save rung |

### Metroidvania and capstone adventures

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Amiga assembly | Echoes of the Ancients | coming-soon | Ability gating, multi-disk loading |
| NES assembly | Echoes of Eponium | coming-soon | MMC3 IRQ split, CHR banking |
| AMOS | Nomad | coming-soon | Capstone arcade-adventure |

| Slot | Verdict | Proposal |
|---|---|---|
| Echoes of Eponium | keep, rename | Two "Echoes of …" connected worlds in coming-soon lineups |
| Echoes of the Ancients | keep | Distinct multi-disk technique |

### Lane crossing (3 entries; 2 complete)

| Track | Slot | Status | Teaches |
|---|---|---|---|
| Spectrum BASIC | Quickstep | complete | Six lanes, plan the next gap |
| Amiga assembly | Flock | complete | Sheep crossing on hardware sprites and collision |
| Amiga assembly | Signal | coming-soon | Lane-crosser with hazards drawn by hand-driven sprite overlay |

| Slot | Verdict | Proposal |
|---|---|---|
| Signal | swap | Flock already crosses lanes on the same track. **Air-traffic control** keeps hardware sprites as moving hazards and gives the player routing decisions |

## Repeated names

| Name | Uses | Proposal |
|---|---|---|
| Gridlock | C64 BASIC (board reasoning), Blitz (data-driven puzzle), NES (falling blocks) | Rename all three; none is published |
| Tarmac / Tarmac Terror | Blitz, NES | Rename NES |
| Crypt / Crypt Crawler / Catacombs | Amiga, NES, C64 | Rename Amiga Crypt with its differentiation |
| Echoes of the Ancients / Echoes of Eponium | Amiga, NES | Rename NES |
| Crates / Crate Escape / Crate Stack | Spectrum BASIC (complete), NES, AMOS | Rename NES and AMOS |
| Brick Bash / Brick Basher | Spectrum BASIC (complete), C64 assembly | Resolved by the Brick Basher swap |
| Nibbler / Nibble Run | C64 BASIC, Spectrum assembly | Resolved by the Nibbler swap |
| Dungeon / Dungeon Doors / Dungeons of Dorin | C64 BASIC, AMOS, Spectrum BASIC | Resolved by the Dungeon Doors swap; rename C64 Dungeon |
| Starfield / Star Catcher / Star Drift / Starfall | C64 (complete), AMOS, Blitz, Spectrum | Acceptable; Star Drift changes with its swap |

## Demos and tools

Across all nine tracks there are **no tool steps** and **one demo-like step**: the Amiga's How the Copper Works, an interval rather than a finished demo. Every other step is a game.

The charter makes [finished demos and tools](../../PROJECT.md#what-makes-a-finished-demo) full track steps, and prefers tools whose output a later production uses. Companion proposals on this branch add a Spectrum BASIC screen designer, a C64 SID tracker and an Amiga intro.

## Summary of recommendations

| Track | Slot | Verdict | Proposed genre or change | Technique preserved |
|---|---|---|---|---|
| C64 BASIC | Bouncer | swap | Shooting gallery | Hardware sprite collision |
| C64 BASIC | Nibbler | swap | Tower defence | Pursuit along paths |
| C64 BASIC | Trackside | swap | First-person maze | Perspective drawing |
| C64 BASIC | Cascade | swap | Card game (patience) | Arrays, settling rules |
| C64 BASIC | Dungeon | differentiate, rename | Inventory-led exploration | Rooms and items as data |
| C64 BASIC | Gridlock | rename | — | Board reasoning |
| C64 assembly | Brick Basher | swap | Pinball | Reflection angles, playfield collision |
| C64 assembly | Raster Rider | swap | Into-the-screen shooter | Per-scanline raster effects |
| C64 assembly | Knuckle | drop | — | Covered by Clash |
| C64 assembly | Strata | drop | — | Covered by Velocity, Hornet and Maelstrom |
| Amiga assembly | Shatter Point | swap | Rhythm action | Copper splits, Paula samples |
| Amiga assembly | Signal | swap | Air-traffic control | Hand-driven hardware sprites |
| Amiga assembly | Gobble | swap | Team sport | Blitter tiles, agent behaviours |
| Amiga assembly | Crypt | differentiate, rename | Puzzle-adventure | Room structures, Copper transitions |
| AMOS | Bounce Back | swap | To choose (golf went to the BBC Micro) | Double-buffering, music bed |
| AMOS | Warren | differentiate | Player pursues | Linked screens, chase AI |
| AMOS | Dungeon Doors | swap | Management game with a save | Room data, save/load |
| AMOS | Block Drop | drop | — | Optional bonus |
| AMOS | Crate Stack | rename | — | Bobs under gravity |
| Blitz | Star Drift | swap | Diving or fishing | Copper split, dual playfield |
| Blitz | Skyfire | drop | — | Moves to Star Drift |
| Blitz | Slipstream | differentiate | Non-racing capstone | Integration |
| Blitz | Gridlock | rename | — | Data-driven structure |
| NES | Fracture Point | swap | Tile-matching | Attribute colour grid |
| NES | Ion Trail | swap | Endless runner | Column-fed scrolling |
| NES | Pavement Justice | differentiate | Flicker-management focus | Many sprites per line |
| NES | Gridlock | rename | — | Big logic without a mapper |
| NES | Tarmac Terror | rename | — | IRQ scanline road |
| NES | Echoes of Eponium | rename | — | MMC3 IRQ, CHR banking |
| NES | Crate Escape | rename | — | Metasprites, jumping |
| Spectrum assembly | Ricochet | keep, reconcile | Match catalogue to ladder rung 8 | Frame budget |

That is 14 swaps, 5 differentiations (two also renamed), 4 drops, 7 renames and 1 reconciliation: 31 of the 104 coming-soon game slots. AMOS rows give way to the AMOS course brief, and Spectrum assembly rows to the ladder. Uncommissioned Spectrum BASIC entries are noted but not ruled on.

Each swapped genre is new to every track and used once. Pinball and the card game also appear on the Spectrum assembly ladder (unplaced and branch respectively), so each needs one agreed home before a brief is written.
