# Rewrite the Spectrum BASIC course: nine fuller games

Status: superseded 2026-12-04 by the [lineup plan](2026-12-04-spectrum-lineup-replacement.md), which replaces every Spectrum BASIC game. Agreed 2026-12-01. The published games stay until their replacements ship.

## Why

The Spectrum BASIC course is Meet BASIC and fifteen published games, from a rewrite finished in 2026. On 1 December 2026 the owner raised the BASIC bar to the best pure-BASIC games of the mid-to-late 1980s ([charter](../PROJECT.md#what-makes-a-finished-game)): custom characters throughout, sound effects, real progression, no machine-code helpers by default, and music only where a game's brief agrees. On the Spectrum, `BEEP` and the 128K's `PLAY` stop the program while they sound, so most games use effects only.

The owner chose a second rewrite to that bar, as for the [C64](2026-12-01-c64-basic-rewrite.md). Two sources list what each game lacks:
- The [September polish audit](../audit/2026-09-basic-polish/REPORT.md) read the code and found 13 of 15 games silent, thin progression, no best results, text-only titles and no loading screens.
- The 1 December visual review looked at the captures and found small outlined playfields on black and letters standing in for objects.

## Decisions

1. **The course's shape.** *Agreed 2026-12-01:* fewer, fuller games. The strongest concepts are rebuilt as full games and the rest retire with redirects, so the course stays a size learners can finish.
2. **Meet BASIC is rewritten too,** *agreed 2026-12-01,* designed with the games so it sets up exactly what the first games need.
3. **The games.** *Agreed 2026-12-01:* nine concepts carry forward, each rebuilt as a full game:
   - **Touchdown:** a lander with fuel and terrain.
   - **Drift:** a rotating ship docking, in vector art.
   - **Crates:** pushing crates onto targets in designed rooms.
   - **Locksmith:** code-breaking deduction.
   - **The Caverns:** a text adventure.
   - **Yearfall:** kingdom management.
   - **Night Patrol:** stealth through patrolled rooms.
   - **Tail Chase:** the snake game. Its brief must give it a twist of its own to make a full game.
   - **Brick Bash:** bricks, bat and ball.

   Six retire: Bright Spark, Volley, Sonar, Three in a Row, Cipher and Quickstep. Quickstep's lanes of traffic read as *Frogger*, the problem that led to Flock's rebuild.

## Grouping and order

*Agreed 2026-12-01.*

| Group | Games, in order | Connection |
|---|---|---|
| First programs | Meet BASIC, Locksmith | A small program, then a turn-based game of deduction |
| Movement and control | Touchdown, Drift | Gravity and thrust, then heading and momentum |
| Boards and puzzles | Crates | Rooms you solve by changing the board |
| Worlds that keep moving | Tail Chase, Brick Bash, Night Patrol | A growing body, a destructible wall, patrols to slip past |
| Words and worlds | The Caverns, Yearfall | A world in words, then a kingdom in numbers |

Every track can still be entered on its own; the order is a suggestion, not a gate.

## Redirects

*Agreed 2026-12-01.*

When the rewritten course is published, each kept game's old units redirect to its rebuilt units, and Meet BASIC's to its rewritten units. Unit-level targets are set once the new units exist. Retired games point at the kept game nearest their ideas:

| Retired game | Redirects to |
|---|---|
| Bright Spark (strings, a game loop, BEEP) | Meet BASIC |
| Volley (keyboard polling, selective redraw, score and retry) | Brick Bash |
| Sonar (a board by row and column, saving to tape) | Crates |
| Three in a Row (a rule-based opponent, rules checked in order) | Locksmith |
| Cipher (string slicing) | The Caverns |
| Quickstep (independent countdowns, buffered input) | Night Patrol |

## Knock-on changes

- **Signwriter,** the agreed screen and character designer, was to supply loading screens and titles for Volley, Brick Bash and Sonar. With Volley and Sonar retiring, its brief's adoption units move to kept games, for example Brick Bash and two others chosen in its brief.
- **The Spectrum skill tree** keeps the techniques the retired games introduced; they move to the kept games or become open slots. Today's games stay published until the rewrite lands.
- **C01 and R1 in `work.md`,** reviews of Bright Spark, close with a note once it retires.

## Work, in order

Good games first: each game's play is prototyped and playtested before its lessons are designed.

1. **A brief for each kept game,** to the [game-brief guidance](../specifications/brief.md), setting its scope at the new bar. Tail Chase's brief adds its twist.
2. **Meet BASIC's rewrite brief:** what it sets up for Locksmith and the games after it.
3. **Signwriter's brief:** move its adoption units to kept games.
4. **Prototype and playtest each game** with real people before deriving units. *Verify:* notes in each game's `docs` folder, with the changes they caused.
5. **Finish each game, then derive its units backwards,** one game at a time. *Verify:* every listing matches what the Spectrum's `LIST` prints, round-tripped by Build198x, contains only taught code, and has scripted Emu198x runs reaching its win and loss states.
6. **Update the Spectrum tree:** the rebuilt games' and Meet BASIC's techniques, and the retired games marked retiring.
7. **Publish and redirect.** *Verify:* `npm run check:release` passes in the website, and every old Spectrum BASIC address resolves.

## Limits every game keeps

- **Pure BASIC by default:** no machine-code helpers unless a game's brief agrees to teach calling machine code.
- **Sound effects, not music,** during play; music only where a brief agrees, between play.
- **Taught code only,** and listings exactly as `LIST` prints them, with no Spectrum keyword used as a variable name.

## Risks

- **BASIC speed.** The action games (Tail Chase, Brick Bash, Night Patrol) are slow in Sinclair BASIC; each prototype measures its pace before the design depends on it.
- **Losing loved material.** Six published games retire. Their redirects and their techniques' new homes must be in place before they go.
- **Scope.** Nine full games plus a rewritten entry. Build and publish one game at a time.
