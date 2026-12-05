"""Build assets/logo-mark-flicker.gif from the exact medallion (assets/logo-mark.png).

Only pixels inside assets/flame-mask.png (the red enamel flame) change:
they brighten/dim and sway slightly. Nothing is drawn on top.
Run from the repo root:  python3 tools/make_flame_gif.py
"""
import math
import numpy as np
from PIL import Image

FRAMES, MS = 24, 80                     # 24 frames x 80 ms = ~1.9 s seamless loop
MATTE = (0x1C, 0x1C, 0x1C)              # header background, used for the soft round edge

src = np.asarray(Image.open("assets/logo-mark.png").convert("RGBA")).astype(np.float32)
mask = np.asarray(Image.open("assets/flame-mask.png").convert("RGBA"))[..., 3].astype(np.float32) / 255
h, w = mask.shape
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

def sample(img, x, y):
    """Bilinear sample img at float coords."""
    x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001)
    x0, y0 = x.astype(int), y.astype(int); fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    a, b = img[y0, x0], img[y0, x0 + 1]; c, d = img[y0 + 1, x0], img[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

frames = []
for i in range(FRAMES):
    t = 2 * math.pi * i / FRAMES
    # Sway: waves rising upward, stronger toward the flame tip (top). Periodic in t, so it loops cleanly.
    up = np.clip((110 - yy) / 80, 0, 1)
    dx = (1.6 * np.sin(yy * 0.16 + 2 * t) + 0.8 * np.sin(yy * 0.31 - 3 * t + 1.3)) * up
    dy = 0.9 * np.sin(xx * 0.2 + 3 * t) * up
    moved = sample(src, xx + dx * mask, yy + dy * mask)
    # Flicker: brightness/warmth pulse
    g = 1.45 + 0.25 * math.sin(t) + 0.15 * math.sin(3 * t + 0.7) + 0.1 * math.sin(5 * t + 2.1)
    hot = moved.copy()
    hot[..., 0] *= g
    hot[..., 1] *= 1 + (g - 1) * 0.55
    m = mask[..., None]
    out = moved * (1 - m) + hot * m
    out[..., 3] = src[..., 3]
    frames.append(np.clip(out, 0, 255))

def flatten(f):
    a = f[..., 3:4] / 255
    rgb = f[..., :3] * a + np.array(MATTE, np.float32) * (1 - a)
    return Image.fromarray(rgb.astype(np.uint8)), f[..., 3] < 128

# One shared palette (255 colors + 1 transparent) so the still parts never shimmer
flat = [flatten(f) for f in frames]
sheet = Image.new("RGB", (w, h * FRAMES))
for k, (im, _) in enumerate(flat): sheet.paste(im, (0, k * h))
pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
out = []
for im, clear in flat:
    q = np.asarray(im.quantize(palette=pal, dither=Image.Dither.NONE)).copy()
    q[clear] = 255
    p = Image.fromarray(q, "P"); p.putpalette(pal.getpalette()[:765] + [0, 0, 0]); out.append(p)
out[0].save("assets/logo-mark-flicker.gif", save_all=True, append_images=out[1:], duration=MS,
            loop=0, transparency=255, disposal=1, optimize=False)
print("wrote assets/logo-mark-flicker.gif")
