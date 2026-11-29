"""finpatch - add a missing fin to finished sheets, for species whose sources are spread over several old pipelines
(Khoi 29 Nov 2026, fin audit: characins, salmonids and most catfish were drawn without their adipose fin).
The patch is written on every frame at the same place (only fins move, the body is still), as a small fleshy fin in the
colour of the species' own dorsal fin, house fin alpha 226, no rim (as finkit.adipose).  The patched sheets go to an output
folder; production stays untouched until approval.  data/fin_patches.json keeps the list, so a rebuilt sheet can be re-patched.
usage: python finpatch.py adipose <out dir> <sheet> [<sheet> ...]"""
import sys, os, re, json
import numpy as np
from PIL import Image


def runs(cols):
    out, cur = [], []
    for x in cols:
        if cur and x != cur[-1] + 1: out.append(cur); cur = []
        cur.append(x)
    if cur: out.append(cur)
    return out


def zone(im, w, h):
    """the free stretch of back between the caudal root and the dorsal fin, over all frames (1 px clear on both sides)"""
    a = im[:h, :w, 3]; body = a >= 250; cols = [x for x in range(w) if body[:, x].sum() >= 2]; x0, x1 = min(cols), max(cols)
    L = x1 - x0; top = {x: int(np.argmax(body[:, x])) for x in cols}; bot = {x: int(h - 1 - np.argmax(body[::-1, x])) for x in cols}
    dep = {x: bot[x] - top[x] + 1 for x in cols}
    ped = min([x for x in cols if x <= x0 + 0.4 * L], key=lambda x: (dep[x], -x))       # the caudal peduncle
    starts, cends = [], []
    for fi in range(im.shape[1] // w):
        af = im[:h, fi * w:(fi + 1) * w, 3]; fin = (af > 0) & (af < 250)
        rs = runs([x for x in cols if x0 <= x < x1 and fin[:top[x], x].any()])
        hs = [max(int(fin[:top[x], x].sum()) for x in r) for r in rs]
        cr = [r for r in rs if r[0] <= ped + 1]; cends.append(max(cr[0]) if cr else ped)
        main = [(hh, r) for hh, r in zip(hs, rs) if (r[0] + r[-1]) / 2 > x0 + 0.3 * L and r[0] > ped + 1]
        if main: starts.append(max(main)[1][0])
    zs = max(cends) + 2
    if starts: ze = min(starts) - 2
    else:                                          # an opaque dorsal (corydoras): the first column where the back rises
        ze = next((x - 2 for x in range(zs, x1) if x in top and x - 1 in top and top[x - 1] - top[x] >= 2), zs + 4)
    return dict(x0=x0, x1=x1, L=L, ped=ped, zs=zs, ze=ze, top=top, cols=cols)


def adipose(path, out, override=None):
    m = re.search(r'_(swim|move)_(\d+)x(\d+)_4f', path); w, h = int(m[2]), int(m[3])
    im = np.array(Image.open(path).convert('RGBA')); H, W = im.shape[:2]
    z = zone(im, w, h); top, x0, x1, L = z['top'], z['x0'], z['x1'], z['L']
    f0 = im[:h, :w]; a = f0[:, :, 3]; fin = (a > 0) & (a < 250)
    # the colour of the species' own dorsal membrane (its lighter 70 %, not the dark rim); else the caudal's
    dpx = [f0[y, x, :3] for x in z['cols'] if z['ze'] + 2 <= x < x1 for y in range(0, top[x]) if fin[y, x]]
    if not dpx: dpx = [f0[y, x, :3] for x in range(0, z['ped']) for y in range(h) if fin[y, x]]
    d = np.array(dpx); lum = d @ [0.3, 0.59, 0.11]; d = d[lum >= np.percentile(lum, 30)]
    col = np.median(d, axis=0).astype(int)
    room = z['ze'] - z['zs'] + 1
    wd = int(min(5, max(2, round(L * 0.07)), room)); hh = 1 if L < 28 else 2 if L < 70 else 3
    xs = z['zs'] + int(round(0.4 * (room - wd))); xs = list(range(xs, xs + wd))
    heights = []
    for i in range(wd):
        if wd == 1: k = 2
        elif wd == 2 and hh == 1: k = 2 if i == 0 else 1                 # a small fish: a 2 px flap, its free tip trailing back
        else: k = hh + (1 if 0 < i < wd - 1 and wd >= 3 else 0)
        heights.append(k)
    px = [(x, top[x] - j) for x, k in zip(xs, heights) for j in range(1, k + 1) if top[x] - j >= 0]
    for r in range(H // h):
        for f in range(W // w):
            for x, y in px:
                X, Y = f * w + x, r * h + y
                if im[Y, X, 3] == 0: im[Y, X] = [col[0], col[1], col[2], 226]
    os.makedirs(out, exist_ok=True); Image.fromarray(im).save(os.path.join(out, os.path.basename(path)))
    return dict(x=[int(v) for v in xs], heights=heights, room=int(room), col=[int(c) for c in col])


if __name__ == '__main__':
    kind, out = sys.argv[1], sys.argv[2]; log = {}
    for p in sys.argv[3:]:
        n = os.path.basename(p).split('_swim')[0].split('_move')[0]
        log[n] = dict(fin=kind, **adipose(p, out)); print(n, log[n])
    lp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'fin_patches.json')
    old = json.load(open(lp)) if os.path.exists(lp) else {}
    old.update(log); json.dump(old, open(lp, 'w'), indent=1, sort_keys=True)
