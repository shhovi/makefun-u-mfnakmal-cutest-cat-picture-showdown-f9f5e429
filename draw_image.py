#!/usr/bin/env python3
"""Draw an original cute cat picture with PIL only. No external images, no network."""
from PIL import Image, ImageDraw, ImageFilter
import math

S = 2048  # supersample, downscaled to 1024 at the end
W = H = S

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def vgrad(draw_img, top, mid, bot):
    d = ImageDraw.Draw(draw_img)
    for y in range(H):
        t = y / H
        c = lerp(top, mid, t * 2) if t < 0.5 else lerp(mid, bot, (t - 0.5) * 2)
        d.line([(0, y), (W, y)], fill=c)

def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)

def heart(d, cx, cy, s, color):
    # two lobes + triangle-ish bottom via polygon
    ellipse(d, [cx - s, cy - s * 0.55, cx, cy + s * 0.45], fill=color)
    ellipse(d, [cx, cy - s * 0.55, cx + s, cy + s * 0.45], fill=color)
    d.polygon([(cx - s * 0.92, cy + s * 0.05), (cx + s * 0.92, cy + s * 0.05), (cx, cy + s * 1.25)], fill=color)

def sparkle(d, cx, cy, s, color):
    d.polygon([(cx, cy - s), (cx + s * 0.22, cy - s * 0.22), (cx + s, cy), (cx + s * 0.22, cy + s * 0.22),
               (cx, cy + s), (cx - s * 0.22, cy + s * 0.22), (cx - s, cy), (cx - s * 0.22, cy - s * 0.22)], fill=color)

img = Image.new("RGB", (W, H), (255, 236, 210))
vgrad(img, (255, 214, 170), (255, 236, 205), (255, 205, 190))

# soft sun glow behind the cat
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
ellipse(gd, [W * 0.18, H * 0.06, W * 0.82, H * 0.70], fill=(70, 45, 20))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.blend(img, Image.blend(img, glow, 0.0), 0.0)  # keep base; glow applied via screen below
# screen-blend glow manually
px = img.load(); gp = glow.load()
for y in range(0, H, 4):
    for x in range(0, W, 4):
        r, g, b = px[x, y]; gr, gg, gb = gp[x, y]
        nr = min(255, r + gr); ng = min(255, g + gg); nb = min(255, b + gb)
        for dy in range(4):
            for dx in range(4):
                if x + dx < W and y + dy < H:
                    px[x + dx, y + dy] = (nr, ng, nb)

d = ImageDraw.Draw(img, "RGBA")

# floating hearts and sparkles (kept sparse)
for (cx, cy, s, a) in [(0.16, 0.20, 42, 200), (0.85, 0.16, 36, 190), (0.78, 0.34, 28, 160), (0.12, 0.42, 26, 150)]:
    heart(d, W * cx, H * cy, s, (255, 120, 140, a))
for (cx, cy, s) in [(0.28, 0.12, 34), (0.68, 0.10, 28), (0.90, 0.44, 30), (0.08, 0.62, 26), (0.60, 0.22, 22)]:
    sparkle(d, W * cx, H * cy, s, (255, 200, 90, 220))

# ground shadow
ellipse(d, [W * 0.16, H * 0.80, W * 0.84, H * 0.94], fill=(190, 120, 90, 120))

# --- cardboard box (too small, that is the joke) ---
box_l, box_r, box_t, box_b = W * 0.24, W * 0.76, H * 0.62, H * 0.90
# side flaps
d.polygon([(box_l, box_t), (W * 0.10, H * 0.56), (W * 0.16, H * 0.66), (box_l, H * 0.70)], fill=(196, 140, 86))
d.polygon([(box_r, box_t), (W * 0.90, H * 0.56), (W * 0.84, H * 0.66), (box_r, H * 0.70)], fill=(196, 140, 86))
# back rim
d.rounded_rectangle([box_l, box_t - 30, box_r, box_t + 40], radius=28, fill=(214, 158, 100))
# front face
d.rounded_rectangle([box_l, box_t, box_r, box_b], radius=36, fill=(222, 166, 106), outline=(170, 116, 64), width=10)
# tape strip + paw print on box
d.rectangle([W * 0.485, box_t, W * 0.515, box_b], fill=(240, 205, 150))
ellipse(d, [W * 0.36, H * 0.76, W * 0.42, H * 0.82], fill=(190, 132, 78))
for dx in (-0.055, -0.02, 0.02, 0.055):
    ellipse(d, [W * (0.39 + dx) - 22, H * 0.735, W * (0.39 + dx) + 22, H * 0.765], fill=(190, 132, 78))

# --- cat body squeezed in box ---
fur = (255, 166, 88); fur_dark = (232, 126, 58); cream = (255, 238, 214); pink = (255, 140, 155)
ellipse(d, [W * 0.30, H * 0.48, W * 0.70, H * 0.72], fill=fur)  # chubby body
ellipse(d, [W * 0.40, H * 0.56, W * 0.60, H * 0.72], fill=cream)  # belly patch

# tail curling out on the right
d.arc([W * 0.62, H * 0.52, W * 0.86, H * 0.74], start=300, end=140, fill=fur_dark, width=64)
ellipse(d, [W * 0.80, H * 0.52, W * 0.875, H * 0.585], fill=fur)

# --- head ---
hx, hy, hr = W * 0.50, H * 0.40, W * 0.205
# ears
d.polygon([(hx - hr * 0.82, hy - hr * 0.62), (hx - hr * 0.95, hy - hr * 1.35), (hx - hr * 0.25, hy - hr * 0.95)], fill=fur)
d.polygon([(hx + hr * 0.82, hy - hr * 0.62), (hx + hr * 0.95, hy - hr * 1.35), (hx + hr * 0.25, hy - hr * 0.95)], fill=fur)
d.polygon([(hx - hr * 0.74, hy - hr * 0.74), (hx - hr * 0.82, hy - hr * 1.16), (hx - hr * 0.38, hy - hr * 0.92)], fill=pink)
d.polygon([(hx + hr * 0.74, hy - hr * 0.74), (hx + hr * 0.82, hy - hr * 1.16), (hx + hr * 0.38, hy - hr * 0.92)], fill=pink)
ellipse(d, [hx - hr, hy - hr, hx + hr, hy + hr], fill=fur)
# forehead stripes
for dx in (-0.34, 0.0, 0.34):
    d.rounded_rectangle([hx + hr * dx - 16, hy - hr * 0.98, hx + hr * dx + 16, hy - hr * 0.66], radius=16, fill=fur_dark)
# muzzle
ellipse(d, [hx - hr * 0.52, hy + hr * 0.18, hx + hr * 0.52, hy + hr * 0.82], fill=cream)

# big sparkling eyes
for sgn in (-1, 1):
    ex, ey = hx + sgn * hr * 0.42, hy - hr * 0.08
    ellipse(d, [ex - hr * 0.20, ey - hr * 0.26, ex + hr * 0.20, ey + hr * 0.26], fill=(58, 36, 28))
    ellipse(d, [ex - hr * 0.075, ey - hr * 0.17, ex + hr * 0.045, ey - hr * 0.05], fill=(255, 255, 255))
    ellipse(d, [ex + hr * 0.04, ey + hr * 0.06, ex + hr * 0.11, ey + hr * 0.13], fill=(255, 255, 255))
# nose + mouth + blep tongue
d.polygon([(hx - 34, hy + hr * 0.30), (hx + 34, hy + hr * 0.30), (hx, hy + hr * 0.42)], fill=pink)
d.arc([hx - 70, hy + hr * 0.36, hx, hy + hr * 0.58], start=20, end=160, fill=(150, 90, 70), width=12)
d.arc([hx, hy + hr * 0.36, hx + 70, hy + hr * 0.58], start=20, end=160, fill=(150, 90, 70), width=12)
d.rounded_rectangle([hx - 26, hy + hr * 0.52, hx + 26, hy + hr * 0.72], radius=24, fill=(255, 150, 165))
d.line([(hx, hy + hr * 0.56), (hx, hy + hr * 0.68)], fill=(230, 110, 130), width=8)
# blush
ellipse(d, [hx - hr * 0.86, hy + hr * 0.22, hx - hr * 0.52, hy + hr * 0.44], fill=(255, 150, 150, 150))
ellipse(d, [hx + hr * 0.52, hy + hr * 0.22, hx + hr * 0.86, hy + hr * 0.44], fill=(255, 150, 150, 150))
# whiskers
for sgn in (-1, 1):
    for i, dy in enumerate((-0.02, 0.10, 0.22)):
        x0 = hx + sgn * hr * 0.55; y0 = hy + hr * (0.30 + dy)
        x1 = hx + sgn * hr * 1.18; y1 = y0 + (i - 1) * 26
        d.line([(x0, y0), (x1, y1)], fill=(190, 130, 95), width=9)

# front paws draped over the box edge
for sgn in (-1, 1):
    px_ = hx + sgn * hr * 0.78
    d.rounded_rectangle([px_ - 62, H * 0.60, px_ + 62, H * 0.70], radius=58, fill=fur)
    ellipse(d, [px_ - 62, H * 0.665, px_ + 62, H * 0.725], fill=cream)
    for dx in (-30, 0, 30):
        d.line([(px_ + dx, H * 0.685), (px_ + dx, H * 0.715)], fill=(220, 170, 140), width=7)

# tiny fish toy beside the box
fx, fy = W * 0.155, H * 0.86
ellipse(d, [fx - 90, fy - 42, fx + 70, fy + 42], fill=(110, 190, 220))
d.polygon([(fx + 60, fy), (fx + 130, fy - 46), (fx + 130, fy + 46)], fill=(90, 165, 200))
ellipse(d, [fx - 62, fy - 14, fx - 40, fy + 8], fill=(40, 60, 80))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written: 1024x1024, chubby kitten in a too-small box")
