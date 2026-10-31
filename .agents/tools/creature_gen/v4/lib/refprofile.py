"""Reference value structure (Oct 2026 study): how light and dark are laid out over a body, measured the same way on any sheet.
  profile(f)   10 rows top->bottom: mean OKLab L of each row band minus the body median (frame E0, body core, middle 60% of length)
  body_L(f)    median L of the body core without its outline ring
  matched(f, pre, k=3)   the k reference fish (ac / bw / pf) nearest in body length and aspect, with their profiles
References: light band across the upper-middle flank, top row about -0.1, belly rows about 0 to +0.1, bottom row -0.2 to -0.3,
body median L 0.50-0.64 whatever the water."""
import os, re, json, glob, numpy as np
from PIL import Image
from scipy import ndimage as ndi
import v4env
NU, NT = 12, 10
def _frame(f):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', f).groups()); return np.array(Image.open(f).convert('RGBA'))[:h, :w]
def _L(rgb):
    c = rgb / 255.; c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    l = 0.4122214708 * c[..., 0] + 0.5363325363 * c[..., 1] + 0.0514459929 * c[..., 2]; m = 0.2119034982 * c[..., 0] + 0.6806995451 * c[..., 1] + 0.1073969566 * c[..., 2]
    s = 0.0883024619 * c[..., 0] + 0.2817188376 * c[..., 1] + 0.6299787005 * c[..., 2]
    return 0.2104542553 * np.cbrt(l) + 0.7936177850 * np.cbrt(m) - 0.0040720468 * np.cbrt(s)
def _core(a):
    core = ndi.binary_opening(a[..., 3] == 255); lab, n = ndi.label(core)
    return lab == (1 + np.argmax(ndi.sum(core, lab, range(1, n + 1)))) if n else core
def profile(f):
    a = _frame(f); core = _core(a); L = _L(a[..., :3].astype(float)); med = np.median(L[core]); ys, xs = np.nonzero(core)
    S = np.zeros((NT, NU)); C = np.zeros((NT, NU)); x0, x1 = xs.min(), xs.max()
    for x in range(x0, x1 + 1):
        c = np.nonzero(core[:, x])[0]
        if len(c) < 3: continue
        iu = min(int((x - x0) / max(x1 - x0, 1) * NU), NU - 1); it = np.minimum(((c - c.min()) / max(c.max() - c.min(), 1) * NT).astype(int), NT - 1)
        for k, j in zip(it, c): S[k, iu] += L[j, x] - med; C[k, iu] += 1
    m = np.where(C > 0, S / np.maximum(C, 1), np.nan); return np.nanmean(m[:, 3:10], 1)
def body_L(f):
    a = _frame(f); core = ndi.binary_erosion(_core(a)); return float(np.median(_L(a[..., :3].astype(float))[core]))
def _shape(f, pre):
    from battery import feats
    r = feats(f, pre); return np.array([np.log(r['g_BL']) / 0.35, (1 / r['g_aspect']) / 0.08])
def matched(f, pre, k=3):
    cache = os.path.join(v4env.CACHE, 'refprofile.json')
    R = json.load(open(cache)) if os.path.exists(cache) else {}
    if not R:
        for p, fs in v4env.ref_sheets().items():
            for g in fs:
                try: R[g] = dict(shape=list(_shape(g, p)), prof=list(map(float, profile(g))))
                except Exception: pass   # a few tiny / translucent references have no measurable body
        json.dump(R, open(cache, 'w'))
    s0 = _shape(f, pre); nb = sorted(R.items(), key=lambda kv: np.linalg.norm(np.array(kv[1]['shape']) - s0))[:k]
    return [g for g, _ in nb], np.nanmean([v['prof'] for _, v in nb], 0)
