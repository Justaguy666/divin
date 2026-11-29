"""Patch #62 (Khoi 29 Nov 2026: "lam sach nhe ban dia"): the koi-pond natives keep their v3 bodies, but their flank reads noisier
than the hand-painted R3 breeds.  A light clean pass on the finished sheets, every frame the same way:
  * de-speckle: an interior body pixel (all 8 neighbours opaque) whose colour no 4-neighbour shares is set to the colour most of
    its 8 neighbours have (>= 5 of 8).  Marks of 2+ pixels survive (parr marks, saddles, stripes); the eye (near-black / near-white)
    and the outline (any pixel touching the water) are never touched.
  * a 1 px break in a horizontal band (both side neighbours the same colour) is closed.
  * no pale lateral streak (house rule): the light row under tamoroko's dark lateral band takes the flank tone.
The white-spotted char is left alone (its 1-2 px white spots are the species mark).
usage: python kp_natives_clean.py -> sheets in _out/kp_clean"""
import os, glob, re, numpy as np
from collections import Counter
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..', '..', '..'))
OUT = os.path.join(H, '..', '_out', 'kp_clean'); os.makedirs(OUT, exist_ok=True)
NAMES = ['dark_chub', 'dojo_loach', 'japanese_bitterling', 'japanese_catfish', 'japanese_dace', 'orange_medaka', 'rhinogobius',
         'tamoroko', 'wild_carp', 'yamame']
lum = lambda c: (0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) / 255


def despeckle(fr, bands=True):
    h, w = fr.shape[:2]; out = fr.copy(); a = fr[:, :, 3]
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if a[y, x] < 250 or (a[y - 1:y + 2, x - 1:x + 2] < 250).any(): continue
            c = tuple(fr[y, x, :3]); L = lum(c)
            if L < 0.16 or L > 0.86: continue
            n4 = [tuple(fr[y + dy, x + dx, :3]) for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0))]
            l, r_ = tuple(fr[y, x - 1, :3]), tuple(fr[y, x + 1, :3])
            if bands and l == r_ and c != l and fr[y, x - 1, 3] >= 250: out[y, x, :3] = l; continue      # a 1 px break in a horizontal band
            if c in n4: continue
            n8 = Counter(tuple(fr[y + dy, x + dx, :3]) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)
            col, k = n8.most_common(1)[0]
            if k >= 5: out[y, x, :3] = col
    return out


def streak(fr, test):
    """rows of light pixels inside the flank: replace each by the pixel below it"""
    out = fr.copy(); h, w = fr.shape[:2]
    for y in range(1, h - 1):
        for x in range(w):
            if fr[y, x, 3] >= 250 and test(fr, y, x): out[y, x, :3] = fr[y + 1, x, :3]
    return out


for n in NAMES:
    f = glob.glob(os.path.join(ROOT, 'assets/creatures/*/koi_pond/kp_%s_*_4f.png' % n))[0]
    pre = os.path.join(H, '..', '_out', 'finfix_C', os.path.basename(f))     # the dojo's new dorsal (fin audit group C) comes first
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', f).groups()); im = np.array(Image.open(pre if os.path.exists(pre) else f).convert('RGBA'))
    for r in range(im.shape[0] // h):
        for k in range(im.shape[1] // w):
            fr = im[r * h:(r + 1) * h, k * w:(k + 1) * w]
            fr2 = despeckle(fr, bands=False) if n == 'wild_carp' else despeckle(despeckle(fr))   # the carp keeps some scale texture
            if n == 'tamoroko':                       # the pale row under its dark lateral band -> the flank tone of row 5
                for x in range(w):
                    if fr2[7, x, 3] >= 250 and fr2[5, x, 3] >= 250 and lum(fr2[7, x, :3]) > 0.62: fr2[7, x, :3] = fr2[5, x, :3]
            fr[:] = fr2
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); print(n)
