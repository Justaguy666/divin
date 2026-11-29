"""Fin audit group D (29 Nov 2026): separate dorsal fins drawn as one continuous fin.
The drawn fins were the right size and place, only joined; one column of fin above the back is cleared at the real gap, in every
frame and every sheet row, so the fins read as separate:
  cw_poor_cod            3 dorsals (cut x17 splits the front fin into D1 / D2; D3 at the rear already separate); its 2 anals were
                         already separate
  cw_two_spotted_goby, hs_stiphodon_ornatus, uc_leopard_spotted_goby   gobies: spiny D1 + soft D2
  pf_threadfin_rainbow   the small first dorsal touched the big second one at one pixel
  ce_mandarin_dragonet   the tall spiny D1 joined the long D2
  ac_fat / longfin / yellowfin sculpin   the notch between the spiny and the soft dorsal
  cs_tidewater_silverside  both tiny dorsals were there but 1-2 px: the rear one is enlarged to a small triangle, the front one
                         gets one more pixel"""
import os, sys, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finfix_groupA import sheet, fin, H
OUT = os.path.join(H, '..', '_out', 'finfix_D'); os.makedirs(OUT, exist_ok=True)
CUT = {'cw_poor_cod': [17], 'cw_two_spotted_goby': [14], 'hs_stiphodon_ornatus': [16], 'uc_leopard_spotted_goby': [17],
       'pf_threadfin_rainbow': [23], 'ce_mandarin_dragonet': [15], 'ac_fat_sculpin': [19], 'ac_longfin_sculpin': [22],
       'ac_yellowfin_sculpin': [24]}
lp = os.path.join(H, '..', 'data', 'fin_patches.json'); log = json.load(open(lp))
for n, xs in CUT.items():
    f, im, w, h = sheet(n)
    for r in range(im.shape[0] // h):
        for k in range(im.shape[1] // w):
            fr = im[r * h:(r + 1) * h, k * w:(k + 1) * w]
            for x in xs:
                body = np.nonzero(fr[:, x, 3] >= 250)[0]
                top = body.min() if len(body) else h
                for y in range(top):
                    if fr[y, x, 3] < 250: fr[y, x] = 0
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='dorsals separated (cut x%s)' % xs, script='batches/finfix_groupD.py'); print(n, 'ok')
n = 'cs_tidewater_silverside'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[5, 15, :3]); a = int(im[5, 15, 3])
fin(im, w, h, {17: [6], 16: [6, 5], 15: [6, 5, 4], 14: [6]}, (c, a), (c, a - 25), overwrite=False)
fin(im, w, h, {21: [5, 4], 20: [5]}, (c, a), (c, a - 25), overwrite=False)
Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='two dorsals enlarged', script='batches/finfix_groupD.py'); print(n, 'ok')
json.dump(log, open(lp, 'w'), indent=1, sort_keys=True)
