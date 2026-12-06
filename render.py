#!/usr/bin/env python3
"""Draw the Cutest Puppy — a golden puppy sitting in a sunny garden.

Deterministic procedural illustration built only with PIL + stdlib.
Drawn at 2x resolution and downscaled for smooth edges.
Output: entry.png (1024 x 1024).
"""

import math
import random
from PIL import Image, ImageDraw

SS = 2                      # supersampling factor
W, H = 1024 * SS, 1024 * SS
OUT = "entry.png"

# ---- palette -------------------------------------------------------------
SKY_TOP = (125, 199, 245)
SKY_MID = (178, 224, 250)
SKY_LOW = (255, 240, 205)
SUN = (255, 214, 90)
SUN_HALO = (255, 236, 160)
HILL_FAR = (126, 200, 110)
HILL_NEAR = (94, 178, 92)
GRASS = (74, 160, 84)
FUR = (238, 178, 92)        # golden coat
FUR_DARK = (198, 128, 46)    # floppy ears / shading
FUR_LIGHT = (252, 226, 176)  # muzzle, chest, belly
CREAM = (255, 243, 214)
NOSE = (74, 44, 28)
EYE = (52, 32, 22)
TONGUE = (244, 130, 150)
BLUSH = (244, 150, 150)
COLLAR = (214, 69, 65)
TAG = (255, 209, 92)

rng = random.Random(7)

img = Image.new("RGB", (W, H), SKY_TOP)
d = ImageDraw.Draw(img, "RGBA")


def ell(cx, cy, rx, ry, fill, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill,
              outline=outline, width=width)


def poly(points, fill):
    d.polygon(points, fill=fill)


def star(cx, cy, r, fill):
    """Four-point sparkle."""
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
           (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
           (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
           (cx - r * 0.28, cy - r * 0.28)]
    d.polygon(pts, fill=fill)


def rotated_ellipse(cx, cy, rx, ry, angle_deg, fill):
    """Draw an ellipse rotated by angle_deg around (cx, cy)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill + (255,))
    layer = layer.rotate(-angle_deg, center=(cx, cy), resample=Image.BICUBIC)
    img.paste(layer, (0, 0), layer)


# ---- sky gradient ---------------------------------------------------------
for y in range(H):
    t = y / H
    if t < 0.55:
        k = t / 0.55
        c = tuple(int(SKY_TOP[i] + (SKY_MID[i] - SKY_TOP[i]) * k) for i in range(3))
    else:
        k = (t - 0.55) / 0.45
        c = tuple(int(SKY_MID[i] + (SKY_LOW[i] - SKY_MID[i]) * k) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# ---- sun with rays ---------------------------------------------------------
sx, sy = 330, 300
for r, a in ((300, 70), (260, 110), (220, 150)):
    ell(sx, sy, r, r, SUN_HALO + (a,))
for i in range(12):
    ang = math.radians(i * 30)
    x1, y1 = sx + math.cos(ang) * 190, sy + math.sin(ang) * 190
    x2, y2 = sx + math.cos(ang) * 260, sy + math.sin(ang) * 260
    d.line([(x1, y1), (x2, y2)], fill=SUN + (220,), width=16)
ell(sx, sy, 150, 150, SUN)
ell(sx - 42, sy - 42, 60, 60, (255, 240, 180))

# ---- clouds ----------------------------------------------------------------
def cloud(cx, cy, s):
    for dx, dy, r in ((-90, 10, 62), (-30, -28, 78), (45, 0, 70),
                      (105, 18, 52), (0, 22, 66)):
        ell(cx + dx * s // 100, cy + dy * s // 100, r * s // 100,
            int(r * 0.72 * s // 100), (255, 255, 255, 235))


cloud(1500, 260, 100)
cloud(700, 470, 80)
cloud(1750, 620, 70)

# ---- hills -----------------------------------------------------------------
ell(W // 2 - 500, 1560, 1300, 420, HILL_FAR)
ell(W // 2 + 520, 1600, 1350, 430, HILL_FAR)
ell(W // 2, 1760, 1500, 460, HILL_NEAR)

# ---- soft ground shadow under the puppy ------------------------------------
ell(1024, 1720, 560, 110, (40, 90, 50, 90))

# ---- grass tufts + flowers (background layer) ------------------------------
def grass_tuft(x, y, s, col=GRASS):
    for dx in (-26, -10, 6, 22):
        d.line([(x + dx * s // 100, y),
                (x + (dx + rng.randint(-14, 14)) * s // 100,
                 y - rng.randint(45, 80) * s // 100)],
               fill=col, width=7)


def flower(x, y, s, petal, center=(255, 209, 92)):
    d.line([(x, y), (x, y + 120 * s // 100)], fill=(60, 140, 70), width=9)
    for i in range(6):
        ang = math.radians(i * 60)
        px, py = x + math.cos(ang) * 34 * s // 100, y + math.sin(ang) * 34 * s // 100
        ell(px, py, 30 * s // 100, 30 * s // 100, petal)
    ell(x, y, 24 * s // 100, 24 * s // 100, center)


for x in range(60, W, 170):
    grass_tuft(x, 1900 + rng.randint(-30, 30), 110)
for (fx, fy, fs, fc) in ((180, 1620, 90, (255, 255, 255)),
                         (380, 1780, 110, (255, 150, 190)),
                         (1880, 1650, 95, (255, 255, 255)),
                         (1700, 1800, 105, (186, 140, 250)),
                         (120, 1850, 100, (255, 200, 120)),
                         (1960, 1860, 90, (255, 150, 190))):
    flower(fx, fy, fs, fc)

# ---- tail (wagging, behind body) -------------------------------------------
# thick curved tail rising from behind the body, cream tip at the end
_tail_pts = []
for _a in range(0, 91, 5):
    _r = math.radians(_a)
    _tail_pts.append((1330 + 280 * math.sin(_r),
                      1260 + 280 * math.cos(_r)))
d.line(_tail_pts, fill=FUR, width=100, joint="curve")
ell(1610, 1260, 92, 92, FUR_LIGHT)

# ---- sitting body ------------------------------------------------------------
ell(1024, 1450, 330, 330, FUR)                       # torso
ell(1024, 1560, 300, 260, FUR_LIGHT)                # cream belly / chest
ell(760, 1640, 150, 190, FUR)                       # left haunch
ell(1290, 1640, 150, 190, FUR)                      # right haunch

# ---- front legs + paws -------------------------------------------------------
for lx in (880, 1168):
    d.rounded_rectangle([lx - 88, 1380, lx + 88, 1700], radius=85, fill=FUR)
    ell(lx, 1705, 112, 62, FUR_LIGHT, outline=FUR_DARK, width=5)  # paw
    for k in (-36, 0, 36):                          # toe lines
        d.line([(lx + k, 1670), (lx + k, 1745)], fill=FUR_DARK, width=6)

# ---- head --------------------------------------------------------------------
ell(1024, 880, 330, 315, FUR)

# floppy ears — long, hanging down beside the cheeks
rotated_ellipse(715, 985, 100, 295, -24, FUR_DARK)
rotated_ellipse(1333, 985, 100, 295, 24, FUR_DARK)
rotated_ellipse(735, 1015, 58, 215, -24, (222, 158, 84))
rotated_ellipse(1313, 1015, 58, 215, 24, (222, 158, 84))

# forehead tuft
for (tx, ty, ta) in ((960, 585, -18), (1024, 565, 0), (1088, 585, 18)):
    rotated_ellipse(tx, ty, 34, 78, ta, FUR_LIGHT)

# ---- face ----------------------------------------------------------------------
ell(1024, 1010, 200, 135, FUR_LIGHT)                # muzzle

# eyes — big and round
for ex in (888, 1160):
    ell(ex, 830, 82, 88, EYE)
    ell(ex - 24, 800, 30, 32, (255, 255, 255))     # main highlight
    ell(ex + 30, 862, 13, 13, (255, 255, 255, 220))
    # lashes
    for a in (-38, -14, 10):
        rad = math.radians(270 + a)
        x1 = ex + math.cos(rad) * 84
        y1 = 830 + math.sin(rad) * 88
        x2 = ex + math.cos(rad) * 112
        y2 = 830 + math.sin(rad) * 116
        d.line([(x1, y1), (x2, y2)], fill=EYE, width=8)

# blush cheeks
ell(760, 1000, 62, 40, BLUSH + (150,))
ell(1288, 1000, 62, 40, BLUSH + (150,))

# nose — soft rounded triangle
poly([(1024, 936), (962, 968), (968, 1016), (1024, 1040),
      (1080, 1016), (1086, 968)], NOSE)
ell(1024, 988, 66, 52, NOSE)
ell(994, 958, 19, 12, (255, 255, 255, 200))

# mouth + tongue
d.arc([948, 1020, 1024, 1130], start=10, end=170, fill=NOSE, width=10)
d.arc([1024, 1020, 1100, 1130], start=10, end=170, fill=NOSE, width=10)
d.rounded_rectangle([978, 1062, 1070, 1160], radius=46, fill=TONGUE)
d.line([(1024, 1062), (1024, 1120)], fill=(214, 90, 110), width=7)

# ---- collar with tag ---------------------------------------------------------
# a band hugging the neck just under the chin, tag hanging below it
d.arc([820, 1120, 1228, 1400], start=20, end=160, fill=COLLAR, width=46)
ell(1024, 1435, 58, 58, TAG, outline=(198, 138, 30), width=6)
poly([(1024, 1413), (1044, 1441), (1024, 1467), (1004, 1441)], COLLAR)

# ---- foreground grass + flowers ----------------------------------------------
for x in range(30, W, 130):
    grass_tuft(x, 1980 + rng.randint(-20, 20), 130, (58, 142, 66))
for (fx, fy, fs, fc) in ((90, 1900, 120, (255, 150, 190)),
                         (300, 1960, 100, (255, 255, 255)),
                         (1760, 1920, 115, (255, 200, 120)),
                         (1950, 1970, 100, (186, 140, 250))):
    flower(fx, fy, fs, fc)

# ---- butterflies ---------------------------------------------------------------
def butterfly(cx, cy, s, col):
    # two upper wings, two smaller lower wings, body in the middle
    rotated_ellipse(cx - 46 * s // 100, cy - 26 * s // 100, 46 * s // 100,
                    32 * s // 100, -30, col)
    rotated_ellipse(cx + 46 * s // 100, cy - 26 * s // 100, 46 * s // 100,
                    32 * s // 100, 30, col)
    rotated_ellipse(cx - 34 * s // 100, cy + 30 * s // 100, 32 * s // 100,
                    22 * s // 100, 30, col)
    rotated_ellipse(cx + 34 * s // 100, cy + 30 * s // 100, 32 * s // 100,
                    22 * s // 100, -30, col)
    d.line([(cx, cy - 44 * s // 100), (cx, cy + 46 * s // 100)],
           fill=(60, 40, 30), width=9)
    d.line([(cx, cy - 40 * s // 100), (cx - 20 * s // 100, cy - 66 * s // 100)],
           fill=(60, 40, 30), width=5)
    d.line([(cx, cy - 40 * s // 100), (cx + 20 * s // 100, cy - 66 * s // 100)],
           fill=(60, 40, 30), width=5)


butterfly(420, 700, 100, (255, 170, 200))
butterfly(1650, 880, 85, (150, 190, 255))

# ---- sparkles --------------------------------------------------------------------
for (sx2, sy2, sr) in ((560, 560, 34), (1500, 480, 28), (1420, 1330, 30),
                       (620, 1330, 26), (1740, 1120, 24)):
    star(sx2, sy2, sr, (255, 255, 255, 220))

# ---- finish ----------------------------------------------------------------------
img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print(f"saved {OUT} ({img.size[0]}x{img.size[1]})")
