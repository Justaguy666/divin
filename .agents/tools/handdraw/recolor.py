"""Recolour an old pf / bw / ac sheet into the current (v3) look WITHOUT touching its silhouette (Khoi 28 Nov 2026: 'only the
colouring - the silhouettes are good').  Every pixel that has alpha in the old sheet has alpha in the new one and vice versa,
frame by frame; body pixels that do not change between old frames do not change between new frames.

What differs, measured on 79 old swimmers against 206 v3 swimmers (Claude outputs/pipeline_study/restyle):
- old bodies carry 'pillow' shading drawn into the colours: a light band under the top edge and a belly that darkens 3-4 steps
  (~ -0.14 / -0.22 OKLab over the lowest quarter) down to a near-black bottom outline.  v3 bodies are a flat base (its
  lightest broad region) + the house volume: one row a step darker under the top outline, the lower 44 % one step darker with
  the last two rows two / three steps, the tail end a step darker; shadows lean redder (warm) or toward teal (cool);
- old outlines are darker and fully saturated (bottom outline darkest); v3 outlines are the adjacent colour darkened, strong on
  top, soft under the belly (volume.finish);
- old fins: alpha ~180 with a pale OPAQUE rim (alpha ~246) round the outer edge; v3 fins: alpha 220 at the body falling to
  ~200 at the tip, no pale rim, a little lighter than the body, tip lifted a little.
How (per sheet row, statistics from frame 0):
- the old dark belly is measured as S(v) over the relative column height from pixel / reference pairs of ONE material in one
  column (references at v 0.3 / 0.45 / 0.6), and only below v 0.6 and only where it darkens; a pixel is lifted by 85 % of it,
  never past its own column's darkest matching flank reference; near-black bars / spots / the pupil match no reference and
  keep their value; the upper body (dark backs, light bands) is the species' own design and stays;
- the v3 net profile goes on (row under the top outline darker, a light band on the upper flank, the row over the bottom
  outline a little darker, the tail end a little darker), then the value range is pulled 0.7 toward the body median (v3:
  no near-white, no near-black inside the body); colours are snapped to a palette no bigger than the old one;
- outline by Creature.render with volume.finish; eye pupil + glint as drawn;
- fins: a function of each pixel's own old RGBA only (alpha 198..222, pale opaque rim -> tip, coloured rims kept);
- see-through bodies (golomyanka, glass bloodfin, deepwater sculpin, isaza goby) get a gentler tone pass only;
- guards: the alpha mask is the old one pixel for pixel; a pixel that does not change between old frames does not change
  between new ones; frame 2 = frame 0 stays.
usage: python3 recolor.py <sheet name prefix> ...   -> hd_paths.OUT"""
import sys, os, re, glob, math, shutil
import numpy as np
from PIL import Image
HD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HD)
from pfdraw import Creature, to_lab, from_lab
from volume import finish, _toward
ROOT = os.path.abspath(os.path.join(HD, '..', '..', '..'))
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def lch(c):
    L, a, b = to_lab(c[:3]); return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def _in_gamut(L, a, b):
    fy = (L + 16) / 116; fx = fy + a / 500; fz = fy - b / 200
    g = lambda t: t ** 3 if t ** 3 > 0.008856 else (t - 16 / 116) / 7.787
    X, Y, Z = g(fx) * 0.9505, g(fy), g(fz) * 1.089
    return all(-0.003 <= v <= 1.003 for v in (3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z,
                                               0.0557 * X - 0.2040 * Y + 1.0570 * Z))


def rgb(L, Ch, h):
    """LCh -> rgb; a colour past the sRGB gamut loses chroma (not hue) until it fits, so a stronger red stays red"""
    L = max(4.0, min(97.0, L)); ca, sa = math.cos(math.radians(h)), math.sin(math.radians(h))
    for _ in range(20):
        if _in_gamut(L, Ch * ca, Ch * sa): break
        Ch *= 0.94
    return from_lab(L, Ch * ca, Ch * sa)


def hd(a, b): return (a - b + 180) % 360 - 180


def runs(op, w):
    """x -> list of (top, bottom) runs of the opaque set"""
    out = {}
    for x in range(w):
        ys = sorted(y for (xx, y) in op if xx == x); r = []
        for y in ys:
            if r and y == r[-1][1] + 1: r[-1][1] = y
            else: r.append([y, y])
        out[x] = [tuple(v) for v in r]
    return out


def geometry(op, w):
    """per opaque pixel: (t, b, hsm, u) of its column run; hsm = run height smoothed over +-3 columns (main runs only)"""
    R = runs(op, w); main = {x: max(r, key=lambda q: q[1] - q[0]) for x, r in R.items() if r}
    xs = sorted(main); x0, x1 = xs[0], xs[-1]; g = {}
    for x, rr in R.items():
        for t, b in rr:
            hs = [main[q][1] - main[q][0] for q in range(x - 3, x + 4) if q in main]
            hsm = sum(hs) / len(hs) if (t, b) == main[x] else b - t
            for y in range(t, b + 1): g[(x, y)] = (t, b, hsm, (x - x0) / max(1, x1 - x0))
    return g


def same_material(a, c):
    """a pixel and a reference pixel of one column are the same material if their hue agrees (both chromatic) or both are
    near-neutral, and their saturation (C / L) is within a factor ~1.8: old ramps lose chroma as they darken"""
    if (a[1] >= 8) != (c[1] >= 8): return False
    if a[1] >= 8 and abs(hd(a[2], c[2])) > 25: return False
    sa, sc = a[1] / max(15.0, a[0]), c[1] / max(15.0, c[0])
    return a[1] < 8 or 0.55 <= sa / max(1e-3, sc) <= 1.8


def decompose(col, g, ps, nb=12, it=5, refs=(0.3, 0.45, 0.6)):
    """old shading S(v) (lightness) and SC(v) (chroma) over the relative column height, from pixel / reference pairs of ONE
    material in one column (references at v = 0.3 / 0.45 / 0.6 of every column >= 5 px tall), chained over the references
    and anchored to 0 on the flank (v 0.25 - 0.6).  Markings never pair with a body reference, so they do not count"""
    by = {}
    for p in ps:
        t, b = g[p][0], g[p][1]
        if b - t >= 5: by.setdefault((p[0], t, b), []).append(p)
    pairs = []
    for (x, t, b), cps in by.items():
        for r in refs:
            q = (x, t + int(round(r * (b - t))))
            if q not in col or q not in g: continue
            kq = min(nb - 1, int(nb * (q[1] - t) / (b - t)))
            for p in cps:
                if p == q or not same_material(col[p], col[q]): continue
                kp = min(nb - 1, int(nb * (p[1] - t) / (b - t)))
                pairs.append((kp, kq, col[p][0] - col[q][0], col[p][1] - col[q][1]))
    S = np.zeros(nb); SC = np.zeros(nb)
    for _ in range(it):
        nS = [[] for _ in range(nb)]; nC = [[] for _ in range(nb)]
        for kp, kq, dl, dc in pairs: nS[kp].append(dl + S[kq]); nC[kp].append(dc + SC[kq])
        S = np.array([float(np.median(v)) if len(v) >= 3 else np.nan for v in nS])
        SC = np.array([float(np.median(v)) if len(v) >= 3 else 0.0 for v in nC])
        ok = ~np.isnan(S); S = np.interp(np.arange(nb), np.where(ok)[0], S[ok]) if ok.any() else np.zeros(nb)
        fl = [i for i in range(nb) if 0.25 <= (i + 0.5) / nb <= 0.6]; S -= float(np.median(S[fl])); SC -= float(np.median(SC[fl]))
    for _ in range(2):                    # a one-bin spike is a stripe drawn in the body colour (cherry barb lateral line), not shading
        for i in range(1, nb - 1):
            lo, hi = min(S[i - 1], S[i + 1]), max(S[i - 1], S[i + 1])
            if S[i] < lo - 8 or S[i] > hi + 8: S[i] = (S[i - 1] + S[i + 1]) / 2; SC[i] = (SC[i - 1] + SC[i + 1]) / 2
    # only the old DARK BELLY is shading to take out: the upper body (dark backs, light bands) is the species' own design and
    # stays; a belly lighter than the flank is a pale belly material (countershading, as in v3) and stays
    for i in range(nb):
        v = (i + 0.5) / nb
        if v < 0.6 or S[i] > 0: S[i] = 0.0; SC[i] = 0.0 if v < 0.6 else min(0.0, SC[i])
    for i in range(1, nb):                # the dark belly deepens downward: never lift a lower bin less than the one above it
        if (i + 0.5) / nb >= 0.6: S[i] = min(S[i], S[i - 1]) if S[i - 1] < 0 and S[i] > S[i - 1] and i < nb - 1 and S[i + 1] < S[i - 1] else S[i]
    return S, SC


def v3_steps(p, gg):
    """the net v3 value profile (measured on 206 v3 swimmers, relative to the flank): the row under the top outline darker,
    a lighter band over the upper flank, the lower body flat (the house volume darkens it, the lighter belly materials of the
    v3 species lift it back), the row over the bottom outline a little darker, the tail end a little darker"""
    x, y = p; t, b, hsm, u = gg; dt, db = y - t, b - y; v = dt / max(1, b - t); d = 0.0
    if dt == 1 and hsm >= 6: d -= 6
    elif dt == 2 and hsm >= 14: d -= 3
    elif 0.18 <= v <= 0.45 and hsm >= 8: d += 4
    if db == 1 and hsm >= 6: d -= 4
    if u < 0.1 and hsm >= 4: d -= 3
    return d


def vol_steps(p, gg, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=-1, min_top_h=6):
    """volume.Vol.steps on a run geometry"""
    x, y = p; t, b, hsm, u = gg; n = max(1, int(hsm * frac + 0.5)); dt, db = y - t, b - y; k = 0
    if 1 <= dt <= len(top) and hsm >= min_top_h: k = top[dt - 1]
    if 1 <= db <= n and hsm >= 4:
        kb = belly[min(db - 1, len(belly) - 1)]
        if db == n and kb == -1 and ((x // 2) + y) % 2: kb = 0
        k = min(k, kb)
    if u < 0.1 and hsm >= 4: k += tail_steps
    return k


def eye_pixels(col, op):
    keep = set()
    for (x, y), c in col.items():
        up = col.get((x, y - 1))
        if c[0] < 22 and up and up[0] > 86 and (x, y - 1) in op:
            keep |= {(x, y), (x, y - 1)}
            for dx, dy in N4:
                q = (x + dx, y + dy)
                if q in col and col[q][0] < 24: keep.add(q)
    return keep


class Sheet:
    def __init__(self, path, name=None):
        self.path = path; n = name or os.path.basename(path)
        self.w, self.h = map(int, re.search(r'_(\d+)x(\d+)_4f', n).groups())
        self.im = Image.open(path).convert('RGBA'); self.rows = self.im.height // self.h

    def frame(self, r, f):
        fr = self.im.crop((f * self.w, r * self.h, (f + 1) * self.w, (r + 1) * self.h)); px = fr.load()
        return {(x, y): px[x, y] for x in range(self.w) for y in range(self.h) if px[x, y][3] > 0}


def body_colours(old, op, g, dec, eye, mid=60.0, k_val=0.78, sat=1.2):
    """per pixel: the old shading S(v) (and its chroma part) taken out, the v3 net profile put in; markings, colour zones and
    their contrast stay exactly as drawn; thin parts (runs < 4) keep their colour (the outline pass redraws their edge)"""
    S, SC = dec; nb = len(S); out = {}
    cache = {}

    def lifts(p, c, t, b):
        # the old belly shading lay on the body materials only: a pixel is lifted if it is the material of one of its
        # column's body references (v 0.3 / 0.45 / 0.6, not a near-black bar or a white glint); dark bars, spots, the
        # pupil keep their value
        key = (p[0], t, b)
        if key not in cache:
            rs = []
            for xx in (p[0] - 1, p[0], p[0] + 1):         # the column and its neighbours: a scale line on the reference
                gq = g.get((xx, t + (b - t) // 2))         # pixel of one column does not hold the lift back
                if not gq: continue
                for r in (0.3, 0.45, 0.6):
                    q = (xx, gq[0] + int(round(r * (gq[1] - gq[0]))))
                    if q in old:
                        cq = lch(old[q])
                        if 25 <= cq[0] <= 92: rs.append(cq)
            cache[key] = rs
        m = [r for r in cache[key] if same_material(c, r)]
        return min(m) if m else None                   # the darkest matching flank reference: no blown-out silver bellies
    lift = {}
    for p in op:                                    # pass 1: the lift each pixel would get from its own column
        c = old[p]
        if p in eye: continue
        L, Ch, h = lch(c); t, b, hsm, u = g[p]
        if b - t < 4: continue
        i = min(nb - 1, int(nb * (p[1] - t) / max(1, b - t)))
        ref = lifts(p, (L, Ch, h), t, b) if S[i] < 0 else None
        if ref: lift[p] = (min(-S[i] * 0.85, max(0.0, ref[0] - L)), ref[1], i)
    # pass 2: one old colour on one row gets ONE lift (the row's median) - a scale grid (silver arowana) or a column of
    # bars must not turn into vertical stripes because each column's own reference differs
    grp = {}
    for p, v in lift.items(): grp.setdefault((old[p][:3], p[1]), []).append(v[0])
    for p, v in list(lift.items()): lift[p] = (float(np.median(grp[(old[p][:3], p[1])])),) + v[1:]
    for p in op:
        c = old[p]
        if p in eye: out[p] = c[:3]; continue
        L, Ch, h = lch(c); t, b, hsm, u = g[p]
        if b - t < 4: out[p] = c[:3]; continue
        if p in lift:                       # lifted by the old belly shading, never past its flank colour
            lv, rc, i = lift[p]
            L += round(lv / 3.5) * 3.5
            if Ch >= 6: Ch = min(max(Ch, rc), max(0.0, Ch - SC[i]))
        d = v3_steps(p, g[p]); k = d / 7.0
        if k < 0:
            warm = (h % 360) < 120 or (h % 360) > 330
            h = h - 2.0 * -k if warm else _toward(h, 210.0, 3.0 * -k)
            Ch *= max(0.7, 1 - 0.04 * -k)
        Ch *= sat                                   # Khoi 28 Nov: 'ruc mau hon, mau noi hon' - richer colour, greys stay grey
        L = mid + (L - mid) * k_val                 # v3 value range: no near-white, no near-black inside the body (measured
        out[p] = rgb(L + d, Ch, h)                  # p5 / p95 0.40 / 0.76 OKLab vs old 0.30 / 0.85); the eye keeps its black + white
    return out


def fin_stats(old):
    fin = [lch(c) for c in old.values() if 0 < c[3] < 236]
    if not fin: return None
    Lm = float(np.median([c[0] for c in fin])); Cm = float(np.median([c[1] for c in fin]))
    hm = math.degrees(math.atan2(np.median([math.sin(math.radians(c[2])) for c in fin]),
                                 np.median([math.cos(math.radians(c[2])) for c in fin]))) % 360
    return Lm, Cm, hm


def fin_colours(old, fin, op, body_L, st, a0=222, a1=198, lift=3.0, tip=5.0, keep_contrast=0.75, glass=False, sat=1.12):
    """v3 fins over the old fin mask.  Every fin pixel's new colour depends only on its own old RGBA (and whether it sits on
    the fin's outer edge), with the fin statistics of the row's frame 0 - so a fin pixel that does not change between old
    frames does not change between new ones.  The old alpha (low at the tip) maps to v3's 198 (tip) .. 222 (base); the pale
    OPAQUE rim of the old fins (alpha >= 236 on the edge) becomes ordinary tip; coloured rims / spots / bands (hue away from
    the fin median, or much darker / lighter) keep their colour; the rest is pulled together round a slightly lifted median"""
    if not st or not fin: return {}
    Lm, Cm, hm = st; Lnew = max(Lm + lift, min(Lm + 12, body_L + 6)); out = {}
    for p in fin:
        c = old[p]; L, Ch, h = lch(c); a = c[3]
        rim = a >= 236 and any((p[0] + dx, p[1] + dy) not in old for dx, dy in N4)
        coloured = (Ch > 10 and Cm > 4 and abs(hd(h, hm)) > 40) or abs(L - Lm) > 20
        if rim and not coloured and not glass: L, Ch, h, a = Lm, Cm, hm, 150
        tt = min(1.0, max(0.0, (222 - min(a, 235)) / 72.0)) if a < 236 else 0.6
        an = a if glass else int(round(a0 - (a0 - a1) * tt))      # see-through bodies (golomyanka, glass bloodfin) keep their alpha
        if coloured: out[p] = (rgb(L, Ch * sat, h), an); continue
        out[p] = (rgb(Lnew + (L - Lm) * keep_contrast + tip * tt, Ch * sat, h), an)
    return out


def snap(cols, pal, de=4.0):
    """pixel-art palette: a new colour within `de` (CIE Lab) of one already used is drawn with that one - the recolour is
    continuous, the v3 sprites use ~30 colours, not ~70"""
    from collections import Counter
    cnt = Counter(cols.values()); lab = {}
    for c, _ in cnt.most_common():
        L, a, b = to_lab(c); best = None
        for q, (L2, a2, b2) in pal:
            d = math.sqrt((L - L2) ** 2 + (a - a2) ** 2 + (b - b2) ** 2)
            if d <= de and (best is None or d < best[0]): best = (d, q)
        if best: lab[c] = best[1]
        else: pal.append((c, (L, a, b))); lab[c] = c
    return {p: lab[c] for p, c in cols.items()}


def recolor_frame(old, geo_src):
    op = {p for p, c in old.items() if c[3] == 255}; fin = {p for p, c in old.items() if 0 < c[3] < 255}
    return op, fin


# Khoi 28 Nov 2026: no mouths (house rule).  The old pf / bw / ac refs carry a mouth DASH - a dark pixel or two in front of
# and 1-3 rows under the eye - found by mouth_pixels(); a few drew a longer jaw line, listed by hand: (pixel, pixel whose colour
# it takes).  MOUTH_CUT: pixels taken away (the leaf fish's jaw stub sticking out under the snout).
MOUTH_EXTRA = {
    'bw_silver_arowana': [((58, 12), (58, 11)), ((59, 12), (59, 11)), ((60, 12), (60, 11)), ((61, 12), (61, 11)), ((62, 11), (61, 11))],
    'ac_burbot': [((43, 12), (43, 11)), ((44, 12), (44, 11))],
    'ac_taimen': [((57, 14), (57, 15)), ((58, 14), (58, 15)), ((59, 14), (59, 15)), ((57, 13), (57, 12)), ((58, 13), (58, 12))],
    'ac_biwa_trout': [((48, 13), (46, 13)), ((49, 13), (46, 13))],
    'ac_gengoro_buna': [((35, 17), (34, 17))],
}
MOUTH_CUT = {'bw_leaf_fish': [(34, 17), (35, 17)]}
MOUTH_KEEP = {'bw_festivum', 'bw_spotted_raphael'}                       # its dark band runs through the eye: not a mouth


def mouth_pixels(F0, name):
    """{pixel: source pixel} - dark dashes in front of and just under the eye (old ref template), plus MOUTH_EXTRA"""
    if name in MOUTH_KEEP: return {}
    op = {p for p, c in F0.items() if c[3] == 255}; L = {p: lch(F0[p])[0] for p in op}
    eye = [p for p in sorted(op, key=lambda q: (q[1], q[0])) if L[p] < 22 and L.get((p[0], p[1] - 1), 0) > 85]
    out = {}
    if eye:
        ex, ey = eye[0]
        for (x, y) in sorted(op):
            if not (x > ex and ey < y <= ey + 3): continue
            l, up = (x - 1, y), (x, y - 1)
            if (x, y + 1) in op and l in op and up in op and L[(x, y)] <= 40 and L[l] - L[(x, y)] >= 12 and L[up] - L[(x, y)] >= 12:
                out[(x, y)] = l
        for p in list(out):                       # the dash continues forward while it stays dark and inside
            q = (p[0] + 1, p[1])
            while q in op and (q[0] + 1, q[1]) in op and (q[0], q[1] + 1) in op and L[q] <= 40: out[q] = p if p not in out else out[p]; q = (q[0] + 1, q[1])
    for a, b in MOUTH_EXTRA.get(name, []): out[a] = b
    for p, q in list(out.items()):                 # the source is never itself a mouth pixel
        while q in out and out[q] != q: q = out[q]
        out[p] = q
    return out


def recolor(path, out_path):
    S = Sheet(path, os.path.basename(out_path)); w, h = S.w, S.h
    name = os.path.basename(out_path).split('_swim_')[0].split('_move_')[0]
    sheet = Image.new('RGBA', (4 * w, S.rows * h), (0, 0, 0, 0))
    M = mouth_pixels(S.frame(0, 0), name); M0 = S.frame(0, 0)
    for r in range(S.rows):
        F = [S.frame(r, f) for f in range(4)]
        for Fr in F:                                  # mouth off: the head is static, so the same pixels in every frame / row
            for p, q in M.items():
                if p in Fr and Fr[p] == M0[p] and q in M0: Fr[p] = M0[q]
            for p in MOUTH_CUT.get(name, []): Fr.pop(p, None)
        op0 = {p for p, c in F[0].items() if c[3] == 255}
        g0 = geometry(op0, w)
        col0 = {p: lch(F[0][p]) for p in op0}
        inner0 = {p for p in op0 if all((p[0] + dx, p[1] + dy) in op0 for dx, dy in N4)}
        dec = decompose(col0, g0, inner0)
        body_L = float(np.median([col0[p][0] for p in inner0])) if inner0 else 60.0
        tr0 = {p for p, c in F[0].items() if c[3] < 255}
        tb0 = {p for p in tr0 if any((p[0], y) in op0 for y in range(p[1])) and any((p[0], y) in op0 for y in range(p[1] + 1, h))}
        glass = len(op0) < 0.25 * len(F[0]) or len(tb0) > 0.2 * (len(op0) + len(tb0))
        # see-through bodies (golomyanka, glass bloodfin, deepwater sculpin, isaza goby): their alpha IS the design - a gentler
        # tone pass only (value range pulled in, eye kept), no new outline, no fin alpha
        fst = fin_stats(F[0]); nold = len({c[:3] for c in F[0].values() if c[3] == 255})
        done = {}; pal = []; fpal = []
        for f in range(4) if glass else ():
            old = F[f]; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); P = im.load()
            eye = eye_pixels({p: lch(old[p]) for p, c in old.items() if c[3] == 255}, {p for p, c in old.items() if c[3] == 255})
            for p, c in old.items():
                if p in eye: P[p] = c; continue
                L, Ch, hh = lch(c); nc = rgb(body_L + (L - body_L) * 0.85, Ch * 1.1, hh); P[p] = tuple(int(v) for v in nc) + (c[3],)
            sheet.paste(im, (f * w, r * h))
        for f in range(4) if not glass else ():
            old = F[f]; op = {p for p, c in old.items() if c[3] == 255}; fin = {p for p, c in old.items() if 0 < c[3] < 255}
            gf = geometry(op, w) if op else {}
            g = {p: (g0[p] if (p in g0 and F[0].get(p) == old[p]) else gf[p]) for p in op}
            eye = eye_pixels({p: lch(old[p]) for p in op}, op)
            raw = body_colours(old, op, g, dec, eye, mid=body_L)
            if f == 0:                                    # loosen the palette until it is no bigger than the old one
                for de in (4.0, 5.0, 6.0, 7.0):
                    pal = []; bc = snap(raw, pal, de)
                    if len(set(bc.values())) <= nold: break
                DE = de
            else: bc = snap(raw, pal, DE)
            fc = fin_colours(old, fin, op, body_L, fst, glass=glass)
            fcs = snap({p: c for p, (c, a) in fc.items()}, fpal); fc = {p: (fcs[p], a) for p, (c, a) in fc.items()}
            cr = Creature(w, h); cr.body = bc; finish(cr)
            fins = [dict(px={p: 1.0 for p in fc}, pxc=fc, norim=True)] if fc else []
            im = cr.render(fins); P = im.load()
            for p in eye: P[p] = old[p][:3] + (255,)
            if f == 0: done = {(x, y): P[x, y] for x in range(w) for y in range(h)}
            else:                                         # an old pixel that did not change keeps frame 0's new colour: the new
                for (x, y), c in done.items():            # sheet moves exactly where the old one moved, nowhere else
                    if (x, y) in old and F[0].get((x, y)) == old[(x, y)]: P[x, y] = c
            for x in range(w):                            # silhouette guard: alpha set must be the old one
                for y in range(h):
                    if ((x, y) in old) != (P[x, y][3] > 0): raise RuntimeError(f'silhouette changed at {x},{y} row {r} frame {f}')
            sheet.paste(im, (f * w, r * h))
    sheet.save(out_path); return out_path


if __name__ == '__main__':
    from hd_paths import OUT
    for a in sys.argv[1:]:
        p = glob.glob(os.path.join(ROOT, 'assets', 'creatures', '*', '*', a + '_*_4f.png'))[0]
        src = os.path.join(HD, 'src', os.path.basename(p).split('_swim_')[0].split('_move_')[0] + '_src.png')
        if not os.path.exists(src): shutil.copyfile(p, src)
        print('built', recolor(src, os.path.join(OUT, os.path.basename(p))))
