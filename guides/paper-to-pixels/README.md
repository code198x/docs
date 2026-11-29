# From paper to pixels

**Spectrum BASIC Crates · Optional pilot · 20 minutes with a working program**

Can you predict which parts of a room change when the player moves, and which
parts survive for a restart? Use the map loader from [Crates Unit 7](https://github.com/code198x/website/blob/3da1fde4ac47fb310f2f2f8b97df90f1526d492d/src/content/curriculum/sinclair-zx-spectrum/basic/crates/unit-07-read-the-room-from-a-map.mdx).
Start with its [complete BASIC program](https://github.com/code198x/code-samples/blob/b8013a2e227afac58b256dceeec72a8b09aff053/sinclair-zx-spectrum/basic/crates/teaching/unit-07/steps/step-01.bas). Keep a copy of that program
so you can get back to the original room.

The National Videogame Museum documents a hand-drawn *Fantasy World Dizzy*
design map by the Oliver Twins. A map like that gives its designers a place to
plan before playing. The room below is a new exercise for *Crates*.
[See the museum’s account](https://thenvm.org/games/fantasy-world-dizzy/).

## Plan a room

Draw an eight-by-eight grid on spare paper and copy the symbols, or copy the
eight text rows into a plain-text editor. Rows count from the top and columns
from the left, starting at 1. The player starts in row 4, column 3, the crate
in row 4, column 4 and the target in row 4, column 6. All edge cells are walls
and all other cells are floor. This coordinate description is sufficient if
reading a grid aloud is awkward.

```text
########
#------#
#------#
#-PC-.-#
#------#
#------#
#------#
########
```

Use `#` for a wall, `-` for floor, `P` for the player on floor, `C` for a crate on
floor and `.` for an uncovered target. Draw or type an arrow from the player
through the crate to the target. Then record the path without the grid by
listing the player and crate coordinates after each push.

## Predict, then try it

1. Trace row 4, column 3 from the symbol on the plan to the fourth BASIC DATA
   string and then to `g(4,3)`, `pr` and `pc`. What value represents the floor
   under the player?
2. Predict the player and crate positions and the step and goal counters after
   one press of L, after a second press, and after R. Release L between presses.
3. With the program stopped, replace lines 8000 to 8070 with the rows below.
   Enter `RUN` and press S at the title. Compare what you see with your
   prediction. Which source line still holds the starting player position?
   If you cannot run BASIC, use the coordinate description and trace the
   rules by hand. Label that result a prediction.

```basic
8000 DATA "########"
8010 DATA "#------#"
8020 DATA "#------#"
8030 DATA "#-PC-.-#"
8040 DATA "#------#"
8050 DATA "#------#"
8060 DATA "#------#"
8070 DATA "########"
```

## Try one change

Put a wall immediately to the right of the crate, at row 4, column 5. Predict
what L will do. Press Q to leave the running game before editing the DATA,
then `RUN` and press S again. Restore the floor afterwards and check that the
same move succeeds. The wall is a test of the movement rule. Your own design
can instead move the target or change the route and test the new solution.

For a machine-focused extension, trace how lines 4020–4100 decode a row once
at load time. Compare that with decoding a symbol on every move. Count the
64 runtime grid elements before estimating bytes. A Spectrum BASIC numeric
array is a different representation from a one-byte-per-cell buffer.

[Assessor notes and expected results](ASSESSOR.md)
