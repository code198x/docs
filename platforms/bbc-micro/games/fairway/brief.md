# Fairway — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | **Dropped** by the owner on 29 December 2026, after playing two prototypes. Kept as a record: see [Why it was dropped](#why-it-was-dropped). |
| **System / track** | BBC Micro / BBC BASIC |
| **Position** | The track's first full game, after *Meet BBC BASIC* |
| **Assumes** | [Meet BBC BASIC](../../courses/meet-bbc-basic/brief.md), or the same grasp of procedures, functions, loops and decisions. No earlier game. |
| **Target** | Model B, MOS 1.20, BASIC II, keyboard, loading from tape |
| **Implementation state** | None. The bidding has been simulated and two speeds measured: see [Verification](#verification-and-finishing). |

## Why it was dropped

The owner played two versions and found each one not bad, but nothing special.

- **Version 1** was one route for two players. The ground was so gentle that 40 degrees was always a good enough shot, and one person had to play both sides.
- **Version 2** added a computer rival, woods to clear, a bridge to go under and pits that needed a steep shot. The verdict didn't change.

Sharing a ball and bidding for it are good rules, but the thing a player does every few seconds is still to pick an angle and stop a bar. The brief was also written before anyone had played the idea. The replacement starts with rough versions to play, and only the chosen one gets a brief.

The closed [pull request](https://github.com/code198x/code-samples/pull/521) has both versions.

## Experience and scope

It's a hard winter and the fields are frozen. Two villagers have one ball between them, and a bet about who can get it to the mill.

**The one rule: there is only one ball, and your rival gets to hit it too.**

1. **Bid.** You look at the country ahead and say how many strokes you need to reach the mill. Your rival can bid lower. Whoever bids lowest has to do it.
2. **Play.** The bidder takes three strokes. Then the rival takes one, in any direction they like. Then three more, and so on.
3. **Settle.** Touch the mill within your bid and you win the route. Run out of strokes and your rival does.

- **Two pulls:** a low bid wins you the ball, and then you have to live with it. Every bid is a boast you may have to keep.
- **The third stroke matters most.** Wherever it stops, your rival hits it next. Forty yards further on is no use if it's beside a pit.
- **Being the rival is the fun part.** You get one stroke, and you spend it on the worst place you can see.
- **Each stroke:** choose an angle, a strength and a direction, then watch it fly. The wind changes between strokes.
- **Failure and retry:** a lost route costs one point, and the next starts at once.

### The country

The game looks at the land from the side. A route is three or four screens long, and the next screen is drawn when the ball gets there.

| Ground | What it does |
|---|---|
| Frozen field | The ball lands and rolls a little |
| Ice | It slides on, whichever way it was going. Both players can use that. |
| Pit | It stops dead, and the next stroke goes only half as far |

**The picture is the map.** The program finds out what the ball has hit by asking the screen what colour is there. If you can see a pit, it's a pit.

### The whole game

- **A match** is the first to win three routes, so three to five routes.
- **Five routes,** each to a landmark: an inn door, a mill, a lone tree, a bridge and the church. They get longer, and each has its own trouble.
- **Two players** share the keyboard, or one plays the machine.
- **The machine's rival** plays by your rules. It looks at the same picture, uses the same sums and has an unsteady hand.
- **Session:** about ten minutes a match. This is an estimate.
- **Finished-game promise:** five routes, a full match for one or two players, sound, and an ending that shows the bids each side kept and broke.

### Left out

- Choosing clubs, par, greens and putting. The bid does the work of par.
- Trees and walls that stop the ball in the air, until a prototype shows they're needed.
- Moving in real time. Nothing moves until you've decided. That is *Tideline*'s job.
- The street version of the game, played in towns.

### Risks

- **The best bid may become obvious.** Then the bid is a sum, not a gamble. Wind, ice and five different routes are there to prevent it. A playtest has to say whether they do.
- **Explaining it.** Three strokes and then one is unusual, so the screen always says whose stroke it is and how many are left.
- **The rival's stroke may only annoy.** If so, the rival gets it less often, not never. Without it there's no game: see the simulation.
- **It isn't golf as most people know it.** The name may promise something else.

## Where the idea comes from

It's a real game. *Crosse* was played across the fields of northern France and Belgium, and clubs there still play it. Both sides hit the same wooden ball. The side offering to do it in the lowest number goes first, takes three strokes, and then has one played against it.

- **The rules:** [Rules of the game of crosse](https://ancientgolf.dse.nl/pdfs/rules%20crosse.pdf) prints the French rules of 1978 and describes the contract, the three strokes and the reply.
- **The story:** four miners play a match across frozen country in Émile Zola's *Germinal* (1885), [part four, chapter six](https://www.gutenberg.org/ebooks/56528). One pair is about to win when a rival's stroke rolls the ball into a deep pit.

**What we change:** the French clubs bid the number of replies they'll allow, so each step is worth three strokes. We bid single strokes, because in the simulation the clubs' way left little to decide. On most routes, one more step took the bid from hopeless to nearly certain. The slide on ice, the half-strength stroke and the routes are ours.

We don't claim that crosse led to golf. That's argued about, and the game doesn't need it.

## Nearest games

From web searches on 28 December 2026. None has been played for this comparison.

| Game | What it shares | How ours differs |
|---|---|---|
| [DrawShot](https://sirbickle101.itch.io/drawshot) (Global Game Jam, 2024) | **The closest.** Several golfers, one ball. | Theirs is a four-player scramble in real time, with a hole each. Ours takes turns, has one target, and starts with a bid. |
| [Tandem Golf](https://itch.io/jam/kenney-jam-2024/rate/2846002) (Kenney Jam, 2024) | You can spoil your rival's shot, because the two balls are joined. | One ball, and a stroke set aside for spoiling. |
| Golf games on the BBC, such as Bug Byte's *Golf* (1982) and *Holed Out* (1989) | Golf on the same machine | Nothing we read about them mentions a shared ball or a bid. |

No computer version of crosse turned up. The name isn't unique: there's a small golf game called [Fairway](https://naoyuee.itch.io/fairway) on itch.io, and a 2014 card game.

**Inside Code198x:**
- **Shove,** which ends *Meet BBC BASIC*, is also two players stopping a bar. Its one choice is how hard. Here you choose an angle too, over country that changes the answer, and you bid before you start.
- **[Volley](../../../sinclair-zx-spectrum/games/volley/brief.md)** and **[Touchdown](../../../sinclair-zx-spectrum/games/touchdown/brief.md)**, on the Spectrum, happen in real time.
- No other game here has a bid, or lets you play your rival's ball.

## Why this machine

- **Its BASIC draws.** `MOVE`, `DRAW` and `PLOT 85`, which fills a triangle, make hills, a mill and ice with no graphics data at all.
- **It can ask the screen a question.** `POINT(X,Y)` gives the colour at a place, so the drawing and the rules can't disagree.
- **Procedures hold it together.** `PROChill`, `PROCstroke` and `FNbid` read like the rules of the game.

Source: John Coll, *The BBC Microcomputer User Guide* (British Broadcasting Corporation, 1982): `MODE`, pp. 300–302; `POINT`, p. 322.

## Learning and connections

**Introduced:**
- graphics coordinates: 1280 across and 1024 up, whatever the mode
- `MOVE`, `DRAW`, `PLOT` and `GCOL 0`, and choosing the four colours with `VDU 19`
- shapes with parameters: one `PROChill`, many hills
- a flight: position, speed, gravity and wind, one small step at a time
- `SIN`, `COS` and `RAD`, which turn an angle and a strength into "along" and "up"
- `POINT`, to find what the ball has hit
- a world wider than the screen
- a computer player that tries strokes in its head before it picks one

**Reinforced:** procedures, functions, `LOCAL`, loops, `RND`, the moving bar from Shove, `SOUND` and saving to tape.

**Game design:** a promise made before play; giving your rival a turn with your things; hazards that help whoever thinks ahead.

**Left to *Tideline*:** exclusive-or drawing, characters of your own, several keys at once and steady timing. The ball leaves a dotted trail and never has to be rubbed out, so none is needed here.

**Authoring work:** a Vault entry for crosse; Pattern Library entries for a trajectory and for using the picture as the map.

**Would it be worth making if no later game existed?** Yes. It's a full match for two people at one keyboard, and none of our other games is about keeping a promise.

## Target and tools

- **Screen mode:** `MODE 1`, for four colours and 40 columns of text. It left 8,268 bytes above a 35-line test program. `MODE 5` left 18,508, but its text is twice as wide and its pixels twice as coarse. Start in `MODE 1` and measure at every stage.
- **Colours:** sky, ground, ice, and one dark colour for the pits, the landmark, the ball and the words.
- **Built with** `build198x basic`, which writes the tape.
- **Runs in** the website's player, for a visitor with their own three ROM files, or on a real Model B from tape.

## Graphics, sound and content

- **Look:** a pale winter sky, bare fields, and a landmark in outline. Each route has one shape you'd know it by.
- **On screen at all times:** whose stroke it is, strokes left, distance to go, the wind, and how many strokes until the reply.
- **Sound:** a hard knock, a ring when the ball meets ice, a dull thud in a pit and a bell at the landmark.
- **Accessibility:** nothing is timed except the strength bar, which can be swapped for typing a number. Ice has a shine drawn on it and pits are cut into the ground, so neither relies on colour.
- **Provenance:** all code, drawing, words and sound are original.

## Runnable development sequence

A first outline, to be corrected by the prototype.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | A line, then a hill | Coordinates, `MOVE`, `DRAW` | Points on the line are the right colour |
| 2 | A winter field | `PLOT 85`, `GCOL`, `VDU 19` | Ground, ice and sky each where they should be |
| 3 | Your own country | Shapes with parameters | Three hills from one procedure |
| 4 | A ball that falls | Speed and gravity | It lands, and lands sooner from lower down |
| 5 | A ball you hit | `SIN` and `COS`, met as a triangle | 45 degrees goes furthest over level ground |
| 6 | It knows what it hit | `POINT` | Field, ice and pit each stop it differently |
| 7 | You choose the stroke | Angle, strength bar and direction | Scripted strokes land where expected |
| 8 | The wind | A push on every step | The same stroke, two winds, two places |
| 9 | Beyond the edge | A world of several screens | The ball crosses over and comes back |
| 10 | Reach the mill in your bid. **The first complete route.** | Counting down a promise | Won with a stroke to spare, won on the last, lost |
| 11 | Three for you, one for them | Taking turns with one ball | The reply comes after every third stroke |
| 12 | The bidding | An auction that must end | Neither side can raise a bid or go below one |
| 13 | A rival who thinks | Trying strokes without drawing them | It beats a random rival, and misses sometimes |
| 14 | Five routes and a match | Several countries from the same shapes | Each route can be won and lost |
| 15 | Sound, an ending and a tape. **Fulfils the finished-game promise.** | Finishing | A full match, loaded from tape |

Practice challenges, such as drawing a landmark of your own, fall between these.

## Verification and finishing

**Simulated, not played.** A quick model of the ground, the strokes and an average player gave these chances of reaching the landmark on a middle-length route, from 2,500 tries each:

| The bid | Without a rival's reply | With it |
|---|---|---|
| 5 strokes | 62% | 29% |
| 6 | 96% | 71% |
| 7 | 100% | 72% |
| 8 | 100% | 90% |
| 9 | 100% | 99% |

- **The reply makes the game.** Without it, six is safe and there's nothing to argue about.
- **There are three or four bids worth making,** where the clubs' way of bidding gave one or two.
- **Seven is hardly better than six,** because the reply comes after the sixth stroke and uses up the seventh. Players may enjoy finding that out.
- **A practised player has less to decide** on the short route, so its trouble may need to be worse.

**Measured** on a Model B in the website's player: a small landscape of three triangles took 0.28 seconds to draw. A ball took 63 steps to cross most of a screen, looking at the ground each time, in 0.73 seconds.

**Each playtest asks:**
1. After one route, can they explain the rule about the third stroke?
2. Did they ever bid lower than they wanted to, just to win the ball?
3. Did the rival's stroke make them laugh or give up?
4. Did they ask for another match?

**What would change this design:** if everyone bids the same number, add a price for losing a low bid. If nobody enjoys the reply, give it after every fourth stroke. If three screens feel long, shorten the routes before cutting any.

**First step:** a prototype of one route for two players, with the bid and the reply. It needs to be played before any lesson is written.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A country of your own | A sixth route, with your own landmark | Shapes with parameters | In this game |
| A thaw | Ice that breaks if the ball lands too hard | `POINT` and the ball's speed | In this game |
| Double or quits | The rival can raise the stakes instead of bidding lower | The auction | In this game |
| Golf | A ball each, a hole and a par | The flight and the ground | In this game |
| Four players | Two against two, as the miners played | Taking turns | In this game |
