# Atari 2600 assembly course proposal

**Status.** The course direction is agreed in principle: a separate introductory module followed by eight games in the order below. The checkpoint designs, finished-game scope and target configurations are proposals for review. Pearl Diver has a playable prototype. The other game designs await their first trials.

**Good games are the priority.** Playtest each game's central decision before expanding it into a lesson sequence. Give each technique a purpose in the game. If a technique weakens the play, revise how it is used or teach it in a later playable version of the game.

A beginner starts by playing a cartridge, changing one visible thing and seeing what the machine did. They then make a one-button game they can share. By the end of the course they can build a scrolling game, measure its display budget and explain which work a modern cartridge can take over. Each module starts with a playable destination and develops the source in working stages. The course has an independent entry point for learners new to programming and assembly.

The Atari 2600 has Code198x pattern material covering a [playfield kernel], [joystick input], a [turn loop], a [tile map] and [one sound effect]. The playfield sample already uses the ACME dialect through Asm198x. These are useful starting points for authoring and comparison. Every routine the learner depends on needs a local explanation and an inspectable source. Use the [Spectrum Meet Assembly module] as a structural precedent and the [unit specification] for checkpoint continuity.

## Meet the Atari 2600

Begin with the console, controller and cartridge. Show what the 6507, TIA and RIOT each contribute while following one button press through the running gate game. The recurring question is how the console knows what to draw next. Use the visible picture to explain registers, memory and instructions. Introduce the stack and subroutines when a later game first needs them. [Atari's Stella Programmer's Guide, sections 2 and 3][Stella guide]

| Checkpoint | Learner action | Observable result |
| --- | --- | --- |
| Play and pause | Play the finished gate game and pause the cartridge in the debugger. Match a pressed button to an input read. | The learner can resume play and explain which part of the machine reads the button and which draws the picture. |
| Change a colour | Use a tiny cartridge listing to follow an immediate load and a store to the background colour register. Change one value, assemble and boot from reset. Trace where execution starts. | The edited ROM boots with the predicted colour. The learner can point to the write that made it change. |
| Draw a frame | Read the reset and frame code in small pieces. Use a counted loop and `WSYNC` to draw two bands. Move one line from one band to the other. | The colour boundary moves one line and the total stays constant. Step through one deliberate extra-line fault to see how the count changes. |
| Draw a shape | Set a playfield bit, then draw a few rows of the diver at a fixed horizontal position. Trace the positioning write once. | One changed playfield bit and one changed sprite bit affect different parts of the picture exactly where predicted. |
| Move with fire | Read fire once per frame. Keep vertical position in RAM. Descend while fire is held and return to the top on release. | A debugger watch shows the position changing during blanking and the next visible frame uses it. The learner can rebuild and show held, released and re-pressed input. |

End with the complete source of the moving diver. The first game takes that code and changes input from holding to move to pressing once to commit. The handoff names the frame loop, sprite drawing and input routine the learner already understands.

## 1. Dive through the gate

**Finished game.** The gate opens and closes on a visible rhythm. Fire sends the diver straight down at a fixed speed. Each clean dive scores a point and returns the diver to the top. A miss ends the streak and permits immediate retry. The gate keeps its phase through the return.

1. **Commit to a dive.** Turn the first frame of a fire press into a launch. Keep descending after release. Check that a held button triggers one launch.
2. **Read the gate.** Draw an open and a closed state, then drive them from a counter. Teach how the travel time to the gate relates to the open window. Have the learner shorten the window and make a prediction before playing.
3. **Resolve a crossing.** Test the gate on the crossing frame. Give success and failure different visible responses and a short sound cue. Replay the last open frame and the first closed one.
4. **Finish the loop.** Show the streak and the result, return the diver and restart cleanly. Check that a successful dive adds exactly one point and a held button through a miss leaves the next decision with the player.

**Trial question.** Can a first-time player read the gate's rhythm, anticipate their arrival and improve within a few attempts?

## 2. Pearl Diver

**Finished game.** Steer through moving fish, collect pearls and reach the surface before air runs out. Banking one, two or three together scores 1, 3 or 6. Carrying more slows ascent and drains air faster. Clearing the seabed advances the level. Start with a complete solo game and add the alternating-turn version after the core loop is accepted.

1. **Bank one pearl.** Add horizontal positioning and a single pickup. Separate touching, carrying and banking. Test the complete trip from surface to seabed and back.
2. **Add one fish and a tank.** Read and clear collision latches, drain and refill air, and restore unbanked pearls on a lost dive. Make pickup, banking and dive loss visible and distinct. Test both ways of losing a dive.
3. **Offer a choice.** Use `NUSIZ` copies and a pearl mask for three pickups. Add the combo and fixed-point ascent. Check each pickup position, every payout and a loss with pearls still carried. Expand to three fish by repositioning one hardware player between bands.
4. **Put the score in sprites.** Start from the working playfield HUD. Use `NUSIZ`, vertical delay and timed graphics writes for a six-digit score presentation. Decide score range and placement after checking legibility and the extra kernel work.
5. **Adapt the cartridge.** Compare NTSC and PAL frame structure and equivalent motion over elapsed time. Add alternating turns with separate scores, lives, levels and seabeds. Check that a turn change preserves the waiting player's state and that final dives and retry work.

**Trial question.** Do players intentionally change their route or timing for another pearl, and can they tell why a dive ended? Use the supplied DASM prototype as the behavioural reference. MAME runs verified one- and three-pearl banking in both regions. Emu198x 0.48.5 reproduced missing missile copies and collisions. Confirm the complete pickup and banking path in the intended learner runtime when the fix is available. [Emu198x #2375]

## 3. Room puzzle

**Finished game.** Explore three small connected rooms and work out how switches change the route to the exit. A second short chapter gives the player a reason to cross a bank boundary and a playable case for comparing period cartridge expansions.

1. **Build one room.** Use floor and wall bits for grid movement and draw the same map. Check that walls drawn on screen match the positions that block movement.
2. **Make the sides independent.** Rewrite the playfield partway through the scanline. Build a room that needs different walls on either side and use the debugger to find the timing window.
3. **Connect rooms.** Add a switch, linked doors and room transitions. Preserve switch state when leaving and returning. Check a complete solution and how the player recovers from an unhelpful move.
4. **Add a banked chapter.** Try an F8 two-bank build and use a second small room set to motivate the switch. Trace the bank selection and control transfer. Verify chapter entry, return or finale, and reset from either bank with the intended persistent state.
5. **Give the game more working memory.** Make an F8SC version with Superchip's 128 extra bytes of cartridge RAM. Use them for a writable room map that remembers a moved object when the player leaves and returns. Trace a write and read through the cartridge's separate RAM windows. Compare the amount of live state with the plain F8 build. [Stella's Superchip documentation]
6. **Load a bonus chapter from tape.** Package a small playable chapter for the Starpath Supercharger. Follow the loader as it brings the program into the cartridge's 6 KB of RAM, then boot and play the chapter. Check the audio load on the intended hardware or describe the image boot if the emulator loads directly. [Supercharger developer interview] · [Stella's Supercharger documentation]

**Trial question.** Can a player infer what a switch changed, and can a learner design and verify a new room? [Existing tile-map pattern][tile map] · [Darrell Spice Jr. on bank switching]

## 4. Paddle target game

**Finished game.** Return a bouncing ball into scoring zones. The contact point across the paddle changes the rebound, so the player can practise placing a shot.

1. **Read the control.** Establish a working paddle measurement and map its range to a visible paddle. Check end stops, centre, steady positions and the input mapping on the learner setup.
2. **Bounce and aim.** Add the ball, walls and paddle. Start with a fixed reflection. Use contact zones to give a centre hit a straighter return and each edge a stronger angle. Test identical incoming paths at different contact points and a fast return near an edge.
3. **Score aimed shots.** Put readable targets across the far edge. Score once per target contact and make misses quick to recover from. Compare deliberate aim with keeping the ball alive.

**Trial question.** Can learners reproduce a shot and explain the difference between their input and the rebound rule? Verify real paddles or the intended emulator's analogue mapping before specifying the final control exercise. [Atari's Stella Programmer's Guide, TIA input ports and PIA controller inputs][Stella guide]

## 5. Two-player beacon contest

**Finished game.** Two players move at once, contest a loose beacon and carry it home. A tag drops it back into play. Approve a first-to-score target after testing round length.

1. **Move together.** Read both joysticks before updating the frame. Test opposing inputs and concurrent movement.
2. **Contest one object.** Represent the beacon as loose or carried by one player. Draw it with the ball where the kernel permits. Start with uncontested pickups, then propose that a simultaneous touch leaves the beacon loose. Reverse the player identities and replay the same inputs.
3. **Make a complete match.** Add tagging, dropping, home zones and round resets. Specify what happens when a tag and a scoring contact occur on the same frame. Exercise both port orders and verify that no frame awards the same point twice.

**Trial question.** Can two people explain who got the beacon and why? Compare outcomes under swapped controllers and verify the two controller mappings and the documented restart controls on the intended setup.

## 6. Garden game

**Finished game.** Tend a few plots with one watering can. Watering takes time while other plots continue to dry. Decide which crop to save and which to bring to harvest before the day ends.

1. **Grow one crop.** Store water and growth separately. Draw dry, growing and ready states with readable shapes. Check what happens at exactly the dry and harvest thresholds.
2. **Care for several plots.** Give each plot its own clock and state. Add limited time and watering. Run a replay that leaves one plot alone while another is tended, then change a drying rate and predict which choice improves the harvest.
3. **Finish the day.** Make the harvest result and retry clear. Build a night-sky pass inspired by the `HMOVE` behaviour used in Cosmic Ark. Measure the register timing and verify the transition back into work on the garden.
4. **Show the harvest.** Try a ChronoColour-inspired end-of-day view as a later playable build. Explain how the colour elements are interleaved. Compare it in motion across the named display configurations and keep the harvest result legible in the normal view.

**Trial question.** Do players prioritise different plots for understandable reasons? The starfield teaches a period effect through later TIA research. ChronoColour gives the learner an example of later homebrew display experimentation. Measure the chosen implementations before promising console compatibility. [Andrew Towers's TIA hardware notes] · [Andrew Davie's ChronoColour development notes]

## 7. Rail-yard dispatch

**Finished game.** Set junctions to direct trains to the right sidings. A busy track makes the player decide which train can wait and which route must clear first.

1. **Route two trains.** Start with one junction, one shared section and two destinations. Set switches and make occupancy visible. Check that a train already committed to a junction keeps its route.
2. **Schedule the yard.** Record each train's route, progress and waiting state. Add deterministic arrivals and a rule for simultaneous requests for the same track. Replay the same schedule, including the last free slot and a blocked exit.
3. **Build one good shift.** Add a short arrival schedule and a result. Test that the player can read the next train and react before committing a switch. Have the learner write a second schedule and explain which arrival creates the new conflict.

**Trial question.** Is the useful challenge deciding who gets a shared track? Keep a small yard until the answer is clear. Garden timers progress independently. Train updates need to respect a shared resource.

## 8. Downhill rally

**Finished game.** Learn one short road, brake for bends and improve the best time across successive runs. Finish the stock version with a readable result and immediate retry. Revisit the same course as a playable CDFJ comparison.

1. **Scroll a straight road.** Separate the car's screen position from progress through the route. Draw a stable road before introducing bends. Check what remains fixed on screen when the course advances.
2. **Drive one bend.** Add acceleration, braking and a clear off-road cost. Build a compact route into a complete run. Replay a bend at two speeds and test the finish boundary and best-time update.
3. **Spend the display budget.** Compare a road updated each scanline with a paired-line version. Measure the busiest line and show what the cheaper version leaves for car graphics or scenery. Schedule engine pitch and a short effect across the TIA channels.
4. **Draw the finish.** Use a wider text kernel for split times or results. Measure what the text costs in cycles, memory and vertical resolution against the earlier numeric result.
5. **Build the assisted edition.** Introduce cartridge assistance through David Crane's DPC in *Pitfall II*, which helps supply graphics data and generate music. Build the rally comparison with CDFJ and try one concrete upgrade, such as denser roadside detail. Preserve the route, controls and scoring. Trace what the cartridge's ARM prepares and what the 6507 sends to the TIA. Test the same timed drive in both editions. Compare newer ELF-based development on Phantom Logic's PXE/Chameleon Cart as a further case study. Use a second assisted build only if it teaches a distinct division of work and the toolchain trial succeeds. [Crane's DPC patent] · [Crane on DPC sound] · [Phantom Logic's Chameleon Cart] · [Gopher2600 cartridge debugging documentation]
6. **Keep a record between sessions.** Try a SaveKey or AtariVox EEPROM build that loads a saved best time and replaces it after a faster run. Test a first run with empty storage and a power cycle after saving. A PlusCart and PlusROM time submission could extend the same results screen if a later trial justifies adding a network service. [Stella's SaveKey and AtariVox documentation] · [PlusCart and PlusROM documentation]

**Trial question.** Can a player improve by reading the road and braking earlier? Can a learner author and verify a second route? [Stella guide] · [Text kernel examples and source] · [SpiceWare's CDFJ overview] · [Gopher2600 cartridge debugging documentation]

## Build, verification and delivery

- **First delivery.** Agree the introductory and gate briefs, then build the finished gate prototype for the opening play experience. Apply the [production workflow] by playing and accepting it before authoring the complete checkpoint chain. The first proof of the authoring workflow is a clean build, cold boot, visible colour edit, counted frame, controlled diver and complete gate run. After that, take Pearl Diver and the room puzzle through their own prototype reviews. The three games together form a coherent first release when commissioned.
- **Assembler.** Try Asm198x with the ACME dialect for new teaching sources, following the existing Atari playfield sample. Verify the chosen source and cartridge output independently on the first checkpoint. Keep the DASM prototype as a reference when developing Pearl Diver's smaller teaching stages. If valid source produces wrong bytes or is rejected, reduce and file the case against Asm198x with the expected bytes or reference assembler result.
- **Emulator and hardware.** Validate the initial NTSC path before teaching PAL differences. Record the actual region, ROM, tool versions, boot method, input and observations. For a differing result, rerun the same ROM and inputs in the reference emulator or on original hardware, then file the smallest useful reproduction against Emu198x. Recheck both the regression and the originating checkpoint after a fix. Verify paddle input, two-controller mappings, display effects and enhanced-cartridge support on their named targets.
- **Test what the learner sees.** For each checkpoint record a visible result or trace, a meaningful boundary, and any deliberate setup. Count frames and scanlines where relevant, measure the busiest paths and exercise rules in a runtime that models TIA collisions. Inspect visuals in motion and listen to sound. A first-time learner trial checks whether the written instructions and debugger steps work.
- **Ship each accepted game.** Provide controls, understandable feedback, a complete play and retry loop, maintained source, a reproducible cartridge build and execution evidence for the named targets. Keep working states in code-samples and use `CodeFromFile` for lesson listings. Verify the site delivery path independently before promising embedded assembly or play. Keep the advanced work inside its game module and link any reusable technique back to its working context.

Resolve the controller targets, advanced display compatibility and cartridge build paths with small executable trials before writing the affected lessons. For cartridge comparisons record the board or mapper, region, load method and runtime. The Atari 2600+ uses emulation and is a separate compatibility target from original hardware. Game titles, balance, layouts and individual release decisions follow their own briefs and playtests. The existing system delivery order remains in the [current work list]. [Atari 2600+ FAQ]

[unit specification]: ../../../specifications/unit.md
[production workflow]: ../../../specifications/content-creation-workflow.md
[current work list]: ../../../work.md
[Spectrum Meet Assembly module]: ../../sinclair-zx-spectrum/assembly/meet-assembly.md
[playfield kernel]: https://github.com/code198x/website/blob/main/src/content/patterns/atari-2600/assembly/rendering/playfield-kernel.mdx
[joystick input]: https://github.com/code198x/website/blob/main/src/content/patterns/atari-2600/assembly/input/read-action.mdx
[turn loop]: https://github.com/code198x/website/blob/main/src/content/patterns/atari-2600/assembly/framework/turn-loop.mdx
[tile map]: https://github.com/code198x/website/blob/main/src/content/patterns/atari-2600/assembly/rendering/tile-map.mdx
[one sound effect]: https://github.com/code198x/website/blob/main/src/content/patterns/atari-2600/assembly/audio/one-effect.mdx
[Stella guide]: https://atarihq.com/danb/files/stella.pdf
[Emu198x #2375]: https://github.com/emu198x/emu198x/issues/2375
[Darrell Spice Jr. on bank switching]: https://spiceware.org/downloads/Atari%202600%20Homebrew.pdf
[Andrew Towers's TIA hardware notes]: https://retroisle.com/atari/vcs/Technical/Hardware/TIAnotes.php
[Andrew Davie's ChronoColour development notes]: https://forums.atariage.com/topic/324173-software-sprite-system/
[Text kernel examples and source]: https://forums.atariage.com/topic/317782-text-kernel-approaches/
[SpiceWare's CDFJ overview]: https://forums.atariage.com/topic/297759-part-1-cdfj-overview/
[Gopher2600 cartridge debugging documentation]: https://github.com/JetSetIlly/Gopher2600#readme
[Stella's Superchip documentation]: https://stella-emu.github.io/changelog.html
[Supercharger developer interview]: https://www.atarimania.com/mags/pdf/atari-2600-connection-014.pdf
[Stella's Supercharger documentation]: https://stella-emu.github.io/docs/index.html
[Crane's DPC patent]: https://patents.google.com/patent/US4644495A/en
[Crane on DPC sound]: https://forums.atariage.com/topic/28149-pitfall-2-how-does-the-sound-travel-from-the-cart/
[Phantom Logic's Chameleon Cart]: https://phantomlogicstudios.com/
[Stella's SaveKey and AtariVox documentation]: https://stella-emu.github.io/docs/
[PlusCart and PlusROM documentation]: https://pcart.firmaplus.de/pico/
[Atari 2600+ FAQ]: https://atari.com/products/atari-2600-plus
