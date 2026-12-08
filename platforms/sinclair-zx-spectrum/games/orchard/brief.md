# Orchard — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Proposal, 8 December 2026. The owner chose Orchard as the first new assembly game that day, and agreed the cuts from the NES version listed under [What changes from the NES game](#what-changes-from-the-nes-game). The rules below are a first draft. No design stress pass has run, and nothing is built. |
| **System / track** | ZX Spectrum / Z80 assembly |
| **Position** | The first game after Meet Assembly, on the assembly track's core path. Garage Door follows. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model. Keyboard. Loads from tape. |
| **Reuses** | The design of the NES track's [Orchard](../../../nintendo-entertainment-system/games/orchard/brief.md), agreed on 1 December 2026. The [charter](../../../../PROJECT.md#what-makes-a-finished-game) allows a teaching game's design to be reused across systems with new code. |
| **Implementation state** | Nothing built. |

## Experience and scope

Fruit drops from an apple tree, and the player moves a basket along the ground to catch it. A fruit shakes on its branch before it falls, so the eye has a moment to find it. The basket holds six fruit. To bank them, the player carries the basket to the cart at the left edge of the orchard, where it tips in and holds still for a moment. Every trip to the cart is time not spent catching.

Moment to moment, the player chooses which falling fruit to chase and which to let go. Across a round, they choose when to bank. A full basket catches nothing more. A rotten apple caught in the basket spoils everything in it that isn't banked.

It suits a first game because it grows from where Meet Assembly ends: a shape that moves left and right on O and P, to a frame clock. Each new rule is one small idea.

### Geometry

The screen's cells are 8 pixels square. Rows and columns count from 0 at the top left.

| Part | Where | Notes |
|---|---|---|
| Tree | Rows 1–6, columns 4–31 | The canopy. Fruit hang in it at fixed places and are drawn as characters. |
| Sky | Rows 7–19, columns 4–31 | Plain. Fruit fall through it, and nothing else is drawn there. |
| Ground | Row 20, columns 4–31 | The basket moves along it. |
| Cart | Rows 17–20, columns 0–3 | The basket tips in from column 4. |
| Compost heap | Row 21, right-hand end | One mark for each bruise this round. |
| Tallies | Rows 22–23 | Baskets left, fruit in the basket, and crates banked, all as pictures. |

### Rules

- **The basket** is 16 pixels wide and 8 high. It moves 2 pixels a frame while O or P is held, and stops at the cart and at the right edge.
- **Fruit:**

  | Fruit | Rule |
  |---|---|
  | Apple | The staple. Falls 1 pixel a frame in the first rounds and 2 later. |
  | Pear | Fills two places in a crate, and falls 1 pixel a frame faster than the apple. |
  | Rotten apple | Let it fall. Caught, it spoils the basket: every fruit not yet banked is lost, and the slumped basket can't move for a second, even if it was empty. |

- **Falling.**
  - At most two fruit fall at once.
  - A fruit shakes on its branch for half a second before it drops: its character is redrawn a pixel left, then right.
  - No fruit falls more pixels in a frame than the basket is tall, so every catch that looks like a catch counts.
- **Drops come from a table.** Each round is a list of drops: which branch, which fruit, and how long after the last one. The same game plays the same way each time. A build-time check confirms that every drop can be reached from where the last one landed.
- **Catching.** A fruit is caught when its box overlaps the basket's box. A caught fruit joins the basket's tally.
- **Banking.** A basket with fruit in it that reaches the cart tips in. It holds still for half a second, and its fruit move to the crates.
- **Bruises.** A good fruit that hits the ground is bruised and adds a mark to the compost heap. Five bruises in a round cost a basket, and the heap clears.
- **Baskets.** The player has three. After one is lost, play resumes with the next drop after a short pause.
- **Rounds.**
  - Each round is one tree's harvest of sixteen fruit.
  - The round ends when the tree is bare and the last fruit has landed or been caught. Whatever is in the basket then is banked.
  - Each round drops fruit sooner after one another, with more pears and more rotten apples.
- **The ending.** There are six trees. When the sixth is bare, the harvest is home: the game shows the crates filled and a closing message. Losing the last basket ends the game early. Either way, a key starts again.
- **Score.** There are no numbers. Banked fruit fill crates of eight, drawn along the bottom of the screen. The basket's contents are drawn beside them, so the player can see what's at risk.
- **Each frame runs in one order:** move the basket, move the fruit, catches, then bruises. At most one basket is lost in a frame.
- **Words.** A title with the keys, the tree's number before each round, and messages for a lost basket, the harvest home and game over.
- **Pause:** H pauses and resumes.
- **Content scale:** six rounds of sixteen fruit. A full game lasts about five minutes.
- **Finished-game promise:** the title, three fruit types, two falling at once, shaking, catching, banking, spoiling, bruises, baskets, six rounds, pause, both endings, and the tallies. Stage 13 of the sequence fulfils it.

### What changes from the NES game

| NES Orchard | Here | Why |
|---|---|---|
| Up to five things falling at once | Two, each with its own variables | Many at once needs an object pool, which Starlings teaches |
| Random drop order from a shuffle bag | A table for each round | The random-number course comes later in the tree |
| Golden apples | Left out | Two yellow fruit are hard to tell apart in one ink per cell |
| Wasps, game B, two players, wind, the magpie and bunches | Left out | A first game needs none of them. Some return as [Make it yours](#make-it-yours) ideas |
| Endless rounds and a high score | Six rounds and an ending | Tables make a fixed length natural, and a first game should be finishable |
| A decimal score | Crates and fruit drawn as pictures | Printing decimal numbers is taught in Garage Door |
| Sound for every event | Silent | The beeper course is still a proposal. Silence here is deliberate |

### Design risks

- **Parking.** A player could wait at the cart and bank each catch at once. As on the NES, every bank holds the basket still, a rotten catch slumps even an empty basket, and fruit falling far from the cart bruise. The playtest checks that parking loses to roaming.
- **Memorising.** Fixed tables can be learned. That is acceptable in a five-minute first game, and "Make it yours" offers random drops once the reader has met them.
- **No numbers.** Crates may not feel like a score. If the playtest says so, decimal scores move here from Garage Door.
- **Colour clash.** Fruit keep to their own columns and fall through plain sky, and the basket stays on the ground row, so two inks meet in a cell only at the moment of a catch, when the fruit disappears.
- **Flicker.** The basket and two fruit are erased and redrawn straight after the frame interrupt, at the top of the frame. The 48K measurement confirms they finish before the beam reaches them.

### Nearest authored games

Inspected:
- the NES [Orchard brief](../../../nintendo-entertainment-system/games/orchard/brief.md), agreed
- the [Garage Door brief](../garage-door/brief.md), agreed for now
- the brief for [Meteor Storm](../meteor-storm/brief.md), published and retiring
- the brief for Jam Jar, which the owner has agreed as the first BASIC game in place of Hoard; it is not yet merged, so it is not linked here

How they compare:
- **NES Orchard** is the same game by design. This is a deliberate revisit for a stated teaching purpose: a small first game, and a pair of implementations to compare across systems.
- **Garage Door** is a bat-and-ball game about aiming. Orchard has nothing to aim.
- **Meteor Storm** shares things falling, but there they are all to be dodged.
- **Jam Jar** has the player steer a jar to fireflies that drift about a dark garden, choosing between the near one, the bright one and the one about to go out. Both first games fill a container and ask which thing to chase next. They differ in what the choice costs: Jam Jar's is a firefly's fading light against the distance, and Orchard's is the trip to the cart and the risk of a rotten catch. A reader taking both tracks will notice the likeness.

## Learning and connections

**Skill tree:** Orchard introduces `pixel-sprites` and `collision`.

**Introduced:**
- **Programming:**
  - drawing a sprite at any pixel row, by finding that row's address
  - drawing a sprite at any pixel column, by shifting its bytes across two cells
  - box collision: two rectangles overlap when they overlap on both axes
  - one routine that serves two fruit, by being given whichever fruit's variables to work on
  - events read from a table, one entry at a time
- **Game design:**
  - risk and reward in banking
  - a warning before an event, so it feels fair
  - why speed must stay below the catch height

**Assumes:**
- [Meet Assembly](../../assembly/meet-assembly.md): registers and memory, screen bytes, counted loops, calls, the keyboard, the frame clock borrowed from the ROM, and debugging with evidence. Orchard also prints words with a ROM routine, which Meet Assembly's revision adds as a lesson.
- [A sprite the Spectrum can show](../../courses/sprites/brief.md): the bytes for the basket and the fruit, and attribute art for the tree and cart.

**Would it be worth making if no later game existed?** Yes. It is a complete game with a choice at its centre and an ending.

**Reinforced:** counted loops, calls with a stated contract, compares and branches, erase and redraw, and the frame clock, all from Meet Assembly.

**Starting point:** a reader arriving from another Z80 course can start at stage 1, which restates the screen layout and the keyboard, with the sprite bytes supplied.

**Connections that exist:** [One Job, Four Ways](../../../../foundations/courses/languages/brief.md), a proposal, for readers who have not met assembly. Links to patterns and Vault entries are to be chosen when the lessons are planned; none is promised here.

**Neighbouring games:** Meet Assembly comes before. Garage Door follows, taking over the frame interrupt and adding a frame budget, sound in slices, decimal scores and a loading screen.

## Target and tools

- **Runtime hardware:** a 48K Spectrum or any later model. Keyboard only. O and P move, H pauses, any key starts.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect, as Garage Door uses.
- **Graphics:** the learner's own sprites from the sprite course, or the supplied ones, converted with Build198x's image converter.
- **Emulator:** Emu198x-Spectrum, with scripted input and capture runs for evidence.
- **On the website:** each stage's program runs in the browser player.
- **Build time versus runtime:** art conversion and the check on the drop tables happen at build time. Sprite shifting happens at runtime.

## Graphics, sound and content

- **Assets:** the basket full, empty and slumped; the apple, pear and rotten apple; the shaking fruit; the tree, the cart, the heap mark and the crate. The lessons supply each with its PNG source. A reader who took the sprite course can use their own.
- **Look:** bright and simple, in the style of single-screen Spectrum games of 1982 and 1983. A green canopy with fruit in their own colours, a plain sky and a dark ground. An art board is drawn before the prototype.
- **Sizes:** basket 16×8; fruit 8×8.
- **Sound:** none. The beeper is taught in a course Orchard does not assume.
- **Accessibility:**
  - The three fruit differ in shape, not only colour: the pear's outline and the rotten apple's dark patch.
  - Every warning is visible, since there is no sound.
  - Nothing flashes. The shake is a small movement of one character.
  - Baskets, bruises and the basket's contents are always shown.
- **Provenance:** all art and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One idea per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The orchard on screen | Recap: screen bytes and attributes | Tree, sky, ground, cart | Capture matches the art |
| 2 | The basket moves along the ground a cell at a time | Recap: keys, the frame clock, erase and redraw | Basket, movement | Scripted input reaches the cart and the right edge and stops |
| 3 | An apple falls a pixel row at a time | A sprite at any pixel row: finding the row's address | Fruit, fall routine | Capture series shows the fall |
| 4 | The basket moves 2 pixels at a time | A sprite at any pixel column: shifting bytes across two cells | Shift routine | Captures at each of the four shifts match the art |
| 5 | Catching the apple | Box collision; why fall speed stays below the catch height | Collision test | Scripted catches at the basket's edges and middle succeed; a miss by one pixel fails |
| 6 | Missed apples bruise | A ground check, and a tally drawn as marks | Heap | Scripted misses add marks |
| 7 | Apples drop from different branches after a shake | Events from a table; a warning before each | Drop table, shake | The run follows the table exactly |
| 8 | Two fruit fall at once | One routine for either fruit, given its variables | Second fruit | Captures show two falling; a third waits |
| 9 | Pears and rotten apples | A type in each table entry; losing what isn't banked | Fruit table, spoil rule | A scripted rotten catch empties the basket and holds it still |
| 10 | The basket fills; banking at the cart | A limit, a hold, and a tally in crates | Basket count, cart, crates | A full basket catches nothing; banking fills the crates |
| 11 | Baskets; five bruises cost one; game over | Lives and a count for each round | Baskets, game over | Scripted bruises cost a basket; the third loss ends the game |
| 12 | Six rounds, each quicker, and the harvest home | A table of tables, and an ending | Round tables | A scripted game reaches the ending; each round ends only when the last fruit lands |
| 13 | Title, keys, round numbers, messages and pause, loaded from tape | Recap: printing with the ROM | Words, tape build | The tape loads on the 48K and a 128K model. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover a catch at each edge of the basket and in the middle, a miss by one pixel on each side, each fruit type, a full basket under falling fruit, a rotten catch with an empty and a full basket, reaching the cart with nothing to bank, and a catch in the same frame as a fifth bruise.
- **Boundaries:** the fifth bruise costs a basket; the last basket ends the game; the basket stops at the cart and at the right edge; a fruit at top speed is caught at the basket's top edge.
- **Tables:** a build-time check confirms every drop is reachable, each round holds sixteen fruit, and no more than two fall at once.
- **Timing:** the erase and redraw are measured on the 48K with a border-colour stripe.
- **Playtests:** the owner plays a prototype of rounds 1 and 2 first, then the whole game, checking that parking loses to roaming, that rotten apples feel fair, and that crates read as a score.
- **What would change this design:**
  - If parking wins, banking takes longer or the cart moves to the middle.
  - If crates don't read as a score, decimal scores move here from Garage Door.
  - If silence makes catches feel flat, Orchard waits for the beeper course.
- **Still to confirm from a source before the lessons are written:** the ROM routine used for printing, and how it behaves on the 128K models.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A new round | A seventh tree with your own drops | Drop tables | — |
| A faster basket with a heavy load | Banking early becomes worth more | The basket count | — |
| A second player taking turns | A rival to beat | A second set of variables | — |
| Random drops | No two games alike | Drop tables | Chance, a proposed course |
| Sound for each event | Catches and bruises you can hear | The frame clock | Beeper Sounds, a proposed course |
| A numbered score | A total to beat | The tallies | Garage Door |

**Patterns to extract:** a sprite at any pixel position, box collision, and events from a table.
