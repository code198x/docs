# Pop-up art board

A proposed look for [Pop-up](../brief.md). It's a standalone NES program that shows the vegetable patch, every critter in every pose, the dimmed button labels and the finale critter. It isn't the game: nothing reads the controller. The owner hasn't agreed the look yet.

![Four screens: a digger up, three critters on one row, dimmed labels, and the finale critter sharing a row with a digger](screens.png)

[board.gif](board.gif) shows the scenes in order.

## The critters

![Every pose, from peeking to dizzy](poses.png)

| Type in the brief | Drawn as | How to tell it apart |
|---|---|---|
| Plain | A digger | A round head and big paws |
| Gold | A rabbit | Long ears, which come up first |
| Helmeted | A digger under a flowerpot | The pot comes up first, and breaks at the first bonk |
| Friendly | A frog | Two round eyes on top of its head |
| Finale | A huge digger in a crown | Four times the area, with the crown knocked off when it's beaten |

The type has to show while a critter is only peeking, because a player can bonk it then. The first drawing failed in a grey copy: the rabbit and the frog were both two bumps. The rabbit's ears are now longer at the peek.

![The four types peeking, in colour and in grey](peek.png)

## What it proves

| Limit | Used | Available |
|---|---|---|
| Background tiles, including digits and a capital alphabet short of J, Q, X and Z | 168 | 256 |
| Sprite tiles | 47 | 256 |
| Sprites on any scanline | at most 8 | 8 |
| Background and sprite palettes | 4 and 4 | 4 and 4 |

- **Three critters and a star fit on the middle row.** So does the finale critter beside one decoy.
- **The soil is the colour every palette shares,** so a lettuce, a carrot or a label sits on it without a box around it.
- **The finale critter needs no free movement.** It's a fixed shape drawn at a hole's position, as the brief asks.

`generate.py` refuses to write a program that breaks the tile, sprite or palette limits. The pictures are captures from Emu198x's NES core, enlarged by whole pixels. The same twenty scenes also appear on its PAL model.

## Rebuild

```sh
python3 generate.py board.asm
asm198x --dialect ca65 board.asm -o board.nes
emu198x-nes --rom board.nes
```

## To settle

- **Does the finale critter stay?** The brief leaves that to this board.
- **The points are examples.** The board shows 10 and 50 to keep the brief's five-to-one ratio; the brief sets no values.
- **The critters haven't been checked against well-known games yet.** The brief asks for that before they're frozen.
- **The dimmed labels are a second screen here.** The game would rewrite the labels' tiles instead, and that hasn't been timed.
- **It hasn't been seen on a television or a real console.**
