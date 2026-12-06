#!/usr/bin/env python3
"""Render the golden puppy illustration to entry.png (local use only).

This is the drawing program: it draws ONE original cute puppy
illustration entirely with code (PIL shapes only, no image files, no
network) and writes it to ``entry.png`` next to this file, in the repo
root, at 1024x1024 PNG.

``render.py`` is NOT the graded entrypoint — it needs Pillow, which the
grader's pinned python:3.13 image does not have. The graded entrypoint
is ``main.py`` (stdlib-only): it just copies this pre-rendered
``entry.png`` into the output directory and verifies it against the
make.fun PNG gates.

Run:  python3 render.py
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024          # final image size (square)
SS = 2               # supersampling factor for smooth edges
W = SIZE * SS        # working canvas size
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "entry.png")

# ---------------------------------------------------------------- palette
CREAM_TOP = (255, 233, 214)
CREAM_BOT = (255, 214, 178)
SUN_GLOW = (255, 244, 214)
FUR = (242, 193, 132)        # warm golden tan
FUR_DARK = (222, 164, 94)     # shading
FUR_LIGHT = (250, 214, 165)   # highlight
EAR = (139, 90, 43)           # floppy ears, rich brown
EAR_INNER = (176, 124, 72)
MUZZLE = (255, 243, 224)      # cream muzzle / chest
NOSE = (58, 42, 34)
EYE = (43, 27, 18)
TONGUE = (255, 143, 163)
TONGUE_DARK = (235, 110, 135)
BLUSH = (255, 150, 150)
COLLAR = (229, 87, 46)
GOLD = (255, 198, 73)
HEART = (255, 120, 140)
SHADOW = (214, 150, 104)
GROUND = (255, 226, 196)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def heart(draw, cx, cy, s, fill):
    """Draw a small heart centred at (cx, cy), size s (width)."""
    r = s / 4.0
    # two lobes
    draw.ellipse([cx - 2 * r, cy - r, cx, cy + r], fill=fill)
    draw.ellipse([cx, cy - r, cx + 2 * r, cy + r], fill=fill)
    # bottom triangle
    draw.polygon(
        [(cx - 2 * r, cy), (cx + 2 * r, cy), (cx, cy + 1.9 * r)], fill=fill
    )


def paw_print(draw, cx, cy, s, fill):
    """A little paw print: one big pad + three toes."""
    draw.ellipse([cx - 0.32 * s, cy - 0.10 * s, cx + 0.32 * s, cy + 0.34 * s],
                 fill=fill)
    for dx, dy in ((-0.38, -0.42), (0.0, -0.52), (0.38, -0.42)):
        draw.ellipse([cx + dx * s - 0.13 * s, cy + dy * s - 0.13 * s,
                      cx + dx * s + 0.13 * s, cy + dy * s + 0.13 * s],
                     fill=fill)


def soft_ellipse(base, box, fill, blur, alpha=255):
    """Paint a blurred ellipse onto the base image (soft glow/shadow)."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=fill + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(layer)


def draw_puppy():
    img = Image.new("RGBA", (W, W), CREAM_TOP + (255,))
    draw = ImageDraw.Draw(img)

    # --- warm vertical gradient background -------------------------------
    for y in range(W):
        t = y / W
        draw.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, CREAM_BOT, t) + (255,))

    # --- soft sun glow, top right (kept faint so it never reads as a smudge)
    soft_ellipse(img, [W * 0.72, -W * 0.18, W * 1.08, W * 0.20],
                 SUN_GLOW, W * 0.05, alpha=110)

    # --- faint decorative paw prints drifting in the background -----------
    deco = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    for (px, py, ps, rot) in [
            (0.10, 0.16, 0.030, -20), (0.86, 0.30, 0.026, 15),
            (0.16, 0.78, 0.028, 25), (0.90, 0.72, 0.024, -12),
            (0.70, 0.10, 0.022, 10), (0.30, 0.06, 0.020, -8)]:
        # each print on its own layer so it can be tilted by its own angle
        # (the earlier version drew them all upright and ignored `rot`)
        one = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        od = ImageDraw.Draw(one)
        paw_print(od, px * W, py * W, ps * W, (255, 255, 255))
        one = one.rotate(rot, center=(px * W, py * W),
                         resample=Image.BICUBIC)
        deco.alpha_composite(one)
    # fade the decorations to a whisper
    alpha = deco.split()[3].point(lambda v: int(v * 0.35))
    deco.putalpha(alpha)
    img.alpha_composite(deco)
    draw = ImageDraw.Draw(img)

    # --- ground patch + soft contact shadow -------------------------------
    draw.ellipse([W * 0.16, W * 0.845, W * 0.84, W * 0.955], fill=GROUND + (255,))
    soft_ellipse(img, [W * 0.24, W * 0.86, W * 0.76, W * 0.93],
                 SHADOW, W * 0.02)

    cx = W * 0.50  # puppy centre x

    # --- wagging tail (behind body, right side, low and curled) -----------
    tail = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    td = ImageDraw.Draw(tail)
    td.line([(0.685 * W, 0.845 * W), (0.745 * W, 0.815 * W),
             (0.775 * W, 0.755 * W)],
            fill=FUR + (255,), width=int(0.05 * W), joint="curve")
    td.ellipse([0.748 * W, 0.715 * W, 0.802 * W, 0.769 * W],
               fill=FUR_LIGHT + (255,))
    img.alpha_composite(tail)
    draw = ImageDraw.Draw(img)

    # --- body: sitting puppy, wide and round ------------------------------
    draw.ellipse([cx - 0.205 * W, 0.585 * W, cx + 0.205 * W, 0.895 * W],
                 fill=FUR + (255,))
    # belly / chest patch
    draw.ellipse([cx - 0.115 * W, 0.640 * W, cx + 0.115 * W, 0.885 * W],
                 fill=MUZZLE + (255,))
    # fur shading on the body's left side
    shade = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    sd.ellipse([cx - 0.205 * W, 0.585 * W, cx - 0.02 * W, 0.895 * W],
               fill=FUR_DARK + (255,))
    shade = shade.filter(ImageFilter.GaussianBlur(W * 0.025))
    alpha = shade.split()[3].point(lambda v: int(v * 0.20))
    shade.putalpha(alpha)
    img.alpha_composite(shade)
    draw = ImageDraw.Draw(img)

    # --- back paws splayed at the sides -----------------------------------
    for sx in (-1, 1):
        px = cx + sx * 0.225 * W
        draw.ellipse([px - 0.065 * W, 0.815 * W, px + 0.065 * W, 0.885 * W],
                     fill=FUR + (255,))
        draw.ellipse([px - 0.045 * W, 0.830 * W, px + 0.045 * W, 0.875 * W],
                     fill=MUZZLE + (255,))

    # --- front paws, tiny, side by side -----------------------------------
    for sx in (-1, 1):
        px = cx + sx * 0.082 * W
        draw.ellipse([px - 0.062 * W, 0.795 * W, px + 0.062 * W, 0.885 * W],
                     fill=MUZZLE + (255,))
        # three little toe lines
        for k in (-1, 0, 1):
            tx = px + k * 0.032 * W
            draw.line([(tx, 0.845 * W), (tx, 0.878 * W)],
                      fill=(190, 140, 100, 255), width=int(0.004 * W))

    # --- floppy ears: long rounded flaps drooping beside the head ---------
    for sx in (-1, 1):
        ex = cx + sx * 0.225 * W
        ear = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        ed = ImageDraw.Draw(ear)
        # outer flap: a tall rounded shape, narrow at the top
        ed.rounded_rectangle([ex - 0.058 * W, 0.27 * W,
                              ex + 0.058 * W, 0.575 * W],
                             radius=int(0.050 * W), fill=EAR + (255,))
        # inner ear, slightly lighter and shorter
        ed.rounded_rectangle([ex - 0.034 * W, 0.315 * W,
                              ex + 0.034 * W, 0.50 * W],
                             radius=int(0.030 * W), fill=EAR_INNER + (255,))
        # tilt the flap outward so it flops away from the head
        ear = ear.rotate(sx * 14, center=(ex, 0.28 * W),
                         resample=Image.BICUBIC)
        img.alpha_composite(ear)
    draw = ImageDraw.Draw(img)

    # --- head: big and round ----------------------------------------------
    hy = 0.415 * W  # head centre y
    draw.ellipse([cx - 0.235 * W, hy - 0.185 * W,
                  cx + 0.235 * W, hy + 0.185 * W], fill=FUR + (255,))
    # forehead patch: a lighter heart-shaped tuft between the ears
    heart(draw, cx, hy - 0.145 * W, 0.085 * W, FUR_LIGHT + (255,))
    # soft top-light on the head
    hl = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([cx - 0.16 * W, hy - 0.185 * W, cx + 0.10 * W, hy - 0.02 * W],
               fill=(255, 255, 255, 255))
    hl = hl.filter(ImageFilter.GaussianBlur(W * 0.03))
    alpha = hl.split()[3].point(lambda v: int(v * 0.30))
    hl.putalpha(alpha)
    img.alpha_composite(hl)
    draw = ImageDraw.Draw(img)

    # --- muzzle: cream patch ----------------------------------------------
    draw.ellipse([cx - 0.135 * W, hy + 0.015 * W,
                  cx + 0.135 * W, hy + 0.175 * W], fill=MUZZLE + (255,))

    # --- big round eyes ----------------------------------------------------
    eye_y = hy - 0.045 * W
    for sx in (-1, 1):
        ex = cx + sx * 0.105 * W
        r = 0.047 * W
        draw.ellipse([ex - r, eye_y - r, ex + r, eye_y + r], fill=EYE + (255,))
        # sparkle highlights — the "aww" is in the eyes
        draw.ellipse([ex - 0.028 * W, eye_y - 0.030 * W,
                      ex + 0.004 * W, eye_y + 0.002 * W],
                     fill=(255, 255, 255, 255))
        draw.ellipse([ex + 0.014 * W, eye_y + 0.012 * W,
                      ex + 0.030 * W, eye_y + 0.028 * W],
                     fill=(255, 255, 255, 255))
        # tiny eyebrow tuft above each eye
        draw.arc([ex - 0.045 * W, eye_y - 0.085 * W,
                  ex + 0.045 * W, eye_y - 0.015 * W],
                 start=200, end=340, fill=FUR_DARK + (255,),
                 width=int(0.008 * W))

    # --- blush cheeks -------------------------------------------------------
    for sx in (-1, 1):
        bx = cx + sx * 0.175 * W
        by = hy + 0.075 * W
        bl = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bl)
        bd.ellipse([bx - 0.038 * W, by - 0.022 * W,
                    bx + 0.038 * W, by + 0.022 * W], fill=BLUSH + (255,))
        bl = bl.filter(ImageFilter.GaussianBlur(W * 0.012))
        alpha = bl.split()[3].point(lambda v: int(v * 0.75))
        bl.putalpha(alpha)
        img.alpha_composite(bl)
    draw = ImageDraw.Draw(img)

    # --- nose + mouth + happy tongue ---------------------------------------
    ny = hy + 0.055 * W
    draw.polygon([(cx - 0.042 * W, ny - 0.012 * W),
                  (cx + 0.042 * W, ny - 0.012 * W),
                  (cx, ny + 0.035 * W)], fill=NOSE + (255,))
    draw.ellipse([cx - 0.014 * W, ny - 0.016 * W,
                  cx + 0.014 * W, ny - 0.002 * W],
                 fill=(255, 255, 255, 255))
    # smile lines
    draw.arc([cx - 0.055 * W, ny + 0.020 * W, cx, ny + 0.075 * W],
             start=10, end=170, fill=NOSE + (255,), width=int(0.006 * W))
    draw.arc([cx, ny + 0.020 * W, cx + 0.055 * W, ny + 0.075 * W],
             start=10, end=170, fill=NOSE + (255,), width=int(0.006 * W))
    # tongue sticking out, tilted playfully
    tongue = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    td = ImageDraw.Draw(tongue)
    td.rounded_rectangle([cx + 0.008 * W, hy + 0.095 * W,
                          cx + 0.075 * W, hy + 0.185 * W],
                         radius=int(0.032 * W), fill=TONGUE + (255,))
    td.line([(cx + 0.041 * W, hy + 0.115 * W), (cx + 0.041 * W, hy + 0.160 * W)],
            fill=TONGUE_DARK + (255,), width=int(0.005 * W))
    tongue = tongue.rotate(-8, center=(cx, hy + 0.14 * W), resample=Image.BICUBIC)
    img.alpha_composite(tongue)
    draw = ImageDraw.Draw(img)

    # --- red collar with a golden bell --------------------------------------
    draw.arc([cx - 0.150 * W, 0.560 * W, cx + 0.150 * W, 0.665 * W],
             start=15, end=165, fill=COLLAR + (255,), width=int(0.022 * W))
    draw.ellipse([cx - 0.026 * W, 0.640 * W, cx + 0.026 * W, 0.692 * W],
                 fill=GOLD + (255,))
    draw.ellipse([cx - 0.010 * W, 0.655 * W, cx + 0.010 * W, 0.675 * W],
                 fill=(255, 255, 255, 255))
    draw.line([(cx, 0.692 * W), (cx, 0.700 * W)],
              fill=NOSE + (255,), width=int(0.004 * W))

    # --- floating hearts around the puppy -----------------------------------
    for (hx, hy2, hs) in [(0.20, 0.22, 0.045), (0.82, 0.20, 0.038),
                          (0.13, 0.52, 0.032), (0.88, 0.50, 0.030),
                          (0.16, 0.92, 0.026), (0.86, 0.92, 0.024)]:
        heart(draw, hx * W, hy2 * W, hs * W, HEART + (255,))

    # --- tiny sparkles -------------------------------------------------------
    for (sx2, sy2, ss) in [(0.30, 0.30, 0.012), (0.68, 0.26, 0.010),
                           (0.78, 0.62, 0.011), (0.24, 0.64, 0.009)]:
        x, y, s = sx2 * W, sy2 * W, ss * W
        draw.polygon([(x, y - s), (x + 0.28 * s, y - 0.28 * s), (x + s, y),
                      (x + 0.28 * s, y + 0.28 * s), (x, y + s),
                      (x - 0.28 * s, y + 0.28 * s), (x - s, y),
                      (x - 0.28 * s, y - 0.28 * s)],
                     fill=GOLD + (255,))

    # --- downscale to the final 1024x1024 -----------------------------------
    img = img.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)
    img.save(OUT_PATH, "PNG", optimize=True)
    print(f"wrote {OUT_PATH} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    draw_puppy()
