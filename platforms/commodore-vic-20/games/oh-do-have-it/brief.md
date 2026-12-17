# Oh, Do Have It — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed for now, 17 December 2026, after the owner played the one-table prototype. The five tables and the stage outline below are the plan. Any of it may change or be dropped once it's been played. |
| **System / track** | VIC-20 / 6502 assembly (ACME syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Assumes** | The introduction to the machine. No earlier game. |
| **Target** | Unexpanded VIC-20, 50 Hz or 60 Hz; one joystick; a cartridge |
| **Implementation state** | [One-table prototype](https://github.com/code198x/code-samples/tree/main/commodore-vic-20/assembly/oh-do-have-it/prototype) in code-samples. No lessons. |
| **Name** | The line that ends the game. It was first called *The Last Biscuit*, which is already a [2025 game](https://hytreofeth.itch.io/the-last-biscuit). One web search found no game called *Oh, Do Have It*. |

## Experience and scope

You've come to tea. One biscuit is left, everybody wants it, and nobody may be seen to take it. That includes you.

**The one rule: eyes go to whoever is talking.** Asking somebody a question is your only way to move them, and everyone looks at you while you ask.

- **Controls:**
  - Up reaches for the biscuit. Let go to freeze.
  - Down pulls back.
  - Left, fire and right each ask one of the three guests something.
- **Two pulls:** Your hand moves while nobody is looking, but the talk that keeps them busy runs out. When it stops, every head turns to the biscuit.
- **Reading faces:** A raised eyebrow means somebody is about to look round. A moving hand is caught quickly. A still one only looks odd after a while.
- **What goes wrong:** Being seen costs an excuse. "I was admiring your plate." After three, they say "Oh, do have it", and you have to say no.
- **Failure and retry:** One press starts the same table again.

### The whole game

The prototype has one table, and later teas only give you less warning. That isn't enough. **Each table needs a guest who breaks something you've learned to rely on:**

| Table | Who's there | What stops working |
|---|---|---|
| 1. Gran's | Gran tells long stories, your aunt is brief, and the vicar wants the biscuit too. The prototype's table. | Nothing. This is where you learn. |
| 2. Next door | A couple who finish each other's sentences | Asking one sets the other talking, so the eyes go where you didn't send them. |
| 3. School | The headteacher, who asks you the questions | You can't always choose when to speak. Her eyebrow means your hand must be back already. |
| 4. The engagement party | A dog under the tablecloth | Freezing isn't safe. A still hand smells of biscuit. |
| 5. The palace | The Queen of somewhere very small | You don't reach at all. See below. |

**The last table turns the rule round.** The Queen wants the biscuit and mustn't be seen wanting it. It's her hand creeping across the cloth, and you do nothing but talk. If she gets there, she breaks it in two and slides you half. Nobody saw.

- **A pot of tea is the clock.** Today, somebody who pulls back at every eyebrow can sit there for ever. When the pot is empty, tea is over and the biscuit goes back in the tin.
- Between tables you see the tin. It holds whatever you got away with.
- **Session:** about two minutes a table, so about ten minutes to the end. This is an estimate.
- **Finished-game promise:** five tables, an ending, and music and sound throughout.

### Left out

- A second player. The first idea had two people sharing a plate, but the machine has one joystick port and the table already has four hands.
- More than three guests. Four faces won't fit at this size.
- Saving, difficulty settings and choosing a table.

### Risks

- **It may be too slight.** It's the strangest and smallest of the new games, and the owner kept it only for now. Table 2 is the test: if it feels like table 1 with new hats, stop there, and make a short game with two tables and the Queen.
- **It's one joke.** The faces and the lines have to keep being funny. Every table needs questions and answers of its own.
- **Reading faces at this size.** Nobody has yet confirmed that the eyebrows read clearly to a new player.

### Nearest games

**Outside Code198x**, from web searches on 17 December 2026 and each game's own page. None has been played.

| Game | What it shares | How ours differs |
|---|---|---|
| [Popcorn Thief](https://idawn.itch.io/popcorn-thief) | **The closest.** Your hand creeps towards food, and you stop when somebody turns round. | There one rival watches. Here you have three, and you move their eyes by talking to them. |
| [Grandma Saw That](https://lagged.com/en/g/grandma-saw-that) | Tricks at the table while Grandma looks away | There you have thirty seconds to empty your plate. |
| [The Last Biscuit](https://hytreofeth.itch.io/the-last-biscuit) (2025) | This game's first name, and one biscuit | There you slap other people's hands away. |
| [Tea with Manners](https://goblincookies.itch.io/tea-with-manners) | Being polite while wanting the sweets | There you draw cards, and the host judges you at the end. |

It honours the playground game of creeping up while somebody's back is turned.

**Inside Code198x:**
- [Full House](../../../sega-master-system/games/full-house/brief.md) shares an idea: there, the spotlight follows whoever is speaking. Each game must stay on its own side of it. Full House is about being seen at the right moment, and its light mostly follows a script. Here you are never seen, and steering the talk is the whole game.
- [The Fifth Guest](../../../msx/games/the-fifth-guest/brief.md) is also about taking something at a party. There you move through a building and gather people's feet. Here you sit still and move their eyes.

## Why this machine

The VIC-20 builds its picture from characters you can redraw. Three large faces and a table fill the screen, and raising an eyebrow changes only a few of those characters. The smallest machine in the line-up can afford the most acting, because acting means changing very little.

It also has 22 columns, so nobody can say much. That suits people at tea.

Source: Commodore, *VIC-20 Programmer's Reference Guide*, 1982, on programmable characters.

## Learning and connections

**Introduced:**
- characters you draw yourself, and a picture built from them
- colour for each cell, and cells with four colours at half the width
- changing one character to change a face
- a conversation as a table of questions, answers and who looks where
- moods with timers: listening, restless, about to look
- a joystick
- sound effects and a tune on the machine's own voices
- a cartridge that starts by itself

**Reinforced:** 6502 loops, tables and subroutines, for anyone who knows the C64 or NES. Everyone else meets them in the introduction.

**Game design:** a warning that is also a character; a safe move that stops being safe; turning the player's role round at the end.

**Authoring work:** the introduction to the machine; Pattern Library entries for animating with redrawn characters and for a conversation table.

**Would it be worth making if no later game existed?** Only if table 2 works. That's why it comes first.

## Target and tools

- **Runtime hardware:** an unexpanded VIC-20 and a joystick.
- **Size:** the prototype nearly fills an 8 KB cartridge, with about 1,400 bytes left. Five tables won't fit. The machine also allows ROM at addresses 8192 to 32767, so the game needs a larger cartridge. It still starts from the part at 40960, where the machine looks for one. Aim for 16 KB.
- **Assembler:** Asm198x in its ACME dialect.
- **Graphics:** the prototype converts its own art with a script. The course needs a VIC-20 character converter in Build198x.
- **Emulator:** Emu198x. The cartridge calls nothing in Commodore's ROMs, so a few lines of our own start-up code can stand in for them and visitors need no files. The website's player doesn't include that yet.

Source for the addresses: Commodore, *VIC-20 Programmer's Reference Guide*, 1982, on expansion RAM and ROM and on power-up.

## Graphics, sound and content

- **Look:** three big faces across a white tablecloth. Simple shapes, and eyes you can read from across a room.
- **Budgets:** each table replaces the last one's faces. Only the hand, the plate and the cloth stay.
- **Words:** two lines of 22 characters. "One a year. We shared it with the horse."
- **Sound:** each guest has a voice. Silence is the danger, so the talk has to be something you notice stopping. The teapot sounds emptier as it goes.
- **Accessibility:** every raised eyebrow has a small sound of its own. Nothing depends on colour.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes as each table is played.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | A tablecloth and a biscuit | Characters you draw yourself | Capture matches the art |
| 2 | A face | A picture from a block of characters | Capture matches the art |
| 3 | It looks left, right and at you | Changing a few characters | Every direction, on every face |
| 4 | A hand that reaches, stops and pulls back | The joystick | Scripted run reaches both ends |
| 5 | An eyebrow, then a look | A warning with a timer | The warning always comes first |
| 6 | Caught moving, or caught waiting | Two ways to be seen | Each one, at its own speed |
| 7 | Ask Gran something | A table of questions and who looks where | All eyes go to you, then to her |
| 8 | Three people who talk differently | One routine, three habits | Length of each answer |
| 9 | The vicar's hand | A rival who obeys the same rules | He reaches only when nobody's looking |
| 10 | Excuses, a win, and "Oh, do have it". **The first complete table.** | Winning and losing | Full teas, won and lost |
| 11 | A teapot that runs out | A clock you can see | Waiting too long ends the tea |
| 12 | Voices and music | The sound registers | Audio capture of every event |
| 13 | Next door | A second set of faces; a larger cartridge | The table from start to end |
| 14 | School and the engagement party | One broken habit each | The old safe play fails at each |
| 15 | The palace. **Fulfils the finished-game promise.** | Reversing the player's role | It can be won by talking alone |

## Verification and finishing

**Checked so far**, with scripted players over 36 games:

| Player | Biscuits, on average |
|---|---|
| Does nothing | 0 |
| Grabs | 0 |
| Only asks Gran | 0 |
| Changes the subject at every eyebrow | 0 |
| Careful, with slow reactions | 2.7 |
| Careful, with quick reactions | 4.7 |

The averages are the same at 50 Hz and 60 Hz, though the 60 Hz version runs about a fifth faster. The finished game should run at one speed on both. It also starts with Commodore's own ROMs.

**Each playtest asks:**
1. Can the player tell who is about to look?
2. Do they ask questions on purpose, to move the eyes?
3. Do they laugh at the answers?
4. After table 2, do they want to meet the next guests?

**What would change this design:** if eyebrows are missed, make the whole head move. If table 2 feels the same as table 1, cut the game to three tables.

**Still to do:** run it on a real VIC-20, and build table 2 before anything else.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| Your own family | New faces, with one habit each | Redrawn characters and habits | In this game |
| New questions | Somebody whose answers get longer or shorter as you ask | The conversation table | In this game |
| Two biscuits | Take both, with twice as far to reach | The hand and the warning | In this game |
| Be the vicar | Reach when the visitor isn't looking | The rival's rules, the other way round | In this game |
