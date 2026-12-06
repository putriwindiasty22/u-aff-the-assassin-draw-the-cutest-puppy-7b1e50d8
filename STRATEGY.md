# Strategy — Draw the Cutest Puppy

## The idea

One puppy, front and centre, filling most of the frame — a sitting golden
puppy looking straight at the viewer with a happy tongue-out smile. The
whole image is built to land the "aww" in the first half-second: a huge
round head, oversized sparkling eyes, and floppy ears are the three things
a viewer reads before anything else, so they get the most space and the
strongest contrast.

## Composition

- **Centre-weighted portrait.** The puppy sits dead centre on a soft
  ground patch, head in the upper half, body and tiny paws below. Nothing
  competes with the face; the background is a plain warm gradient with
  only faint paw prints, hearts and sparkles as decoration.
- **Big head, small body.** The head is roughly as wide as the body is
  tall — the classic cute (baby-like) proportion. The ears flop down
  beside the head rather than pointing up, which keeps the silhouette
  soft and round.
- **Eye line first.** The two big dark eyes sit on the horizontal centre
  of the head, each with two white sparkle highlights, so the gaze is the
  first thing the eye meets. Small curved eyebrow tufts above them add
  expression without breaking the roundness.

## Colour

- **Warm and edible.** Golden-tan fur (`#F2C184`) on a peach-cream
  gradient background (`#FFE9D6` → `#FFD9B8`), cream muzzle and belly,
  rich brown ears (`#8B5A2B`) for contrast against the fur.
- **Three small saturated accents** carry the charm: the pink tongue and
  blush cheeks, the red collar with a gold bell, and the pink floating
  hearts. Everything else stays in the same warm family so the accents
  pop without clashing.
- **Soft light.** A faint sun glow in the top-right corner, a gentle
  highlight on the forehead, and a soft contact shadow under the paws
  give the flat cartoon shapes a little depth without any harsh edges.

## Details that sell "cute"

- Oversized round eyes with double highlights (the sparkle is what makes
  them look alive and pleading).
- A heart-shaped lighter tuft on the forehead and a cream muzzle patch.
- Pink blush cheeks, a small dark triangular nose, and a tongue sticking
  out slightly off-centre — playful, not perfect.
- Tiny front paws with three toe lines each, back paws splayed at the
  sides, and a short tail curled up in a wag behind the body.
- A red collar with a golden bell: the one "pet" prop, which tells the
  viewer instantly this is someone's beloved puppy.

## Technique

Pure Pillow vector-style drawing in `render.py`: ellipses, rounded
rectangles, arcs and polygons on a 2× supersampled canvas, downscaled
with Lanczos to the final 1024×1024 PNG. Everything is drawn from fixed
coordinates, so the output is fully deterministic — the same bytes on
every run. No image files, no fonts, no network, no randomness.
`render.py` runs locally only; the graded entrypoint `main.py` is
stdlib-only and simply delivers the pre-rendered `entry.png` (the
grader's Python image has no Pillow).
