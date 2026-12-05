"""Build assets/logo-mark-flicker.gif from the exact medallion (assets/logo-mark.png).

The flame (red enamel plus its outline) is lifted out of the medallion, the spot
behind it is filled with surrounding bronze, and the flame's own pixels are then
bent and stretched each frame like a real fire: the base stays put, the tip
sways, licks upward and settles, and the enamel brightens and dims.
Nothing is drawn on top; every flame pixel comes from the logo.

Needs: pip install pillow numpy opencv-python-headless
Run from the repo root:  python3 tools/make_flame_gif.py
"""
import math
import cv2
import numpy as np
from PIL import Image

FRAMES, MS = 54, 45                     # 54 frames x 45 ms = ~2.4 s seamless loop
MATTE = (0x1C, 0x1C, 0x1C)              # header background, used for the soft round edge

src = np.asarray(Image.open("assets/logo-mark.png").convert("RGBA")).astype(np.float32)
red = np.asarray(Image.open("assets/flame-mask.png").convert("RGBA"))[..., 3]   # red enamel only
h, w = red.shape

# Whole flame = enamel + its outline (grow the enamel mask by ~5 px)
core = (red > 40).astype(np.uint8)
flame = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
flame_a = cv2.GaussianBlur(flame.astype(np.float32), (3, 3), 0.8)             # soft edge 0..1
ys, xs = np.nonzero(flame)
BASE, TIP = ys.max(), ys.min()                                                 # bottom / top rows
CX = xs.mean()

# Background with the flame removed (filled from surrounding bronze)
rgb8 = src[..., :3].astype(np.uint8)
hole = cv2.dilate(flame, np.ones((5, 5), np.uint8)) * 255
bg = src.copy()
bg[..., :3] = cv2.inpaint(rgb8, hole, 6, cv2.INPAINT_TELEA).astype(np.float32)
# Inpainting is smooth; add the medallion's own grain (from a plain bronze patch, mirror-tiled)
PATCH = src[95:145, 192:236, :3]
grain = PATCH - cv2.GaussianBlur(PATCH, (0, 0), 3)
tile = np.concatenate([grain, grain[:, ::-1]], 1)
tile = np.concatenate([tile, tile[::-1]], 0)
reps = (h // tile.shape[0] + 1, w // tile.shape[1] + 1, 1)
grain_full = np.tile(tile, reps)[:h, :w]
holef = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
bg[..., :3] += grain_full * holef

layer = src.copy()
layer[..., 3] = flame_a * src[..., 3]
redf = red.astype(np.float32) / 255
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

def loop_noise(seed, kmin, kmax, amp):
    """Random-looking motion that still loops: random waves that all repeat within the loop."""
    rng = np.random.default_rng(seed)
    ks = np.arange(kmin, kmax + 1)
    a = rng.normal(0, 1, len(ks)) / ks ** 0.6
    ph = rng.uniform(0, 2 * np.pi, len(ks))
    tt = 2 * np.pi * np.arange(FRAMES) / FRAMES
    v = (a[:, None] * np.sin(ks[:, None] * tt + ph[:, None])).sum(0)
    return v / np.abs(v).max() * amp

STRETCH = loop_noise(11, 3, 14, 0.12)       # tip licks up / settles, quick and uneven
SWAY = loop_noise(23, 2, 12, 5.5)           # px at the tip, darting side to side
RIPPLE = loop_noise(37, 4, 16, 1.8)         # S-bend running up the flame
GLOW = loop_noise(41, 6, 20, 0.18)          # fast flicker of the red

def wave(t, parts):
    return sum(a * math.sin(k * t + p) for a, k, p in parts)

frames = []
for i in range(FRAMES):
    t = 2 * math.pi * i / FRAMES
    # 0 at the base, 1 at the tip; motion grows toward the tip like a real flame
    up = np.clip((BASE - yy) / (BASE - TIP), 0, 1.4)
    up2 = up ** 1.7
    stretch = 1 + STRETCH[i]
    squeeze = 1 - (stretch - 1) * 0.6                                          # thinner when taller
    sway = SWAY[i]
    ripple = RIPPLE[i]
    dx = sway * up2 + ripple * np.sin(up * 4.5 - 9 * t) * up
    # inverse map: where in the original flame does this output pixel come from?
    sx = CX + (xx - CX - dx) / (1 + (squeeze - 1) * up)
    sy = BASE - (BASE - yy) / (1 + (stretch - 1) * up)
    mx, my = sx.astype(np.float32), sy.astype(np.float32)
    moved = np.dstack([cv2.remap(layer[..., c], mx, my, cv2.INTER_LINEAR, borderValue=0) for c in range(4)])
    mred = cv2.remap(redf, mx, my, cv2.INTER_LINEAR, borderValue=0)[..., None]
    # Glow: enamel brightens/dims with the motion
    g = 1.4 + 0.3 * (stretch - 1) / 0.12 + GLOW[i]
    hot = moved[..., :3].copy()
    hot[..., 0] *= g
    hot[..., 1] *= 1 + (g - 1) * 0.6
    hot[..., 2] *= 1 + (g - 1) * 0.2
    col = moved[..., :3] * (1 - mred) + hot * mred
    a = moved[..., 3:4] / 255
    out = bg.copy()
    out[..., :3] = col * a + bg[..., :3] * (1 - a)
    frames.append(np.clip(out, 0, 255))

def flatten(f):
    a = f[..., 3:4] / 255
    rgb = f[..., :3] * a + np.array(MATTE, np.float32) * (1 - a)
    return Image.fromarray(rgb.astype(np.uint8)), f[..., 3] < 128

# One shared palette (255 colors + 1 transparent) so the still parts never shimmer
flat = [flatten(f) for f in frames]
sheet = Image.new("RGB", (w, h * FRAMES))
for k, (im, _) in enumerate(flat):
    sheet.paste(im, (0, k * h))
pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
out = []
for im, clear in flat:
    q = np.asarray(im.quantize(palette=pal, dither=Image.Dither.NONE)).copy()
    q[clear] = 255
    p = Image.fromarray(q, "P")
    p.putpalette(pal.getpalette()[:765] + [0, 0, 0])
    out.append(p)
out[0].save("assets/logo-mark-flicker.gif", save_all=True, append_images=out[1:], duration=MS,
            loop=0, transparency=255, disposal=1, optimize=False)
print("wrote assets/logo-mark-flicker.gif", "flame rows", TIP, "-", BASE)
