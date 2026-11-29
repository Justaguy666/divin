"""Glass bloodfin (Prionobrama filigera) - fin audit 29 Nov 2026: its dorsal was a 1 px faint strip (reads as no dorsal) and the
adipose was missing.  Hand placed: a characin dorsal (tallest at the front rays, free tip trailing back), clear membrane in the
fish's own glass tones with the ray stripes it already uses, the leading ray brighter; a small adipose behind it.  The dorsal
flutters A-B-A-C (frame 2 = frame 0).  Body and the other fins untouched."""
import glob, os, json, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..', '..', '..'))
src = glob.glob(os.path.join(ROOT, 'assets/creatures/*/*/bw_glass_bloodfin_swim_32x28_4f.png'))[0]
im = np.array(Image.open(src).convert('RGBA')); W = 32
M1, M2, LEAD = (230, 206, 188), (188, 176, 152), (229, 208, 182)
# column -> rows (row 9 sits on the back, row 10 is the top of the body)
DORSAL = {0: {19: [7, 8, 9], 18: [6, 7, 8, 9], 17: [7, 8, 9], 16: [8, 9], 15: [9]},
          1: {19: [7, 8, 9], 18: [7, 8, 9], 17: [6, 7, 8, 9], 16: [8, 9], 15: [9]},     # tip swept back
          3: {19: [7, 8, 9], 18: [7, 8, 9], 17: [7, 8, 9], 16: [8, 9], 15: [9]}}        # tip folded down
DORSAL[2] = DORSAL[0]
ADIPOSE = {11: [9, 10], 12: [10]}
for f in range(4):
    o = f * W
    for x in range(14, 21):
        for y in range(5, 10): im[y, o + x] = 0                       # the old faint strip
    for x, ys in DORSAL[f].items():
        for y in ys:
            c, a = (LEAD, 185) if x == 19 else ((M1 if x % 2 else M2), 118 if f != 3 else 126)
            im[y, o + x] = [*c, a]
    for x, ys in ADIPOSE.items():
        for y in ys: im[y, o + x] = [*M1, 150]
out = os.path.join(H, '..', '_out', 'finfix'); os.makedirs(out, exist_ok=True)
Image.fromarray(im).save(os.path.join(out, os.path.basename(src))); print('ok')
lp = os.path.join(H, '..', 'data', 'fin_patches.json'); j = json.load(open(lp))
j['bw_glass_bloodfin'] = dict(fin='dorsal+adipose', script='batches/finfix_glass_bloodfin.py'); json.dump(j, open(lp, 'w'), indent=1, sort_keys=True)
