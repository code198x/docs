# Full House — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Proposal for review, 16 December 2026. The owner chose the concept that day. One scene is built and waits for its first playtest, and the rest of this brief depends on the result. |
| **System / track** | Sega Master System / Z80 assembly (PasmoNext syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Target** | Master System, first or second model, 60 Hz or 50 Hz; one or two standard pads; a plain cartridge |
| **Implementation state** | [One-scene prototype](https://github.com/code198x/code-samples/pull/508) in code-samples under `sega-master-system/assembly/full-house/prototype/`. No lessons. |

## Experience and scope

You are a ghost, and a theatre is your home. Tonight's play is terrible. If it closes, they'll knock the building down, so you have to keep the show going without anyone seeing you.

**The one rule: the spotlight is where everyone's looking.** It follows whoever is speaking. In the dark you can go anywhere. In the light you need scenery in front of you. When nobody speaks, whoever works the spotlight gets bored and lets it wander across the stage.

- **Controls:**
  - The pad floats you around.
  - Button 1 holds things: it steadies a wall, pushes a moon or carries a sword.
  - Button 2 is a boo. It startles the nearest actor, and the light swings to them.
- **Two pulls:** The thing that needs fixing is nearly always beside the actor who's talking about it. You can wait for the light to move on, or boo somebody to move it.
- **What goes wrong:** The script sets up every fault. The wall wobbles while Maud admires how sturdy it is, and her last line is the deadline. The joke tells you what is about to break and when.
- **Both endings are funny:** Each fault has a line for success and a line for failure. If the wall falls, it stays down, and you've lost the best hiding place on the stage.
- **The score is the audience.** Sixteen people sit along the bottom of the screen. They clap when a scene comes off, and walk out one at a time when it doesn't. A ghost in plain sight costs one person after a quarter of a second, then another about every three-quarters of a second.
- **Failure and retry:** If every seat empties, the curtain comes down. The same night starts again at one press.

### The whole game

Six nights, each about two minutes long, with a new play each night:

| Night | Adds |
|---|---|
| 1 | The wall, the moon and the sword: the prototype's scene |
| 2 | A trapdoor that opens by itself, and a third actor |
| 3 | Scenery that moves, so your cover does too |
| 4 | A storm scene: lightning lights the whole stage for a moment |
| 5 | An understudy who doesn't know the play and follows the light |
| 6 | A critic in the front row, and everything at once |

- A good night sells more seats for the next. A bad one leaves gaps, and the theatre looks shabbier.
- **Two players:** a second ghost can join on the second pad. Both can be seen.
- **Finished-game promise:** six nights, one or two players, an ending for saving the theatre and one for losing it, and music and sound throughout.

### Left out

- Choosing nights, saving and difficulty settings. Six two-minute nights fit in one sitting.
- Scrolling. The stage is one screen, and the audience has to stay in view.
- Speech in the sound hardware. Each actor has a squeak of their own instead.

### Risks

- **The dark may be too safe.** The wandering light is the first answer. If hiding still doesn't matter, the dark patches get smaller in later nights.
- **Nobody may use the boo.** The prototype can be won without it. If playtesters ignore it, a later night needs a fault that can't be reached any other way.
- **Reading while dodging.** The jokes are in the words, and the action is above them. The lines are short, and the faults show without reading.
- **The second time through.** A script plays the same way each night. Each night needs two or three versions of its lines.

### Nearest games

**Outside Code198x**, from a web search on 16 December 2026 and each game's own page or listing. None has been played yet.

| Game | What it shares | How ours differs |
|---|---|---|
| [The Show Must Go On!](https://www.digipen.edu.sg/showcase/student-games/the-show-must-go-on) (DigiPen student game, 2017) | **The closest.** A stagehand stops a play being sabotaged while keeping out of the audience's sight, for up to four players. | Theirs calls itself a "stealth-brawler-platformer" with saboteurs to stop. Ours has no enemies or fighting. The light, the script and the scenery are the puzzle. |
| [StageHand](https://crudeoil.itch.io/stagehand) (Crude Oil, about 2023) | A stagehand keeps a show running, and stage light is the rule. | Their actors must stay in the light. Our ghost must stay out of it. |
| [Phantom](https://rawg.io/games/phantom-itch-phantomgame) (2019) | You are a ghost in a theatre. | Theirs wants revenge on the cast. Ours wants them to do well. |

*The Show Must Go On!* is close enough to play before this brief is agreed, and to credit if the game goes ahead. "Full House" is a common phrase; the search found no theatre game using it.

**Inside Code198x:**
- [Night Patrol](../../../sinclair-zx-spectrum/games/night-patrol/brief.md) is also about not being seen. There you cross a map past guards. Here one light follows a script, and you can steer it.
- Commedia, a held idea in the game catalogue, is about performing a play. Here nobody may know you exist.
- The Fifth Guest, chosen for the MSX the same day, is also about hiding. There you hide inside a crowd you gather. Here you hide behind things, from a light.

## Why this machine

The display keeps a two-byte entry for every tile on the screen. Two of its bits are this game's rules:

- **Which of two palettes the tile uses.** The light is the tiles set to the bright palette.
- **Whether the tile stands in front of the sprites.** Those tiles are the cover.

The program looks at the tiles under the ghost in its own copy of that map. If one is bright and not in front, the ghost has been seen. The picture and the rules can't disagree, because they are the same data.

Other uses of the machine:
- Two palettes of sixteen from 64 colours give a bright stage and a dark one. Both start bright, so changing one dims the house as the curtain goes up.
- Eight sprites fit on a line. Two actors, the ghost and a carried sword use exactly eight, so a third actor must stand apart from the others or be drawn as background.

Sources: Sega, *Software Reference Manual for the Sega Mark III Console*, display section; Charles MacDonald, [*SMS VDP Documentation*](https://www.smspower.org/uploads/Development/msvdp-20021112.txt), 2002.

## Learning and connections

**Introduced:**
- tiles, the tile map and two palettes
- tiles in front of sprites
- sprites, and characters built from several of them
- sending changes to the display while it isn't drawing
- a script: a list of cues the program works through, with branches
- a light that follows a target
- sound effects and short tunes on the sound chip
- a second player

**Reinforced:** Z80 loops, tables, subroutines and 16-bit arithmetic. A reader from the Spectrum's assembly course knows these already. Everyone else meets them in the machine's introduction.

**Game design:** setting up a joke so it's also a warning; failure that is worth watching; a score that is part of the scene.

**Authoring work:** the introduction to the machine, a Pattern Library entry for tile priority as cover, and one for a cue list.

## Target and tools

- **Runtime hardware:** a Master System of either model and one pad. The second pad is optional. The prototype uses 23 KB of a 32 KB cartridge. Six nights will probably need a larger one with bank switching, which the course must then teach.
- **Assembler:** Asm198x in its PasmoNext dialect.
- **Graphics:** the prototype converts its own art with a script. The course needs a Master System tile converter in Build198x, with flips, two palettes and duplicate tiles removed.
- **Emulator:** Emu198x. Building the prototype exposed a display fault in it, [fixed here](https://github.com/emu198x/sega-315-5124/pull/10).
- **On the website:** plays in the browser with no files to find.

## Graphics, sound and content

- **Look:** a children's picture-book stage. Bold outlines, flat colour, and scenery that is obviously painted board on strings.
- **Budgets in the prototype:** 309 background tiles and 126 sprite tiles, out of 448 that fit beside the tile map. New scenery for each night replaces the old; it can't be added to it.
- **Words:** two lines of thirty characters. Every joke has to fit.
- **Sound:** a squeak for each actor, effects for every fault, a gasp, applause, a fanfare, and music before the curtain.
- **Accessibility:** lit and dark differ in brightness as well as colour. Faults carry a blinking mark. The storm night needs a setting or a design without rapid flashes.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes after the playtest.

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
| 9 | The wall wobbles, and holding it stops it | Replacing a block of tiles | Fixed and failed runs |
| 10 | The script answers what happened | Branches in the cue list | Both lines appear |
| 11 | The moon and the sword | More faults from the same parts | Each fault, both ways |
| 12 | An audience that claps and leaves | A score drawn as people | Seats match scripted events |
| 13 | Boo | Moving the light on purpose | Light reaches the startled actor |
| 14 | Sounds and tunes | The sound chip | Audio capture of every event |
| 15 | A curtain, a verdict and another go. **The first complete night.** | Starting and ending | Full runs, won and lost |
| 16 | Six nights | Loading new scenery; larger cartridges | Each night from start to end |
| 17 | Two players | A second pad | Scripted run with both |
| 18 | The theatre's two endings. **Fulfils the finished-game promise.** | Carrying results between nights | Best and worst seasons |

## Verification and finishing

**Checked so far**, with scripted players on both models at 60 Hz and 50 Hz:

| Player | Audience left, of 16 |
|---|---|
| Stands still in the open | 0 |
| Fixes everything, ignores the light | 0 |
| Hides behind the tree throughout | 7 |
| Moves between cover and fixes everything | 14 at 60 Hz, 9 at 50 Hz |

So hiding pays, helping pays more, and ignoring the light loses. No run missed a frame. This doesn't show that it's fun.

**The first playtest asks:**
1. Does the player laugh?
2. Do they hide without being told to?
3. Do they use the boo?
4. Do they want another go?

**What would change this design:** if nobody laughs, stop. If they laugh but don't hide, change the light before building a second night. If they never boo, design a fault that needs it or remove the button.

**Still to do:** run it on a real console, play it with two people, and play *The Show Must Go On!*.
