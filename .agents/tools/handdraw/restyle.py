"""Restyle an earlier sprite into the v3 look while keeping its SILHOUETTE and COLOUR SCHEME (Khoi 26 Nov: the uc pearlfish and
blue devilfish looked better in their old shape and colours - "just change the style").  Per frame of the old sheet:
- the BODY is the old fully opaque pixels: its per-column extent becomes cr.prof (so the silhouette is kept pixel for pixel);
- the BASE colours are the medians of the old back / flank / belly bands (the old per-pixel shading is dropped), then volume.py
  shades it the v3 way (base = lightest broad region, one step under the top, belly steps) and finish() outlines it;
- MARKINGS are old pixels far from their band median in lightness or hue (spots, stripes, the eye) - kept as fixed colours;
- FINS are the old semi-transparent pixels, re-rendered as one fin set with v3 rays (lines every 2 px) and the old fin colour.
The old sheets are kept as sources in src/ (the installed files get replaced)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from volume import *
from pfdraw import Creature, to_lab


def _lch(c):
    L, a, b = to_lab(c[:3]); return (L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360)


def _med(vals):
    s = sorted(vals); return s[len(s) // 2] if s else None


def restyle(src, f, w, h, mark_dl=9.0, mark_dh=40.0, bands=(0.3, 0.75), fin_alpha=None, base_q=0.5, belly=(-3, -2, -1), row=0):
    im = Image.open(src).convert('RGBA').crop((f * w, row * h, f * w + w, row * h + h)); px = im.load()
    body = {(x, y): px[x, y] for x in range(w) for y in range(h) if px[x, y][3] == 255}
    fin = {(x, y): px[x, y] for x in range(w) for y in range(h) if 0 < px[x, y][3] < 255}
    cr = Creature(w, h)
    xs = sorted({x for x, _ in body})
    cr.prof = {x: (min(y for xx, y in body if xx == x), max(y for xx, y in body if xx == x)) for x in xs}
    cr.x0, cr.x1 = xs[0], xs[-1]
    inner = {p: c for p, c in body.items() if cr.prof[p[0]][0] < p[1] < cr.prof[p[0]][1]}

    def band(p):
        t, b = cr.prof[p[0]]; v = (p[1] - t) / max(1, b - t)
        return 0 if v < bands[0] else (2 if v > bands[1] else 1)
    groups = {0: [], 1: [], 2: []}
    for p, c in inner.items(): groups[band(p)].append(_lch(c))
    base = {}
    for k, g in groups.items():
        g = g or groups[1] or [l for gg in groups.values() for l in gg]
        Ls = sorted(l[0] for l in g)
        base[k] = (Ls[min(len(Ls) - 1, int(len(Ls) * base_q))], _med([l[1] for l in g]), _med([l[2] for l in g]))
    V = Vol(cr, top=(-1,), belly=belly, frac=0.44)
    V.fill(lambda x, y, u, v: base[band((x, y))])
    marks = []
    for p, c in body.items():                                                    # hue marks anywhere, lightness marks inside
        L, Ch, hh = _lch(c); bl, bc, bh = base[band(p)]
        dh = abs((hh - bh + 180) % 360 - 180) if (Ch > 8 and bc > 4) else (99 if Ch > bc + 14 else 0)
        if dh > mark_dh or (p in inner and abs(L - bl) > mark_dl): marks.append((p, c))
    for p, c in marks: V.mark([p], fixed=c[:3])
    V.apply(); finish(cr)
    fins = []
    if fin:
        fl = [_lch(c) for c in fin.values()]
        col = C(_med([l[0] for l in fl]), _med([l[1] for l in fl]), _med([l[2] for l in fl]))
        tip = C(min(94, _med([l[0] for l in fl]) + 5), _med([l[1] for l in fl]), _med([l[2] for l in fl]))
        a = fin_alpha or (min(240, _med([c[3] for c in fin.values()]) + 20), _med([c[3] for c in fin.values()]))
        fins = [dict(px={p: 1.0 for p in fin}, col=(0, 0, 0),
                     fx=dict(col=col, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=a))]
        fm, fh = _med([l[0] for l in fl]), _med([l[2] for l in fl]); fc = _med([l[1] for l in fl])
        fins[0]['marks'] = {p: c[:3] for p, c in fin.items()                    # fin markings (a red rim, sail spots) kept
                            if abs(_lch(c)[0] - fm) > mark_dl or (_lch(c)[1] > 10 and fc > 4 and
                                                                 abs((_lch(c)[2] - fh + 180) % 360 - 180) > mark_dh)}
    return cr, fins


def restyle_mask(src, row, f, w, h, mark_dl=12.0, mark_dh=40.0, step=7.0):
    """For shapes that are not one solid column per x (an octopus with separate arms): keep the old opaque MASK pixel for pixel and
    its colour scheme, and re-shade it the v3 way PER VERTICAL RUN of pixels: base = the median colour of the sheet's inner pixels,
    the top pixel of each run lit one step only on wide runs (no highlight streak), the lower part of each run stepping darker,
    the run edges outlined with a darker shade of the colour inside; markings (eye, suckers, spots) far from the base are kept."""
    im = Image.open(src).convert('RGBA').crop((f * w, row * h, f * w + w, row * h + h)); px = im.load()
    body = {(x, y): px[x, y] for x in range(w) for y in range(h) if px[x, y][3] > 0}
    lch = {p: _lch(c) for p, c in body.items()}
    inner = [lch[p] for p in body if all((p[0] + a, p[1] + b) in body for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    base = (_med([l[0] for l in inner]), _med([l[1] for l in inner]), _med([l[2] for l in inner]))
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); po = out.load()
    for x in range(w):
        ys = sorted(y for (xx, y) in body if xx == x); runs = []
        for y in ys:
            if runs and y == runs[-1][-1] + 1: runs[-1].append(y)
            else: runs.append([y])
        for run in runs:
            n = len(run)
            for i, y in enumerate(run):
                L, Ch, hh = lch[(x, y)]
                dh = abs((hh - base[2] + 180) % 360 - 180) if Ch > 8 else 0
                edge = any((x + a, y + b) not in body for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if (abs(L - base[0]) > mark_dl or dh > mark_dh) and not edge:
                    po[x, y] = body[(x, y)]; continue
                k = 0
                if n >= 3 and i >= n - max(1, int(n * 0.45)): k = -1 - (1 if i >= n - 1 else 0)
                Lf = base[0] + k * step - (step * 2.2 if edge else 0)
                c = C(max(8, Lf), base[1] * (0.9 if k < 0 or edge else 1), base[2] - (3 if (k < 0 or edge) else 0))
                po[x, y] = tuple(int(v) for v in c[:3]) + (body[(x, y)][3],)
    return out


def restyle_v3(src, f, w, h, row=0, mark_dl=9.0, mark_dh=40.0, bands=(0.3, 0.72), compress=0.6, fin_alpha=(226, 206),
               belly=(-2, -1), frac=0.3):
    """pf / bw / ac into the CURRENT game look (Khoi 28 Nov 2026: 'only the colouring' - silhouettes stay pixel for pixel).
    Measured against the v3 biomes (fs, ms, cs, by, bb, hs, cw, ce, uc, sp; Claude outputs/pipeline_study, stylecmp):
    the old refs span a much larger value range (L 0.53 vs 0.32), carry a dark belly (-0.17 vs ~0) and paler, more see-through
    fins (alpha 180 vs 210).  So, unlike restyle():
    - the band base colours are taken DE-SHADED: each band at its 70th lightness percentile, and the belly band no darker than
      one step under the flank when it is the same material (the old belly darkening is not baked into the base again);
    - the house volume then adds only a light belly (two steps over a thin band);
    - MARKINGS keep their hue and chroma but their lightness is pulled toward the base by `compress` (bands, spots and eyes stay
      readable without the old deep contrast); the eye pupil / glint are kept as they are;
    - FINS take the v3 alpha and rays; fin markings (a red rim, sail spots) keep their colour at the fin's alpha."""
    im = Image.open(src).convert('RGBA').crop((f * w, row * h, f * w + w, row * h + h)); px = im.load()
    body = {(x, y): px[x, y] for x in range(w) for y in range(h) if px[x, y][3] == 255}
    fin = {(x, y): px[x, y] for x in range(w) for y in range(h) if 0 < px[x, y][3] < 255}
    cr = Creature(w, h)
    xs = sorted({x for x, _ in body})
    cr.prof = {x: (min(y for xx, y in body if xx == x), max(y for xx, y in body if xx == x)) for x in xs}
    cr.x0, cr.x1 = xs[0], xs[-1]
    inner = {p: c for p, c in body.items() if cr.prof[p[0]][0] < p[1] < cr.prof[p[0]][1]}

    def band(p):
        t, b = cr.prof[p[0]]; v = (p[1] - t) / max(1, b - t)
        return 0 if v < bands[0] else (2 if v > bands[1] else 1)
    groups = {0: [], 1: [], 2: []}
    for p, c in inner.items(): groups[band(p)].append(_lch(c))
    base = {}
    for k, g in groups.items():
        g = g or groups[1] or [l for gg in groups.values() for l in gg]
        Ls = sorted(l[0] for l in g)
        base[k] = [Ls[min(len(Ls) - 1, int(len(Ls) * 0.7))], _med([l[1] for l in g]), _med([l[2] for l in g])]
    same = lambda a, b: abs((a[2] - b[2] + 180) % 360 - 180) < 30 or (a[1] < 8 and b[1] < 8)
    if same(base[2], base[1]): base[2][0] = max(base[2][0], base[1][0] - 7)                       # no baked-in dark belly
    if same(base[0], base[1]): base[0][0] = max(base[0][0], base[1][0] - 7)
    V = Vol(cr, top=(-1,), belly=belly, frac=frac)
    V.fill(lambda x, y, u, v: tuple(base[band((x, y))]))
    for p, c in body.items():
        L, Ch, hh = _lch(c); bl, bc, bh = base[band(p)]
        dh = abs((hh - bh + 180) % 360 - 180) if (Ch > 8 and bc > 4) else (99 if Ch > bc + 14 else 0)
        if dh > mark_dh or (p in inner and abs(L - bl) > mark_dl):
            if L < 18 or L > 90: V.mark([p], fixed=c[:3]); continue                                   # pupil / glint as they are
            V.mark([p], fixed=C(bl + (L - bl) * compress, Ch, hh))
    V.apply(); finish(cr)
    fins = []
    if fin:
        fl = [_lch(c) for c in fin.values()]
        fm, fc, fh = _med([l[0] for l in fl]), _med([l[1] for l in fl]), _med([l[2] for l in fl])
        fins = [dict(px={p: 1.0 for p in fin}, col=(0, 0, 0),
                     fx=dict(col=C(fm, fc, fh), tip=C(min(94, fm + 5), fc, fh), rays='lines', every=2, ray_dl=8, rim='none',
                             alpha=fin_alpha))]
        fins[0]['marks'] = {p: c[:3] for p, c in fin.items()
                            if abs(_lch(c)[0] - fm) > mark_dl or (_lch(c)[1] > 10 and fc > 4 and
                                                                 abs((_lch(c)[2] - fh + 180) % 360 - 180) > mark_dh)}
    return cr, fins
