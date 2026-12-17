# Wet Cement — Brief

Format: [Game brief](../../../../specifications/brief.md)

| | |
|---|---|
| **Status** | Agreed for now, 17 December 2026, after the owner played the one-screen prototype. The five jobs and the stage outline below are the plan. Any of it may change or be dropped once it's been played. |
| **System / track** | Atari ST / 68000 assembly (vasm syntax) |
| **Position** | The machine's first game. A short introduction to the machine comes before it and needs its own brief. |
| **Assumes** | The introduction to the machine. No earlier game. |
| **Target** | 520ST or later, 512 KB, a colour monitor, 50 Hz or 60 Hz; the mouse; one floppy disk |
| **Implementation state** | [One-screen prototype](https://github.com/code198x/code-samples/tree/main/atari-st/assembly/wet-cement/prototype) in code-samples. No lessons. |

## Experience and scope

You've just laid a perfect square of cement in the middle of town. Keep it perfect until it sets.

**The one rule: whatever is there when it sets stays for good.** Dark cement is wet and takes a mark. Pale cement has set, and nothing can change it, including you.

- **Controls:**
  - Hold the button and rub to smooth a mark away. That patch is wet again.
  - Click on people to turn them back, on pigeons to scare them and on a ball to move it.
  - The dog follows your hand when you rub, so you can lead it away.
- **Two pulls:** While you mend one corner, nobody is guarding the others. Every mend also restarts the clock on that patch.
- **What goes wrong:** Each visitor has a reason to cross. Nobody is being unkind. The child wants the ball, the man is reading his paper, and the dog thinks this is a game.
- **Failure and retry:** A job that doesn't reach its target can be done again at one press. The slab you left behind still goes on show.

### The whole game

Five jobs. Each adds one new thing to think about:

| Job | Adds |
|---|---|
| 1. A garden path | Rubbing, and a cat. Long and thin, so you can't see both ends at once without moving your hand. |
| 2. A playground | A child and a ball. Move the ball and the child goes with it. |
| 3. The seafront | Wind. Leaves and hats blow across, and you can't talk a hat out of it. |
| 4. The film star's doorstep | One mark that you want. Let the star through to leave two handprints in exactly the right place, and keep the fans off. |
| 5. The town square | Everybody, and the mayor's opening. The prototype's scene. |

**The ending is a gallery.** All five slabs are on the wall, exactly as you left them, with titles. A spoiled one is called "Untitled, with Pigeon", and somebody is admiring it. Doing well shows you a blank wall and five puzzled critics.

- **Session:** about two minutes a job, so ten to fifteen minutes to the end. This is an estimate.
- **Finished-game promise:** five jobs, the gallery, and music and sound throughout.

### Left out

- **Signs, cones and barriers.** They would be an easy fix for the problem the game is about, and another game already uses them (see below).
- A second player. There is one mouse.
- The monochrome monitor. It has a different picture and would need its own art. The game should say so politely instead of showing nonsense.
- Saving, difficulty settings and choosing a job.

### Risks

- **Rubbing may become a chore.** The prototype's main question. The owner found the game "perfectly fine", which isn't yet a yes. The sound and the smear have to feel good by themselves.
- **The last half-minute has little to decide.** In the prototype, leaving late marks alone scores about the same as mending them. Either late marks must cost more, or the wait must get shorter.
- **It slows down when it's busy.** The worst round missed about a tenth of its frames while rubbing. This has to be fixed before a second job is built, because every later job is busier.
- **The blank wall may feel like a poor reward.** If playtesters spoil slabs on purpose to see the titles, that's fine, but doing well needs its own joke.

### Nearest games

**Outside Code198x**, from web searches on 17 December 2026 and each game's own page. None has been played. No game about guarding cement turned up.

| Game | What it shares | How ours differs |
|---|---|---|
| [!CAUTION! WET FLOOR](https://neltile.itch.io/caution-wet-floor) (Mini Jam 180, 2025) | **The closest.** You clean up after people and steer them round wet floor. | There you are a janitor keeping a stream of guests happy, with signs and a sponge. Here the surface is finished once, marks become permanent, and mending restarts the clock. |
| [Clean Sweep](https://parthvadia.itch.io/clean-sweep) (2024) | You clean up footprints as they're made. | There you follow one robber and hide from guards. |

**Inside Code198x:** no other game has you guard something that gets safer by itself. Flock, the Amiga herding game, also has you turn creatures aside. There you bring them somewhere; here you send them away.

## Why this machine

The ST has no hardware sprites, and its processor draws everything in the picture. That is usually a cost. Here it helps:

- **A footprint is drawn once and stays.** It becomes part of the picture, and costs nothing from then on.
- **Only moving things need redrawing,** so most of the screen never changes.
- **The mouse comes with the machine,** and rubbing is what a hand does.
- **Sixteen colours at 320 by 200** leave room for the cement's own shades, so you can see how dry each patch is.

Source: Abacus Software, *Atari ST Internals*, 1986, on the low-resolution screen.

## Learning and connections

**Introduced:**
- the screen's layout in memory, and drawing straight into it
- saving what's behind a moving picture and putting it back
- reading the mouse
- a grid of small clocks, one for each patch
- people who follow a timetable and can be turned back
- drawing order, so nearer things cover farther ones
- sound effects and music on three channels
- starting from a floppy disk

**Reinforced:** loops, tables, subroutines and bit patterns, for anyone who knows another 68000 machine. Everyone else meets them in the introduction.

**Game design:** a repair that costs time; a threat with a reason; showing a hidden clock through colour.

**Authoring work:** the introduction to the machine; Pattern Library entries for saving and restoring a background, and for a grid of timers.

**Would it be worth making if no later game existed?** Yes. It stands alone, and it uses the ST's lack of sprites rather than working round it.

## Target and tools

- **Runtime hardware:** an ST with a colour monitor, a mouse and a floppy drive.
- **Size:** the prototype is about 140 KB, nearly all of it pictures. Five jobs need about half a megabyte of art if each is stored whole, so pictures must load from disk between jobs or be packed. The second job has to settle this.
- **Assembler:** Asm198x in its vasm dialect. The prototype works round [a gap in it](https://github.com/asm198x/asm198x/issues/1265).
- **Graphics:** the prototype converts its own art with a script. The course needs an ST picture converter in Build198x.
- **Emulator:** Emu198x, with the free [EmuTOS](https://emutos.sourceforge.io) start-up ROM, so visitors need no files. The website's player doesn't include the ST yet.

## Graphics, sound and content

- **Look:** a sunny town seen from slightly above, in flat colour with dark outlines.
- **The cement:** wet, drying and set must differ in brightness, not only in colour.
- **Faces:** small and simple, and drawn with care at this size. Check them for likeness to old caricatures; one early face was redrawn for that reason.
- **Words:** one line of about forty characters. "Oh! Sorry. I'll go back..."
- **Sound:** the rub is the most important sound in the game. Then footsteps on wet cement, a bark, pigeons, the town clock and a fanfare.
- **Accessibility:** every visitor has a sound before they reach the edge. Hold-to-rub needs a click-once alternative for people who can't hold a button down.
- **Provenance:** all words, art, sound and code are original.

## Runnable development sequence

A first outline. It changes as each job is played.

| Stage | Playable or inspectable result | New idea | How to check it |
|---|---|---|---|
| 1 | The town square | Putting a picture in screen memory | Capture matches the art |
| 2 | A hand that follows the mouse | Saving and restoring the background | No trail at any edge |
| 3 | The hand leaves prints | Drawing something that stays | Prints survive the hand passing over them |
| 4 | Rubbing takes them out again | Copying clean picture back | The patch matches the original exactly |
| 5 | The cement gets paler, then sets | A clock for each patch | Wet, drying and set: three results |
| 6 | Rubbing makes it wet again | A repair with a cost | The clock restarts |
| 7 | Somebody walks across | Frames, steps and footprints | Prints match the route |
| 8 | Click, and they go back | Finding what the mouse is over | Each visitor, at each edge |
| 9 | Several people at once | Drawing from back to front | No stray pixels after a full round |
| 10 | The child, the pigeons and the dog | One odd habit each | Each habit, set off and prevented |
| 11 | A target, a crowd and a verdict. **The first complete job.** | Starting, ending and scoring | Full rounds, won and lost |
| 12 | Sounds and music | The sound chip | Audio capture of every event |
| 13 | It keeps up when it's busy | Measuring, then drawing less | Missed frames in the worst round |
| 14 | The other four jobs | Loading a new picture; one new rule at a time | Each job from start to end |
| 15 | The gallery. **Fulfils the finished-game promise.** | Keeping the slabs you made | Spoiled and perfect slabs both appear |

## Verification and finishing

**Checked so far**, with scripted players at about a person's speed. A job needs 90% of the cement unmarked:

| Player | Perfect at the end, five rounds |
|---|---|
| Does nothing | 21% to 29% |
| Only turns people back | 73% to 80% |
| Only rubs out marks | 35% to 51% |
| Does both | 89% to 95% |
| Does both, slowly | 83% to 92% |

So neither job is enough by itself. Five rounds each shows the order, not exact odds. The disk starts on a 520ST and a 1040ST, European and American, with EmuTOS.

**Each playtest asks:**
1. Does rubbing feel good, or like work?
2. Does the player notice that pale means safe?
3. Do they ever choose to leave a mark?
4. Do they laugh at the modern art?

**What would change this design:** if rubbing is a chore after two jobs, make each rub cover more and the game shorter. If nobody reads the colours, show a patch setting with a sound.

**Still to do:** run it on a real ST and on Atari's own TOS, fix the slowdown, and build the film star's doorstep early, because it turns the rule round.

## Make it yours

| Idea | What it adds to play | Techniques it uses | Where a missing technique is taught |
|---|---|---|---|
| A visitor of your own | One more reason to cross | Timetables and habits | In this game |
| Rain | Patches get wetter by themselves | The grid of clocks | In this game |
| Sign your name | The one mark you want, drawn by hand | Drawing something that stays | In this game |
| Be the pigeon | Leave as many prints as you can before it sets | The same rules, the other way round | In this game |
