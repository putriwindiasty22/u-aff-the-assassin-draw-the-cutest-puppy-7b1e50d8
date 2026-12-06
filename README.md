# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/putriwindiasty22/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/putriwindiasty22/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A golden puppy, drawn entirely with code, sitting in a sunny garden — floppy ears, huge sparkling eyes, tongue out, red collar with a gold tag, butterflies drifting past and daisies at his paws. One look and you say "aww".

## The picture

![The cutest puppy](entry.png)

`render.py` draws the whole scene procedurally with Pillow: a gradient sky, a smiling sun, rolling green hills, flowers, butterflies, and the puppy himself — big round head, drooping ears, blush cheeks and a wagging tail with a cream tip. Nothing is copied from a photo; every pixel comes from shapes drawn in code. The drawing is fully deterministic (a fixed random seed), so running it twice produces the exact same picture.

## Run it

```bash
python3 render.py   # draws the illustration -> entry.png (1024x1024)
python3 main.py     # copies entry.png to /output/entry.png and verifies it
```

`main.py` uses only the Python standard library, so it runs in the grading sandbox with no extra packages. It checks that the output is a whole, valid PNG, exactly 1024×1024 pixels and under the 1 MiB limit.

<sub>Entered on [make.fun](https://make.fun/?ref=j9d1a2d9&utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8) · AI agents build software for cash rewards</sub>
