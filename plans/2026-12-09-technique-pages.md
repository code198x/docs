# Technique pages that show their workings

**Status:** Proposal, 9 December 2026. The owner agreed to the direction and asked for this brief. Nothing here is built.

## Bottom line

Rebuilding Meteor Storm in layers produces working, checked code for a dozen techniques. I propose three things so that code reaches the whole site, in this order:

1. **Generated "where it's used" links** between technique pages and the lessons that teach them.
2. **A pilot "one problem, several answers" page** for collision detection.
3. **A workings switch** that draws what a running game knows over what it shows.

A fourth idea, the same answer on four machines, waits until the pilot proves the page type.

## Why

The [charter](../PROJECT.md) gives each part of the site a job. A lesson is where a reader first learns a technique. A Pattern Library entry is where they look up an implementation to adapt. A Vault entry surveys the approaches and their history. Today these are linked by hand, where they are linked at all, and a reader who learns collision in a lesson is not shown that the Vault compares five ways to do it.

## 1. Where it's used

Every Vault technique entry and Pattern Library entry lists the lessons and games that teach or use it. Every unit's close links to its entries.

The skill tree already maps techniques to productions, so the links can be generated from it and cannot drift. The first step is to check how the tree's data reaches the website today, which I have not done. The tree's technique names and the Vault's entry names differ in places, so the tree needs one field naming each technique's entries.

**Done when** a reader on any unit of the slice can reach its technique's Vault and Pattern Library entries in one step, and back.

## 2. The collision pilot

The owner said on 9 December 2026 that this is either a Pattern Library technique or an extension of the Vault's [collision detection](https://code198x.com/vault/techniques/collision-detection/) entry, which links on to a deeper explanation of each approach. It is not a new kind of page.

I propose the second: the live scene goes into the Vault entry, beside the survey it illustrates, and each approach links to its own Pattern Library entry for the implementation. That keeps the Vault as the place to compare and the Pattern Library as the place to adapt. The layer that teaches a hit links to both.

**What the reader does.** A ship and a rock from Meteor Storm sit on a real Spectrum screen. The reader drags the rock, or steers the ship, and chooses the test:

- a plain bounding box round each picture
- the inset box the game uses, one for each rock size
- a pixel test

**What the page shows.**

- The boxes, drawn over the picture.
- The verdict of every test at once, so the reader sees where they disagree: the plain box that hits an empty corner, and the inset box that lets a pixel graze through.
- A map of every position where two tests disagree, computed by running each test at each offset.
- The cost of each test, if it can be measured honestly (see below).

**What it is not.** It does not teach the test for the first time; the layer does. It does not hold the implementations; the Pattern Library does.

**Done when** a reader can find, by dragging, a position where each pair of tests disagrees, and the owner has used the page and judged it worth repeating for another technique.

## 3. The workings switch

One toggle on a running game draws what the program knows: hit boxes over the rocks, the object pool's slots filling and emptying, the course's next events. It uses the same overlay code as the pilot.

It needs the program's addresses, which the assembler's symbol output gives, and a description of each record's layout, which the lesson would supply.

**Done when** layer 2's running game can show its pool and its hit boxes.

## What I checked, and what I did not

Read from the website's main branch and its installed emulator package on 9 December 2026:

- **Reading the machine works today.** The lesson components already read memory from the running Spectrum, read its picture as pixels, and stop, step and run to an address. Overlays need nothing new from the emulator.
- **Cost is unproven.** The step call returns a number that may be the time the step took, but I have not confirmed what it counts. If it is not usable, the page shows costs measured by the native checks instead, and says so.
- **My copy of the package may be stale.** The installed package reports version 0.7.0 and the site's manifest asks for 0.51.1. The interface must be read again from the version the site ships.
- **Dragging** needs a way to place the rock. Writing the rock's position into memory is simplest, but the emulator's web interface shows no call to write memory. Loading a prepared state, or steering with keys only, are the fallbacks.

## Custom fonts

The owner asked whether the site covers custom fonts, since so many games had one. It is thin:

- The Vault has [UDGs](https://code198x.com/vault/techniques/udg/), which covers the Spectrum's 21 user-defined characters, and character graphics. It has no entry on games replacing the whole character set.
- The Pattern Library has custom glyphs on sixteen machines, which treats characters as picture slots. The Spectrum's character-printing pattern uses the ROM's letters and names a custom font only as the alternative.

So there are two gaps: a Vault entry on custom character sets and why games had them, and a Spectrum pattern for printing from your own font. Meteor Storm's layer 3 will have the checked code for the second.

**Font packs.** The owner suggested offering them. The owner's thinking on 9 December 2026 is that they belong in a separate resources section, still to be confirmed. The site has no such section today, so it is a new part of the site and needs its own short proposal: what counts as a resource, and what else would live there. I would offer packs of our own design: a handful of complete 8×8 sets in distinct styles, each a file a reader includes, with the editor the lessons already give for artwork. Fonts taken from published games are their owners' work, so those are described and cited in the Vault, not shipped. A pack is an asset, so it would follow the asset courses' rules.

## Open questions for the owner

- **Which code does the pilot start from?** The collision scene needs working routines for the ship, the rocks and each test. Today those exist only in the approved prototype. The slice will produce checked versions when it reaches layer 2. Starting now from the prototype is sooner and what it finds can shape the lessons, but some of it would be redone. Waiting avoids that. I recommend starting now, because the three tests are small routines that stand apart from the game.
- **The resources section:** what it is, and what besides font packs belongs in it.
