"""Fin audit group B (29 Nov 2026): a fin the species does not have / a fin in the wrong place.
  hs_channa_bleheri   rainbow snakehead has NO pelvic fins: the two small fins under the throat (x24-32, rows 12-14) are removed
                      in every frame; the long anal stays.
  ce_porcupinefish    puffers have no pelvic fins; its broad pectoral was hanging under the belly (x17-24, rows 14-16) and read as
                      a pelvic.  Moved onto the flank behind the head as a rounded fan (painted over the body, blended with it,
                      darker trailing edge); it flaps A-B-A-C (f1 spread back, f3 folded)."""
import glob, os, re, json, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..', '..', '..'))
OUT = os.path.join(H, '..', '_out', 'finfix_B'); os.makedirs(OUT, exist_ok=True)
def sheet(n):
    f = glob.glob(os.path.join(ROOT, 'assets/creatures/*/*/%s_*_4f.png' % n))[0]
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', f).groups()); return f, np.array(Image.open(f).convert('RGBA')), w, h
def save(n, f, im, note):
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f)))
    lp = os.path.join(H, '..', 'data', 'fin_patches.json'); j = json.load(open(lp)); j[n] = dict(fin=note, script='batches/finfix_groupB.py')
    json.dump(j, open(lp, 'w'), indent=1, sort_keys=True); print(n, 'ok')

n = 'hs_channa_bleheri'; f, im, w, h = sheet(n)
for k in range(im.shape[1] // w):
    for y in range(12, h):
        for x in range(24, 33):
            if im[y, k * w + x, 3] < 250: im[y, k * w + x] = 0
save(n, f, im, 'pelvic fins removed')

n = 'ce_porcupinefish'; f, im, w, h = sheet(n); fc = im[15, 19, :3].astype(float)
for k in range(im.shape[1] // w):
    for y in range(13, h):
        for x in range(16, 26):
            if 0 < im[y, k * w + x, 3] < 250: im[y, k * w + x] = 0
FAN = {0: {25: [10, 11], 24: [9, 10, 11, 12], 23: [9, 10, 11, 12], 22: [10, 11, 12]},
       1: {25: [10, 11], 24: [9, 10, 11, 12], 23: [9, 10, 11, 12], 22: [9, 10, 11, 12], 21: [10, 11]},
       3: {25: [10, 11], 24: [10, 11, 12], 23: [10, 11, 12]}}
FAN[2] = FAN[0]
for k in range(4):
    cols = FAN[k]; rear = min(cols)
    for x, ys in cols.items():
        for y in ys:
            X = k * w + x; b = im[y, X, :3].astype(float)
            edge = x == rear or y == ys[-1]
            c = b * 0.5 if x == rear else (fc * 0.95 if y % 2 else fc * 0.72)   # rays (alternate rows) + dark trailing rim, so it reads as a fin, not a sheen
            im[y, X] = [*np.clip(c, 0, 255).astype(int), 255]
save(n, f, im, 'pectoral moved from under the belly onto the flank')
