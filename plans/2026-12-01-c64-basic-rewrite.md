# Rewrite the C64 BASIC course: eight full, distinct games

Status: plan agreed 2026-12-01. Next: step 1, Rhythm's feasibility prototype, then a brief for each game.

## Why

Today's C64 BASIC course is Meet C64 BASIC and eight games. Each game is 19 to 50 lines long. Five end at `READY.` instead of offering a replay, and two, Skyline and Tally, aren't games. Three repeat Spectrum BASIC games: Bleeper is a memory sequence like Bright Spark, Dropzone a lander like Touchdown, and Safe Cracker's higher-or-lower deduction sits close to Locksmith.

On 1 December 2026 the owner raised the BASIC bar to the best pure-BASIC games of the mid-to-late 1980s ([charter](../PROJECT.md#what-makes-a-finished-game)): custom characters or sprites throughout, sound effects, real progression, no machine-code helpers by default, and music only where a game's brief agrees. The owner chose to rewrite the course to that bar ([C64 skill tree plan](2026-12-01-c64-skill-tree.md)).

## Decisions

1. **The course's shape.** *Agreed 2026-12-01:* fewer, fuller, distinct games in place of today's eight short programs. Each is distinct from the Spectrum BASIC lineup and the family's other games, and is built on C64 BASIC's strengths: sprites and the SID by `POKE`, colour RAM, custom characters and the joystick.
2. **Meet C64 BASIC is rewritten too,** *agreed 2026-12-01,* so the entry and the games are designed together. It sets up exactly what the first games need.
3. **The games.** *Agreed 2026-12-01:* eight.
   - **Darts:** aim a wobbling hand and throw; 501 with a double to finish, against a friend or a computer player.
   - **Penalty shoot-out:** pick a corner and power against a goalkeeper who learns your habits, then take your turn in goal.
   - **Artillery duel:** two tanks on a hilly character landscape trade shots by angle and power, with wind and craters.
   - **Fishing:** cast, wait for a bite, strike, and reel against line tension; different fish fight differently.
   - **Pipeline:** lay pipe pieces on a grid before the water reaches the end of your line.
   - **Trader:** sail between ports buying and selling, with weather, shifting prices and a ship to upgrade. Its brief must give it an angle of its own, away from Yearfall's kingdom management.
   - **Lift operator:** run a building's lift for impatient passengers who call from floors.
   - **Rhythm:** notes stream down columns to a SID tune and you hit them in time. It's the one game with music during play, an exception its brief must agree. The C64's SID plays without stopping the program, but BASIC's timing is coarse, so a prototype must show the beat holds before anything else is built.
4. **Reflex and Quizmaster.** *Settled 2026-12-01:* both names retire. Reflex goes with today's games, and Quizmaster went with the old coming-soon lineup.

## Grouping and order

*Agreed 2026-12-01.*

| Group | Games, in order | Connection |
|---|---|---|
| First programs | Meet C64 BASIC, Darts, Penalty shoot-out | A small program, then rules and arithmetic, then sprites and an opponent that learns |
| Movement and control | Fishing, Artillery duel | Timing and tension, then angles, gravity and turns |
| Boards and puzzles | Pipeline | A grid that changes while you build on it |
| Worlds that keep moving | Lift operator, Trader, Rhythm | Queues and impatience, an economy across ports, and a game played to the beat |

Every track can still be entered on its own; the order is a suggestion, not a gate.

## Redirects

*Agreed 2026-12-01.*

Today's games redirect when the rewritten course is published. Unit-level targets are set when the new games' units exist; until then each old game points at the new game or module covering its ideas.

| Today's module | Redirects to |
|---|---|
| Meet C64 BASIC, each unit | the rewritten Meet C64 BASIC's matching unit |
| Skyline (screen memory, colour RAM, screen codes) | Meet C64 BASIC |
| Oracle (RND, INPUT, IF) | Meet C64 BASIC |
| Reflex (the jiffy clock, GET) | Rhythm |
| Tally (arrays as counters, a bar chart) | Darts |
| Bleeper (SID voice, a sequence in an array) | Rhythm |
| Safe Cracker (a loop with a goal, higher or lower) | Penalty shoot-out |
| Rover (the joystick, a continuous loop, look-ahead collision) | Lift operator |
| Dropzone (velocity, gravity, thrust) | Artillery duel |

## Work, in order

Good games first: each game's play is prototyped and playtested before its lessons are designed.

1. **Rhythm's feasibility prototype:** a column of notes and one SID tune in pure BASIC. *Verify:* in Emu198x, measured hits land within an agreed window of the beat on PAL and NTSC. If not, replace Rhythm before the lineup is final.
2. **A brief for each game,** to the [game-brief guidance](../specifications/brief.md), with Trader's own angle and Rhythm's music exception agreed in theirs.
3. **Meet C64 BASIC's rewrite brief:** what it sets up for the first games.
4. **Prototype and playtest each game** with real people before deriving units. *Verify:* notes in each game's `docs` folder, with the changes they caused.
5. **Finish each game, then derive its units backwards,** one game at a time. *Verify:* every listing round-trips through the C64's `LIST` (Build198x's BASIC check), contains only taught code, and has scripted Emu198x runs reaching its win and loss states.
6. **Update the C64 tree:** the new games and Meet C64 BASIC's techniques, and today's games marked retiring.
7. **Publish and redirect.** *Verify:* `npm run check:release` passes in the website, and every old C64 BASIC address resolves.

## Limits every game keeps

- **Pure BASIC by default:** no machine-code helpers unless a game's brief agrees to teach calling machine code.
- **Music only where a brief agrees;** Rhythm is the only planned exception.
- **Taught code only:** every listing contains only code that unit or an earlier unit has taught.
- **Listings as the machine lists them:** samples match what `LIST` prints, and variable names respect C64 BASIC's two significant characters.

## Risks

- **BASIC speed.** Sprites moved by `POKE`, real-time play and collision checks are slow in C64 BASIC. Each prototype measures its frame rate before the design depends on it.
- **Rhythm's timing,** checked first.
- **Trader's overlap** with Yearfall, settled in its brief.
- **Scope.** Eight full games plus a rewritten entry is a large course. Build and publish one game at a time.
