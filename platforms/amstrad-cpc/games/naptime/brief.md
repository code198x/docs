# Naptime — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed for now, 17 December 2026, after the owner approved the one-street prototype. The week of jobs and the stage outline below are the plan. Any of it may change or be dropped once it's been played. |
| **System / track** | Amstrad CPC / Z80 assembly (PasmoNext syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Assumes** | The introduction to the machine. No earlier game. |
| **Target** | CPC 464, 664 or 6128, 64 KB, a colour monitor; keyboard or joystick; tape or disc |
| **Implementation state** | [One-street prototype](https://github.com/code198x/code-samples/tree/main/amstrad-cpc/assembly/naptime/prototype) in code-samples. It runs in an emulator but isn't a tape or disc yet. No lessons. |

## Experience and scope

You're babysitting. The baby is forty metres tall, and you have a tram. Tire it out and get it to the park for a nap before its parents come home at six.

**The one rule: the arm comes down wherever the tram was.** You never control the baby. You choose where to tempt it, and that decides what gets flattened.

- **Controls:**
  - Left and right drive the tram.
  - The button rings the bell, which brings the baby's attention back to you.
- **Two pulls:** Keep the tram close and the baby follows, but it also grabs. Keep away and it gets bored, then picks a building to play with.
- **Tiring it out:** Walking makes it sleepy. Chewing the tram is a rest. It falls asleep wherever it is when it's tired enough, so that has to be the park.
- **What goes wrong:** An arm going up is your warning. Dodge too often and there's a tantrum.
- **The score is your pay.** Breakages come out of it. No nap in the park means no pay at all.
- **Failure and retry:** The town is rebuilt and the same day starts again at one press.

### The whole game

You've been booked for the week. The baby learns something new each day, and so does the town:

| Day | The town | The baby has learned |
|---|---|---|
| Monday | A village street: the prototype's scene | To shuffle |
| Tuesday | A market town with tall and short buildings | To pull itself up. If it stops beside something tall, it holds on and stands. |
| Wednesday | A harbour, with a ferry as well as the tram | To want the other toy. You drive one at a time and swap between them. |
| Thursday | A funfair | To throw. Whatever it catches, it throws the way it's facing. |
| Friday | The capital | Nothing. But it has brought its twin, and crying wakes the other one. |
| Saturday | Yours | It's your day off. |

**Saturday has no pay, no clock and no rules.** Lead the baby anywhere you like and flatten the lot. The first person to play the prototype did exactly that, believing it was the point. It's fun, so it's the reward for finishing the week.

- Pay adds up over the week. The ending depends on how much is left: a holiday, a new hat or a bill.
- **Two babysitters:** from Wednesday, a second player can drive the other toy. This hasn't been tried.
- **Session:** about two to three minutes a day, so about fifteen minutes to the end. This is an estimate.
- **Finished-game promise:** five working days and a day off, an ending, and music and sound throughout.

### Left out

- **Ice-cream vans and a toy on a string from a helicopter.** The first idea had both, and they are too close to *Honey, I Blew Up the Kid* (1992), a film about a giant toddler.
- Controlling the baby directly, even on Saturday. Tempting it is the game.
- Scrolling. The whole street has to be in view, because you plan where the arm will land.
- Saving and difficulty settings.

### Risks

- **It's too easy once you know how.** The careful scripted player loses nothing and finishes with over an hour of the afternoon to spare. Monday can be gentle. Each later day must make the safe route cost something.
- **People may think smashing is the point.** The first player did. The prototype now has pay, bills and a sad tune, and nobody new has tried it. If it still happens, show the pay falling where the building stood.
- **Five towns may not fit.** See the sizes below.
- **The twin may be unfair.** Two babies and one tram could be too much. If so, the twin sleeps until it's woken.

### Nearest games

**Outside Code198x**, from web searches on 17 December 2026 and each game's own page. None has been played. No game has you lead a giant baby about with a toy to save a town.

| Game | What it shares | How ours differs |
|---|---|---|
| [Totzilla](https://guanomancer.itch.io/totzilla) (2022) | **The closest.** A giant toddler, a babysitter, a city, and parents on their way home. | There you are the toddler, smashing the city and dodging the sitter. Here you are the sitter. |
| [Entitled Kaiju Game](https://moritzjaeger.itch.io/entitled-kaiju-game) (2020) | A giant baby to look after | There you feed it buildings. Here every building costs you money. |
| [The Babysitter](https://jmonzone.itch.io/the-babysitter) (2021) | Distracting babies with toys | Ordinary babies, in a house. |
| [Kaiju Cut](https://radesignr.itch.io/kaiju-cut) (2026) | A baby giant in a city | There you film the damage. |

It honours *Lemmings* for guiding someone who has their own ideas.

**Inside Code198x:** Flock, the Amiga herding game, also moves creatures you can't control. There you push a group from behind. Here one very large creature comes towards you, and being followed is the danger.

## Why this machine

The CPC has no hardware sprites, so its processor draws everything, and large things take time. Here the large thing is a toddler.

- **The baby is redrawn a third at a time,** head, body and bottom. The wobble is the machine keeping up.
- **Sixteen colours at once** make a very large character worth looking at.
- **Two screen modes share the picture:** sharp four-colour words above, sixteen colours below. A regular interrupt, about 300 times a second, says when to change over.

Sources: Amstrad, *CPC664 User Instructions*, 1985, on modes and colours; Amsoft, *CPC464 Firmware*, 1984, section 10.1, on the time interrupt.

## Learning and connections

**Introduced:**
- the screen's layout in memory, and two pixels to a byte
- drawing a large character in parts
- changing mode part-way down the screen
- keeping a clean copy of a street, and mending the picture from it
- a character with wants: bored, curious, cross, sleepy
- an anticipation, a blow and what's left afterwards
- sound effects and music on three channels
- saving to tape or disc with a loader

**Reinforced:** Z80 loops, tables, subroutines and 16-bit arithmetic. A reader from the Spectrum's assembly course knows these already. Everyone else meets them in the introduction.

**Game design:** control by temptation; a warning the player can use; making the aim visible, learned from a first player who missed it.

**Authoring work:** the introduction to the machine; Pattern Library entries for splitting the screen between modes and for redrawing a large character in parts.

**Would it be worth making if no later game existed?** Yes. It stands alone, and its main character only makes sense on a machine that draws slowly.

## Target and tools

- **Runtime hardware:** any CPC with a colour monitor. A joystick is optional.
- **Size:** the prototype is about 37 KB before packing and 20 KB after. The screen takes another 16 KB. One street fits a 64 KB machine comfortably. Five towns and a twin probably need loading in parts, and the Tuesday town must measure it.
- **Assembler:** Asm198x in its PasmoNext dialect.
- **Build:** the prototype replaces the machine's start-up ROM, which only works in an emulator. A tape and a disc image are needed before anything else.
- **Emulator:** Emu198x. The tape and disc loaders need the machine's own ROMs, so playing on the website depends on including those with the notice their owners ask for. That isn't settled yet.

## Graphics, sound and content

- **Look:** a toy town in bright flat colour, and a very large baby in a romper suit.
- **Reading the baby:** eyes first, then hands. It looks at what it wants before it moves.
- **Words:** two lines of forty characters. "There will be no bread tomorrow."
- **Sound:** a tram bell, a gurgle, a yawn, and a falling tune for every breakage. Nothing happy may play when something breaks, except on Saturday.
- **Accessibility:** the arm's warning has a sound. Sleepiness is a bar as well as a face.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes as each day is played.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | An empty street | The screen in memory | Capture matches the art |
| 2 | A tram you can drive | Keys, and a small moving picture | Scripted run reaches both ends |
| 3 | Words in sharper letters above | Changing mode part-way down | Steady picture on each model |
| 4 | A very large baby | Drawing in parts | All parts line up when it's still |
| 5 | It shuffles after the tram | A target and a step | It follows in both directions |
| 6 | An arm goes up, then comes down | Warning, blow, recovery | The arm lands where the tram was |
| 7 | A flat building | Keeping a clean copy of the street | The rest of the street is untouched |
| 8 | It gets bored, and the bell helps | Wants that rise and fall | Each want, reached and relieved |
| 9 | It gets sleepy, and there's a park | A long total behind short ones | It sleeps where it stands |
| 10 | A clock, your pay and a parent. **The first complete day.** | Winning, losing and scoring | Full afternoons, won and lost |
| 11 | Sounds and music | The sound chip | Audio capture of every event |
| 12 | A tape and a disc | A loader | Starts on each model from both |
| 13 | Tuesday to Friday | One new habit at a time; loading a town | Each day from start to end |
| 14 | Two babysitters | A second set of controls | Scripted run with both |
| 15 | Saturday, and the endings. **Fulfils the finished-game promise.** | The same rules with the aim taken away | Best and worst weeks |

## Verification and finishing

**Checked so far**, with scripted babysitters on a CPC 464:

| Babysitter | What happens | Pay, of 8 |
|---|---|---|
| Does nothing | Still awake at six | 0 |
| Only rings the bell | Still awake at six | 0 |
| Races up and down | Asleep on top of the town | 0 |
| Smashes everything | Sent home at 4:01 | 0 |
| Careful | Nap in the park by 4:42 | 8 |

Nothing lies between none and all, so the prototype doesn't yet show what an average player earns. A beginner who reacts late has to be added to the test before Tuesday is built.

**Each playtest asks:**
1. Does the player know that buildings matter before losing one?
2. Do they see the arm as a warning?
3. Do they ever let it catch the tram on purpose?
4. Does Saturday feel like a reward?

**What would change this design:** if players still smash everything, start on Saturday and make them pay for it on Monday. If the wobble looks like a fault, slow the baby down.

**Still to do:** make a tape and a disc, run it on a real CPC, and try a 664 and a 6128.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A town of your own | A new layout, and a new safe route to find | The street and its clean copy | In this game |
| A favourite toy | One vehicle it will follow anywhere, and cry for | Wants that rise and fall | In this game |
| Hiccups | A small jump you can't stop, wherever it's standing | Timers, warning and blow | In this game |
| Feeding time | A second thing to run out, before it can sleep | A long total behind short ones | In this game |
