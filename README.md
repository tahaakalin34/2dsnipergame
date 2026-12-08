# 2D Sniper Game · Slingshot Bird Hunt

A small **2D arcade shooter written in Python with Pygame**, built as my **year-end project
for 9th grade (my first year of high school)**.

The idea was simple: instead of a rifle and crosshair, you aim with a **slingshot**. Birds
fly across a sky-blue background, you click them to score, and the game slowly gets harder
the better you get.

## Gameplay

- Birds spawn randomly and fly around the screen, bouncing off the edges and changing
  direction slightly, so they never move in a straight predictable line.
- Each bird lives for only a short time (1.5 – 2.5 s), so you have to be quick.
- Aim with the **slingshot crosshair** that follows the mouse; the normal cursor is hidden.
- **Left click** on a bird → it is hit, you get **+1 point** and a slingshot sound plays.
- **Miss** (click while birds are on screen but hit nothing) → **−1 point** (never below 0).
- Difficulty ramps up with your score:
  - spawn delay drops from 1000 ms down to 400 ms
  - the number of birds on screen grows from 5 up to 10
- `Esc` or closing the window quits.

## Features

- **Everything drawn in code** — the slingshot crosshair and the birds are generated with
  `pygame.draw` at runtime, no image assets needed.
- **Pixel-art birds** — each bird is a 16×16 pixel map rendered at the target size, with a
  random colour palette (gold, steel blue, red, green, orange), an eye and a beak.
- **Wing-flip animation** — the sprite is mirrored based on horizontal direction, so birds
  always face where they are flying.
- **Parallax-ish clouds** — procedurally generated clouds drift slowly across the sky.
- **Sound** — a slingshot shot effect and looping background music, loaded from `sounds/`
  and skipped gracefully if the files are missing (the game then runs silent).
- **Frame-rate independent loop** — `clock.tick(60)` with `asyncio` so the same file can
  also run in a browser/Pyodide environment.

## Controls

| Input | Action |
|---|---|
| Mouse move | Aim the slingshot |
| Left click | Shoot |
| `Esc` | Quit |

## Requirements

- Python 3.9+
- [pygame](https://www.pygame.org/) (`pip install pygame`)

## Run

```bash
pip install pygame
python 2dsnipergame.py
```

Optional: keep the `sounds/` folder next to the script (`slingshot.mp3`,
`backgroundmusic.mp3`). Without it the game still runs, just without audio.

## Build a standalone .exe

```bash
pip install pyinstaller
pyinstaller 2dsnipergame.spec
```

Output: `dist/2dsnipergame.exe`

## Project structure

```
2dsnipergame.py     # the whole game: loop, sprites, spawning, scoring, audio
2dsnipergame.spec   # PyInstaller build configuration
sounds/             # slingshot.mp3 + backgroundmusic.mp3
```

## What I learned

This was my first bigger Python project, and most of it was written by figuring things out
step by step:

- structuring a game loop with **delta-time / fps clock** instead of a busy loop
- drawing with primitives (`draw.rect`, `draw.circle`, `draw.line`) and building sprite
  surfaces with `SRCALPHA`
- turning a 16×16 grid of numbers into a scaled, coloured pixel-art sprite
- simple **collision detection** with a distance check instead of rectangles
- game feel: spawn timing, difficulty curve, feedback with sound and score
- handling missing assets so the program never crashes because of a file

## Note

The in-game text is in Turkish because it was made for a Turkish school project; the code
itself is plain Python and easy to translate.
