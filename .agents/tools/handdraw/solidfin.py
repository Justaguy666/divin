"""solidfin.py - reef fish whose fins are ONE MASS with the body (Khoi 27 Nov: 'species with a pattern on the fins, the same colour
as the body pattern, or a body in one piece - like many coral reef fish - need no outline between body and fin: in the photos those
parts are one, there is no division').  The traced FULL silhouette (body + soft dorsal + anal, trace.py) is the Creature's body,
so shading and pattern run across body and fins in one go and the outline goes round the whole mass only; the fins differ from
the body by their own texture (fine rays sloping back), their colour where the species has one, a light translucent margin (the
house pf rim) instead of the dark outline, and their motion (the rear of the dorsal / anal edge breathes A-B-A-C, as fp.edge's flut).
The tail is the TRACED tail (its true shape), sheared by the house BEND, joined to the peduncle with no seam line.

Khoi 27 Nov: 'the animation only needs the fins to move, not the body' - the body mass is built and shaded ONCE at rest (identical
in every frame); flutter() then moves only fin pixels: on the rear part of the dorsal / anal free edge the margin steps one pixel
out (FL +1) or in (FL -1), the fin pixel behind it taking the membrane colour; the body is never touched.

    S = Solid(T)                         # S.cr: Creature (prof = full silhouette at rest), S.D / S.An: fin zones
    V = Vol(S.cr, ...); V.fill(mat) ; S.rays(V) ; V.apply(); finish(S.cr)
    im = S.cr.render(paired(S.cr, [S.tail(f, k), pelvic...], f)) ; S.soften(im) ; S.flutter(im, f)"""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
from pfdraw import Creature, mix
import math
from sp_a import BEND, FL

RIP = [0.0, 0.6 * math.pi, 0.0, -0.6 * math.pi]


class Solid:
    def __init__(self, T, f=0, amp=1, rear=0.45):
        """f / amp: kept for old callers - pass f=0 (the default) and animate with flutter(): the body is built ONCE, at rest"""
        self.T = T
        full = set(T.full)
        up, dn = set(), set()
        cols = {}
        for (x, y) in T.body: cols.setdefault(x, []).append(y)
        for (x, y) in T.fin_zone:
            if x in cols: above = y < min(cols[x])
            else:
                ys = [yy for (xx, yy) in full if xx == x]; above = y < (min(ys) + max(ys)) / 2.0
            (up if above else dn).add((x, y))
        fl = FL[f] * amp
        for Z, d in ((up, -1), (dn, 1)):
            if not Z or not fl: continue
            xs = sorted({x for x, y in Z}); xa, xb = xs[0], xs[-1]
            for x in xs:
                if (x - xa) / max(1, xb - xa) > rear: continue
                col = [y for (xx, y) in Z if xx == x]
                yo = min(col) if d < 0 else max(col)
                if fl > 0: Z.add((x, yo + d)); full.add((x, yo + d))
                elif len(col) > 1: Z.discard((x, yo)); full.discard((x, yo))
        self.D, self.An, self.full = up, dn, full
        cr = Creature(T.W, T.H); c = {}
        for (x, y) in full: c.setdefault(x, []).append(y)
        cr.prof = {x: (min(v), max(v)) for x, v in c.items()}
        xs = sorted(cr.prof); cr.x0, cr.x1 = xs[0], xs[-1]
        cr.ol_seam = 0                                      # no line where the tail / fins meet the body
        self.cr = cr

    @property
    def fins(self): return self.D | self.An

    def rays(self, V, every=2, slope=0.5, dk=-1, skip=1):
        """fine rays on the dorsal / anal, leaning back: a pixel is on a ray when (x + slope * distance-from-body) falls on the
        ray period; the row next to the body is left plain so the fin grows out of the body"""
        cr = self.cr; body = self.T.body
        bcols = {}
        for (x, y) in body: bcols.setdefault(x, []).append(y)
        pts = []
        for Z, up in ((self.D, True), (self.An, False)):
            for (x, y) in Z:
                if x in bcols: dist = (min(bcols[x]) - y) if up else (y - max(bcols[x]))
                else: dist = 2
                if dist <= skip: continue
                if int(round(x + slope * dist)) % every == 0: pts.append((x, y))
        V.mark(pts, dk=dk)
        return pts

    def tail(self, f, k=1.0):
        """the traced tail, sheared by the house BEND; colour it with fx like any fin"""
        return self.T.tail_fin(f, BEND[f] * k)

    def soften(self, im, rim_k=0.42, a_edge=196, a_in=208, margin=None, body_ol=12):
        """the fin zones' outer edge: the dark outline becomes the house light rim (translucent), the rest of the fin a touch
        translucent; margin=(colour, test(x, y)) or a function (x, y) -> colour / None paints a coloured outer edge instead (black-edged
        dorsal etc.)"""
        px = im.load(); W, H = im.size
        Z = self.fins
        for (x, y) in Z:
            if not (0 <= x < W and 0 <= y < H) or not px[x, y][3]: continue
            out = any((q not in self.full) for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
            if out:
                mc = margin(x, y) if callable(margin) else (margin[0] if margin is not None and margin[1](x, y) else None)
                if mc is not None: px[x, y] = tuple(int(v) for v in mc[:3]) + (240,); continue
                # inner neighbour colour, lifted toward white
                inn = [px[q] for q in ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)) if q in Z and q in self.full and 0 <= q[0] < W
                       and 0 <= q[1] < H and px[q][3] and not any(r not in self.full for r in ((q[0] + 1, q[1]), (q[0] - 1, q[1]), (q[0], q[1] + 1), (q[0], q[1] - 1)))]
                base = inn[0][:3] if inn else px[x, y][:3]
                px[x, y] = tuple(int(v) for v in mix(base, (246, 248, 240), rim_k)) + (a_edge,)
            else:
                c = px[x, y]; px[x, y] = c[:3] + (min(c[3], a_in),)

        if body_ol:                                                                 # the house soft outline round the BODY
            from pfdraw import darken_lab                                           # (fins keep their pale rim)
            for (x, y) in self.T.body:
                if not (0 <= x < W and 0 <= y < H) or not px[x, y][3]: continue
                if any(q not in self.full for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
                    c = px[x, y]; px[x, y] = tuple(int(v) for v in darken_lab(c[:3], body_ol, 1.0)) + (c[3],)

    def flutter(self, im, f, amp=1, rear=0.45, wave=None):
        """the house fin flutter on the rest image, fins only: over the rear `rear` of each of the dorsal / anal, the free-edge pixel
        moves one step out (FL[f] * amp > 0: the margin pixel is copied outward, the old one takes the colour of the fin pixel
        inside it) or in (< 0: the margin pixel goes, the fin pixel inside it takes the margin colour); a column keeps at least
        one fin pixel, the body is never changed.  wave=k: instead, a sine of spatial frequency k travels along the WHOLE fin edge
        (the undulating dorsal / anal of triggerfish and boxfish, which swim on them), A-B-A-C phases"""
        fl = FL[f] * amp
        if not fl and not wave: return im
        px = im.load(); W, H = im.size
        for Z, d in ((self.D, -1), (self.An, 1)):
            if not Z: continue
            xs = sorted({x for x, y in Z}); xa, xb = xs[0], xs[-1]
            for x in xs:
                if wave:                                             # a wave travelling along the whole fin (triggerfish, boxfish)
                    fl = int(round(amp * math.sin(wave * x + RIP[f] + (0 if d < 0 else math.pi))))
                    if not fl: continue
                elif (x - xa) / max(1, xb - xa) > rear: continue
                col = sorted(y for (xx, y) in Z if xx == x)
                yo = col[0] if d < 0 else col[-1]                    # the free-edge pixel
                yi = yo - d                                          # the fin pixel inside it
                if not (0 <= x < W and 0 <= yo < H) or not px[x, yo][3]: continue
                edge = px[x, yo]
                if fl > 0:
                    yn = yo + d
                    if 0 <= yn < H and not px[x, yn][3]:
                        px[x, yn] = edge
                        if (x, yi) in Z and 0 <= yi < H and px[x, yi][3]: px[x, yo] = px[x, yi]
                elif len(col) > 1 and (x, yi) in Z:
                    px[x, yo] = (0, 0, 0, 0); px[x, yi] = edge
        return im


def house_vol(S, mat, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), rays=True, ray_kw=None, scales=True, frac=0.44):
    """Khoi 27 Nov ('the coral reef lost the game's style'): the Solid body shaded the HOUSE way - no lit top row, the belly
    darkening step by step, a fine scale texture as value steps on the body (not the fins) so a single-colour fish is not flat;
    the fins stay one mass with the body (no seam), translucent through soften()"""
    from volume import Vol
    def tamed(x, y, u, v):                                                         # house colours: signature hues stay, but no
        L, Ch, h = mat(x, y, u, v)                                                 # neon - chroma and lightness capped like the
        return (min(L, 82), min(Ch, 62), h)                                        # pf / bw references (discus, ram)
    V = Vol(S.cr, top=top, belly=belly, frac=frac)
    V.fill(tamed)
    if rays: S.rays(V, **(ray_kw or {}))
    if scales:
        V.mark([(x, y) for (x, y) in S.T.body if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)
    return V
