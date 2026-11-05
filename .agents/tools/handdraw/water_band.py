"""Darken a biome's background layers in the fish band with a depth gradient (surface stays bright) and report the
fish-band lightness. clear spring: L 65 -> 52 with top=0.98 mid=0.71 bot=0.64 sat=1.22.
usage: python water_band.py <biome> <prefix> [top mid bot sat]   -> writes to hd_paths.OUT/<prefix>_bg_*.png"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from hd_paths import ENV, OUT
biome, pre = sys.argv[1], sys.argv[2]
top, mid, bot, sat = (float(v) for v in (sys.argv[3:7] if len(sys.argv) > 6 else (0.98, 0.71, 0.64, 1.22)))
def lab_L(rgb):
    c = rgb / 255.0; c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    Y = c[..., 0] * 0.2126 + c[..., 1] * 0.7152 + c[..., 2] * 0.0722
    return 116 * np.where(Y > 0.008856, np.cbrt(Y), 7.787 * Y + 16 / 116) - 16
def fix(im, top, mid, bot, sat):
    a = np.array(im).astype(float); H = a.shape[0]; y = np.arange(H)[:, None] / H
    k = np.where(y < 0.12, top + (mid - top) * (y / 0.12) * 0.3, np.interp(y, [0.12, 0.45, 1.0], [top - (top - mid) * 0.3, mid, bot]))
    rgb = a[..., :3]; g = rgb.mean(-1, keepdims=True); rgb = (g + (rgb - g) * sat) * k[..., None]
    a[..., :3] = np.clip(rgb, 0, 255); return Image.fromarray(a.astype(np.uint8))
lay = {n: Image.open(os.path.join(ENV, biome, 'background', n, f'{pre}_bg_{n}.png')).convert('RGBA') for n in ['far', 'mid', 'near']}
adj = {'far': (top, mid, bot, sat), 'mid': (top, mid + 0.07, bot + 0.06, sat), 'near': (top, mid + 0.11, bot + 0.1, sat)}
comp_o, comp_n = Image.new('RGBA', lay['far'].size), Image.new('RGBA', lay['far'].size)
for n in ['far', 'mid', 'near']:
    new = fix(lay[n], *adj[n]); new.save(os.path.join(OUT, f'{pre}_bg_{n}.png'))
    comp_o.alpha_composite(lay[n]); comp_n.alpha_composite(new)
for t, c in [('old', comp_o), ('new', comp_n)]:
    print(t, 'fish-band L %.1f' % lab_L(np.array(c)[40:260, :640, :3].astype(float)).mean())
