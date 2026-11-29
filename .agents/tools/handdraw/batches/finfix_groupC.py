"""Fin audit group C (29 Nov 2026): missing dorsal fins.
  by_brook_silverside  silversides carry TWO small dorsals over the long anal: the tiny rear one (x10-11) is enlarged and the
                       first (spiny) dorsal is added over the anal's front (x19-21)
  rl_usipa             its dorsal was a 1 px stub: a small triangular dorsal set back as in Engraulicypris; the caudal fork is
                       deepened (lobe tips 1 px longer, middle notch cleared)
  kp_dojo_loach        the dorsal was a 1 px stub: a small rounded dorsal mid-back
New fins flutter A-B-A-C (outer row 1 px back on f1, forward on f3)."""
import os, sys, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finfix_groupA import sheet, fin, H
OUT = os.path.join(H, '..', '_out', 'finfix_C'); os.makedirs(OUT, exist_ok=True)
def save(n, f, im, note):
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f)))
    lp = os.path.join(H, '..', 'data', 'fin_patches.json'); j = json.load(open(lp)); j[n] = dict(fin=note, script='batches/finfix_groupC.py')
    json.dump(j, open(lp, 'w'), indent=1, sort_keys=True); print(n, 'ok')

n = 'by_brook_silverside'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[11, 14, :3]); a = int(im[11, 14, 3])
fin(im, w, h, {12: [6, 5], 11: [6, 5, 4], 10: [6, 5, 4], 9: [6]}, (c, a), (c, a - 30))
fin(im, w, h, {21: [5], 20: [5, 4], 19: [5, 4], 18: [5]}, (c, a), (c, a - 30))
save(n, f, im, 'two dorsals')

n = 'rl_usipa'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[3, 14, :3]); a = int(im[3, 14, 3])
fin(im, w, h, {16: [3, 2], 15: [3, 2, 1], 14: [3, 2], 13: [3]}, (c, a), (c, a - 25))
for k in range(4):                                     # close any 1 px hole the flutter shift leaves inside the fin
    for y in range(2, 4):
        for x in range(12, 18):
            X = k * w + x
            if im[y, X, 3] == 0 and im[y + 1, X, 3] > 0 and (im[y, X - 1, 3] > 0 or im[y, X + 1, 3] > 0): im[y, X] = [*c, a]
for k in range(4):                                     # deepen the fork: frame-local tail = columns 0..7, fin pixels only
    t = im[:, k * w:k * w + 8]; fa = (t[:, :, 3] > 0) & (t[:, :, 3] < 250)
    ys, xs = np.nonzero(fa)
    if not len(ys): continue
    for y0, sgn in ((ys.min(), -1), (ys.max(), 1)):
        x0 = xs[ys == y0].min(); src = t[y0, x0].copy()
        if 0 <= y0 + sgn < h and x0 > 0 and t[y0 + sgn, x0 - 1, 3] == 0: t[y0 + sgn, x0 - 1] = src
    mid = (ys.min() + ys.max()) // 2
    for y in (mid, mid + 1):
        row = [x for x in range(8) if fa[y, x]]
        if row and row[0] < 6 and t[y, row[0] + 1, 3] != 0: t[y, row[0]] = 0
save(n, f, im, 'dorsal + deeper caudal fork')

n = 'kp_dojo_loach'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[2, 21, :3]); a = int(im[2, 21, 3])
for k in range(4):
    for x in range(18, 25): im[2, k * w + x] = 0 if im[2, k * w + x, 3] < 250 else im[2, k * w + x]
fin(im, w, h, {23: [2], 22: [2, 1], 21: [2, 1], 20: [2, 1], 19: [2]}, (c, a), (c, a - 25))
save(n, f, im, 'dorsal')
