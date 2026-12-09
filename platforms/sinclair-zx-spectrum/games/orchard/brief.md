# Orchard — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Proposal, 9 December 2026. The owner chose Orchard as the first new assembly game on 8 December and agreed the cuts from the NES version. Two stress passes followed: [mine](design-stress-2026-12-08.md) on the first draft, and an [independent one](design-stress-2026-12-08-independent.md) on the second. The independent pass showed that table rules alone don't make banking a decision, so on 9 December the owner chose to bring the magpie back. This third draft answers both passes (see [Answers to the stress passes](#answers-to-the-stress-passes)). It has not been attacked yet. Nothing is built. |
| **System / track** | ZX Spectrum / Z80 assembly |
| **Position** | The first game after Meet Assembly, on the assembly track's core path. Garage Door follows. The [skill tree](../../curriculum.md) sets the order. |
| **Target** | 48K Spectrum and every later model. Keyboard. Loads from tape. |
| **Reuses** | The design of the NES track's [Orchard](../../../nintendo-entertainment-system/games/orchard/brief.md), agreed on 1 December 2026. The [charter](../../../../PROJECT.md#what-makes-a-finished-game) allows a teaching game's design to be reused across systems with new code. |
| **Implementation state** | Nothing built. |

## Experience and scope

Fruit drops from an apple tree, and the player moves a basket along the ground to catch it. A fruit shakes on its branch before it falls, so the eye has a moment to find it. The basket holds six fruit. To bank them, the player carries the basket to the cart at the left edge of the orchard, where it tips in and holds still for a moment.

A magpie sleeps on top of the tree. When the basket holds four fruit or more, it wakes, hops along the treetop until it is over the basket, and dives. Its shadow on the ground gives warning. A basket still under the shadow when it lands loses a fruit, and the magpie keeps coming until the basket is light again or banked.

So the choice is when to bank. A full basket banks a bonus fruit and saves a trip, but every catch after the fourth is made with the magpie overhead. Banking early is safe and costs more trips, and each trip is fruit left to fall.

It suits a first game because it grows from where Meet Assembly ends: a shape that moves left and right on O and P, to a frame clock. Each new rule is one small idea.

### Geometry

The screen's cells are 8 pixels square. Rows and columns count from 0 at the top left. Pixel positions count the same way.

| Part | Where | Notes |
|---|---|---|
| Treetop | Row 0, columns 8–30 | Plain sky. The magpie's perch. It moves a cell at a time. |
| Tree | Rows 1–6, columns 4–31 | The canopy. Fruit hang only on its bottom row, row 6, and are drawn as characters. |
| Sky | Rows 7–19, columns 4–31 | Plain. Fruit fall through it, and nothing else is drawn there. |
| Ground | Row 20, columns 4–31 | The basket moves along it. |
| Earth | Row 21, columns 4–31 | Two of its cells darken to show the magpie's shadow. |
| Cart | Rows 17–20, columns 0–3 | The basket tips in from column 4. |
| Tallies | Rows 22–23 | Row 22: baskets left, the fruit in the basket (each drawn as its own type), and five places for bruises. Row 23: crates. |

### Rules

- **The basket** is 16 pixels wide and 8 high.
  - Its left edge runs from pixel 32, at the cart, to 240, at the right edge.
  - It moves 2 pixels a frame while O or P is held. With both held, or neither, it stays still.
  - It starts each round, and returns after a lost basket, at pixel 136.
- **Fruit:**

  | Fruit | Rule |
  |---|---|
  | Apple | The staple. Falls 2 pixels a frame in rounds 1 to 4 and 3 after. |
  | Pear | Takes one place in the basket and fills two in a crate. Falls 1 pixel a frame faster than the apple. |
  | Rotten apple | Let it fall. Caught, it spoils the basket: every fruit not yet banked is lost, and the slumped basket can't move or catch for a second. This holds for an empty basket and for a full one. It falls at the speed of the good fruit it is paired with. |

- **Falling.**
  - At most two fruit fall at once.
  - A fruit shakes on its branch for half a second before it drops. Fruit are drawn six pixels wide, so the shake stays inside the fruit's own cell.
  - A fruit's box is its six drawn pixels across and 8 pixels down.
- **Catching.**
  - A fruit is caught when its box overlaps the basket's box. A caught fruit joins the basket's tally.
  - A fruit can be caught from the frame its bottom edge reaches the basket's top, for as long as it has not sunk past level with the basket. That is four frames at 2 pixels a frame, three at 3 and two at 4.
  - A good fruit still uncaught after its last such frame is bruised. A rotten apple simply goes.
  - If a good fruit and a rotten apple touch the basket in the same frame, the rotten apple counts first. The good fruit is spoiled, and it counts as a bruise.
- **Drops come from a table.** Each round is a list of drops: which column, which fruit, and how long after the last one. The same game plays the same way each time. The tables follow four rules:
  - **Nothing drops near the cart.** No fruit falls in columns 4 to 7, so a basket at the cart catches nothing.
  - **Rotten apples fall in pairs with good fruit.** A rotten apple hangs two columns from a good fruit. The two shake together, drop together and land in the same frame. Of the eleven places the basket can stand to catch the good fruit, eight are clear of the rotten apple and three take both. A pair is allowed only where the basket can reach at least six clear places, which rules out a good fruit in columns 30 and 31.
  - **A rest after each pair.** Nothing lands for a second after a pair, so a spoiled basket misses nothing while it is slumped.
  - **A stated player can clear every round.** A build-time check plays each round as a player who:
    - stays put until a fruit starts to shake or a shadow appears, then takes 15 frames to react
    - goes for the fruit that will land first, and must arrive 10 frames before it lands
    - never catches a rotten apple
    - steps out of every shadow
    - goes to the cart when the basket holds six

    That player must finish the round with no more than two bruises.
- **A full basket** holds six and is drawn heaped. A good fruit that reaches it bounces off and bruises. The first time the basket fills in a game, a message says "Take it to the cart".
- **Banking.** A basket with fruit in it that reaches the cart tips in. It holds still for half a second, and its fruit move to the crates. A full basket banks one bonus fruit, drawn above the cart while the basket is held.
- **The magpie.**
  - It sleeps on the treetop while the basket holds three fruit or fewer. Its picture shows whether it is asleep or awake.
  - At four or more it wakes and hops one cell every three frames towards the column that holds the basket's left edge. That is a little faster than the basket moves.
  - When it gets there, two cells of earth darken: the one beneath it and the next to the right. That is its shadow, 16 pixels wide. It never falls left of column 8, so the cart is safe.
  - Forty frames later the magpie lands on the shadow. If the basket's box overlaps the shadow in that frame, the magpie takes one fruit. Only that one frame counts.
  - It stands on the ground for a quarter of a second, returns to the treetop above the shadow, and rests for a second. If the basket still holds four or more, it starts again.
  - If the basket drops below four before the magpie lands, the shadow clears and the magpie goes back to sleep.
  - A stolen fruit is not a bruise.
- **Bruises.** A bruised fruit fills one of the five places in the tallies. The fifth bruise in a round costs a basket, and the places clear.
- **Baskets.** The player has three. When one is lost:
  - falling fruit are cleared and don't count as bruises
  - fruit in the basket that isn't banked is lost
  - any slump ends, and the magpie goes back to sleep
  - after a second's pause the table carries on from its next drop
- **Rounds.**
  - Each round is one tree's harvest of sixteen fruit.
  - The round ends when the tree is bare and the last fruit has landed or been caught. Whatever is in the basket then is banked, with the bonus if it holds six.
  - Each round brings one new thing, and the screen before it names it:

    | Round | New |
    |---|---|
    | 1 | Apples only. The magpie is asleep on the treetop whatever the basket holds |
    | 2 | The magpie wakes |
    | 3 | Pears |
    | 4 | Rotten apples |
    | 5 | Every fruit falls 1 pixel a frame faster |
    | 6 | Everything, with the shortest gaps |
- **The ending.** There are six trees. When the sixth is bare, the harvest is home: the game shows the crates filled against a mark for a good harvest, and a closing message. Losing the last basket ends the game early.
  - If the last tree is bare in the same frame as the last basket is lost, the harvest comes home and the basket's fruit is banked.
  - The closing screen stays for at least two seconds, and then waits for every key to be released before a new press starts again.
- **Score.** There are no numbers.
  - Each crate is one cell, and it fills a pixel row for each fruit banked, so a crate holds eight. A pear fills two rows.
  - One crate along the row is drawn in a different colour: fill it and the harvest is a good one. The table check reports the largest harvest the tables allow, and the mark is set from that.
- **Each frame runs in one order:** move the basket, move the fruit, move the magpie, catches, then bruises. At most one basket is lost in a frame.
- **Words.** A title with the keys, the tree's number and its new thing before each round, and messages for a full basket, a lost basket, the harvest home and game over.
- **Pause:** H pauses and resumes. It must be released before it acts again. While paused, nothing moves and no timer runs.
- **Content scale:** six rounds of sixteen fruit. A full game lasts about four minutes.
- **Finished-game promise:** the title, three fruit types, two falling at once, shaking, catching, banking, the bonus, the magpie, spoiling, bruises, baskets, six rounds, pause, both endings, and the tallies. Stage 23 of the sequence fulfils it.

### What changes from the NES game

| NES Orchard | Here | Why |
|---|---|---|
| Up to five things falling at once | Two, each with its own variables | Many at once needs an object pool, which Starlings teaches |
| Random drop order from a shuffle bag | A table for each round | The random-number course comes later in the tree |
| A magpie that arrives in round 8 and dives at a marked spot | A magpie from round 2 that hunts a basket of four or more | With two fruit and fixed tables, nothing else threatens what the player is carrying. The magpie is what makes banking a choice |
| Golden apples | Left out | Two yellow fruit are hard to tell apart in one ink per cell |
| Wasps, game B, two players, wind and bunches | Left out | A first game needs none of them. Some return as [Make it yours](#make-it-yours) ideas |
| Endless rounds and a high score | Six rounds and an ending | Tables make a fixed length natural, and a first game should be finishable |
| A decimal score | Crates and fruit drawn as pictures | Printing decimal numbers is taught in Garage Door |
| Sound for every event | Silent | The beeper course is still a proposal. Silence here is deliberate |

### Design risks

- **The magpie may be too easy to dodge.** Stepping out of a shadow takes at most eight frames of the forty. A practised player may be hit so rarely that holding for six is always right. Three levers change that, and the prototype tunes them: the fruit a dive takes, the length of the warning, and the rest between dives.
- **Banking early may cost too much.** In a round of sixteen good fruit, banking at three means five trips where holding for six means two. If the extra trips always cost a basket, early banking stops being a real option. The playtest plays both ways. If one always wins, the magpie wakes at five, or the levers above move.
- **Parking.** A player could wait at the cart and bank each catch at once. Nothing drops within four columns of the cart, every bank holds the basket still, and fruit falling far away bruise. The independent pass checked this and it held.
- **Memorising.** Fixed tables can be learned, and the magpie's timing follows from the player's own moves. That is acceptable in a four-minute first game, and "Make it yours" offers random drops once the reader has met them.
- **No numbers.** Crates may not feel like a score. If the playtest says so, decimal scores move here from Garage Door.
- **A bank by accident.** A basket chasing fruit near the cart can overshoot, touch the cart and tip in. If the playtest finds it happens, banking takes a key.
- **Colour clash.** Fruit keep to their own columns and fall through plain sky, the basket stays on the ground row, the magpie moves by whole cells over plain sky, and its shadow is a change of colour in the earth row, where nothing else is drawn. Two inks meet in a cell only at a catch, when the fruit disappears, and where the landed magpie stands on the ground.
- **Flicker.** The basket, two fruit and the magpie are erased and redrawn straight after the frame interrupt, at the top of the frame. The 48K measurement confirms they finish before the beam reaches them.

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
- **Jam Jar** has the player steer a jar to fireflies that drift about a dark garden, choosing between the near one, the bright one and the one about to go out. Both first games fill a container and ask which thing to chase next. They differ in what the choice costs: Jam Jar's is a firefly's fading light against the distance, and Orchard's is the trip to the cart against the magpie. A reader taking both tracks will notice the likeness.

## Learning and connections

**Skill tree:** Orchard introduces `pixel-sprites` and `collision`.

**Introduced:**
- **Programming:**
  - a cell at any row and column: its screen address and its attribute address
  - drawing a sprite at any pixel row, by finding that row's address
  - drawing a sprite at any pixel column, by shifting its bytes across two cells
  - box collision: two rectangles overlap when they overlap on both axes
  - a thing with states, each with its own countdown: a fruit that hangs, shakes and falls, and a magpie that sleeps, hops, waits and dives
  - one routine that serves two fruit, by being given whichever fruit's variables to work on
  - events read from a table, one entry at a time
- **Game design:**
  - risk and reward in banking
  - a threat that answers what the player does
  - a warning before an event, so it feels fair
  - how fast a thing can move before it passes through another without touching

**Assumes:**
- [Meet Assembly](../../assembly/meet-assembly.md): registers and memory, screen bytes, counted loops, calls, the keyboard, the frame clock borrowed from the ROM, and debugging with evidence. Orchard also prints words with a ROM routine, which Meet Assembly's revision adds as a lesson. That revision is agreed and not yet written.
- [A sprite the Spectrum can show](../../courses/sprites/brief.md): the bytes for the basket and the fruit, and attribute art for the tree and cart.

**Would it be worth making if no later game existed?** Yes. It is a complete game with a choice at its centre and an ending.

**Reinforced:** counted loops, calls with a stated contract, compares and branches, erase and redraw, and the frame clock, all from Meet Assembly.

**Starting point:** a reader arriving from another Z80 course can start at stage 1, which restates the screen layout, with the sprite bytes supplied.

**Connections that exist:** [One Job, Four Ways](../../../../foundations/courses/languages/brief.md), a proposal, for readers who have not met assembly. Links to patterns and Vault entries are to be chosen when the lessons are planned; none is promised here.

**Neighbouring games:** Meet Assembly comes before. Garage Door follows, taking over the frame interrupt and adding a frame budget, sound in slices, decimal scores and a loading screen.

## Target and tools

- **Runtime hardware:** a 48K Spectrum or any later model. Keyboard only. O and P move, H pauses, any key starts.
- **Development host:** any machine that runs the family tools.
- **Assembler:** Asm198x in its PasmoNext dialect, as Garage Door uses.
- **Graphics:** the learner's own sprites from the sprite course, or the supplied ones, converted with Build198x's image converter.
- **Emulator:** Emu198x-Spectrum, with scripted input and capture runs for evidence.
- **On the website:** each stage's program runs in the browser player.
- **The table check** is authoring work that doesn't exist yet. It is a second, small implementation of the rules that plays each round as the stated player. It runs in the game's build and ships with the game's source, so a reader who writes their own round gets the same check.
- **Build time versus runtime:** art conversion and the table check happen at build time. Sprite shifting happens at runtime.

## Graphics, sound and content

- **Assets:** the basket empty, heaped and slumped; the apple, pear and rotten apple, each six pixels wide; the magpie asleep, awake and landed; the bonus fruit; the tree, the cart, the bruise mark and the crate. The lessons supply each with its PNG source. A reader who took the sprite course can use their own.
- **Look:** bright and simple, in the style of single-screen Spectrum games of 1982 and 1983. A green canopy with fruit in their own colours, a plain sky and a dark ground. An art board is drawn before the prototype.
- **Sizes:** basket 16×8; fruit and magpie 8×8.
- **Sound:** none. The beeper is taught in a course Orchard does not assume.
- **Accessibility:**
  - The three fruit differ in shape, not only colour: the pear's outline and the rotten apple's dark patch.
  - Every warning is visible, since there is no sound: the shake, the magpie's hops and its shadow.
  - Nothing flashes. The shake is a small movement inside one cell.
  - Baskets, bruises and the basket's contents are always shown.
- **Provenance:** all art and code are original and made for Code198x.

## Runnable development sequence

Every stage builds and runs. One idea per unit; the count follows from that and isn't fixed.

| Stage | Playable or inspectable result | New idea and local explanation | Changes to code/data/assets | How to check it |
|---|---|---|---|---|
| 1 | The orchard's colours: sky, canopy, ground and earth | The attribute address of a cell at any row and column; filling a run of cells | Colour fills | Capture matches the art's colours |
| 2 | The tree and the cart, drawn from the supplied art | The screen address of a cell at any row and column; copying a character's eight bytes | Tree, cart | Capture matches the art |
| 3 | "Tree 1" on the screen | Recap: printing with the ROM | Words | Capture shows the words and the orchard undisturbed |
| 4 | The basket moves along the ground a cell at a time | Recap: keys, the frame clock, erase and redraw | Basket, movement | Scripted input reaches the cart and the right edge and stops; O and P together hold still |
| 5 | An apple falls a pixel row at a time | A sprite at any pixel row: finding the row's address | Fruit, fall routine | Capture series shows the fall |
| 6 | One row of the basket drawn at any pixel across | Splitting a position into a cell and a shift; shifting one byte into its neighbour | Shift routine | Captures at each shift match the art |
| 7 | The whole basket moves 2 pixels at a time | A loop inside a loop, with one counter saved while the other runs | Basket draw | Captures at each of the four shifts match the art |
| 8 | Catching the apple | Box collision. The lesson also drops a fruit fast enough to pass through the basket, to show the limit | Collision test | Scripted catches at the basket's edges and middle succeed; a miss by one pixel fails; a fruit in column 31 is caught by a basket at the right edge |
| 9 | Missed apples bruise | A ground check, and a tally drawn as marks | Bruise places | Scripted misses fill the places |
| 10 | Apples drop from different columns, one after another | Events from a table, with a countdown between them | Drop table | The run follows the table exactly |
| 11 | Each apple shakes before it drops | A thing with states: hanging, shaking, falling | Fruit state | Captures show the shake stay inside its cell |
| 12 | Two fruit fall at once | One routine for either fruit: it is given the address of a fruit's variables and works through it | Second fruit | Captures show two falling; a third waits |
| 13 | Pears | A type in each table entry, looked up for its picture, speed and worth | Fruit table | A pear falls faster and is drawn as a pear |
| 14 | Each fruit falls in its own colour | Finding the attribute cell from a pixel row; restoring the sky behind | Colour | Captures show each fruit's ink follow it and the sky restored |
| 15 | Rotten apples: a rotten catch spoils the basket | Losing what isn't banked; the order of two catches in one frame | Spoil rule, pairs | A scripted rotten catch empties the basket and holds it still; a basket in a clear place catches the good fruit alone |
| 16 | The basket fills | A limit, and what happens at it | Basket count, message | A fruit bounces off a full basket and bruises; the message shows once |
| 17 | Banking at the cart | A hold, and a tally that fills crates a row at a time | Cart, crates | Banking fills the crates; a pear fills two rows; a full basket banks seven |
| 18 | The magpie wakes and hops towards the basket | A second thing with states, whose state answers what the player does | Magpie | It wakes at four, follows the basket, sleeps below four and never passes column 8 |
| 19 | The shadow and the dive | A timed warning drawn with colour alone; risk against the bonus | Shadow, dive | A basket under the shadow loses one fruit; a basket one step clear loses none; a basket that keeps moving away is not hit |
| 20 | Baskets; five bruises cost one; game over | Lives and a count for each round | Baskets, game over | Scripted bruises cost a basket; the third loss ends the game |
| 21 | A second tree follows the first | A table of tables; ending a round and banking what's left | Round tables | Each round ends only when the last fruit lands; a basket of six at the end banks seven |
| 22 | Six trees and the harvest home | Settings that change with the round; an ending that waits for the keys | Six tables, ending | A scripted game reaches the ending; a held key doesn't restart it |
| 23 | Title, keys, pause and the tape | Finishing: a title screen, a pause and a tape build | Title, tape build | The tape loads on the 48K and a 128K model. **Fulfils the finished-game promise.** |

## Verification and finishing

- **Rules:** scripted runs cover:
  - a catch at each edge of the basket and in the middle, and a miss by one pixel on each side
  - each fruit type
  - a full basket under falling fruit
  - a rotten catch with an empty and a full basket, and a good fruit and a rotten apple caught in the same frame
  - a slumped basket under a good fruit
  - the magpie landing on an empty basket, a basket of four, a full one, a moving one and one held at the cart
  - a basket that drops below four while the shadow is down
  - reaching the cart with nothing to bank
  - a catch in the same frame as a fifth bruise
  - pausing during a shake, a slump, a bank and a shadow
- **Boundaries:** the fifth bruise costs a basket; the last basket ends the game; the basket stops at the cart and at the right edge; a fruit in column 31 is caught by a basket at pixel 240; the shadow never falls left of column 8; a fruit at top speed is caught at the basket's top edge.
- **Tables:** the build-time check plays each round as the stated player and must finish with no more than two bruises. It also confirms that each round holds sixteen fruit, no more than two fall at once, nothing drops in columns 4 to 7, every rotten apple is paired with at least six clear places, and a second's rest follows each pair. It reports the largest harvest the tables allow.
- **Restart:** a script loses the game in round 4, mid-slump, with fruit falling and the magpie awake, starts again, and compares the screen and every variable with a fresh start.
- **Keys:** a key held through the closing screen doesn't restart the game; H held down pauses once.
- **Timing:** the erase and redraw, with the magpie, are measured on the 48K with a border-colour stripe.
- **Playtests:** the owner plays a prototype of rounds 2 and 6 first, since round 1 shows nothing the stress passes questioned. Then the whole game. The playtests check:
  - that a heavy basket feels hunted
  - that banking early and holding for six can both finish, and neither always wins
  - that rotten apples feel fair
  - that parking loses to roaming
  - that crates read as a score
- **What would change this design:**
  - If the magpie is dodged without thought, a dive takes two fruit, or the warning shortens.
  - If banking early always loses, the magpie wakes at five.
  - If no table at round 6's pace lets the stated player through, the pace eases before the allowance of two bruises grows.
  - If parking wins, banking takes longer or the cart moves to the middle.
  - If crates don't read as a score, decimal scores move here from Garage Door.
  - If silence makes catches feel flat, the prototype tries one short note through the ROM for a catch. If that holds the game up, Orchard waits for the beeper course.
- **Still to confirm from a source before the lessons are written:** the ROM routine used for printing, how it behaves on the 128K models, and whether it leaves rows 22 and 23 alone.

## Answers to the stress passes

### The first pass

The [first pass](design-stress-2026-12-08.md) gated the prototype on six findings. The second draft answered them, and the independent pass then showed that the answers to B1, L1 and L2 didn't hold. This draft replaces those three.

| Finding | Answer now |
|---|---|
| B1. The reachability check ignored trips to the cart | Replaced: the check plays a stated player, trips included (independent L2) |
| B2. Parking in the cart's own columns | Nothing drops in columns 4 to 7. Held |
| L1. When to bank was not a decision | Replaced: the magpie (independent L1) |
| L2. "Let go" contradicted "every drop reachable" | Replaced: authored dilemmas are gone (independent L5) |
| L3. A full basket looked like broken collision | Fruit bounce off a heaped basket, and a message says where to take it. Held |
| L4. A lost basket left things in the air | The rules list what a lost basket clears. Held |

### The independent pass

The [independent pass](design-stress-2026-12-08-independent.md) found no breaks, ten bleeds and nine blemishes.

| Finding | Answer |
|---|---|
| L1. Banking still wasn't a decision: the bonus was free and the rotten apple's risk could be declined | The magpie hunts any basket of four or more. The player can't decline it except by banking. Whether it bites hard enough is the first thing the prototype tests |
| L2. The check proved a path only a perfect player could take | The check plays a stated player who reacts late, needs slack and banks by a simple rule |
| L3. The rotten apple left four safe places of eleven, and none at the right edge | The pair sits two columns apart, which leaves eight of eleven. A pair needs six clear places the basket can reach |
| L4. The ground line and the pair's landing were undefined | The rules give the frames a fruit can be caught, and a pair drops and lands together at one speed |
| L5. Dilemmas took two of five bruises unannounced | Authored dilemmas are gone. The magpie's dive makes the forced choices, and the player can see it coming |
| L6. The bonus and the limit of five couldn't be seen | The bonus fruit is drawn at the cart, the bruises have five places, and each round's screen names its new thing. Bruise and bounce pictures wait for the art board |
| L7. For four rounds the basket outran everything | Apples fall 2 pixels a frame from round 1. The prototype judges the curve |
| L8. One rotten catch could cost a basket in round 6 | A second's rest follows every pair |
| L9. Stages carried several ideas, and printing came too late | The sequence is split into 23 stages, and printing moves to stage 3. The table check is listed as authoring work |
| L10. A prototype of rounds 1 and 2 couldn't test the answers | The first prototype plays rounds 2 and 6 |
| M1. The speed limit's arithmetic was wrong | The rule is gone. A fruit passes through the basket only at 16 pixels a frame, and stage 8 shows that happen |
| M2. "One hold at a time" could never apply | Removed |
| M3. The shake crossed into the next cell, and fruit fell through leaves | Fruit hang on the canopy's bottom row and are six pixels wide |
| M4. The right edge overflows a byte | A catch in column 31 with the basket at pixel 240 is a named check |
| M5. Seven unstated rules | All stated: both keys, the slumped basket, the order of two catches, the rotten apple's speed, the bonus at a round's end, the tie, and pause |
| M6. A rotten catch laundered a bruise | A good fruit spoiled in the same frame counts as a bruise |
| M7. Banking can happen by accident | Left for the playtest, with a key as the fix |
| M8. The tallies had no stated size | A crate is one cell, and the check reports the largest harvest |
| M9. A reviewer of 1983 would find it thin | Unchanged. Each cut is deliberate, and it is the owner's call |

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A new round | A seventh tree with your own drops, passed by the table check | Drop tables | — |
| A greedier magpie | It takes two fruit, or wakes sooner | The magpie's settings | — |
| A faster basket with a heavy load | Banking early becomes worth more | The basket count | — |
| A second player taking turns | A rival to beat | A second set of variables | — |
| Random drops | No two games alike | Drop tables | Chance, a proposed course |
| Sound for each event | Catches and bruises you can hear | The frame clock | Beeper Sounds, a proposed course |
| A numbered score | A total to beat | The tallies | Garage Door |

**Patterns to extract:** a sprite at any pixel position, box collision, events from a table, and a thing with states.
