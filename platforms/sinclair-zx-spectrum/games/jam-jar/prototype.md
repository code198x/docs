**Status: chosen as the first Sinclair BASIC game.** The owner played the second prototype natively on 7 December 2026 and judged that it "plays well enough". Hoard, the agreed first game, was then [prototyped](../hoard/prototype.md) to the same standard and judged by the owner not to be a good game: "Jam Jar is better." Decision 5 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md) records the change. Jam Jar still needs its brief and a design stress pass.# Jam Jar prototype record

**Status: candidate, not in the agreed lineup.** The owner played the second prototype natively on 7 December 2026 and judged that it "plays well enough". Jam Jar was chosen that day as the first game after the [fresh Meet BASIC proposal](../../basic/meet-basic-fresh.md), but the [agreed lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md) makes Hoard the first Sinclair BASIC game (decision 3). Jam Jar has no brief. Its place, if any, needs the owner's decision and an amended plan.

## The game

A hot summer night: the player's little sister can't sleep because she is scared of the dark. The player fills a jam jar with firefly light before night falls; they will let the fireflies go in the morning. Fireflies drift at random and glow green, then bright yellow, then flashing, before they go out. Brighter fireflies give more light (1, 3 or 5), so the brightest is the one about to go out. The jar beside the garden fills towards a target, and the sky darkens in six steps as the sun sets. A full jar ends the night with her asleep and raises the next night's target; a short one repeats the night.

It recovers ideas from [Jarful](../jarful/brief.md), superseded on 4 December 2026: a summer night, fireflies, a glowing jar, a nightly target and the sky as the clock. It differs in track (Sinclair BASIC rather than assembly), in having no moths, bats or banking, in its story, and in its central decision, which is which firefly to go for next.

## Versions

| Version | Change | Found by |
|---|---|---|
| 1 | Five fireflies served one per main-loop pass in rotation; 90-second evening as a number; score only. | Platform-fit measurement (below). |
| 1a | `PAUSE 0` replaced by an `INKEY$` loop: `PAUSE 0` returned at once after any earlier key press, so the next evening began before the score could be read. Glow lifetimes cut from 25–44 to 8–13 firefly services. Clock updated every third round; cheaper bounds; drift on half of each firefly's turns. | Scripted play and screenshots in Emu198x. |
| 2 | The story screen, the jar gauge with a target, the darkening sky, and nights. | The owner's native play of 1a: no reason to catch, an unconvincing countdown and no target. |
| 2a | End-of-night messages shortened so they no longer overran the jar and wrapped. | Scripted play and screenshots. |
| 2b | Targets 14 + 6 × night (20, 26, 32…); glows shorten from night 3 and again from night 5. | The owner's native play of 2a scored 36 against a target of 12. |

## Evidence

Builds used `build198x basic` for the 48K Spectrum. Scripted runs used a headless release build of `emu198x-spectrum` through its MCP interface, from Emu198x commit `ab0d94edd` (its working tree had uncommitted changes in unrelated ZX81 and CPC crates), loading through the 48K ROM from tape with no injected state. Native play used a windowed release build of the same commit, with tape autoload and turbo loading.

- **Pace, measured.** With five fireflies served in rotation and the player stepping every pass, version 1a ran at 14.1 frames a pass (about 3.5 jar steps a second); version 1 at 16.0. Updating every firefly every pass costs about 25 frames for three fireflies, so rotation is required. Earlier readings that started timing before the tape had finished loading were discarded.
- **Scripted play of version 2a.** The story screen, a mid-night garden with the jar a third full and a flashing firefly, the end of a failed night with stars in the sky, and the next night all rendered correctly, with `ERR_NR` 255 throughout.
- **Native play of version 2b.** The owner reached night 6 (target 50) before failing, having filled 44 on night 5: "This plays well enough."

Not established: performance on original hardware, the full listing's round trip through the Spectrum's `LIST`, and play by readers new to the game.

## Source

The 60-line version 2b listing, as played. It is not yet in code-samples; it moves there if the game is adopted.

```basic
  10 REM Jam Jar - prototype 2
  20 BORDER 0: PAPER 0: INK 7: CLS : RANDOMIZE
  30 LET n=5: DIM x(n): DIM y(n): DIM g(n): DIM s(n): LET nt=1
  40 REM The story
  50 PRINT AT 3,9; INK 6;"J A M   J A R"
  60 PRINT AT 6,0;"It's a hot summer night and"'"your little sister can't sleep."'"She's scared of the dark."
  70 PRINT '"Fill the jam jar with firefly"'"light before night falls, and"'"she'll sleep. You can let them"'"go in the morning."
  80 PRINT '"Brighter fireflies light more,"'"and they glow brightest just"'"before they go out."
  90 PRINT AT 20,0; INK 5;"Q A O P to move the jar"'"Press a key to go out": GO SUB 950
 100 REM A new night
 110 CLS : LET tg=14+6*nt: LET sc=0: LET jf=0: LET px=13: LET py=20: LET c=1: LET w=0: LET st=-1: LET ov=0
 120 FOR i=1 TO n: GO SUB 600: NEXT i
 130 FOR r=4 TO 19: PRINT AT r,28;CHR$ 133;AT r,31;CHR$ 138: NEXT r: PRINT AT 20,28;CHR$ 131;CHR$ 131;CHR$ 131;CHR$ 131
 140 PRINT AT 21,0; INK 5;"NIGHT ";nt;AT 21,16; INK 7;"LIGHT 0/";tg;"  "
 150 LET t0=PEEK 23672+256*PEEK 23673: GO SUB 800
 160 PRINT AT py,px; INK 5;"U"
 200 REM Main loop: the jar, then one firefly
 210 LET k$=INKEY$: IF k$="" THEN GO TO 250
 220 LET nx=px+(k$="p" AND px<26)-(k$="o" AND px>0): LET ny=py+(k$="a" AND py<20)-(k$="q" AND py>2)
 230 IF nx=px AND ny=py THEN GO TO 250
 240 PRINT AT py,px;" ": LET px=nx: LET py=ny: IF ATTR (py,px)<>7 THEN GO SUB 700
 245 PRINT AT py,px; INK 5;"U"
 250 LET i=c: GO SUB 400: LET c=c+1: IF c>n THEN LET c=1: LET w=w+1: IF w=3 THEN LET w=0: GO SUB 800
 255 IF ov THEN GO TO 900
 260 GO TO 210
 400 REM Serve one firefly: fade, drift on half its turns, redraw only if changed
 410 LET g(i)=g(i)-1: IF g(i)<1 THEN PRINT AT y(i),x(i);" ": GO SUB 600: RETURN
 420 LET ox=x(i): LET oy=y(i): LET r=INT (RND*8): IF r>3 THEN GO TO 450
 430 LET x(i)=x(i)+(r=0 AND x(i)<26)-(r=1 AND x(i)>0): LET y(i)=y(i)+(r=2 AND y(i)<20)-(r=3 AND y(i)>2)
 440 IF x(i)=px AND y(i)=py THEN PRINT AT oy,ox;" ": LET j=i: GO SUB 720: RETURN
 450 LET l=(g(i)<5)+(g(i)<2)
 460 IF x(i)=ox AND y(i)=oy AND l=s(i) THEN RETURN
 470 PRINT AT oy,ox;" ";AT y(i),x(i); INK 4+2*(l>0); BRIGHT (l>0); FLASH (l=2);"*": LET s(i)=l: RETURN
 600 REM A new firefly somewhere in the garden
 610 LET x(i)=INT (RND*27): LET y(i)=2+INT (RND*19): IF x(i)=px AND y(i)=py THEN GO TO 610
 620 LET g(i)=8-(nt>2)-(nt>4)+INT (RND*6): LET s(i)=0: PRINT AT y(i),x(i); INK 4;"*": RETURN
 700 REM The jar reached a firefly: which one?
 710 FOR j=1 TO n: IF x(j)=px AND y(j)=py THEN GO TO 720
 715 NEXT j: RETURN
 720 LET v=1+2*(g(j)<5)+2*(g(j)<2): LET sc=sc+v: BEEP .01,10+v*4
 725 LET f=INT (sc*16/tg): IF f>16 THEN LET f=16
 726 IF f>jf THEN FOR r=jf+1 TO f: PRINT AT 20-r,29; PAPER 6; BRIGHT 1;"  ": NEXT r: LET jf=f
 727 PRINT AT 21,16;"LIGHT ";sc;"/";tg;"  "
 730 LET i=j: GO SUB 600: RETURN
 800 REM Dusk: the sky darkens in six steps as the sun goes down
 810 LET d=PEEK 23672+256*PEEK 23673-t0: IF d<0 THEN LET d=d+65536
 820 LET e=INT (d/750): IF e>=6 THEN LET ov=1: RETURN
 830 IF e=st THEN RETURN
 840 LET st=e: LET p=5*(e<2)+(e=2 OR e=3): LET b=(e=0 OR e=2)
 850 PRINT AT 0,0; PAPER p; BRIGHT b;"                                                                "
 860 IF e<4 THEN PRINT AT (e>1),3+6*e; PAPER p; BRIGHT b; INK 6;"O": RETURN
 870 FOR q=1 TO 3*e-9: PRINT AT INT (RND*2),INT (RND*32); INK 7;".": NEXT q: RETURN
 900 REM Night has fallen
 910 IF sc>=tg THEN PRINT AT 8,1; PAPER 1; INK 7;" FAST ASLEEP. GOOD NIGHT! ": LET nt=nt+1: GO TO 930
 920 PRINT AT 8,1; PAPER 2; INK 7;" STILL AWAKE. TRY AGAIN. "
 930 PRINT AT 10,1;"YOUR JAR: ";sc;" OF ";tg;" LIGHT"
 940 PRINT AT 12,1;"PRESS A KEY FOR"'" THE NEXT NIGHT": GO SUB 950: GO TO 110
 950 IF INKEY$<>"" THEN GO TO 950
 960 IF INKEY$="" THEN GO TO 960
 970 RETURN
```

## Teaching notes

Beyond the fresh Meet BASIC's endpoint, the listing uses arrays (`DIM`) for the fireflies, which is the intended one new idea, and serving them in rotation, which comes with the arrays. It also uses `CHR$` for block graphics in the jar, `ATTR` to detect a catch, and the `FRAMES` system variable for the clock, each of which needs a local explanation or a simpler substitute. `PAUSE 0` must not follow `INKEY$` polling without clearing the key: the bug found here is worth a short explanation in whichever lesson first waits for a key.

## Open

- A brief and a design stress pass, as the plan requires before a game's lessons.
- The skill tree: which of Hoard's techniques Jam Jar and the opening course take over.
