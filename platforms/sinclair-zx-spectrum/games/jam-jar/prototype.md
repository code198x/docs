# Jam Jar prototype record

**Status: chosen as the first Sinclair BASIC game; its [brief](brief.md) agreed on 8 December 2026.** The owner played the second prototype natively on 7 December 2026 and judged that it "plays well enough". Hoard, the agreed first game, was then [prototyped](../hoard/prototype.md) to the same standard and judged by the owner not to be a good game: "Jam Jar is better." Decision 5 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md) records the change. The [brief](brief.md) and a [design stress pass](design-stress-2026-12-07.md) followed; the third prototype, built to the brief's revised rules, was played natively by the owner on 8 December 2026: "I'm happy with this." Version 3b, which answers the rest of the stress pass, was accepted the same day: "That seems fine, go with it." An [independent stress pass](design-stress-2026-12-08.md) followed, and version 3c builds the answers the owner chose; the owner played it and accepted it: "That's fine, go with it." Version 3d restores the main loop's pace after the owner found the keys sluggish, and was accepted: "Yes, this is fine now."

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
| 3 | The [brief](brief.md)'s revised rules: shy fireflies, one firefly per cell, spawning away from the jar, catching only by the jar's move, and the ten-night holiday for seven good nights with nights left on the status line and two closing screens. | The [design stress pass](design-stress-2026-12-07.md) (B1, BL1, BL2, BL4) and the owner's choices. |
| 3a | Targets 15 + 5 × good night (20, 25 … 50); the status line's nights left updates at the night's end. | B2's greedy-player measurement; a scripted run's screenshot. |
| 3b | A moon in the last two dusk steps, moving east each night and waxing over the holiday; H pauses, and the clock (now `FRAMES` read as three bytes) leaves out paused time; the status line shows each catch's value; the win line says "SHE SLEPT ALL HOLIDAY!". The moon's first sequence of shapes was revised after screenshots, when two phases read as a block and a plus sign. | The stress pass's BL3, M2, M3 and M6. |
| 3c | The night ends when the jar is full, drawing the starry sky first; the holiday ends once seven good nights are out of reach; a cornered firefly slips along the wall; glows no longer shorten; the sky and moon drawn with plain `IF` lines; `FRAMES` read twice through one subroutine; the night's-end panel clears a box first; the win line "SEVEN GOOD NIGHTS!"; `RANDOMIZE` after the story's key press. | The [independent stress pass](design-stress-2026-12-08.md) and the owner's choices. |
| 3d | The busiest variables are made first, in one line, and the jar's key line becomes one `IF` per key: a pass with a key held drops from 19.2 to 14.5 frames. Targets scaled to 18 + 6 × good night (24 … 60). | The owner's native play of 3c ("a little sluggish"), then a frame-by-frame profile of the line being run. |

## Evidence

Builds used `build198x basic` for the 48K Spectrum. Scripted runs used a headless release build of `emu198x-spectrum` through its MCP interface, from Emu198x commit `ab0d94edd` (its working tree had uncommitted changes in unrelated ZX81 and CPC crates), loading through the 48K ROM from tape with no injected state. Native play used a windowed release build of the same commit, with tape autoload and turbo loading.

- **Pace, measured.** With five fireflies served in rotation and the player stepping every pass, version 1a ran at 14.1 frames a pass (about 3.5 jar steps a second); version 1 at 16.0. Updating every firefly every pass costs about 25 frames for three fireflies, so rotation is required. Earlier readings that started timing before the tape had finished loading were discarded.
- **Scripted play of version 2a.** The story screen, a mid-night garden with the jar a third full and a flashing firefly, the end of a failed night with stars in the sky, and the next night all rendered correctly, with `ERR_NR` 255 throughout.
- **Native play of version 2b.** The owner reached night 6 (target 50) before failing, having filled 44 on night 5: "This plays well enough."
- **Scripted play of version 3.** The story screen, a mid-night garden, a failed night's end panel and the next night rendered correctly, with `ERR_NR` 255.
- **B2, measured on version 3.** A scripted greedy player (each decision, about one main-loop pass apart, steps the jar towards the firefly with the best light per cell of distance) played two holidays on the 14 + 6 curve. It scored between 26 and 54 light a night, with a median of about 41, and never reached 56; it reached six good nights in both runs but not a seventh (the first run was stopped with two nights left). Version 3a's last target of 50 sits just under its best nights. The harness is a pilot script, not yet in code-samples.
- **Native play of version 3a.** The owner, 8 December 2026: "I'm happy with this."
- **Scripted play of version 3b.** A 30-second pause delayed the night's end by the same amount. A copy with a target of 0 reached the win screen after seven nights with 3 spare nights; a copy with an unreachable target ran ten nights to "the holiday's over". Each night's sky showed the moon's expected place and phase. `ERR_NR` was 255 throughout. Earlier runs whose key presses landed before the story or a night's end had finished printing were discarded. No scripted run caught a firefly, so the catch value has not been seen in a scripted run.
- **Native play of version 3b.** The owner, 8 December 2026: "That seems fine, go with it."
- **Scripted play of version 3c.** A 30-second pause delayed the night's end by the same amount. A copy with a target of 0 reached "SEVEN GOOD NIGHTS!" after seven nights; a copy with an unreachable target ended the holiday after night 4, the first night on which seven good nights were out of reach, with "STILL AWAKE." and no "TRY AGAIN". The panel cleared its box. `ERR_NR` was 255 throughout.
- **Scores without the glow rule, measured on version 3c.** The greedy player played full nights (the early end and the holiday's early end disabled in a measuring copy) against an unreachable target: 23 nights over three runs scored 28 to 52, median 41, the same as on version 3 with the glow rule. Two runs started on the same frame gave identical holidays, because `RANDOMIZE` takes its seed from the frame counter, so the measuring runs vary the frame of their first key press.
- **Native play of version 3c.** The owner, 8 December 2026: "That's fine, go with it", though the keys felt a little sluggish.
- **Pace of version 3c, measured.** A main-loop pass, counted over 1,000 frames, took 13.6 frames with no key held and 19.2 with the jar moving (about 2.6 cells a second), against version 1a's 14.1. Sampling the running line (`PPC`) once a frame over 1,600 frames with a key held put 31% of the time in moving the jar (13.5% in its one-line key expression) and 55% in serving a firefly.
- **Speed-ups, measured.** Making the busiest variables first brought the passes to 11.4 and 15.2 frames; adding one `IF` per key gave 11.1 and 14.5 (version 3d, about 3.4 cells a second).
- **Playing styles, measured on version 3c.** Full nights against an unreachable target: best light per cell of distance, 23 nights, 28 to 52, median 41; waiting beside a yellow firefly for its flash and chasing flashes within five moves, 16 nights, 24 to 58, median 41.5; the nearest firefly whatever its colour, 15 nights, 24 to 50, median 37. No style dominates.
- **Scores at version 3d's pace.** The greedy player, 24 full nights over three runs: 36 to 63, median 49. The targets were scaled from 15 + 5 to 18 + 6 per good night to keep the holiday's difficulty.
- **The frame counter.** A test program measured two consecutive `PEEK`s of `FRAMES` straddling an interrupt in 577 of 3,000 tries, so they are about 3.9 ms apart, and a single three-byte read tears about once in 1,300 reads. Version 3c's double read makes a wrong clock reading negligible.
- **Native play of version 3d.** The owner, 8 December 2026: "Yes, this is fine now."

Not established: performance on original hardware, the full listing's round trip through the Spectrum's `LIST`, and play by readers new to the game.

## Source

The 100-line version 3d listing, as played. It is not yet in code-samples; it moves there if the game is adopted.

```basic
  10 REM Jam Jar - prototype 3d
  20 BORDER 0: PAPER 0: INK 7: CLS
  30 LET n=5: DIM x(n): DIM y(n): DIM g(n): DIM s(n)
  35 REM Make the busiest variables first: BASIC finds them in the order they were made
  36 LET i=0: LET px=0: LET py=0: LET ox=0: LET oy=0: LET nx=0: LET ny=0: LET ax=0: LET ay=0: LET r=0: LET l=0: LET c=0: LET k$=""
  40 REM The story
  50 PRINT AT 2,9; INK 6;"J A M   J A R"
  60 PRINT AT 5,0;"It's a hot summer night and"'"your little sister can't sleep."'"She's scared of the dark."
  70 PRINT AT 9,0;"Fill the jam jar with firefly"'"light before night falls. You"'"can let them go in the morning."
  75 PRINT AT 13,0;"Ten nights of the holiday are"'"left. Help her sleep seven."
  80 PRINT AT 16,0;"Brighter fireflies light more,"'"and they glow brightest just"'"before they go out."
  90 PRINT AT 20,0; INK 5;"Q A O P move the jar. H pauses"'"Press a key to go out": GO SUB 950
  95 RANDOMIZE : LET hl=10: LET gd=0
 100 REM A new night
 110 CLS : LET nt=gd+1: LET tg=18+6*nt: LET sc=0: LET jf=0: LET px=13: LET py=20: LET c=1: LET w=0: LET st=-1: LET ov=0
 120 FOR i=1 TO n: GO SUB 600: NEXT i
 130 FOR r=4 TO 19: PRINT AT r,28;CHR$ 133;AT r,31;CHR$ 138: NEXT r: PRINT AT 20,28;CHR$ 131;CHR$ 131;CHR$ 131;CHR$ 131
 140 PRINT AT 21,0; INK 5;"NIGHTS LEFT ";hl;AT 21,16; INK 7;"LIGHT 0/";tg;"  "
 150 GO SUB 975: LET t0=fr: LET pz=0: GO SUB 800
 160 PRINT AT py,px; INK 5;"U"
 200 REM Main loop: the jar, then one firefly
 210 LET k$=INKEY$: IF k$="" THEN GO TO 250
 215 IF k$="h" THEN GO SUB 980: GO TO 250
 220 LET nx=px: LET ny=py: IF k$="p" THEN LET nx=px+(px<26): GO TO 230
 222 IF k$="o" THEN LET nx=px-(px>0): GO TO 230
 224 IF k$="a" THEN LET ny=py+(py<20): GO TO 230
 226 IF k$="q" THEN LET ny=py-(py>2)
 230 IF nx=px AND ny=py THEN GO TO 250
 240 PRINT AT py,px;" ": LET px=nx: LET py=ny: IF ATTR (py,px)<>7 THEN GO SUB 700
 245 PRINT AT py,px; INK 5;"U"
 250 LET i=c: GO SUB 400: LET c=c+1: IF c>n THEN LET c=1: LET w=w+1: IF w=3 THEN LET w=0: GO SUB 800
 255 IF ov THEN GO TO 900
 260 GO TO 210
 400 REM Serve one firefly: fade, then shy away from the jar or drift
 410 LET g(i)=g(i)-1: IF g(i)<1 THEN PRINT AT y(i),x(i);" ": GO SUB 600: RETURN
 420 LET ox=x(i): LET oy=y(i): LET ax=ABS (ox-px): LET ay=ABS (oy-py)
 425 IF ax<2 AND ay<2 THEN GO TO 435
 427 LET r=INT (RND*8): IF r>3 THEN GO TO 450
 430 LET nx=ox+(r=0)-(r=1): LET ny=oy+(r=2)-(r=3): GO SUB 490: GO TO 450
 435 LET sx=SGN (ox-px): LET sy=SGN (oy-py): IF sx=0 THEN LET sx=1-2*INT (RND*2)
 436 IF sy=0 THEN LET sy=1-2*INT (RND*2)
 437 IF ax>=ay THEN LET nx=ox+sx: LET ny=oy: GO SUB 490: LET nx=ox: LET ny=oy+sy: GO TO 445
 438 LET nx=ox: LET ny=oy+sy: GO SUB 490: LET nx=ox+sx: LET ny=oy
 445 REM Cornered against a wall? Slip sideways instead
 447 IF x(i)=ox AND y(i)=oy THEN GO SUB 490
 450 LET l=(g(i)<5)+(g(i)<2)
 460 IF x(i)=ox AND y(i)=oy AND l=s(i) THEN RETURN
 470 PRINT AT oy,ox;" ";AT y(i),x(i); INK 4+2*(l>0); BRIGHT (l>0); FLASH (l=2);"*": LET s(i)=l: RETURN
 485 REM Move the firefly to nx,ny if that cell is in the garden and empty
 490 IF nx>=0 AND nx<=26 AND ny>=2 AND ny<=20 THEN IF ATTR (ny,nx)=7 THEN LET x(i)=nx: LET y(i)=ny
 495 RETURN
 600 REM A new firefly in an empty cell, away from the jar
 610 LET x(i)=INT (RND*27): LET y(i)=2+INT (RND*19): IF ATTR (y(i),x(i))<>7 OR (ABS (x(i)-px)<3 AND ABS (y(i)-py)<3) THEN GO TO 610
 620 LET g(i)=8+INT (RND*6): LET s(i)=0: PRINT AT y(i),x(i); INK 4;"*": RETURN
 700 REM The jar reached a firefly: which one?
 710 FOR j=1 TO n: IF x(j)=px AND y(j)=py THEN GO TO 720
 715 NEXT j: RETURN
 720 LET v=1+2*(g(j)<5)+2*(g(j)<2): LET sc=sc+v: BEEP .01,10+v*4
 725 LET f=INT (sc*16/tg): IF f>16 THEN LET f=16
 726 IF f>jf THEN FOR r=jf+1 TO f: PRINT AT 20-r,29; PAPER 6; BRIGHT 1;"  ": NEXT r: LET jf=f
 727 PRINT AT 21,16;"LIGHT ";sc;"/";tg;" +";v;" ": IF sc>=tg THEN LET ov=1
 730 LET i=j: GO SUB 600: RETURN
 800 REM Dusk: the sky darkens in six steps as the sun goes down
 810 GO SUB 975: LET d=fr-t0-pz
 820 LET e=INT (d/750): IF e>=6 THEN LET ov=1: RETURN
 830 IF e=st THEN RETURN
 840 LET st=e: LET p=0: LET b=0: IF e<4 THEN LET p=1: IF e<2 THEN LET p=5
 845 IF e=0 OR e=2 THEN LET b=1
 850 PRINT AT 0,0; PAPER p; BRIGHT b;"                                                                "
 860 IF e<4 THEN PRINT AT (e>1),3+6*e; PAPER p; BRIGHT b; INK 6;"O": RETURN
 870 FOR q=1 TO 3*e-9: PRINT AT INT (RND*2),INT (RND*32); INK 7;".": NEXT q
 875 REM The moon waxes through the holiday and rises further east each night
 880 LET h=11-hl: LET m=INT ((h+1)/2): LET mc=4+2*hl: IF h=9 THEN LET m=4
 881 IF m=1 THEN PRINT AT 0,mc; INK 7; BRIGHT 1;CHR$ 128;CHR$ 132;AT 1,mc;CHR$ 128;CHR$ 129
 882 IF m=2 THEN PRINT AT 0,mc; INK 7; BRIGHT 1;CHR$ 128;CHR$ 134;AT 1,mc;CHR$ 128;CHR$ 137
 883 IF m=3 THEN PRINT AT 0,mc; INK 7; BRIGHT 1;CHR$ 128;CHR$ 142;AT 1,mc;CHR$ 128;CHR$ 139
 884 IF m=4 THEN PRINT AT 0,mc; INK 7; BRIGHT 1;CHR$ 133;CHR$ 142;AT 1,mc;CHR$ 133;CHR$ 139
 885 IF m=5 THEN PRINT AT 0,mc; INK 7; BRIGHT 1;CHR$ 141;CHR$ 142;AT 1,mc;CHR$ 135;CHR$ 139
 890 RETURN
 900 REM The night is over: she fell asleep, or night fell
 905 IF st<5 THEN LET e=5: GO SUB 840
 910 LET hl=hl-1: PRINT AT 21,12; INK 5;hl;" ": FOR r=8 TO 16: PRINT AT r,0;"                           ": NEXT r
 915 IF sc>=tg THEN LET gd=gd+1: PRINT AT 8,1; PAPER 1; INK 7;" FAST ASLEEP. GOOD NIGHT! ": GO TO 930
 920 PRINT AT 8,1; PAPER 2; INK 7;" STILL AWAKE. ";: IF 7-gd<=hl THEN PRINT PAPER 2; INK 7;"TRY AGAIN. "
 930 PRINT AT 10,1;"YOUR JAR: ";sc;" OF ";tg;" LIGHT"
 935 PRINT AT 11,1;"GOOD NIGHTS: ";gd;" OF 7"
 940 IF gd=7 THEN PRINT AT 13,1; PAPER 1; INK 7;" SEVEN GOOD NIGHTS! ";AT 14,1;"SPARE NIGHTS: ";hl: GO TO 946
 942 IF 7-gd>hl THEN PRINT AT 13,1; PAPER 2; INK 7;" THE HOLIDAY'S OVER. ": GO TO 946
 944 PRINT AT 13,1;"NIGHTS LEFT: ";hl;AT 15,1;"PRESS A KEY FOR"'" THE NEXT NIGHT": GO SUB 950: GO TO 110
 946 PRINT AT 16,1;"PRESS A KEY": GO SUB 950: RUN
 950 IF INKEY$<>"" THEN GO TO 950
 960 IF INKEY$="" THEN GO TO 960
 970 RETURN
 973 REM Read the frame counter twice: it can change mid-read, and a torn read is always too big
 975 LET fr=PEEK 23672+256*PEEK 23673+65536*PEEK 23674: LET f2=PEEK 23672+256*PEEK 23673+65536*PEEK 23674: IF f2<fr THEN LET fr=f2
 977 RETURN
 980 REM Pause: the clock skips the frames spent paused
 982 GO SUB 975: LET t1=fr: PRINT AT 21,0; INK 6; FLASH 1;"PAUSED"; FLASH 0;"        ": GO SUB 950
 985 IF INKEY$<>"" THEN GO TO 985
 990 GO SUB 975: LET pz=pz+fr-t1: PRINT AT 21,0; INK 5;"NIGHTS LEFT ";hl: RETURN
```

## Teaching notes

Beyond the fresh Meet BASIC's endpoint, the listing uses arrays (`DIM`) for the fireflies, which is the intended one new idea, and serving them in rotation, which comes with the arrays. It also uses `CHR$` for block graphics in the jar, `ATTR` to detect a catch, and the `FRAMES` system variable for the clock, each of which needs a local explanation or a simpler substitute. `PAUSE 0` must not follow `INKEY$` polling without clearing the key: the bug found here is worth a short explanation in whichever lesson first waits for a key.

## Open

- Play by a reader new to the game.
- The listing and its scripted checks (the verification runs, the greedy and other players, the pace and profile measurements) move to code-samples under `sinclair-zx-spectrum/basic/jam-jar/` once lessons begin.
