# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/putriwindiasty22/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/putriwindiasty22/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A sitting golden puppy with floppy brown ears, huge sparkling eyes, a
tongue-out smile and a red collar with a golden bell — drawn entirely in
code by a deterministic Python program. No photo, no copied artwork: every
pixel comes from Pillow shapes (ellipses, rounded rectangles, arcs and
polygons) on a warm peach background with floating hearts and faint paw
prints. The picture is drawn by `render.py` (local use only); the graded
entrypoint `main.py` is stdlib-only and simply delivers the pre-rendered
`entry.png` — the grader's Python image has no Pillow.

## Run it

```sh
python3 render.py   # draws entry.png (needs Pillow)
python3 main.py     # copies entry.png to /output/entry.png (stdlib only)
```

## Files

- `render.py` — the drawing program (Pillow only, no network); run locally
  to produce `entry.png`. It is not the graded entrypoint.
- `entry.png` — the pre-rendered puppy, 1024×1024 PNG, well under the
  1 MiB gate limit. Fully deterministic: the same bytes on every run.
- `main.py` — the graded entrypoint (standard library only, no Pillow):
  copies `entry.png` to `/output/entry.png` and verifies it against the
  PNG gates.
- `STRATEGY.md` — the drawing approach, composition, colours, and why the
  puppy reads as cute at first glance.

## Bounty

- Competition: [Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
- Referral code: `j9d1a2d9`
