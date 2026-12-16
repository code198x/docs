   10 REM Night train
   20 MODE 1
   30 carriages%=RND(3)+1
   40 PROCrails(20)
   50 PROCengine(1,20)
   60 FOR n%=1 TO carriages%
   70 PROCcarriage(1+8*n%,20)
   80 NEXT
   90 PRINT TAB(0,24);
  100 END
  110 DEF PROCrails(y%)
  120 LOCAL n%
  130 FOR n%=0 TO 39:PRINT TAB(n%,y%);"=":NEXT
  140 ENDPROC
  150 DEF PROCengine(x%,y%)
  160 PROCblock(x%,y%-3,7,2,1)
  170 PROCblock(x%+4,y%-5,3,2,1)
  180 PROCblock(x%+1,y%-4,1,1,1)
  190 PROCwheels(x%,y%-1)
  200 ENDPROC
  210 DEF PROCcarriage(x%,y%)
  220 LOCAL n%
  230 PROCblock(x%,y%-4,7,3,1)
  240 FOR n%=1 TO 5 STEP 2
  250 IF RND(2)=1 THEN PROCblock(x%+n%,y%-3,1,1,2) ELSE PROCblock(x%+n%,y%-3,1,1,0)
  260 NEXT
  270 PROCwheels(x%,y%-1)
  280 ENDPROC
  290 DEF PROCwheels(x%,y%)
  300 PRINT TAB(x%+1,y%);"O";TAB(x%+5,y%);"O"
  310 ENDPROC
  320 DEF PROCblock(x%,y%,w%,h%,c%)
  330 LOCAL n%
  340 COLOUR 128+c%
  350 FOR n%=0 TO h%-1:PRINT TAB(x%,y%+n%);SPC(w%):NEXT
  360 COLOUR 128
  370 ENDPROC
