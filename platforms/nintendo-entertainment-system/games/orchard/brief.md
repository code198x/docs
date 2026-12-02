# Orchard — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed specification, 1 December 2026. The owner chose the concept from three. A [design stress pass](design-stress-2026-12-01.md) followed, and the brief answers every finding it marked as blocking the prototype. The owner then chose landmarks: a lasting new rule every fourth round. |
| **System / track** | Nintendo Entertainment System / 6502 assembly (ca65 syntax) |
| **Position** | After [Pop-up](../pop-up/brief.md) and before [Rink](../rink/brief.md). It stands on its own; the [skill tree](../../curriculum.md) recommends the order. |
| **Target** | NES, Famicom or a Dendy-style clone, NTSC or 50 Hz (detected at start-up); one or two standard controllers; NROM cartridge (32 KB program, 8 KB tile data) |
| **Implementation state** | Nothing built. Source will live in code-samples under `nintendo-entertainment-system/assembly/orchard/`; lessons in the website under `src/content/curriculum/nintendo-entertainment-system/assembly/orchard/`. |

## Experience and scope

Fruit drops from an apple tree, and the player moves a basket along the ground to catch it. A fruit wobbles on its branch before it falls, so the eye has a moment to find it. The basket holds eight fruit. To bank them, the player carries the basket to the cart at the left edge of the orchard and tips it in, which holds the basket still for a moment. Every trip to the cart is time not spent catching.

Moment to moment, the player chooses which falling fruit to chase and which to let go. Across a round, they choose when to bank. A full basket catches nothing more. A rotten apple caught in the basket spoils everything in it that isn't banked.

- **Fruit:**

  | Fruit | Rule |
  |---|---|
  | Apple | The staple. Falls steadily. |
  | Pear | Worth more, and falls faster. |
  | Golden apple | Rare, fastest, and worth far more. |
  | Rotten apple | Let it fall. Caught, it spoils the basket: every fruit not yet banked is lost, and the slumped basket can't move for a moment, even if it was empty. |

- **Wasps (game B only).**
  - A nest hangs in the tree, and wasps fly down from it on diagonal paths, turning at the screen's edges.
  - A sting costs a basket, one of three lives.
  - Wasps leave the screen at the bottom.
- **Bruises.**
  - A good fruit that hits the ground is bruised and lands on the compost heap.
  - Five bruises in a round cost a basket, and the heap clears.
- **Rounds.**
  - Each round is one tree's harvest: a fixed number of fruit, dropped in random order from its branches.
  - The round ends when the tree is bare and the last fruit has landed or been caught. Whatever is in the basket then is banked.
  - The tree refills for the next round.
  - Each round drops fruit faster, with more pears, more rotten apples and, in game B, more wasps. The rise continues until play can't be sustained.
  - No fruit ever falls more pixels in a frame than the basket's catch height, so every catch that looks like a catch counts.
- **Landmarks.** Every fourth round brings a new rule, announced with a message. The rule stays in the mix for every later round, in both games.

  | Round | Landmark | Rule |
  |---|---|---|
  | 4 | Wind | Fruit drift sideways as they fall. A pennant on the cart shows the wind's direction and strength before each drop. Drifting fruit stop at the orchard's edges and never drift into the cart. |
  | 8 | Magpie | A magpie crosses the top of the screen, then dives at a spot marked by its shadow on the ground. A basket under the shadow loses one unbanked fruit. It never dives at the cart. |
  | 12 | Bunches | A branch drops three fruit together, spread a little apart, and the player chooses which to chase. |

  After round 12, the rounds keep rising, with all three rules mixed in.
- **Score.**
  - Banked fruit scores. The basket's unbanked value shows beside the score, so the player can see what's at risk.
  - Each game keeps its own high score.
- **Title screen.**
  - Choose one or two players, and game A or game B, with Select.
  - Start begins the game.
  - Two players take turns, each turn lasting until a basket is lost. Player 2 moves with the second controller's D-pad.
  - Start and Select are always read from controller 1, because a Famicom's second controller has neither.
- **Pause:** Start on controller 1 pauses and resumes, whoever's turn it is.
- **Rules for awkward moments:**
  - **Each frame runs in one order:** catches, then bruises, then stings. At most one basket is lost in a frame.
  - **When a basket is lost:**
    - Falling fruit and wasps are cleared, and the unbanked basket is lost.
    - Each player keeps their own score, baskets, round, the fruit left on their tree, their compost heap and their round's shuffle bag.
    - Player 2 never inherits player 1's tree.
  - **Choosing a branch:** drops are chosen among branches the basket can reach in time. When none can be reached, any branch with fruit left is chosen. The minimum gap between drops keeps the pace fair.
  - **The cap of five** counts wasps as well as fruit.
  - **The first full basket** shows "Take it to the cart".
  - **The random seed** is mixed with the frame count at each new press, so no two games match.
- **Feedback:**
  - A wobble and a rustle before each drop.
  - A catch sound, with a higher one for a golden apple.
  - A squelch and a slumped basket for a rotten catch.
  - A thud for a bruise.
  - A till sound and the banked total for a bank.
  - A buzz while a wasp is on screen.
  - A sting blinks the basket.
- **Failure and retry:**
  - Three baskets per player.
  - After a lost basket, play resumes with the next fruit, after a short pause.
  - Game over returns to the title screen, keeping the high scores.
- **Content scale:** endless rounds, with landmarks at rounds 4, 8 and 12, rising until play can't be sustained. A good first game in game A lasts about five minutes.
- **Finished-game promise:** the title screen, one and two players, games A and B, every fruit, wasps, the three landmarks, banking, bruises, baskets, rounds, pause, game over, high scores and sound for every event. Stage 24 of the sequence fulfils it.
- **Deliberate exclusions:**
  - **Smooth acceleration.** The basket moves at a whole number of pixels a frame. The third game teaches fixed point.
  - **Animation cycles.** Fruit wobble by changing a tile, and the basket slumps, but nothing loops. The third game teaches animation.
  - **Speed constants for each region.** Orchard rebuilds the region check and catch-up update as a recap of Pop-up's. Its fruit fall whole pixels, so the extra update is hard to see. Rink teaches constants for each region, for smooth movement.
  - **A table of names.** One high score per game; entering initials needs text entry, which comes later.
- **Design risks:**
  - **Parking.** A player could sit at the cart, bank each catch at once and never risk spoiling. Three things should make parking a losing strategy:
    - every bank holds the basket still
    - a rotten catch slumps even an empty basket
    - fruit falling far from the cart bruise

    The playtest checks it.
  - **Never banking.** The round-end bank removes the need to bank for a skilled player, who then only avoids rotten fruit. The basket's limit of eight forces trips, so the choice is when to go, not whether.
  - **Sprite limits.** The basket is three sprites wide. At most five falling things are on screen at once, one sprite each, so the ground row stays within eight.
  - **Unfair drops.** Random drops may put two fruit at opposite edges at once. Drops are spaced by a minimum gap in time, and the random choice never picks a branch beyond reach.

### Nearest authored games

Inspected:
- the [Pop-up brief](../pop-up/brief.md)
- the brief for [Meteor Storm](../../../sinclair-zx-spectrum/games/meteor-storm/brief.md) on the Spectrum
- the brief for [Flock](../../../commodore-amiga/games/flock/brief.md) on the Amiga
- the list of family briefs, which holds no catching game

How they compare:
- **Pop-up** asks where to strike, but nothing moves under the player's control. Orchard gives the player a body to place, and the decision is where to stand.
- **Meteor Storm** shares things falling, but there they're all to be dodged. In Orchard most are wanted, and the danger is greed.
- **Flock** steers a character among moving things to gather them, but has nothing like the bank-or-risk basket.

Orchard belongs to the catching genre. Its orchard, basket, banking, bruises and wasps are original.

## Learning and connections

**Introduced:**
- **Programming:**
  - box collision: two rectangles overlap when they overlap on both axes
  - slots for many objects, allocated when a fruit drops and freed when it lands
  - a pseudo-random sequence from a shift register, seeded by how long the title screen waits
  - weighted choices and a shuffle bag, so each round's mix is fair
  - a state machine: title, playing, paused, turn change, game over
  - two sets of player variables, swapped at each turn
- **Hardware:** the second controller.
- **Game design:**
  - risk and reward in banking
  - spacing random events so they stay fair
  - a game choice that changes the rules
  - turns for two players

**Reinforced:** from Pop-up:
- sprites and the OAM buffer
- the nametable, the attributes and the update queue
- button edges, now in a menu
- sound effects
- the region check and catch-up update
- tile text and decimal score
- the high score

**Starting point:** Pop-up, as knowledge rather than code. A reader arriving from elsewhere needs sprites, the nametable and printing a decimal score; the first unit restates them.

**Connections that exist:**
- **Craft:** [Maths for Games](https://code198x.com/craft/maths-for-games/), units 1–5, for random choices, tallies and what a fair distribution looks like.
- **NES patterns:**
  - [object pool](https://code198x.com/patterns/nintendo-nes/assembly/framework/object-pool/)
  - [seeded random](https://code198x.com/patterns/nintendo-nes/assembly/framework/seeded-random/)
  - [game flow](https://code198x.com/patterns/nintendo-nes/assembly/framework/game-flow/)
  - [pause clock](https://code198x.com/patterns/nintendo-nes/assembly/framework/pause-clock/)
  - [menu navigation](https://code198x.com/patterns/nintendo-nes/assembly/input/menu-navigation/)
  - [damage rules](https://code198x.com/patterns/nintendo-nes/assembly/framework/damage-rules/)
  - [sprite movement bounds](https://code198x.com/patterns/nintendo-nes/assembly/physics/sprite-movement-bounds/)
  - [reflected axis](https://code198x.com/patterns/nintendo-nes/assembly/physics/reflected-axis/)
  - [score counter](https://code198x.com/patterns/nintendo-nes/assembly/framework/score-counter/)
- **Vault:**
  - [random numbers](https://code198x.com/vault/techniques/random-numbers/)
  - [sprite flicker](https://code198x.com/vault/techniques/sprite-flicker/), for why Orchard caps what falls at once

**Authoring work, not yet written:**
- a Vault entry on the NES controller (also listed by Pop-up)
- a pattern for a shuffle bag on the NES

**Neighbouring games:**
- **Pop-up** comes before. Orchard takes up what Pop-up's stress pass handed on: a title screen with a choice of game and two players.
- **Rink** follows, with metasprites, animation, fixed-point movement and graphics conversion. Orchard's play doesn't need them:
  - the basket moves at whole pixels and can't ease in
  - its wasps don't flap
  - its art was supplied, not drawn by the learner

## Target and tools

- **Runtime hardware:** an NES or Famicom with one or two standard controllers. The cartridge is NROM-256: 32 KB of program ROM, 8 KB of tile ROM, no battery.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its ca65 dialect, using the built-in NROM layout. It writes an `.nes` file.
- **Graphics:** supplied as converted tile, screen and palette data, included with `.incbin`. The supplied data is produced by the Build198x NES tiles converter ([build198x/build198x#136](https://github.com/build198x/build198x/issues/136)) once it lands.
- **Emulator:** Emu198x-NES, with scripted input on both controllers and capture runs for evidence.
- **On the website:** each unit's program runs in the browser player. Its second-controller mapping is checked before the two-player units are written.
- **Build time versus runtime:** art conversion happens at build time. Everything else happens at runtime.

## Graphics, sound and content

- **Supplied assets:** the lessons supply the orchard, the tree, the fruit, the basket, the cart, the wasps, the compost heap and the title screen, with their PNG sources. The learner may replace any of them within the budgets below.
- **Look:** the Dash [art board](../dash/art-board/README.md) sets the drawing style: bold outlines, flat colour, small repeating patterns. Fruit hanging in the tree are background tiles. When one drops, its tile is cleared through the update queue and a sprite takes its place. The fruit types differ in shape as well as colour: the pear's outline, the rotten apple's dark patch and the golden apple's shine.
- **Budgets:**

  | Limit | Notes |
  |---|---|
  | 256 background tiles | The orchard, the tree with hanging fruit, the cart, the heap, the font and the title. Well below the limit. |
  | 256 sprite tiles | Four fruit, the basket full, empty and slumped, a wasp, the magpie and its shadow. |
  | 64 sprites, 8 per scanline | The basket is three sprites. At most five other things move at once: fruit and wasps take one sprite each, and the magpie takes two. Its shadow takes one and replaces a fruit. |
  | Four background and four sprite palettes | One background palette per 16×16 area: tree, ground, cart and heap, text. Fruit types share the sprite palettes, so shape must carry the difference. |
  | Vertical-blank time | Clearing and refilling tree tiles, and digits: a few tiles a frame through an update queue, recapped from Pop-up. |
- **Sound:**
  - the rustle, catches, the golden chime, the squelch, the bruise, the till, the wasp buzz, the sting, a gust, the magpie's call, round clear and game over
  - a short phrase on the title screen
  - all on the two pulse channels
- **Accessibility:**
  - Fruit types read by shape.
  - The sting blink stays within photosensitivity guidance.
  - Game A has no wasps, for a gentler game.
- **Provenance:** all art, sound and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One concept per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The orchard on screen, tree full of fruit | Recap: nametable, attributes, palettes | Orchard screen | Capture matches the art |
| 2 | The basket moves along the ground and stops at the edges | Recap: sprites; movement with bounds | Basket, movement | Scripted input reaches both edges and stops |
| 3 | One apple falls from a branch | A falling object: position plus speed each frame. Recap: the region check and catch-up update | Fruit sprite, fall routine | Capture series shows the fall |
| 4 | Catching the apple | Box collision: overlap on both axes; why fall speed must stay below the catch height | Collision test | Scripted catches at the basket's edges and middle succeed; a near miss fails; a catch at top speed still counts |
| 5 | Missed apples bruise; catches score | Recap: the score in digits | Ground check, score | Scripted catch and miss change the score and heap |
| 6 | Several fruit fall at once | Object slots: allocate on drop, free on landing | Fruit slots | Five at once in a capture; a sixth waits |
| 7 | Fruit drop from random branches, after a wobble | A shift-register random sequence; choosing among reachable branches; clearing a tree tile. Recap: the update queue | Random routine, wobble | Drops spread across branches over a long run; the choice always ends; the tree tile clears |
| 8 | Pears, golden apples and rotten apples | Weighted choice and a shuffle bag | Fruit table, bag | Each round's mix matches its table exactly |
| 9 | The basket fills; banking at the cart | A capacity, and a bank that holds the basket still | Basket count, cart, bank timer | A full basket catches nothing; banking adds to the score and holds the basket for the set time |
| 10 | A rotten catch spoils the basket | Losing unbanked value | Spoil rule | Scripted rotten catch empties the basket, not the bank |
| 11 | Sounds for every event | Recap: sound effects | Sound tables | Audio capture holds each sound |
| 12 | Baskets as lives; five bruises cost one | Lives and a per-round count | Lives, heap | Scripted bruises cost a basket; the heap clears |
| 13 | Rounds: the tree empties, refills, and speeds up | Round tables; a fair minimum gap between drops | Round tables, refill | Scripted rounds end when the tree is bare; drops never closer than the gap |
| 14 | Playing, round clear and game over as states | A state machine replacing the single playing flag | State variable, handlers | Each state reached by script; no state is a dead end |
| 15 | A title screen; Start begins | A second screen; seeding the random sequence from the wait | Title screen | Two runs started at different frames differ |
| 16 | Choosing one or two players and game A or B | A menu. Recap: button edges | Menu | Scripted Select cycles the choices; held Select moves once |
| 17 | Pause | A paused state | Pause handling | Start freezes everything; resumes cleanly |
| 18 | Wasps in game B | Moving on two axes; turning at the edges; a sting | Wasp slots and rules | Scripted sting costs a basket; game A has no wasps |
| 19 | Round 4: wind | Drift on a second axis, every few frames; a background tile as a gauge | Wind rule, pennant tiles | Drifting fruit stop at the edges and never enter the cart; a catch still counts |
| 20 | Round 8: the magpie | A two-phase enemy: cross, then dive at a telegraphed spot | Magpie slots, shadow | The dive takes one unbanked fruit, nothing from an empty basket, and never targets the cart |
| 21 | Round 12: bunches | One event allocating several objects | Bunch rule | Three fruit fall together within the five-object cap; a sixth thing waits |
| 22 | Player 2 on the second controller | Reading the second controller; why Start stays on controller 1 | Second read | Scripted input on controller 2 moves player 2's basket; Start on controller 1 pauses player 2's turn |
| 23 | Two players take turns | Two sets of player variables, swapped at each turn; clearing what belongs to no one | Player blocks | Scores, baskets, rounds, trees and heaps stay separate; nothing falling survives a turn change |
| 24 | A high score for each game | Recap: comparing decimal numbers; one per game | High score table | Each game's best survives the other's play. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a catch at each edge of the basket and in the middle
  - a near miss by one pixel on each side
  - each fruit type
  - a full basket under falling fruit
  - a rotten catch with an empty and a full basket
  - banking with nothing in the basket
  - a sting, and a sting in the same frame as a catch and a fifth bruise: one basket lost, the catch counted first
  - wind pushing fruit at each orchard edge and towards the cart
  - the magpie diving on an empty basket, a full one, and a basket held still by banking
  - a bunch of three under the five-object cap
  - fruit at the top fall speed caught at the basket's top edge
- **Boundaries:**
  - the fifth bruise costs a basket
  - the last basket ends the turn or the game
  - the round ends only when the last fruit has landed or been caught
  - the basket stops at both edges, and at the cart
- **States:** every state is reached and left by script. Pause during a turn change, and Start held through game over, behave as designed.
- **Two players:** a scripted two-player game keeps each player's score, baskets and round apart, and ends only when both are out.
- **Randomness:**
  - long runs count drops per branch
  - each round's shuffle bag delivers its exact mix
  - the minimum gap holds
- **Playtests:** first with game A's early rounds, then both games, checking that parking at the cart loses to roaming, that rotten apples feel fair, and that the pace stays fair.
- **Sound and timing:** checked by ear and from audio captures.
- **What would change this design:**
  - If parking at the cart wins, the cart moves to the middle, or banking takes time.
  - If wasps feel unfair, they telegraph their dive from the nest.
- **Patterns to extract:** a shuffle bag, banking unbanked value, and a telegraphed dive.
