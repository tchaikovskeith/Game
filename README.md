# Game 3 — Collect the Butterflies 🦋🌷

A garden-themed, mobile-friendly digital transformation (Dx) learning game.

## How to play

1. Select **I'm ready — start 3:00**. The 3-minute timer starts only after this click.
2. For each of five workplace situations, choose **one Dx skill** and **one soft skill**.
3. A correct match brings its butterfly to a flower bud and makes a calla lily bloom. An incorrect match reveals the correct skill pairing and its short lesson.
4. After five situations—or when the countdown reaches **00:00**—the final score appears.
5. Select **Download my score (JPG)** to save a garden-themed scorecard that includes butterflies collected, situations answered, and time remaining. **Play again** starts a fresh attempt.

## Play online

If GitHub Pages is enabled for the main branch, open:

https://tchaikovskeith.github.io/Game/

Otherwise enable Pages under **Settings → Pages → Build and deployment → Deploy from a branch → main → /(root)**.

## Curriculum note

**Only the first scenario and pair (Process + Communication) were confirmed from the provided instructions.** The other four questions and pairings remain *illustrative examples*. Please confirm the lists and answer keys for Games 1 and 2 before using this in formal training.

To edit the scenario texts, digital transformation and soft-skill labels, correct pairs, or lessons, edit the `GAME_CONFIG` object in `index.html`.

## Technical notes

- Single self-contained `index.html`; no build step or third-party JavaScript libraries.
- Countdown uses a real elapsed-time deadline (including while a tab is in the background).
- The JPG scorecard is produced locally in the player's browser and **is not uploaded**.
- The interface includes keyboard-focus styles and respects reduced-motion settings.
