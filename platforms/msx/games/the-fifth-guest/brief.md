# The Fifth Guest — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed, 17 December 2026, after the owner approved the one-scene prototype. The five parties and the stage outline below are the plan; nothing beyond the prototype's scene is built, and each party is settled as it's built and played. |
| **System / track** | MSX / Z80 assembly (PasmoNext syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Assumes** | The introduction to the machine. No earlier game. |
| **Target** | Any MSX, from the first models on, at 50 Hz or 60 Hz; keyboard or one joystick; a plain cartridge |
| **Implementation state** | [Prototype](https://github.com/code198x/code-samples/tree/main/msx/assembly/the-fifth-guest/prototype) of the first party's first two trips in code-samples. No lessons. |

## Experience and scope

There's a party at the Grand Hotel and you aren't invited. You want the cake.

**The one rule: four guests on a floor make a crowd, and nobody notices a fifth.** When four other people share your floor, you vanish. The host can't see you, and neither can you.

- **Controls:**
  - Left and right walk.
  - Up uses whatever you're standing at: stairs, a bell or the thing you came for.
  - The button jumps. Your head shows above a crowd, so you can find yourself. The host can see it too.
- **Two pulls:** A bell brings the nearest three guests, and the host. The crowd that hides you always comes with the person you're hiding from.
- **What goes wrong:** Guests drift off. If the crowd thins while the host is near, you're shown out, politely. After three times he keeps your hat.
- **Failure and retry:** One press starts the same party again.

### The whole game

The prototype's scene can be won in about 22 seconds, so it needs more to do. **You can carry only one thing at a time.** Each party has three things worth taking, and each one means going in, up, and out again past a host who is more suspicious than before.

**Everything you steal changes the crowd.** That's what makes each party different:

| Party | The prize | What it does to the crowd |
|---|---|---|
| 1. The dog's birthday | The cake | The dog follows it, and counts as a guest. The prototype's scene. |
| 2. A wedding | The bouquet | Guests chase whoever holds it, so a crowd comes with you whether you want one or not. A lift moves people between floors. |
| 3. A concert | The trumpet | It toots when you jump. A child can always see you, and points. |
| 4. A grand reception | The punch bowl | It spills if you jump, so you can't check where you are. Nobody will stand near the dowager, so she breaks up crowds. |
| 5. A party for you | Your invitation | See below. |

**The last party turns the rule round.** The host is tired of showing you out, so he has put your name on the list. To collect your invitation, he has to see you. But everyone wants to meet the famous thief, and wherever you go, a crowd gathers and you vanish.

- The two smaller things at each party are optional. Between parties you see your own small flat, with everything you've taken on the shelf.
- **Session:** about two to three minutes a party, so ten to fifteen minutes to the end. This is an estimate, not a measurement.
- **Finished-game promise:** five parties, an ending, a shelf that shows how well you did, and music and sound throughout.

### The second trip

The prototype's second trip is for the dog's present. The host suspects something:

- He waits by the front door, looking into the hotel. You arrive behind him, and when a guest comes down the stairs you vanish and can slip past.
- He glances round twice as often.
- He has heard about the bells. A bell brings him at once, running, and he looks about. Then he breaks up the gathering: "MOVE ALONG, PLEASE."

So on the first trip a bell makes a crowd to hide in. On the second it sends the host somewhere, and the crowd it brings doesn't last. Scripted players who play as on the first trip never get out. A person still has to say whether it feels different.

### Left out

- A second player. You'd both count as guests, so you'd hide each other by accident.
- Scrolling. The whole hotel has to be in view, because you plan by watching other floors.
- Saving, difficulty settings and choosing a party.

### Risks

- **Losing yourself may annoy rather than amuse.** It's the joke and the danger. The first person to play it (the owner, 29 December 2026) didn't understand the game at all: they thought their player had gone behind the stairs, because nothing said what had happened. The prototype now shows a white arrow above the crowd while you're hidden, states the rule on the title, says so the first time you vanish, and never starts a trip with you hidden. People on the stairs now stand in the doorway, and the doorways are no longer black, so nobody seems to vanish into them.
- **Carrying one thing at a time may feel like repetition.** The host must change between trips. If he doesn't change enough, cut to one prize and one extra. The second trip is built to test this: see "The second trip" below.
- **Some emulators can show every sprite.** With that setting on, you never vanish. The page should say so.
- **It's one of three new games about not being seen,** with Full House and Oh, Do Have It. See below.

### Nearest games

**Outside Code198x**, from web searches on 16 and 17 December 2026. None has been played for this comparison.

| Game | What it shares | How ours differs |
|---|---|---|
| *Assassin's Creed* (Ubisoft, from 2007) | **The closest in idea.** You disappear into a group of people. In a [2026 remake](https://news.ubisoft.com/en-gb/article/2SslOS0ZO4iBLFKpTJgpzo/assassins-creed-black-flag-resynced--deep-dive-into-parkour-stealth--combat), any three civilians are enough. | There you can still see yourself. Here you can't, and you gather the crowd yourself. |
| [Hidden in Plain Sight](https://store.steampowered.com/app/303590) | You hide among people the computer controls. | Theirs is a contest between players who look like everyone else. Ours is one player against a host. |
| [Lazy Jones](https://rawg.io/games/lazy-jones) (1984) | Sneaking about a three-floor hotel, on the MSX among others. | The hotel there is a way into fifteen small games. Here it's the whole game. |

No game called The Fifth Guest turned up, and none that uses the sprite limit as a hiding place. *The 7th Guest* (1993) is the nearest name.

**Inside Code198x:**
- [Full House](../../../sega-master-system/games/full-house/brief.md): you hide behind scenery between cues, then step into the light on purpose. Here the hiding place is people, it moves, and it hides you from yourself.
- [Oh, Do Have It](../../../commodore-vic-20/games/oh-do-have-it/brief.md), for the VIC-20: you stay put and steer people's eyes by talking. Here you move through a building and steer their feet.
- [Night Patrol](../../../sinclair-zx-spectrum/games/night-patrol/brief.md): you cross a map past guards and avoid everyone. Here you need company.

## Why this machine

The display draws at most four sprites on any line. When a fifth shares the line, it isn't drawn. The player is always last in the list, so in a crowd of four the player is the one left out.

Most MSX games work hard to hide this. Here it's the rule of the world.

**The rule holds on later machines too.** An MSX2 in the screen mode used here keeps the limit of four. Only its newer sprite mode allows eight.

The program hides the player by counting people on the floor, because the display reports only the first crowded line in each frame. The prototype's check compares the two in every frame.

Source: ASCII Corporation, *MSX2 Technical Handbook*, 1987, chapter 4, sprite modes 1 and 2, in a [public transcription](https://github.com/Konamiman/MSX2-Technical-Handbook).

## Learning and connections

**Introduced:**
- a tile screen with two colours in every strip of eight pixels
- sprites, and people made of two, one above the other
- the limit of four on a line, met as a nuisance first and used as a rule second
- people who decide for themselves: walk, wait, answer a bell, follow
- a host with moods: doing the rounds, suspicious, guarding the door
- stairs, floors and a jump
- carrying something that changes the rules
- sound effects and music on three channels

**Reinforced:** Z80 loops, tables, subroutines and 16-bit arithmetic, for anyone who knows the Spectrum's assembly course. Everyone else meets them in the introduction.

**Game design:** turning a limit into a rule; a hiding place with a cost; teaching a rule, then reversing it.

**Authoring work:** the introduction to the machine; Pattern Library entries for the sprite limit as a rule and for a crowd that answers a call.

**Would it be worth making if no later game existed?** Yes. It stands alone, and no other machine in the line-up has exactly this limit.

## Target and tools

- **Runtime hardware:** any MSX with a cartridge slot. A joystick is optional.
- **Size:** the prototype fills about 16 KB of a 32 KB cartridge. About 6 KB of that is the hotel's picture. Whether five parties fit depends on how well each hotel's picture packs, so the second party must measure it.
- **Assembler:** Asm198x in its PasmoNext dialect.
- **Graphics:** the prototype converts its own art with a script. The course needs a tile and sprite converter in Build198x.
- **Emulator:** Emu198x, with the free C-BIOS start-up ROM, so visitors need no files. The website's player doesn't include C-BIOS yet.

## Graphics, sound and content

- **Look:** a grand hotel cut open like a doll's house, in greens, brass and cream.
- **Budgets:** one colour for each sprite, so every guest needs a clear outline and a colour of their own. The prototype uses 41 of 64 sprite shapes. New guests replace old ones between parties.
- **Words:** short and polite. "SO SORRY. PRIVATE PARTY."
- **Sound:** bells, footsteps, a bark, and a small tune for each party. When you vanish, the tune should change, so you can hear what you can't see.
- **Accessibility:** vanishing needs its own sound as well as its absence from the picture. The child points rather than relying on colour.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes as each party is played.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | An empty hotel | Tiles and their colours | Capture matches the art |
| 2 | You walk along a floor | Sprites and the controls | Scripted run reaches both ends |
| 3 | Stairs and a jump | Moving between floors | Every floor reached |
| 4 | Guests wander | One routine shared by several people | Nobody leaves the hotel |
| 5 | Five people on a floor, and somebody flickers out of existence | The limit of four | Capture with four and with five |
| 6 | It's always you | The order of the sprite list | You're last in every frame |
| 7 | A bell gathers a crowd | Calling the nearest three | Scripted ring from each floor |
| 8 | A host who sees you, unless you're hidden | Counting, line of sight and moods | Seen and unseen, at each distance |
| 9 | A cake, a dog and a front door. **The first complete party.** | Carrying; winning and losing | Full runs, won and lost |
| 10 | Three things to take, one at a time | A host who changes between trips | Each trip starts differently |
| 11 | Sounds, and a tune that changes when you vanish | The sound chip | Audio capture of every event |
| 12 | The wedding, concert and reception | One new rule at a time; loading a new hotel | Each party from start to end |
| 13 | The party for you | Reversing the rule | It can't be won while hidden |
| 14 | The flat, the shelf and the ending. **Fulfils the finished-game promise.** | Carrying results between parties | Best and worst endings |

## Verification and finishing

**Checked so far**, with scripted players on a 50 Hz Toshiba HX-10 in Emu198x. The first trip:

| Player | Out with the cake |
|---|---|
| Stands still | 0 of 8 |
| Rushes | 1 of 8 |
| Rings each bell and waits for a crowd | 4 of 8 |
| Watches the host and uses the crowd | 7 of 8 |

So the crowd matters. The second trip:

| Player | Out with the present |
|---|---|
| Rushes | 0 of 8 |
| Plays as on the first trip | 0 of 8 |
| Never rings a bell | 7 of 8, slowly |
| Rings a bell, then slips away | 8 of 8 |

What worked before fails, so the trips really are different. The second is also more predictable: the player who slips away wins in much the same way every time, in about 22 seconds. These players read the game's memory, so they say nothing about whether a person can follow it.

The first version of the second trip failed this test. With the host standing at the door all the time, the upper floors were safe, and every careful player won every visit. Over 55,223 hidden frames on both trips, the rule and the display never disagreed. Both trips also start on five other models, one of them 60 Hz.

**Each playtest asks:**
1. Does the player work out the vanishing without being told?
2. Do they laugh the first time it happens?
3. Do they ring bells on purpose?
4. After the second trip, do they want to make the third?

**What would change this design:** if nobody rings a bell on purpose, the crowds form too easily by themselves. If the third trip bores people, each party keeps one prize. If the reversal in the last party confuses people, end on the fourth.

**Still to do:** have a person play both trips again, now the rule is shown, run it on a real MSX and check the balance at 60 Hz. Then build the third trip, before any new party.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A sixth guest of your own | Someone with one odd habit | Guests that share a routine | In this game |
| A sneeze | A countdown you can't stop, which gives you away in a crowd | Timers, the sound chip | In this game |
| Your own hotel | A new layout, with a rule about where the bells go | Tiles, floors and stairs | In this game |
| Be the host | You look for a thief the computer plays | Moods and line of sight, the other way round | In this game |
