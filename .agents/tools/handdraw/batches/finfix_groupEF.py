"""Fin audit groups E + F (29 Nov 2026).
E  one continuous dorsal (spiny front + soft rear) drawn as two pieces: the gap is bridged by a low membrane row on the back
   (colour of the neighbouring fin pixel), leaving the spiny part lower - a notch, not a split.  Every frame.
     ap_nebulous_leaf_fish (x18, x20 on row 6), hs_badis_ruber (x15-16 row 4), uc_swallowtail_seaperch (x21-24 row 8),
     uc_yellowtail_snapper (x23 row 6).  ap_indonesian_leaf_fish was already joined (row 5) - a checker flag only, unchanged.
F  pf_chili_rasbora: the caudal was cut square; Boraras has a forked tail - lobe tips 1 px longer, middle notch cleared."""
import os, sys, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finfix_groupA import sheet, H
OUT = os.path.join(H, '..', '_out', 'finfix_EF'); os.makedirs(OUT, exist_ok=True)
lp = os.path.join(H, '..', 'data', 'fin_patches.json'); log = json.load(open(lp))
BRIDGE = {'ap_nebulous_leaf_fish': [(18, 6), (20, 6)], 'hs_badis_ruber': [(15, 4), (16, 4)],
          'uc_swallowtail_seaperch': [(20, 8), (21, 8), (22, 8), (23, 8), (24, 8)], 'uc_yellowtail_snapper': [(23, 6)]}
for n, pts in BRIDGE.items():
    f, im, w, h = sheet(n)
    for r in range(im.shape[0] // h):
        for k in range(im.shape[1] // w):
            fr = im[r * h:(r + 1) * h, k * w:(k + 1) * w]
            for x, y in pts:
                if fr[y, x, 3]: continue
                nb = [fr[y, xx] for xx in range(x - 1, x - 4, -1) if 0 < fr[y, xx, 3] < 250] + [fr[y, xx] for xx in range(x + 1, x + 4) if 0 < fr[y, xx, 3] < 250]
                if nb: fr[y, x] = nb[0]
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='dorsal joined (notch kept)', script='batches/finfix_groupEF.py'); print(n, 'ok')
n = 'pf_chili_rasbora'; f, im, w, h = sheet(n)
for k in range(im.shape[1] // w):
    t = im[:, k * w:k * w + 11]; fa = (t[:, :, 3] > 0) & (t[:, :, 3] < 250); ys, xs = np.nonzero(fa)
    for y0, sgn in ((ys.min(), -1), (ys.max(), 1)):
        x0 = xs[ys == y0].min()
        if t[y0 + sgn, x0 - 1, 3] == 0: t[y0 + sgn, x0 - 1] = t[y0, x0]
    mid = (ys.min() + ys.max()) / 2
    for y in (int(np.floor(mid)), int(np.ceil(mid))):
        row = [x for x in range(11) if fa[y, x]]
        if row and t[y, row[0] + 1, 3] != 0: t[y, row[0]] = 0
Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='forked caudal', script='batches/finfix_groupEF.py'); print(n, 'ok')
json.dump(log, open(lp, 'w'), indent=1, sort_keys=True)
