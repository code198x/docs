# Course brief: Meet BBC BASIC

| | |
|---|---|
| **Status** | Agreed by the owner on 16 December 2026, including the two projects and ending on a small game. Both projects are [prototyped](#prototypes) and run on a Model B in Emu198x. Arcs 1 and 2 are drafted on the website's development server and wait for the owner and a first reader to try them. |
| **Kind** | The BBC BASIC track's opening course. It keeps an opening course's own length and pace, so it has three arcs and eighteen stages. |
| **Feeds** | *Fairway*, the golf game, which is agreed as the next step but has no brief yet. |
| **Assumes** | Nothing. A learner can start here with no programming. |
| **Models** | BBC Micro Model B, MOS 1.20, BASIC II, loading from tape. |
| **Theme** | None across the course. Each arc is a small project: a sign, a night train and a pub game. |
| **Checks** | In the browser, for a visitor with [three ROM files of their own](#checks). |

## The idea

**You can teach the BBC new words.** Define a procedure called `PROCtrain`, type its name at the prompt, and the machine does it. It works before the program has ever been run, as if the word had always been there.

That is the course's thread, and it is what this machine offers that the Spectrum and C64 can't. Their BASICs name a job by its line number. Here the learner gives it a name in stage 3, and every project after that is built from named jobs. Structure is how the learner works from the start, not a tidy-up at the end.

The course does not teach `GOTO`. It says once that other BASICs lean on it, so a magazine listing isn't a surprise.

## What it teaches

A learner who finishes can make, run, change, save and debug a small BBC BASIC program built from procedures. In detail:

- commands at the prompt, stored lines, `RUN`, `LIST`, `SAVE` and `CHAIN`;
- `MODE`, `COLOUR`, `CLS` and `PRINT TAB(x,y)`;
- `DEF PROC`, `ENDPROC` and `END`, parameters and `LOCAL`;
- `DEF FN`, on one line and on several;
- variables, integer variables such as `x%`, and `INPUT`;
- `FOR…NEXT`, `REPEAT…UNTIL` and `IF…THEN…ELSE`, with `AND` and `OR`;
- `RND(n)`, `DIV`, `MOD` and `INT`;
- `TIME`, and waiting without stopping the whole program for a fixed count;
- `INKEY(n)`, the keyboard queue, and emptying it;
- `SOUND`, for single notes and noise.

Shove's prototype also uses `STR$`, `LEN` and `SPC` to write its messages. The stages don't: each message is a plain `PRINT` with spaces on the end to rub out the one before.

**Left to the games that need them:** `MOVE`, `DRAW` and `PLOT`, and `SIN` and `COS` (Fairway); `VDU 23` characters, `GCOL` and negative `INKEY` (Tideline); MODE 7's colour codes, `ENVELOPE`, arrays and `DATA` (later, undecided).

## Levels

Estimates on the site's one-to-five scale, to be corrected by the trial before publishing.

| Level | Stages |
|---|---|
| 1 | 1, 2, 3, 4, 5, 6 |
| 2 | 7, 8, 10, 11, 13, 14, 18 |
| 3 | 9, 12, 15, 16, 17, and both practice challenges |

Hints are written with each stage. No supplied program uses anything the learner hasn't met: the engine and the carriages are drawn with plain `PRINT TAB` lines all through arc 2. The prototype's loop-driven `PROCblock` isn't used: it needs `SPC`, which no stage teaches, and a loop inside a loop.

## Arc 1: A word of your own (`a-word-of-your-own`)

The arc ends with a program that has taught the machine one new word, saved on tape and loaded back.

### 1. `say-something`: commands at the prompt

- **Idea:** type a command, press RETURN, and it happens at once. `MODE 1` clears the screen and allows four colours; `COLOUR 1` changes the next text to red.
- **Challenge:** at the prompt, print your name in red on a yellow screen.
- **Check:** MODE 1, with red text on a yellow background that fills the screen.
- **On the page:** there is no listing. The learner types straight into the BBC, and "Check" judges that machine as it stands. A mistake gets the BBC's own answer and can be put right: only the outcome counts.
- **Wrong solutions:** `COLOUR 130` without `CLS`, so only new text is on yellow; text and background the same colour; `MODE 1` last, which undoes the colours; `COLOR`; a name with no quotation marks.

### 2. `stored-lines`: a program

- **Idea:** a line with a number is kept, not done. `RUN` does the lines in number order. Counting in tens leaves room between them. A misspelt command gives `Mistake at line 20`, which says where to look. Typing a line again replaces it, its number alone deletes it, and `LIST` shows the program.
- **Challenge:** a supplied three-line sign has a misspelt command and is missing its middle line. Mend it.
- **Check:** the sign's lines appear in order and the program ends without an error.
- **Wrong solutions:** the new line numbered after the last; the spelling left.

### 3. `name-a-job`: a procedure

- **Idea:** `DEF PROCsign` starts a job, `ENDPROC` ends it, and `PROCsign` does it. Try it at the prompt before running anything. The name joins straight on to `PROC`, with no space, because BASIC takes the very next character as its start. The space after `DEF` is only for reading.
- **Sees early:** typing a word the machine doesn't know gives `No such FN/PROC`. Three lines later the same word works.
- **Challenge:** turn the sign into `PROCsign`, then write a program that shows it twice.
- **Check:** the sign appears twice, and typing `PROCsign` at the prompt shows it once more.
- **Wrong solutions:** a space before the name. `PROC sign` gives `Bad call`, and `DEF PROC sign` is stored without complaint but then `PROCsign` gives `No such FN/PROC`. Neither mentions the space, so the stage's hint must. Also no `END` before the `DEF`, so the program runs on into the procedure and stops with `No PROC`; the sign's lines copied twice, with no procedure.

### 4. `keep-it`: save and load

- **Idea:** `SAVE "SIGN"` records the program on tape. `CHAIN "SIGN"` loads and runs it. A tape name can't have a space in it.
- **Challenge:** save the sign, switch the machine off and on, and bring it back.
- **Check:** the program in memory after loading is the one that was saved.
- **On the page:** the learner types into the BBC, as in stage 1, and works a cassette recorder under the screen: Record, Play, Wind back, and a switch for the BBC itself. The save and the load are real, and take about ten seconds each.
- **The tape in view:** the page shows what is in the memory, what is on the tape and what the recorder is doing, with an arrow for the way the program is being copied. The recorder is as strict as a real one. Nothing is saved unless Record is down, and nothing is found unless the tape is wound back and playing. The page says which of those is wrong.
- **One simplification:** each save replaces what was on the tape, even if it wasn't wound back first.
- **Wrong solutions:** never saved; saved and never loaded; not switched off in between, or switched off too soon; Record not pressed; the tape not wound back, or not playing; a different name; `RUN` instead of loading; a name with no quotation marks.
- **Why it changed:** the owner found the first version hard to follow, because the page typed the lines and worked the tape itself. They also wanted to type into the BBC, which that version didn't check.
- **A space in the name** isn't an error. `SAVE "WET SIGN"` saves as `WET`, and `CHAIN "WET SIGN"` finds it.

## Arc 2: Night train (`night-train`)

A train stands on its rails, some windows lit and some dark. The learner chooses how many carriages it pulls, and no two runs light the same windows.

### 5. `a-place-on-the-screen`: `TAB`

- **Idea:** MODE 1 has 40 columns and 32 rows of text. `PRINT TAB(x,y)` goes to a place, counting from 0 at the top left. A space printed on a coloured background is a solid block.
- **Challenge:** a supplied engine has no cab. Add it from two blocks.
- **Check:** the cab's cells are red and the engine's others are unchanged.
- **Wrong solutions:** `x` and `y` swapped; the cab one column out.

### 6. `over-and-over`: `FOR…NEXT`

- **Idea:** `FOR n%=0 TO 39` repeats a job, with `n%` counting. The `%` means a whole number.
- **Challenge:** lay rails across the whole screen as `PROCrails`.
- **Check:** all 40 cells of the row hold a rail.
- **Wrong solutions:** starting at 1, so the first column is bare; running to 40, which spills on to the next row.

### 7. `a-word-with-numbers`: parameters

- **Idea:** `DEF PROCcarriage(x%,y%)` is a word that needs to be told where. `PROCcarriage(9,16)` draws one with its top left corner there.
- **Challenge:** a supplied `PROCcarriage` always draws in the same place. Make it take its place, then have the program draw two, side by side.
- **Check:** two whole carriages at the places given, and a third where the check asks for one at the prompt.
- **Wrong solutions:** the parameter named but the old number still used inside; a call with no numbers, which gives `Arguments`.

### 8. `how-many`: ask, then count

- **Idea:** `INPUT "How many carriages",carriages%` waits for an answer and keeps it. A loop can run to it, and work out each place: `1+8*n%`. Four carriages just fit: start one column further right, and the last one's edge spills on to the next row.
- **Challenge:** ask for a number from 1 to 4 and draw that many carriages behind the engine. `PROCcarriage` here is a plain one with no windows, so no loop hides inside it.
- **Check:** the program is run three times, with the answers 3, 1 and 4. Each gives that many carriages, evenly spaced.
- **Wrong solutions:** all the carriages in one place; one too many.

### 9. `keep-it-to-yourself`: `LOCAL`

- **Idea:** a procedure can have variables of its own. `LOCAL n%` keeps its `n%` apart from everyone else's.
- **Sees early:** the carriages gain windows, drawn by a loop that also counts with `n%`. Ask for three carriages and one appears. Nothing reports an error. The inner loop has changed the outer loop's count.
- **Challenge:** find which variable is shared, and give the procedure its own.
- **Check:** three carriages with three windows each.
- **Wrong solutions:** `LOCAL` in the main program, which BASIC refuses; more carriages asked for, to hide the fault.
- **Why it's here:** the learner meets the fault in a program they understand, and one word mends it.

![The finished night train: an engine and three carriages, some windows lit](prototype/train.png)

![The same program without the LOCAL line in PROCcarriage: one carriage, and no error](prototype/train-without-local.png)

### 10. `lit-or-dark`: chance and choice

- **Idea:** `RND(2)` is 1 or 2, chosen by the machine. `IF…THEN…ELSE` does one thing or the other.
- **Challenge:** light each window, or leave it dark, by chance.
- **Check:** over two trains of four carriages, every window is lit or dark, both happen, and neither a carriage nor a train is all one choice.
- **The first train is always the same.** A BBC Micro picks the same numbers in the same order each time it is switched on. The page says so, and has the learner run the program again for another train.
- **Wrong solutions:** one choice made for the whole train; `RND(2)=0`, which never happens.

## Arc 3: Shove (`shove`)

The course ends on a finished game for two players at one keyboard. Shove ha'penny is a traditional pub game: push a coin up a board and stop it between two lines. Here a bar grows and shrinks, a key press shoves the coin with that much force, and the coin slides, slows and stops. Beds score 1 to 5, a coin on a line scores nothing, and a coin off the end loses 5. Ten coins, five each, and the higher score wins.

Each game's board is polished a little differently, so the first coins are for finding out how far a shove goes. A machine that has just been switched on always picks the same first polish. Running the program again gives another board.

The owner played the prototype on 24 December 2026 and was happy with the speed of the bar and the length of the slide. The stages' programs are laid out differently, so their numbers were set to match those speeds: `INKEY(2)` for the bar, and `40/(end%-x%+4)` for the slide's wait.

The real game usually has nine beds, five coins a turn and a chalk mark for each coin that scores. The page says that Shove is a simpler game with rules of its own.

![A finished game of Shove: coins at rest on a yellow board](prototype/shove.png)

### 11. `slide-a-coin`: `REPEAT…UNTIL`

- **Idea:** `FOR` is for a known number of times. `REPEAT…UNTIL` goes on until something is true.
- **Challenge:** move a coin along its row until it reaches a given column. It leaves a trail; the next stage sees to that.
- **Check:** the coin reaches the column and the program stops.
- **Wrong solutions:** a test that skips past the column and never ends; stopping one short.

### 12. `take-your-time`: `TIME`

- **Idea:** `TIME` counts hundredths of a second. Waiting until it reaches a number sets a pace. Draw, wait, rub out, move.
- **Challenge:** make the coin slide without a trail, slowing as it comes to rest. Write the wait as `PROCwait(t%)`.
- **Check:** one coin on the row at the end, and the last steps take longer than the first.
- **Wrong solutions:** rubbing out the coin after it stops; rubbing out a line on the board and not putting it back.

### 13. `a-bar-that-moves`: a key, or no key

- **Idea:** `INKEY(2)` waits two hundredths of a second for a key. If none comes it gives -1, and the program gets on with something else. That is how a game keeps moving while it waits for you.
- **Challenge:** a supplied bar only grows when a key is pressed, because it uses `GET`. Make it move by itself and stop on a key.
- **Check:** with no key, the bar keeps moving both ways; a key stops it where it is.
- **Wrong solutions:** `GET` left in; the bar running off the screen because it never turns back.

### 14. `the-queue`: a key pressed too soon

- **Idea:** keys wait in a queue until the program asks for them. `*FX 15,1` empties it. A line that starts with `*` is a message to the machine's operating system, not to BASIC.
- **Sees early:** press the key twice on one turn, and the other player's coin goes off without them.
- **Challenge:** make each turn wait for a fresh press.
- **Check:** a key pressed during a slide doesn't shove the next coin.
- **Wrong solutions:** emptying the queue after the bar instead of before it; a longer wait, which only makes it less likely.

### 15. `how-far`: a function

- **Idea:** a procedure does something; a function answers a question. `DEF FNdistance(power%)` gives back how far. Try it at the prompt: `PRINT FNdistance(20)`.
- **Challenge:** twice the force should carry a coin four times as far. Write `FNdistance`, using the board's `polish`.
- **Check:** the answers for several forces and a second polish, and a coin that stops there.
- **Wrong solutions:** distance that grows evenly with force; a procedure used where an answer is wanted.

### 16. `which-bed`: working out a score

- **Idea:** beds are five columns apart, so `DIV` says which bed and `MOD` says whether the coin is on a line. A function can take several lines and give its answer with `=`.
- **Challenge:** write `FNscore(x%)`: 1 to 5 in a bed, 0 on a line or short, -5 off the end.
- **Check:** the score for every column from 2 to 45.
- **Wrong solutions:** one bed out; a line scored as a bed; the end of the board left out.

### 17. `ten-coins`: a whole game

- **Idea:** the main program is now a dozen short lines that read like the rules. `turn% MOD 2` says whose go it is.
- **Challenge:** play ten coins, keep both scores and announce the winner.
- **Check:** three games: a win for each player and a draw. The check doesn't play them on the bar. It puts a `PROCshove` of its own in front of the learner's, and BASIC uses the first one it finds, so it can deal the scores.
- **Wrong solutions:** one player taking every turn; the scores swapped.

### 18. `knock-and-clatter`: sound

- **Idea:** `SOUND channel,loudness,pitch,length`. Channels 1 to 3 play notes, and channel 0 makes noise. Loudness counts down: -15 is loud and 0 is silent.
- **Challenge:** a note that is higher for a better bed, a low one for a line, and a clatter off the end.
- **Check:** which channel sounded, and that the notes rise with the beds. A learner who can't hear it has the same news in words on the screen.
- **Wrong solutions:** a positive loudness, which asks for an envelope; the same note for every bed.

The finished game is complete here.

## Practice challenges

Two, both optional. The first starts from an empty program, and the second from the finished game.

1. **`a-picture-of-your-own`, after arc 2:** draw a scene from one procedure with at least two parameters, used at least three times. The procedure is called `PROCshape(x%,y%)`, so that the check can type it at the prompt in two places and look for the same shape in the picture.
2. **`against-the-board`, after arc 3:** a game for one player. Reach 15 in as few coins as possible, on a board whose polish changes each game. The program ends by saying how many coins it took, such as `9 coins`. One of the check's games needs more coins than the board has rows.

## Make it yours

| Idea | What it adds to play | Uses |
|---|---|---|
| Every bed once | Each player needs a coin in all five beds, so no single bed is always the right aim | `FNscore`, and a variable for each bed and player |
| A shorter board | The two end beds go, and the bar moves faster | Numbers already in the program |
| Best of three | A close match has a decider | `REPEAT…UNTIL` round the whole game |
| A computer player | Someone to play alone. It aims well on some turns and badly on others | `RND`, `FNdistance` |

## Checks

The [course specification](../../../../specifications/course.md#opening-modules) asks for stages that the learner's browser checks. The website can do this for the BBC Micro. Two trial stages are on the development server's stage preview page, and the owner tried them on 16 December 2026. Every stage uses it now.

**What a stage does.** A BBC Micro sits beside the listing, and the two hold one program. A line typed on the BBC appears in the listing, and a change to the listing goes into the BBC's memory once the learner stops typing. That way what they type on the screen counts, and `LIST`, retyping a line and deleting one by its number all do something useful, while a long program can still be read and edited as ordinary text. "Run" stops whatever is going and types `RUN`. "Check" runs the program on a second BBC, out of sight, and leaves the learner's alone. The machine stays on throughout; "Start again" gives a new one. Two stages from this brief are built: a simple version of 3, `name-a-job`, and 9, `keep-it-to-yourself`. On 16 December 2026 the first verdict took just over a second in Chromium on the owner's Mac, including starting the machine, and later ones under a second. A phone hasn't been timed.

| What a check can read | Where it comes from |
|---|---|
| The text on the screen, and the colours of each character | The screen's memory and the machine's own character shapes |
| BASIC's variables | BASIC's own lists of them |
| Whether the program has stopped, the error and its line | BASIC's record of the last error |
| The notes being played | The operating system's sound workspace |

A check can also answer `INPUT`, run the program again with other answers, hold keys down, look at the screen while the program runs, and type a command at the prompt once the program has ended. It can put lines of its own, numbered below 10, in front of the learner's program. In stages 1 and 4 there is no listing: the check is given a copy of the learner's own machine, with a note of each line typed and the error it gave. Before the program runs, the page points out a space after `PROC` or `FN`.

**These addresses belong to MOS 1.20 and BASIC II.** The page knows its files by their contents and refuses any other version, rather than marking a good program wrong.

**A third file draws the text.** A BBC starts in `MODE 7`, where the SAA5050 teletext chip draws the characters from shapes of its own. Without that file the program runs but its text can't be seen, so a stage asks for all three.

**Tests.** Every stage's right and wrong answers run on the real ROMs. CI can't hold those, so it skips them. Run them locally before publishing a BBC lesson.

**The limit is the ROMs, not the checking.** We have found no permission to supply MOS 1.20 or BASIC II, and no public record of who holds their copyright now. The SAA5050's characters came from Mullard, the chip's maker, so permission from whoever holds Acorn's rights may not cover them. We haven't looked into who owns them. A visitor must add their own files before any check can run, and they would do that once per browser. Anyone without them can read the course but not check their work.

**Still write each stage with a clear finish that a learner can judge by eye.** Someone without the ROM files has no other way to tell.

The lessons must also work for someone with no ROM files. Each stage therefore shows its program, its result and, where timing matters, a recording.

## Prototypes

Both were built with `build198x basic` 0.7.0 and loaded from tape on 16 December 2026, in Emu198x 0.56.0 as a Model B with MOS 1.20 and BASIC II.

| Program | Size | What was seen |
|---|---|---|
| [Night train](prototype/train.bas) | 37 lines, 696 bytes | Draws as intended. Without the `LOCAL` line in `PROCcarriage` it draws one carriage, with no error. |
| [Shove](prototype/shove.bas) | 92 lines, 1,857 bytes | A whole game plays to a result, and the scores match the coins. Before `*FX 15,1` was added, a key pressed early shoved the next player's coin. |

MODE 1 leaves 8,702 bytes for a program and its variables, so both have plenty of room.

These claims in the stages were also tried on the same machine: calling a procedure before any `RUN`, `No such FN/PROC`, `No PROC`, `Mistake at line`, `Arguments`, `INKEY(50)` giving -1 after half a second, `TIME`, `Not LOCAL`, a loop to 40 spilling on to the next row, and parameters being local without saying so. `MODE` inside a procedure gives `Bad MODE`, so every program sets its mode first.

**The scoring was changed by a simulation.** With no penalty, aiming for bed 5 was best or nearly best for everyone, which leaves nothing to decide. Losing 5 for going off the end makes the best bed depend on the player: bed 3 for an unsteady hand, 4 for a fair one, 5 for an expert.

## Still to check

- **The owner hasn't listened to the sound.** The stage pages have none, so stage 18 has a recording with sound. The pitches in it were measured, and are the ones the program asks for.
- **The course with a learner.** Its stages and checks run on the real ROMs, but nobody new to programming has tried them.
- **The getting-started page** is on the development server beside the course. When the course is published, move it to `/systems/bbc-micro/getting-started/`.

## Distinct from

- **Meet BASIC** (Spectrum) has a title card, a postcard, the dice game Bust and a walker. No project here repeats one.
- **Skyline**, the C64's retained plan, builds towers with lit windows from screen memory. The night train also lights windows, but its subject is named jobs with parameters.
- **Fairway** is also aim and commit. Shove has one dimension, one choice and no scenery. It stands as a small game without Fairway, and gives a golfer nothing they need beyond procedures and functions.
