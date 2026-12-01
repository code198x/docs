# Rebuild Meteor Storm: a scrolling voyage on the 128K

Status: in discussion. Decisions 1 to 8 are agreed; the rest are open and are settled one at a time with the owner.

## Why

Meteor Storm is today's first Spectrum assembly game: a timed, boosted dodge through a meteor field, accepted after native play, with 36 published lessons. A visual review on 1 December 2026 found it closest of the first games to the bar. It still had an empty black playfield, an unframed status area, a plain font and one small meteor shape. The owner chose a late-era look, as for Dash, Flock and Starfield.

The [Spectrum skill tree](../platforms/sinclair-zx-spectrum/curriculum.md) places the rebuild mid-track as a 128K showcase. It introduces masked sprites over a detailed backdrop, double buffering with the shadow screen, AY music on interrupts, and software scrolling (added with decision 2). Earlier new games teach object pools, collision, the frame clock, dirty rectangles and profiling, and 128K paging. Today's course stays published as the assembly opener until a new first game replaces it, and the rebuild then takes its address.

## Decisions

1. **The design, reopened.** *Agreed 2026-12-01:* the owner chose to rethink the game rather than keep the accepted play exactly. The new core is a **scrolling voyage**.
   - Dodge-and-collect stays, but the game becomes a journey: the storm scrolls as the ship travels a hand-built route through distinct places, such as a belt, a ring planet's shadow and a nebula.
   - The route has forks where the player chooses a safer or a richer path.
   - Boost, lives and checkpoints replace the timed, one-life run.
   - It stays distinct from its neighbours: Starfield (C64) is now the shooter, and the Spectrum BASIC games already have a lander (Touchdown) and a docking game (Drift). It does not add shooting.
2. **Scrolling.** *Agreed 2026-12-01:* Meteor Storm teaches it, and the voyage scrolls vertically.
   - Software scrolling becomes the rebuild's fourth signature technique. It builds on a back buffer from an earlier new game and tile maps from Allotment, so Meteor Storm stays mid-track.
   - The ship flies up the screen and the storm streams down, as today's meteors and stars do. Forks read as left or right branches.
3. **Colour and attribute clash.** *Agreed 2026-12-01:* a single-colour play area, coloured by place. The play area uses one ink and paper at a time, so masked sprites never clash and read cleanly over a detailed backdrop at speed. The colours change by place along the voyage, for example a blue belt or an amber nebula. The status panel and title are in full colour.
4. **The ship.** *Agreed 2026-12-01:* light inertia and free boost.
   - Sideways speed builds up and runs down over a few frames, so dodges feel weighted without being sluggish. This uses fixed-point motion from an earlier game.
   - Boost stays unlimited and doubles the scroll, trading reaction time for distance and points.
   - Keys, and a Kempston or Sinclair joystick, using Allotment's joystick interfaces.
5. **Places and hazards.** *Agreed 2026-12-01:* five places, one new idea each, each with its own colour and backdrop:
   1. an open belt, with meteors in sizes: big ones slow, small ones fast
   2. a dense belt, where the route forks
   3. a ring planet's shadow, where meteors show only as a light sweeps past
   4. a nebula that slows boost and drifts the ship
   5. the storm's heart, combining them before clear space

   Stars to collect appear throughout.
6. **Lives, checkpoints and scoring.** *Agreed 2026-12-01:*
   - Three lives, with an extra one at score milestones. Losing a life restarts the ship at the start of the current place.
   - Score comes from stars, doubled while boosting, and a bonus for taking each place's richer fork. A best score is kept for the session, as today.
   - Game over returns to the title, where an assist option continues from the last place reached.
7. **Layout and graphics.** *Agreed 2026-12-01:* a side panel.
   - The play area is about 24 characters wide, with an 8-character full-colour panel beside it: score, lives, the current place and a voyage map showing the forks taken.
   - Less to redraw each frame than a full-width play area. The target is smooth scrolling at 25 frames a second or better, to be measured by the art board and prototype, not assumed.
   - Masked sprites over a detailed tile backdrop drawn for each place, with meteors in several sizes.
   - **The lessons supply the art,** as for the other rebuilds, and explain how to swap in your own.
   - **Conversion uses Build198x `image`.** It already writes Spectrum `.scr` screens for the title and loading screen. Tiles and masked sprites need a new target, filed before any lesson depends on it.
8. **Sound.** *Agreed 2026-12-01:* a theme for each place.
   - In-play music on two AY channels, with effects on the third.
   - A different theme for each of the five places, changing as the ship crosses into it, so the music marks the journey's progress.
   - A title tune and a game-over phrase.
   - Every tune is our own or clearly licensed, with its provenance kept beside the source.
9. **Machines: 128K models, and the 48K.** Open.
10. **Unit addresses:** where each of today's 36 units redirects. Open.
