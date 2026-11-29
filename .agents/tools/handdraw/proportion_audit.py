"""Proportion audit of the installed swimmers (Khoi 28 Nov 2026: species must read as the real animal - where the body is
deepest, head size / taper, no gloss band).  Per sheet (frame 0, opaque body only): deepest point m (centre of the columns within
95 % of the max depth; 0 tail .. 1 head), head fullness (mean depth over u 0.8-0.95 / max depth), snout height, and the value
profile over the relative height (8 bins, OKLab L minus the column median) with a GLOSS flag when a middle bin stands >= 0.05
above the bins on both sides.  Level check: droop = snout-end centre minus caudal-peduncle centre over the max depth (+ = nose-down), tilt = slope of
the centre line over u 0.1-0.9, belly_u / back_u = where the belly is lowest / the back highest.
usage: python proportion_audit.py [--csv out.csv] [--board out.png] [globs...]"""
import sys, os, re, glob, csv, numpy as np
from PIL import Image, ImageDraw
HD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HD)
import stylecheck as sc
from hd_paths import ROOT


def measure(path):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', path).groups())
    im = np.array(Image.open(path).convert('RGBA'))[:h, :w]; body = im[..., 3] >= 250
    cols = [x for x in range(w) if body[:, x].sum() >= 2]
    if len(cols) < 6: return None
    x0, x1 = min(cols), max(cols); L = x1 - x0 + 1
    hs = np.array([body[:, x].sum() for x in range(x0, x1 + 1)]); H = hs.max()
    near = np.where(hs >= 0.95 * H)[0]; m = float(near.mean() / max(1, L - 1))
    u = np.arange(L) / max(1, L - 1)
    hf = float(hs[(u >= 0.8) & (u <= 0.95)].mean() / H) if ((u >= 0.8) & (u <= 0.95)).any() else 0
    tf = float(hs[(u >= 0.05) & (u <= 0.2)].mean() / H)
    snout = int(hs[-1])
    inner = body.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): inner &= sc.shift(body, dy, dx)
    Lk = sc.oklab(im[..., :3])[..., 0]
    P = [[] for _ in range(8)]
    for x in range(x0 + L // 5, x1 - L // 5 + 1):
        yy = np.where(inner[:, x])[0]
        if len(yy) < 6: continue
        med = np.median(Lk[yy, x])
        for i, y in enumerate(yy): P[min(7, int(8 * i / len(yy)))].append(Lk[y, x] - med)
    prof = [float(np.median(p)) if p else np.nan for p in P]
    gloss = max([prof[i] - max(prof[i - 1], prof[i + 1]) for i in range(2, 7)
                 if not np.isnan(prof[i]) and not np.isnan(prof[i - 1]) and not np.isnan(prof[i + 1])] or [0])
    # level check (Khoi 28 Nov, tiger perch): body centre line, snout vs the caudal-peduncle axis (+ = head lower = nose-down)
    tops = np.array([np.where(body[:, x])[0].min() if body[:, x].any() else np.nan for x in range(x0, x1 + 1)], float)
    bots = np.array([np.where(body[:, x])[0].max() if body[:, x].any() else np.nan for x in range(x0, x1 + 1)], float)
    cen = (tops + bots) / 2
    def band_mean(arr, a_, b_):
        sel = (u >= a_) & (u <= b_) & ~np.isnan(arr); return float(np.mean(arr[sel])) if sel.any() else np.nan
    droop = (band_mean(cen, 0.9, 1.0) - band_mean(cen, 0.03, 0.15)) / H
    sel = (u >= 0.1) & (u <= 0.9) & ~np.isnan(cen)
    tilt = float(np.polyfit(u[sel], cen[sel], 1)[0] / H) if sel.sum() > 3 else 0.0
    bmax = np.nanmax(bots); belly_u = float(np.mean(u[bots >= bmax - 0.5]))
    tmin = np.nanmin(tops); back_u = float(np.mean(u[tops <= tmin + 0.5]))
    return dict(name=os.path.basename(path).split('_swim_')[0].split('_move_')[0], w=w, h=h, L=L, H=int(H), ar=round(L / H, 2),
                droop=round(droop, 2), tilt=round(tilt, 2), belly_u=round(belly_u, 2), back_u=round(back_u, 2),
                m=round(m, 2), hf=round(hf, 2), tf=round(tf, 2), snout=snout, gloss=round(float(gloss), 3), prof=prof, path=path)


if __name__ == '__main__':
    args = sys.argv[1:]; out_csv = out_board = None
    if '--csv' in args: i = args.index('--csv'); out_csv = args[i + 1]; del args[i:i + 2]
    if '--board' in args: i = args.index('--board'); out_board = args[i + 1]; del args[i:i + 2]
    ps = sorted(p for g in (args or [os.path.join(ROOT, 'assets', 'creatures', '*', '*', '*_swim_*_4f.png')]) for p in glob.glob(g))
    R = [r for r in (measure(p) for p in ps) if r]
    if out_csv:
        with open(out_csv, 'w', newline='') as fh:
            wr = csv.writer(fh); wr.writerow(['name', 'w', 'h', 'L', 'H', 'L/H', 'deepest_m', 'head_full', 'tail_full', 'snout', 'gloss',
                                              'droop', 'tilt', 'belly_u', 'back_u'])
            for r in R: wr.writerow([r['name'], r['w'], r['h'], r['L'], r['H'], r['ar'], r['m'], r['hf'], r['tf'], r['snout'], r['gloss'],
                                     r['droop'], r['tilt'], r['belly_u'], r['back_u']])
    for r in sorted(R, key=lambda r: -r['m'])[:15]: print('%-40s m %.2f hf %.2f snout %d gloss %.3f droop %+.2f tilt %+.2f belly_u %.2f' % (r['name'], r['m'], r['hf'], r['snout'], r['gloss'], r['droop'], r['tilt'], r['belly_u']))
    print(len(R), 'swimmers')
