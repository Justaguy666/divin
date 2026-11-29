"""Fin audit group A (29 Nov 2026, Khoi ok on the audit): anal fins missing or far too short, the payara mistake.
Hand-placed on the finished sheets (their sources are old pipelines / recolours), in each species' own fin colours.
Every new fin flutters A-B-A-C: its outer row slides 1 px back on frame 1 and 1 px forward on frame 3 (frame 2 = frame 0).
Coordinates are frame-local (head on the right); rows listed per column, inner row first.
  big / small golomyanka   long low anal under the rear half (real golomyanka: long dorsal AND long anal, no pelvics); the
                           huge pectoral stays on top of it
  chocolate gourami        long anal from mid-belly to the tail root, deepest at the rear, pale-yellow edge like its tail
  walking catfish          anal running from mid-body to the tail root like the dorsal; the fish moves up 2 px to make room
  african arowana (Heterotis)  dorsal and anal both lengthened forward, set back as in life"""
import glob, os, re, json, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..', '..', '..'))
OUT = os.path.join(H, '..', '_out', 'finfix_A'); os.makedirs(OUT, exist_ok=True)


def sheet(n):
    f = glob.glob(os.path.join(ROOT, 'assets/creatures/*/*/%s_*_4f.png' % n))[0]
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', f).groups()); return f, np.array(Image.open(f).convert('RGBA')), w, h


def fin(im, w, h, cols, inner, outer, keep=lambda x, y: False, overwrite=True):
    """cols: {x: [rows inner->outer]}.  inner / outer: (rgb, alpha).  Outer row = last row of each column."""
    for r in range(im.shape[0] // h):
        for f in range(im.shape[1] // w):
            dx = {0: 0, 1: -1, 2: 0, 3: 1}[f]
            for x, ys in cols.items():
                for i, y in enumerate(ys):
                    last = i == len(ys) - 1 and len(ys) > 1
                    X = f * w + x + (dx if last else 0); Y = r * h + y
                    if keep(x, y): continue
                    a = im[Y, X, 3]
                    if a >= 250 or (a and not overwrite): continue
                    c, al = outer if last else inner
                    im[Y, X] = [*c, al]


def save(n, f, im, note):
    Image.fromarray(im).save(os.path.join(OUT, os.path.basename(f)))
    lp = os.path.join(H, '..', 'data', 'fin_patches.json'); j = json.load(open(lp))
    j[n] = dict(fin=note, script='batches/finfix_groupA.py'); json.dump(j, open(lp, 'w'), indent=1, sort_keys=True); print(n, 'ok')


if __name__ == '__main__':
    # big golomyanka: dorsal 'i' colour; the pectoral fan (rows 16-21) is never overwritten
    n = 'ac_big_golomyanka'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[6, 20, :3])
    cols = {x: [17, 18] for x in range(10, 22)}; cols[9] = [17]; cols[22] = [17]
    fin(im, w, h, cols, (c, 118), (c, 92), overwrite=False); save(n, f, im, 'anal (long, low)')
    # small golomyanka
    n = 'ac_small_golomyanka'; f, im, w, h = sheet(n); c = tuple(int(v) for v in im[10, 15, :3])
    cols = {x: [18, 19] for x in range(10, 18)}; cols[7] = [17]; cols[8] = [17, 18]; cols[9] = [17, 18, 19]   # rear end shows behind the pectoral
    fin(im, w, h, cols, (c, 120), (c, 94), overwrite=False); save(n, f, im, 'anal (long, low)')
    # chocolate gourami: membrane = caudal brown, edge = the caudal's pale yellow rim; pelvic threads (x20-23, rows 17-19) kept
    n = 'ap_chocolate_gourami'; f, im, w, h = sheet(n); mem = tuple(int(v) for v in im[10, 6, :3]); edge = tuple(int(v) for v in im[10, 4, :3])
    prof = {21: 1, 20: 1, 19: 2, 18: 3, 17: 3, 16: 3, 15: 3, 14: 3, 13: 3, 12: 3, 11: 3, 10: 2}
    cols = {x: list(range(16, 16 + k)) for x, k in prof.items()}
    pelvic = lambda x, y: (x, y) in {(20, 17), (21, 18), (22, 18), (23, 19)}
    for k in range(4):                                     # clear the old scattered anal pixels on row 16
        for x in range(7, 20):
            if 0 < im[16, k * w + x, 3] < 250 and x >= 10: im[16, k * w + x] = 0
    fin(im, w, h, cols, (mem, 205), (edge, 200), keep=pelvic); save(n, f, im, 'anal (long, deep at the rear)')
    # walking catfish: move the fish up 2 px (both sheet rows), then a long anal like its dorsal
    n = 'ap_walking_catfish'; f, im, w, h = sheet(n); new = np.zeros_like(im)
    for r in range(im.shape[0] // h): new[r * h:r * h + h - 2] = im[r * h + 2:r * h + h]
    im = new; c = tuple(int(v) for v in im[6, 14, :3]); a = int(im[6, 14, 3])          # its dorsal 'w' (row 8 before the move)
    cols = {x: [14, 15] if x >= 20 else [13, 14] for x in range(12, 34)}; cols[11] = [13]; cols[34] = [14]; cols[35] = [14]
    fin(im, w, h, cols, (c, a), (c, a - 30)); save(n, f, im, 'anal (long, to the tail root); fish 2 px higher')
    # african arowana: dorsal on (row 2, x19-23), anal on (row 15 x17-23, row 16 x17-19); colours from its own dorsal / anal
    n = 'mr_african_arowana'; f, im, w, h = sheet(n); dc = tuple(int(v) for v in im[2, 14, :3]); ac = tuple(int(v) for v in im[15, 12, :3])
    fin(im, w, h, {x: [2] for x in range(19, 24)}, (dc, int(im[2, 14, 3])), (dc, int(im[2, 14, 3])))
    fin(im, w, h, {**{x: [15, 16] for x in range(17, 20)}, **{x: [15] for x in range(20, 24)}}, (ac, int(im[15, 12, 3])), (ac, int(im[15, 12, 3]) - 25))
    save(n, f, im, 'dorsal + anal lengthened forward')
