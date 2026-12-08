# Jam Jar — design stress pass, 7 December 2026

Against the [brief](brief.md) as drafted on 7 December 2026, and its accepted [prototype](prototype.md). The pass looks for ways a player can break the design, not for matters of taste.

**Limits of this pass:** the brief's author ran it, so it is a first pass. Garage Door's passes were run by a separate reviewer; an independent pass should follow before the brief is agreed.

## Findings

### BREAKS

**B1. Two fireflies in one cell, and one goes invisible.**
- **Scenario:** a firefly drifts onto a cell another firefly occupies, or a new one appears there. Both are drawn in the same cell. When one moves away, it prints a space over its old cell, erasing the other. The hidden firefly's cell now has the empty attribute, so the jar moving onto it doesn't detect a catch. It stays invisible until its own turn redraws it.
- **The brief:** says a new firefly appears "at a random empty cell", but the prototype only avoids the jar's cell. Drift doesn't check for other fireflies at all.
- **Direction:** a firefly may not drift onto another (it stays put that turn), and spawning picks only cells whose attribute is empty.

**B2. Night 7 may be unwinnable.**
- **Scenario:** the target rises by 6 a night to 56, while glows shorten twice. In native play the owner filled 44 on night 5 and failed night 6's 50. The best possible rate is bounded by the jar's pace (about 3.5 cells a second) and by how often bright and flashing fireflies occur. Nobody knows whether 56 can be reached.
- **What breaks:** a week the player can never finish breaks the finished-game promise, and unlimited retries make it a wall rather than a challenge.
- **Direction:** measure an upper bound with a scripted greedy player in Emu198x, then set the last target below what a good human reaches. Alternatively, let targets rise more slowly after night 4.

### BLEEDS

**BL1. Waiting for the flash.**
- **Scenario:** glow stages are fully visible and deterministic: a yellow firefly turns into a 5-point flash after a known number of its turns. The player parks beside one yellow firefly and waits, catching it as it flashes. Fireflies drift only on half their turns and only one cell, so a parked jar rarely loses its mark.
- **What bleeds:** the intended decision (near, bright or about to go out) collapses into "shadow one and wait" whenever there's time. The tension the dusk should create disappears on early nights.
- **The prototype:** the owner's 36 on night 1 suggests a mix of strategies in practice. It's untested whether waiting is simply better.
- **Direction:** pick one. (a) A firefly next to the jar drifts away from it on its turn, so waiting costs chasing. (b) Its flash lasts 1 or 2 turns at random, so waiting risks losing it. (c) Accept it on nights 1 and 2 and let shorter glows erode it later. (a) adds the most play and stays in budget, because it's a comparison of positions.

**BL2. Unlimited retries remove failure.**
- **Scenario:** a failed night repeats with no cost, so the week can be finished by attrition.
- **What bleeds:** the week's arc carries no stakes beyond time.
- **Direction:** keep unlimited retries, because this is a first game and kindness fits the story, but show the week's retries on the closing screen so there is something to improve. The brief already does; the owner should confirm.

**BL3. Every night looks the same.**
- **Scenario:** across seven nights only the target and the glow lengths change. The garden, the five fireflies and the dusk are identical.
- **What bleeds:** boredom by night 4, especially when replaying failed nights.
- **Direction:** one small visible change per night, within budget: the moon's phase in the final sky step, a different garden border, or one more firefly from night 4 (which costs pace, so measure it). Avoid map features, which belong to Two Moons.

**BL4. Camping the spawn.**
- **Scenario:** new fireflies appear anywhere, including next to the jar. A jar parked mid-garden occasionally gets free catches.
- **What bleeds:** little. It's chance, and the drift is slow.
- **Direction:** spawn at least three cells from the jar. Cheap, and it keeps catches earned.

### BLEMISHES

**M1. The clock pauses during beeps.** `BEEP` stops the frame interrupt, so `FRAMES` doesn't advance while a catch sounds. Each catch lengthens the night by a hundredth of a second. Negligible, but the lesson that teaches `FRAMES` should say so.

**M2. No pause.** A first game played by beginners will be interrupted. *Direction:* H pauses; the clock should count only frames played (store the pause length and add it to the start time).

**M3. Catch feedback is only a beep and a number.** Nothing shows +1, +3 or +5 at the catch. *Direction:* flash the jar's new light rows briefly, or show the value at the catch cell for one pass.

**M4. One key per pass.** `INKEY$` reads one key, so holding two directions picks one unpredictably. Fine for four-way movement, but the brief should say "four directions, one at a time", and Reading the Keyboard later shows why.

**M5. The gauge rounds down.** A jar at 19 of 20 shows fifteen sixteenths, which reads as clearly short. That's acceptable and honest. The status line shows the exact number.

**M6. The seventh night's ending is new.** The prototype has no week and no closing screen; the brief adds them. They need building and playing like everything else.

## Coverage of the ten attacks

1. **Dominant strategy:** BL1.
2. **Tension collapse:** BL1 and BL2.
3. **Unwinnable states:** B2.
4. **Verb interactions:** B1 (drift and spawn), M1 (beep and clock).
5. **Edges and mid-states:** B1, M5.
6. **Boredom:** BL3.
7. **Discoverability:** M3. The stages' values are told on the story screen but never shown in play.
8. **The era bar:** BL3 and M6. A 1982–83 BASIC game of this scale would ship with a week and a closing screen; music is not expected.
9. **Pedagogy collision:** none of the directions above needs a technique the track hasn't taught by then. BL1(a) uses comparisons, B1 and BL4 use `ATTR` and comparisons, and M2 uses `FRAMES` arithmetic. The brief's note stands: `DIM`, `ATTR` and `FRAMES` move earlier than the current courses teach them.
10. **Wants:** M2 (pause), M3 (seeing what a catch was worth) and BL3 (something new each night).

## Gating

**Before the brief is agreed:** B1 and B2 need stated rules and a measured last target, and the owner chooses BL1's direction and confirms BL2's.

**Before lessons:** BL3, BL4 and M2 to M6 as stated, then a second native play of the revised prototype, and an independent stress pass.
