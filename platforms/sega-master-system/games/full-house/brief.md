# Full House — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed, 17 December 2026, replacing the version agreed the day before. The owner approved the new premise after playing one scene. The six nights and the stage outline below are the plan; each night is settled as it's built and played. |
| **System / track** | Sega Master System / Z80 assembly (PasmoNext syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Target** | Master System, first or second model, 60 Hz or 50 Hz; one or two standard pads; a plain cartridge |
| **Implementation state** | [One-scene prototype](https://github.com/code198x/code-samples/pull/514) in code-samples under `sega-master-system/assembly/full-house/prototype/`. No lessons. |

## Experience and scope

A play needs a ghost, and you've been given the part. You are a real ghost. Don't tell anybody.

**The one rule: the spotlight is where everyone's looking.** It follows whoever is speaking. Be in it when the play calls for a ghost. The rest of the time, keep out of it or get behind some scenery.

- **Controls:**
  - The pad floats you around.
  - Button 1, held, drops you to the floor in a pair of boots. People have feet.
  - Button 2 is a boo. On cue, it gives the house a big thrill the first time and a small one after that. Between cues, it startles an actor and the light swings to them.
- **Two pulls:** On cue, flying thrills the house, and flying higher thrills it more. It also makes people wonder where the wires are. Boots calm them down and thrill nobody. You have to keep choosing between the two.
- **Getting there and getting away:** A lamp hangs above your next spot, red for wait and green for go. You cross the stage in the dark to reach it. You have two seconds to leave when the scene ends.
- **The score is the audience.** Sixteen seats run along the bottom of the screen, and half are empty at the start. Thrills bring people in. Question marks show who is wondering, and after the fourth, somebody runs.
- **Both endings are funny:** Each appearance has a line for when you turned up and a line for when you didn't. "Any minute now. It's a very shy ghost."
- **Failure and retry:** Missing a cue costs two people. If every seat empties, the curtain comes down. The same night starts again at one press.

### The whole game

Six nights, each about two minutes long, with a new play each night. Only the first is built:

| Night | Adds |
|---|---|
| 1 | Four appearances, the last in front of the moon: the prototype's scene |
| 2 | Different people in the seats: some love flying, some wonder sooner, some can't bear a boo |
| 3 | Scenery that moves, so your cover does too, and a trapdoor to arrive by |
| 4 | A storm scene: lightning lights the whole stage for a moment |
| 5 | The actor you replaced comes back, in an identical sheet |
| 6 | A critic in the front row who has seen every trick, and everything at once |

- A good night sells more seats for the next. A bad one leaves gaps, and the theatre looks shabbier.
- **Two players:** a second ghost shares the part on the second pad. The play only has one ghost, so never be seen together. This hasn't been tried.
- **Finished-game promise:** six nights, one or two players, an ending for a hit and one for being found out, and music and sound throughout.

### Left out

- Choosing nights, saving and difficulty settings. Six two-minute nights fit in one sitting.
- Scrolling. The stage is one screen, and the audience has to stay in view.
- Speech in the sound hardware. Each actor has a squeak of their own instead.
- Fixing things that go wrong in the play. That was the first version, and it belongs to another game.

### Risks

- **It may be too hard at first.** The first player found it hard. The first night now gives more time, and boots blink under the ghost when it should land. A new player has to confirm that's enough.
- **Reading while flying.** The jokes are in the words, and the action is above them. The lines are short, and the lamp and question marks work without reading.
- **Cues may become a routine.** Up, down and up again could get dull over six nights. Each night has to change who is watching or what the stage does.
- **The second time through.** A script plays the same way each night. Each night needs two or three versions of its lines.

### Nearest games

**Outside Code198x**, from web searches on 16 and 17 December 2026 and each game's own page or listing. None has been played. Eight searches found no game in which a real ghost plays a ghost. Searches like these miss small games, so look again before the game is finished.

| Game | What it shares | How ours differs |
|---|---|---|
| [The Show Must Go On!](https://www.digipen.edu.sg/showcase/student-games/the-show-must-go-on) (DigiPen student game, 2017) | A theatre, and keeping out of the audience's sight | There you are a stagehand who stops a play being sabotaged. Here nothing needs saving, you're in the play, and being seen is the point. |
| [StageHand](https://crudeoil.itch.io/stagehand) (Crude Oil, about 2023) | A stage, and light as the rule | You keep actors in the light there. Here you step in and out of it yourself. |
| [Phantom](https://phantomgame.itch.io/phantom) (2019) | You are a ghost in a theatre | Theirs wants revenge on the cast. Ours wants applause. |
| [Haunting Starring Polterguy](https://en.wikipedia.org/wiki/Haunting_(video_game)) (Mega Drive, 1993) | You are a ghost who frightens people | There you drive a family out of a house. Here frightened people leaving is how you lose. |

**Why the first version was dropped.** It was agreed on 16 December 2026: a ghost secretly fixed a terrible play while hiding from the audience. That was *The Show Must Go On!*'s premise with a different hero, so the story, the aim and the main decision were replaced. "Full House" is a common phrase; the search found no theatre game using it.

**Inside Code198x:**
- [Night Patrol](../../../sinclair-zx-spectrum/games/night-patrol/brief.md) is about not being seen. There you cross a map past guards. Here you hide only until your cue.
- Commedia, a held idea in the game catalogue, is also about performing a play. There the performances are battles. Here the danger is being too good.
- [The Fifth Guest](../../../msx/games/the-fifth-guest/brief.md) is about hiding inside a crowd you gather. Here the crowd is watching you.
- [The Last Biscuit](../../../commodore-vic-20/games/the-last-biscuit/brief.md) shares an idea: there, too, eyes go to whoever is speaking. There, steering them is the whole game and being seen loses. Here the light mostly follows a script, and being seen at the right moment wins. Keep it that way in later nights.

## Why this machine

The display keeps a two-byte entry for every tile on the screen. Two of its bits are this game's rules:

- **Which of two palettes the tile uses.** The light is the tiles set to the bright palette.
- **Whether the tile stands in front of the sprites.** Those tiles are the cover.

The program looks at the tiles under the ghost in its own copy of that map. If one is bright and not in front, the house can see the ghost. The picture and the rules can't disagree, because they are the same data.

Other uses of the machine:
- Two palettes of sixteen from 64 colours give a bright stage and a dark one. Both start bright, so changing one dims the house as the curtain goes up.
- Eight sprites fit on a line. Two actors, the ghost and the mark on the floor use exactly eight, so a third actor must stand apart from the others or be drawn as background.

Sources: Sega, *Software Reference Manual for the Sega Mark III Console*, display section; Charles MacDonald, [*SMS VDP Documentation*](https://www.smspower.org/uploads/Development/msvdp-20021112.txt), 2002.

## Learning and connections

**Introduced:**
- tiles, the tile map and two palettes
- tiles in front of sprites
- sprites, and characters built from several of them
- sending changes to the display while it isn't drawing
- a script: a list of cues the program works through, with branches
- a light that follows a target
- two running totals that pull against each other, drawn as people and question marks
- sound effects and short tunes on the sound chip
- a second player

**Reinforced:** Z80 loops, tables, subroutines and 16-bit arithmetic. A reader from the Spectrum's assembly course knows these already. Everyone else meets them in the machine's introduction.

**Game design:** a reward and a risk on the same control; warnings that show what to do next; failure that is worth watching; a score that is part of the scene.

**Authoring work:** the introduction to the machine, a Pattern Library entry for tile priority as cover, and one for a cue list.

## Target and tools

- **Runtime hardware:** a Master System of either model and one pad. The second pad is optional. The prototype uses 21 KB of a 32 KB cartridge. Six nights will probably need a larger one with bank switching, which the course must then teach.
- **Assembler:** Asm198x in its PasmoNext dialect.
- **Graphics:** the prototype converts its own art with a script. The course needs a Master System tile converter in Build198x, with flips, two palettes and duplicate tiles removed.
- **Emulator:** Emu198x. Building the prototype exposed a display fault in it, [fixed here](https://github.com/emu198x/sega-315-5124/pull/10).
- **On the website:** plays in the browser with no files to find.

## Graphics, sound and content

- **Look:** a children's picture-book stage. Bold outlines, flat colour, and scenery that is obviously painted board on strings.
- **Budgets in the prototype:** 254 background tiles and 134 sprite tiles, out of 448 that fit beside the tile map. New scenery for each night replaces the old; it can't be added to it.
- **Words:** two lines of thirty characters. Every joke has to fit.
- **Sound:** a squeak for each actor, a phrase for each cue, a gasp, applause, a fanfare, and music before the curtain.
- **Accessibility:** lit and dark differ in brightness as well as colour. The cue lamp blinks while it is red, and turns steady as well as green. Boots blink when it is time to land. The storm night needs a setting or a design without rapid flashes.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes as each night is played.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | An empty stage | Tiles and the tile map | Capture matches the art |
| 2 | The stage in the dark, with a fixed pool of light | The palette bit | Capture shows both palettes |
| 3 | A ghost floats over it | Sprites and the pad | Scripted run reaches every edge |
| 4 | The ghost goes behind the scenery | The priority bit | Captures in front and behind |
| 5 | The ghost turns white when seen | Reading the map under a sprite | Lit and covered, lit and bare, dark: three results |
| 6 | The light moves | Changing only the tiles that change | No missed frames at full speed |
| 7 | An actor walks and speaks, and the light follows | Characters from several sprites; text | Capture of each pose |
| 8 | The actor performs a whole speech | A list of cues | Cues run in order |
| 9 | A lamp shows where to be, and turns green | Cues that switch a rule on and off | Seen on cue, seen off cue, not seen: three results |
| 10 | The script answers what happened | Branches in the cue list | Both lines appear |
| 11 | An audience that comes in and runs away | A score drawn as people | Seats match scripted events |
| 12 | Flying thrills them, and makes them wonder | Two totals from one height | Question marks match the total |
| 13 | Boots, and a boo | Trading a reward for safety | Boots clear the question marks; a second boo counts for less |
| 14 | Sounds and tunes | The sound chip | Audio capture of every event |
| 15 | A curtain, a verdict and another go. **The first complete night.** | Starting and ending | Full runs, won and lost |
| 16 | Six nights, and different people in the seats | Loading new scenery; larger cartridges | Each night from start to end |
| 17 | Two players | A second pad | Scripted run with both |
| 18 | The two endings. **Fulfils the finished-game promise.** | Carrying results between nights | Best and worst seasons |

## Verification and finishing

**Checked so far**, with scripted players. The house starts with 8 of its 16 seats filled:

| Player | Seats filled at the end |
|---|---|
| Never turns up | 0 |
| Flies without a break | 4 |
| Wears boots for every cue | 8 |
| Beginner: notices late, hides late, often forgets the boots | 12, or 13 at 50 Hz |
| Knows the rules but reacts slowly | 14 |
| Plays well | 16 |

Playing safe keeps the house you have, showing off loses it, and only judging the two fills it. No run missed a frame. The prototype's README says which models each player ran on.

One person has played it. They found that it worked and was hard, and it was made easier afterwards.

**Each playtest asks:**
1. Does the player laugh?
2. Do they work out the boots without being told?
3. Which trips them up: reaching the spot, noticing the question marks, or getting away?
4. Do they want another go?

**What would change this design:** if nobody laughs, stop. If players stay in boots, make flying pay more. If they never land, make the warning plainer before adding a second night.

**Still to do:** run it on a real console, watch a new player try the easier version, and try two ghosts sharing the part.
