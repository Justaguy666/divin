"""Fin audit group E2 (29 Nov 2026, Khoi: some species were drawn with only a tuft on the back where the real fish has a long
dorsal, so the checker never flagged them).  Found by measuring the dorsal base length of every fish and checking the short ones
against the real species.  Long dorsals completed (new pixels only, existing fins untouched):
  ap_climbing_perch       spiny dorsal drawn as separate spikes: the membrane between them is filled (lower alpha)
  bw_leaf_fish            Monocirrhus: the spiny dorsal along the back was missing (only the soft rear lobe) - a low membrane
  ms_ruffe                the soft rear part of the joined dorsal was missing - added behind the spines, to near the tail
  ce_cleaner_wrasse       long low wrasse dorsal (was a 5 px tuft)
  sp_fangtooth            the dorsal now runs back toward the peduncle
  ap_licorice_gourami     long dorsal, mirroring its anal
  ce_ocellaris_clownfish  the notched dorsal spans the back (spiny front lengthened, soft rear lobe added)
Checked and already long: cyprichromis, giant gourami, java combtail, paradise fish, bird wrasse, butterflyfish, sweetlips,
pundamilia, flagfish, bowfin, anthias, orange roughy."""
import os, sys, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finfix_groupA import sheet, fin, H
OUT = os.path.join(H, '..', '_out', 'finfix_E2'); os.makedirs(OUT, exist_ok=True)
lp = os.path.join(H, '..', 'data', 'fin_patches.json'); log = json.load(open(lp))
def col(im, x, y): return tuple(int(v) for v in im[y, x, :3]), int(im[y, x, 3])
SPEC = {
 'ap_climbing_perch': ((19, 6), {x: [6] for x in range(17, 30)}, -40),
 'ms_ruffe': ((16, 5), {14: [6, 5], 13: [7, 6], 12: [7, 6], 11: [7], 10: [7], 9: [8]}, 0),
 'ce_cleaner_wrasse': ((11, 2), {**{x: [3] for x in range(5, 9)}, **{x: [2] for x in range(15, 22)}}, 0),
 'sp_fangtooth': ((14, 6), {12: [8, 7], 11: [8, 7], 10: [8], 9: [8]}, 0),
 'ap_licorice_gourami': ((11, 7), {13: [6], 14: [6], **{x: [6] for x in range(17, 22)}}, 0),
 'ce_ocellaris_clownfish': ((15, 4), {20: [4], 21: [4], 22: [4], 23: [5], 11: [5, 4], 10: [5]}, 0),
}
for n, (src, cols, da) in SPEC.items():
    f, im, w, h = sheet(n); c, a = col(im, *src)
    fin(im, w, h, cols, (c, a + da), (c, a + da - 25), overwrite=False)
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='long dorsal completed', script='batches/finfix_groupE2.py'); print(n, 'ok')
# leaf fish: one membrane pixel above the back from the soft lobe to the nape
n = 'bw_leaf_fish'; f, im, w, h = sheet(n); c, a = col(im, 12, 7)
body = im[:h, :w, 3] >= 250; top = {x: int(np.argmax(body[:, x])) for x in range(w) if body[:, x].any()}
fin(im, w, h, {x: [top[x] - 1] for x in range(14, 27)}, (c, a - 20), (c, a - 20), overwrite=False)
Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f))); log[n] = dict(fin='spiny dorsal added', script='batches/finfix_groupE2.py'); print(n, 'ok')
json.dump(log, open(lp, 'w'), indent=1, sort_keys=True)
