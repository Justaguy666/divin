"""Creature style check (standard: .agents/rules/creature_style_standard.md).  Measures sheets against the rules and against the
pf / bw / ac references.  HARD = must be fixed before install; FLAG = look at it on the review board (the refs themselves trip
some flags - a flag is a question, not a verdict).
usage:
  python stylecheck.py <sheet.png | glob> ...            check sheets (water from the biome background of the prefix)
  python stylecheck.py <sheets> --refs bw_diamond_tetra,ac_omul   also print the named refs' numbers beside them
  python stylecheck.py --ref-table                        p10 / p50 / p90 of every metric over the pf / bw / ac swimmers
  python stylecheck.py <sheets> --budget                  frame-size budget of the set (small / large / showpiece counts)
Countershaded species (pale belly material, darker back: silver fish, catfish) skip the back / belly value flags: --counter name,name"""
import sys, os, re, glob, json, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CACHE = os.path.join(HERE, '_out', 'stylecheck_refs.json')


def _lin(c):
    c = c / 255.0; return np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)


def oklab(rgb):
    r, g, b = [_lin(rgb[..., i].astype(float)) for i in range(3)]
    l = np.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    m = np.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    s = np.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    return np.stack([0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
                     0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s], -1)


def shift(m, dy, dx):
    out = np.zeros_like(m); H, W = m.shape
    out[max(dy, 0):H + min(dy, 0), max(dx, 0):W + min(dx, 0)] = m[max(-dy, 0):H + min(-dy, 0), max(-dx, 0):W + min(-dx, 0)]
    return out


from functools import lru_cache


@lru_cache(None)
def water(pre):
    fs = glob.glob(f'{ROOT}/assets/environments/*/*/background/far/{pre}_bg_far.png')
    if not fs: return None
    im = np.array(Image.open(fs[0]).convert('RGB')); h = im.shape[0]
    return float(np.median(oklab(im[int(h * 0.3):int(h * 0.6)].reshape(-1, 3))[:, 0]))


def measure(path, wl=None):
    m = re.search(r'_(swim|move|crawl)_(\d+)x(\d+)_4f', path); kind, w, h = m[1], int(m[2]), int(m[3])
    sh = np.array(Image.open(path).convert('RGBA')); rows = sh.shape[0] // h
    fr = [sh[:h, i * w:(i + 1) * w] for i in range(4)]; im = fr[0]; a = im[..., 3]
    body = a >= 250; inner = body.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): inner &= shift(body, dy, dx)
    fin = (a > 0) & (a < 250); ok = oklab(im[..., :3]); L = ok[..., 0]; C = np.hypot(ok[..., 1], ok[..., 2])
    H = np.degrees(np.arctan2(ok[..., 2], ok[..., 1])) % 360
    r = dict(name=os.path.basename(path).split('_' + kind)[0], kind=kind, w=w, h=h, rows=rows, hard=[], flag=[])
    cols = [x for x in range(w) if body[:, x].sum() >= 2]
    if not cols or inner.sum() < 20: r['note'] = 'translucent body (alpha < 250): body checks skipped'; r['skip'] = True; return r
    x0, x1 = min(cols), max(cols); hs = np.array([body[:, x].sum() for x in range(x0, x1 + 1)])
    r.update(BL=x1 - x0 + 1, BH=int(hs.max()), aspect=round((x1 - x0 + 1) / hs.max(), 2))
    # eye: light pixel directly over a near-black one, inside the body
    eyes = [(x, y) for y in range(1, h) for x in range(w) if body[y, x] and body[y - 1, x] and L[y, x] < 0.22 and L[y - 1, x] > 0.85]
    r['eyes'] = len(eyes)
    right = (not eyes) or eyes[0][0] > (x0 + x1) / 2
    head = x1 if right else x0
    r['snout_px'] = int(body[:, head].sum())
    # palette and value
    Li = L[inner]; r['colours'] = int(len(np.unique(im[body][:, :3], axis=0)))
    u, cnt = np.unique(im[body][:, :3], axis=0, return_counts=True); r['cov8'] = round(float(np.sort(cnt)[::-1][:8].sum() / cnt.sum()), 2)
    r['L_range'] = round(float(np.percentile(Li, 95) - np.percentile(Li, 5)), 2)
    prof = [[] for _ in range(10)]
    for x in range(x0 + int((x1 - x0) * 0.2), x0 + int((x1 - x0) * 0.8) + 1):
        yy = np.where(inner[:, x])[0]
        if len(yy) < 5: continue
        col = L[yy, x]; med = np.median(col)
        for i, y in enumerate(yy): prof[min(9, int(10 * i / len(yy)))].append(col[i] - med)
    vp = [round(float(np.median(p)), 3) if p else None for p in prof]; r['vprof'] = vp
    r['back'] = vp[0]; r['belly'] = vp[9] if vp[9] is not None else (vp[8] if vp[8] is not None else None)
    top = np.percentile(Li, 95); bright = inner & (L >= top - 0.03)
    ys = np.where(inner.any(1))[0]; upper = inner.copy(); upper[ys.min() + int((ys.max() - ys.min()) * 0.5):] = False
    bc = [bright[:, x].sum() for x in range(w) if bright[:, x].any()]
    r['bright_share'] = round(float(bright.sum() / inner.sum()), 2); r['bright_rows'] = round(float(np.mean(bc)), 1)
    r['bright_over_upper'] = round(float(top - np.median(L[upper])), 3)
    r['body_L_vs_water'] = None if wl is None else round(float(np.median(Li) - wl), 2)
    # outline vs the body pixel inside it
    outline = body & ~inner; dl = []; dh = []
    for y, x in zip(*np.where(outline)):
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and inner[yy, xx]:
                dl.append(L[y, x] - L[yy, xx])
                if C[y, x] > 0.03 and C[yy, xx] > 0.03: dh.append(abs((H[y, x] - H[yy, xx] + 180) % 360 - 180))
                break
    r['outline_dL'] = round(float(np.median(dl)), 3) if dl else None
    r['outline_dhue'] = round(float(np.median(dh)), 1) if dh else None
    # fins
    if fin.any():
        r['fin_alpha'] = (int(a[fin].min()), int(np.median(a[fin])), int(a[fin].max()))
        r['fin_L_vs_water'] = None if wl is None else round(float(np.median(L[fin]) - wl), 2)
    else: r['fin_alpha'] = None; r['fin_L_vs_water'] = None
    # motion / layout
    r['A_eq_C'] = bool(np.array_equal(fr[0], fr[2]))
    core = inner.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): core &= shift(inner, dy, dx)
    chg = (np.any(fr[0] != fr[1], -1) | np.any(fr[0] != fr[3], -1)) & core
    r['body_changed'] = round(float(chg.sum() / max(1, core.sum())), 3)
    r['moving_px'] = int((np.any(fr[0] != fr[1], -1) | np.any(fr[0] != fr[3], -1)).sum())
    edge = [bool(f[..., 3][:, 0].any() or f[..., 3][:, -1].any() or f[..., 3][0].any() or f[..., 3][-1].any()) for f in fr]
    r['touches_edge'] = any(edge)
    if kind != 'swim':
        r['on_floor'] = all(np.where(sh[k * h:(k + 1) * h, i * w:(i + 1) * w, 3].max(1) > 0)[0].max() == h - 1 for k in range(rows) for i in range(4))
    return r


def judge(r, band, counter=False):
    """HARD = structural, every pf / bw / ac swimmer passes it (pf pea puffer's A-B-A-C aside); FLAG = look at it on the board.
    Calibrated 25 Nov 2026 on the 91 ref swimmers: the refs trip flags too - a flag is a question.  Not measurable here, so it
    stays a visual check on the value map: the 'no highlight streak' rule (refs with silver / neon bands look the same to
    any numeric test as the rejected glossy pilot)."""
    if r.get('skip'): return r
    if r['kind'] == 'swim' and r['rows'] != 1: r['hard'].append(f"swim sheet has {r['rows']} rows (must be 1)")
    if r['kind'] != 'swim' and r['rows'] < 2: r['hard'].append('move sheet needs move + idle rows')
    if r['kind'] != 'swim' and not r.get('on_floor', True): r['hard'].append('a frame does not reach the floor row')
    if r['kind'] == 'swim' and not r['A_eq_C']: r['hard'].append('frame 2 != frame 0 (cycle must be A-B-A-C)')
    if r['moving_px'] == 0: r['hard'].append('nothing moves')
    if r['w'] > 72: r['hard'].append(f"frame {r['w']} px wide (max 64, 72 for a declared showpiece)")
    if r['body_changed'] > 0.03: r['flag'].append(f"{r['body_changed']:.0%} of the inner body changes between frames: only fins / barbels "
                                                  '(or a pectoral lying over the flank) may move')
    if r['eyes'] != 1: r['flag'].append(f"{r['eyes']} eye stacks (standard: exactly 1 light pixel over a near-black pupil)")
    if r['kind'] == 'swim' and r['snout_px'] > 3: r['flag'].append(f"snout tip {r['snout_px']} px tall (Khoi: <= 3 for a normal fish; disc fish excepted)")
    if r['outline_dL'] is not None and r['outline_dL'] > -0.06: r['flag'].append(f"outline barely darker than the body ({r['outline_dL']:+.2f})")
    if r['w'] > 64: r['flag'].append('frame wider than 64 px: only for a declared showpiece')
    if not counter:
        if r['back'] is not None and r['back'] < -0.13: r['flag'].append(f"back darker than the flank ({r['back']:+.2f}; refs p10 -0.13)")
        if r['belly'] is not None and r['belly'] > 0.0: r['flag'].append(f"belly not darker than the flank ({r['belly']:+.2f})")
    if r['belly'] is not None and r['belly'] < -0.45: r['flag'].append(f"belly very dark ({r['belly']:+.2f})")
    if r['fin_L_vs_water'] is not None and r['fin_L_vs_water'] < -0.02: r['flag'].append(f"fins at or below the water's lightness ({r['fin_L_vs_water']:+.2f})")
    if r['fin_alpha'] and (r['fin_alpha'][1] < 140 or r['fin_alpha'][1] > 235): r['flag'].append(f"fin alpha median {r['fin_alpha'][1]} (refs 150-230)")
    if r['outline_dhue'] is not None and r['outline_dhue'] > 25: r['flag'].append(f"outline hue drifts {r['outline_dhue']} deg from the body")
    for k in ('L_range', 'colours', 'cov8'):
        if band and k in band and r.get(k) is not None:
            lo, hi = band[k][0], band[k][2]
            if not lo <= r[k] <= hi: r['flag'].append(f"{k} {r[k]} outside the refs' p10-p90 {lo}-{hi}")
    return r


def ref_band(rebuild=False):
    if os.path.exists(CACHE) and not rebuild: return json.load(open(CACHE))
    vals = {}
    for pre in ('pf', 'bw', 'ac'):
        wl = water(pre)
        for f in glob.glob(f'{ROOT}/assets/creatures/*/*/{pre}_*_swim_*_4f.png'):
            r = measure(f, wl)
            if r.get('skip'): continue
            for k in ('L_range', 'colours', 'cov8', 'aspect', 'bright_share', 'bright_over_upper', 'back', 'belly', 'outline_dL',
                      'body_L_vs_water', 'fin_L_vs_water', 'BL', 'BH'):
                if r.get(k) is not None: vals.setdefault(k, []).append(r[k])
    band = {k: [round(float(np.percentile(v, q)), 3) for q in (10, 50, 90)] for k, v in vals.items()}
    os.makedirs(os.path.dirname(CACHE), exist_ok=True); json.dump(band, open(CACHE, 'w'), indent=1); return band


def budget(rs):
    sw = [r for r in rs if r['kind'] == 'swim']
    s = sum(r['w'] <= 34 for r in sw); l = sum(48 <= r['w'] <= 64 for r in sw); xl = sum(r['w'] > 64 for r in sw)
    print(f"\nframe budget ({len(sw)} swimmers): small <=34 px {s} (refs 8-19 of 30), 48-64 px {l} (refs <= 6), >64 px {xl} (refs <= 1)")


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--ref-table' in args:
        b = ref_band(rebuild=True)
        for k, v in b.items(): print(f'{k:18s} p10 {v[0]:>8} p50 {v[1]:>8} p90 {v[2]:>8}')
        sys.exit(0)
    refs = []; counter = set()
    if '--refs' in args: i = args.index('--refs'); refs = args[i + 1].split(','); del args[i:i + 2]
    if '--counter' in args: i = args.index('--counter'); counter = set(args[i + 1].split(',')); del args[i:i + 2]
    do_budget = '--budget' in args; args = [a for a in args if a != '--budget']
    paths = sorted({p for a in args for p in glob.glob(a)})
    band = ref_band(); rs = []; nhard = 0
    for p in paths:
        pre = os.path.basename(p).split('_')[0]; r = judge(measure(p, water(pre)), band, counter=os.path.basename(p).split('_swim')[0].split('_move')[0][len(pre) + 1:] in counter)
        rs.append(r); nhard += bool(r['hard'])
        print(f"\n{r['name']} {r['kind']} {r['w']}x{r['h']}{'  (touches edge)' if r.get('touches_edge') else ''}  body {r.get('BL')}x{r.get('BH')}  L range {r.get('L_range')}  colours {r.get('colours')} "
              f"(8 cover {r.get('cov8')})  back {r.get('back')}  belly {r.get('belly')}  outline {r.get('outline_dL')}  "
              f"body-water {r.get('body_L_vs_water')}  fins {r.get('fin_alpha')} fin-water {r.get('fin_L_vs_water')}  "
              f"lightest tone {r.get('bright_share')} of body, {r.get('bright_rows')} rows, {r.get('bright_over_upper')} over the upper half")
        if r.get('note'): print('  note ', r['note'])
        for t in r['hard']: print('  HARD ', t)
        for t in r['flag']: print('  FLAG ', t)
        if not r['hard'] and not r['flag']: print('  ok')
    for n in refs:
        f = glob.glob(f'{ROOT}/assets/creatures/*/*/{n}_*_4f.png')[0]; r = measure(f, water(n.split('_')[0]))
        print(f"\nref {n}: L range {r['L_range']} colours {r['colours']} (8 cover {r['cov8']}) back {r['back']} belly {r['belly']} "
              f"bright {r['bright_share']} / {r['bright_rows']} rows / +{r['bright_over_upper']} outline {r['outline_dL']} fins {r['fin_alpha']}")
    if do_budget: budget(rs)
    print(f'\n{len(rs)} sheets, {nhard} with HARD problems')
