# Hoard prototype record

**Status: not chosen.** Built on 7 December 2026 to the same standard as [Jam Jar's prototype](../jam-jar/prototype.md), so the agreed first BASIC game could be compared with Jam Jar by play. After native play the owner judged: "I'm sorry, this just isn't a good game. Jam Jar is better." Under decision 5 of the [lineup plan](../../../../plans/2026-12-04-spectrum-lineup-replacement.md), Hoard leaves the classic BASIC track. Like any replaced game, it can return on its merits.

## The game as built

It follows the concept as written in the 198x game concepts working document. A young dragon carries scattered gold home to its cave before dawn, when the knights ride out. It can carry up to three pieces, and each one slows it: after a step the dragon waits one main-loop pass per piece carried. Trees block its path. Flying into the cave mouth adds the load to the hoard. Dawn lightens the sky in six steps; at sunrise the knights take any gold still outside or carried. A week of nights follows, each shorter, with more gold, and the hoard is kept across nights. The dragon, gold and trees are custom characters.

The magpies the concept mentions were not built; the night structure, load rule, trees and dawn clock were.

## Evidence

Built with `build198x basic` for the 48K Spectrum. Its linter refused the first listing because a variable was named `ln`, which is also the keyword `LN`; the variable was renamed. Scripted runs used `emu198x-spectrum` through its MCP interface, loading through the 48K ROM from tape: the story screen, a mid-night valley with the dragon carrying two pieces, and dawn with the knights' tally all rendered correctly, with `ERR_NR` 255. While steering, an instrumented copy ran at 9.6 frames a main-loop pass, faster than Jam Jar's 14.1 because only the dragon moves. Native play used a windowed build of the same Emu198x commit.

Performance was not the problem. The owner's judgement was on the game itself. For teaching, it also needed more than Jam Jar: custom characters through `POKE USR` and `READ`/`DATA`, map collision by attribute codes, a movement delay for the load rule, banking, and a hoard kept across nights.

## Source

```basic
  10 REM Hoard - prototype
  20 BORDER 0: PAPER 0: INK 7: CLS : RANDOMIZE
  30 REM Characters: A dragon, B gold, C tree
  40 FOR i=0 TO 23: READ b: POKE USR "a"+i,b: NEXT i
  50 DATA 6,15,159,254,124,60,36,102
  60 DATA 0,60,110,126,126,60,0,0
  70 DATA 24,60,126,255,126,24,24,60
 100 LET nt=1: LET h=0
 110 REM The story
 120 PRINT AT 3,11; INK 6;"H O A R D"
 130 PRINT AT 6,0;"You are a young dragon. Your"'"gold lies scattered across the"'"valley, and at dawn the knights"'"ride out to take it."
 140 PRINT '"Carry it home to your cave"'"before sunrise. Gold is heavy:"'"the more you carry, the slower"'"you fly."
 150 PRINT AT 20,0; INK 5;"Q A O P to fly"'"Press a key to begin": GO SUB 950
 200 REM A new night
 210 CLS : LET gn=6+2*nt: LET gl=gn: LET ld=0: LET dl=0: LET sv=0: LET px=2: LET py=11: LET st=-1: LET ov=0: LET w=0: LET sl=750-50*nt
 220 FOR r=9 TO 13: PRINT AT r,0; PAPER 2;" ": NEXT r
 230 FOR i=1 TO 30: LET x=2+INT (RND*30): LET y=2+INT (RND*19): IF ATTR (y,x)=7 THEN PRINT AT y,x; INK 4;CHR$ 146
 235 NEXT i
 240 FOR i=1 TO gn
 250 LET x=4+INT (RND*28): LET y=2+INT (RND*19): IF ATTR (y,x)<>7 THEN GO TO 250
 260 PRINT AT y,x; INK 6; BRIGHT 1;CHR$ 145: NEXT i
 270 PRINT AT 21,0; INK 5;"NIGHT ";nt;AT 21,10; INK 6;"CARRY 0";AT 21,20; INK 7;"HOARD ";h
 280 LET t0=PEEK 23672+256*PEEK 23673: GO SUB 800
 290 PRINT AT py,px; INK 2; BRIGHT 1;CHR$ 144
 300 REM Main loop: fly, collect, bank
 310 LET k$=INKEY$: IF k$="" THEN GO TO 400
 320 IF dl>0 THEN LET dl=dl-1: GO TO 400
 330 LET nx=px+(k$="p" AND px<31)-(k$="o" AND px>0): LET ny=py+(k$="a" AND py<20)-(k$="q" AND py>2)
 340 IF nx=px AND ny=py THEN GO TO 400
 350 LET a=ATTR (ny,nx)
 360 IF a=4 THEN GO TO 400
 370 IF a=23 THEN GO SUB 700: GO TO 400
 380 IF a=70 AND ld=3 THEN GO TO 400
 385 IF a=70 THEN LET ld=ld+1: LET gl=gl-1: BEEP .01,20: PRINT AT 21,10; INK 6;"CARRY ";ld
 390 PRINT AT py,px;" ": LET px=nx: LET py=ny: PRINT AT py,px; INK 2; BRIGHT 1;CHR$ 144: LET dl=ld
 400 LET w=w+1: IF w>=8 THEN LET w=0: GO SUB 800: IF ov THEN GO TO 900
 410 GO TO 310
 700 REM Into the cave: the load joins the hoard
 710 IF ld=0 THEN RETURN
 720 LET h=h+ld: LET sv=sv+ld: FOR q=1 TO ld: BEEP .03,10+q*5: NEXT q: LET ld=0: LET dl=0
 730 PRINT AT 21,10; INK 6;"CARRY 0";AT 21,20; INK 7;"HOARD ";h: RETURN
 800 REM Dawn creeps up the sky
 810 LET d=PEEK 23672+256*PEEK 23673-t0: IF d<0 THEN LET d=d+65536
 820 LET e=INT (d/sl): IF e>=6 THEN LET ov=1: RETURN
 830 IF e=st THEN RETURN
 840 LET st=e: LET p=(e>=2)+4*(e>=4): LET b=(e=3 OR e=5)
 850 PRINT AT 0,0; PAPER p; BRIGHT b;"                                                                "
 860 IF e<2 THEN FOR q=1 TO 6: PRINT AT INT (RND*2),INT (RND*32);".": NEXT q
 870 IF e>=4 THEN PRINT AT 1,26; PAPER p; BRIGHT b; INK 6;"O"
 880 RETURN
 900 REM Dawn: the knights ride out
 910 PRINT AT 8,3; PAPER 1; INK 7;" DAWN. THE KNIGHTS RIDE OUT. "
 920 PRINT AT 10,3;"YOU SAVED ";sv;" OF ";gn;" GOLD"
 930 IF ld+gl>0 THEN PRINT AT 11,3;"THE KNIGHTS TOOK ";ld+gl
 940 LET nt=nt+1: IF nt>7 THEN PRINT AT 13,3;"A WEEK IS DONE. HOARD: ";h: PRINT AT 15,3;"PRESS A KEY": GO SUB 950: RUN
 945 PRINT AT 13,3;"PRESS A KEY FOR NIGHT ";nt: GO SUB 950: GO TO 210
 950 IF INKEY$<>"" THEN GO TO 950
 960 IF INKEY$="" THEN GO TO 960
 970 RETURN
```
