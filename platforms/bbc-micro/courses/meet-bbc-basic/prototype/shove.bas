   10 REM Shove
   20 MODE 1
   30 one%=0:two%=0
   40 polish=.025+RND(15)/1000
   50 PROCboard
   60 FOR turn%=1 TO 10
   70 player%=2-turn% MOD 2
   80 PROCshove(6+turn%)
   90 PROCscores
  100 NEXT
  110 PROCresult
  120 PRINT TAB(0,23);
  130 END
  140 DEF PROCboard
  150 LOCAL x%,y%
  160 PRINT TAB(12,1);"SHOVE HA'PENNY"
  170 FOR x%=1 TO 5:PRINT TAB(10+5*x%,5);x%:NEXT
  180 FOR y%=7 TO 16
  190 FOR x%=2 TO 38:PROCwood(x%,y%):NEXT
  200 NEXT
  210 PROCscores
  220 ENDPROC
  230 DEF PROCwood(x%,y%)
  240 COLOUR 130
  250 IF FNonline(x%) THEN COLOUR 128
  260 PRINT TAB(x%,y%);" "
  270 COLOUR 128
  280 ENDPROC
  290 DEF PROCcoin(x%,y%)
  300 COLOUR 130
  310 IF player%=1 THEN COLOUR 1 ELSE COLOUR 0
  320 PRINT TAB(x%,y%);"O"
  330 COLOUR 128:COLOUR 3
  340 ENDPROC
  350 DEF PROCshove(y%)
  360 LOCAL end%,score%
  370 PRINT TAB(0,y%);player%
  380 PROCsay("Player "+STR$(player%)+": press a key to shove")
  390 end%=2+FNdistance(FNmeter)
  400 PROCslide(end%,y%)
  410 score%=FNscore(end%)
  420 IF score%>0 THEN PROCsay("Bed "+STR$(score%)+"!"):SOUND 1,-12,100+score%*8,6
  430 IF score%=0 THEN PROCsay("On a line: no score"):SOUND 1,-12,20,6
  440 IF score%<0 THEN PROCsay("Off the end: lose 5"):SOUND 0,-12,5,10
  450 IF player%=1 THEN one%=one%+score% ELSE two%=two%+score%
  460 PROCwait(150)
  470 ENDPROC
  480 DEF PROCsay(m$)
  490 PRINT TAB(0,19);m$;SPC(39-LEN(m$))
  500 ENDPROC
  510 DEF FNmeter
  520 LOCAL p%,step%,key%
  530 PRINT TAB(0,21);SPC(39)
  540 step%=1
  550 *FX 15,1
  560 REPEAT
  570 IF step%=1 THEN COLOUR 129 ELSE COLOUR 128
  580 PRINT TAB(p%,21);" "
  590 p%=p%+step%
  600 IF p%=0 OR p%=38 THEN step%=-step%
  610 key%=INKEY(3)
  620 UNTIL key%<>-1
  630 COLOUR 128
  640 =p%
  650 DEF FNdistance(power%)=INT(power%*power%*polish)
  660 DEF PROCslide(end%,y%)
  670 LOCAL x%
  680 x%=2
  690 REPEAT
  700 PROCcoin(x%,y%)
  710 PROCwait(2+60/(end%-x%+4))
  720 IF x%<end% THEN PROCwood(x%,y%)
  730 x%=x%+1
  740 UNTIL x%>end% OR x%>38
  750 ENDPROC
  760 DEF FNonline(x%)=x%>12 AND (x%-13) MOD 5=0
  770 DEF FNscore(x%)
  780 IF x%>38 THEN =-5
  790 IF x%<13 OR FNonline(x%) THEN =0
  800 =(x%-13) DIV 5+1
  810 DEF PROCscores
  820 PRINT TAB(0,3);"Player 1: ";one%;"  ";TAB(26,3);"Player 2: ";two%;"  "
  830 ENDPROC
  840 DEF PROCwait(t%)
  850 t%=TIME+t%
  860 REPEAT UNTIL TIME>=t%
  870 ENDPROC
  880 DEF PROCresult
  890 IF one%>two% THEN PROCsay("Player 1 wins!")
  900 IF two%>one% THEN PROCsay("Player 2 wins!")
  910 IF one%=two% THEN PROCsay("A draw.")
  920 ENDPROC
