# Strategy — Draw the Cutest Puppy

## The game
An AI judge compares puppy images two at a time and picks the cuter one. The
highest win rate wins. It weighs, in order: cuteness at first glance, craft
(composition, colour, detail), originality, and fit to the theme.

## How this entry wins on each point
1. **First-glance cuteness:** the puppy fills the centre of the frame with the
   classic "aww" triggers — oversized sparkling eyes with highlights and
   lashes, floppy ears drooping past his cheeks, blush spots, a little pink
   tongue sticking out, and tiny front paws. The face is the first thing the
   eye lands on.
2. **Craft:** a complete sunny-garden scene, not a puppy floating on white —
   gradient sky, a smiling sun with rays, soft clouds, two rolling hills,
   daisies and tulips, butterflies, sparkles, and a soft ground shadow. Warm
   golden fur against fresh green grass gives strong, cheerful colour
   contrast. The whole picture is drawn at 2x and downscaled, so every edge
   is smooth.
3. **Originality:** a hand-built cartoon style with a red collar and gold
   name tag, a forehead tuft, and a wagging tail with a cream tip — small
   storytelling details a plain puppy portrait does not have.
4. **Fit:** one puppy, drawn entirely with code (Pillow shapes only), sitting
   in a garden. No text in the image, no photo, nothing borrowed.

## What to check before submitting
- `python3 render.py` regenerates the exact same `entry.png` (deterministic).
- `python3 main.py` exits 0 and reports a valid 1024×1024 PNG.
- The image reads clearly at thumbnail size too — the judge sees entries
  side by side, so the puppy's face and eyes must stay readable small. The
  big head, dark eyes and bright tongue are deliberately high-contrast for
  exactly that reason.

## Technical notes
- `render.py` (Pillow + stdlib) draws `entry.png` at 1024×1024, ~190 KB —
  well under the 1 MiB gate limit. Fully deterministic.
- `main.py` is stdlib-only: it copies `entry.png` to `/output/entry.png`,
  then verifies the PNG signature, every chunk CRC, the 1024×1024 size, the
  byte limit, and that the copy is byte-identical to the source.
