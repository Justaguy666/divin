"""roundbody - round, curved fish bodies (Khoi, 28 Nov 2026: fancy goldfish are round, all curves; the old 6-8 knot outlines came
out as diamonds / octagons).  A body is a QUAD SUPERELLIPSE fitted to photo traces (rembg mask + hand-marked fin bases, averaged over
2-5 side views, Claude outputs/pipeline_study/round/): one centre (uc, vc), back / front radii along the body, top / bottom radii,
and an exponent per quadrant (>= 2: an ellipse or rounder, never a straight facet), smooth-joined to a short peduncle.  Coordinates
are in body lengths: u 0 peduncle .. 1 snout, v down from the axis.  data/body_shapes.json holds the fits."""
import json, math, os
_S = None
def shapes():
    global _S
    if _S is None:
        _S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'body_shapes.json')))
    return _S
def _q(du, r, rv, n):
    x = min(1.0, abs(du) / r)
    return rv * (1.0 - x ** n) ** (1.0 / n)
def _smin(a, b, k):
    if k <= 0: return min(a, b)
    m = min(a, b); return m - k * math.log(math.exp(-(a - m) / k) + math.exp(-(b - m) / k))
def edges(S, u, depth=1.0):
    """top / bottom of the body at u (in body lengths, v down)"""
    if 'u' in S:                                                         # a traced profile (no fit): interpolate the stations
        us = S['u']; uu = min(1.0, max(0.0, u)); k = min(len(us) - 2, int(uu / (us[1] - us[0])))
        f = (uu - us[k]) / (us[k + 1] - us[k])
        return depth * (S['top'][k] + f * (S['top'][k + 1] - S['top'][k])), depth * (S['bot'][k] + f * (S['bot'][k + 1] - S['bot'][k]))
    uc, vc = S['uc'], S['vc']; rb, rf = S['rb'], 1.0 - uc
    rb = max(rb, uc + 0.04)                                           # the back arc reaches past the peduncle (no closed rear)
    if u < uc: t, b = _q(u - uc, rb, S['rt'], S['nbt']), _q(u - uc, rb, S['rbt'], S['nbb'])
    else: t, b = _q(u - uc, rf, S['rt'], S['nft']), _q(u - uc, rf, S['rbt'], S['nfb'])
    top, bot = vc - depth * t, vc + depth * b
    ph = S.get('ped', 0.1) * depth
    ut = S.get('taper', 0.3)                                             # the rear narrows into the peduncle: concave throat, then the round flank
    if u < ut:
        w = (u / ut); w = w * w * (3 - 2 * w)                            # smoothstep
        top = -ph + (top + ph) * w if top < -ph else top
        bot = ph + (bot - ph) * w if bot > ph else bot
    return top, bot
def round_body(cr, x0, x1, yc, shape, depth=1.0, tilt=0.0):
    """lay the body between x0 (peduncle) and x1 (snout tip), the axis at yc; depth scales the depth; tilt lowers the snout by
    tilt * L px.  Pixel rows are in where the row centre is inside; then one peak per edge (no 1 px reversals)."""
    S = shapes()[shape] if isinstance(shape, str) else shape
    L = float(x1 - x0); xs = list(range(x0, x1 + 1)); T, B = [], []
    for x in xs:
        u = (x + 0.5 - x0) / (L + 1.0)
        t, b = edges(S, u, depth)
        yt, yb = yc + tilt * L * u + t * L, yc + tilt * L * u + b * L
        T.append(int(math.ceil(yt - 0.5))); B.append(int(math.floor(yb - 0.5)))
    uc = S.get('uc', 0.5)
    pk = min(range(len(T)), key=lambda i: (T[i], abs(i - len(T) * uc)))
    for i in range(pk - 1, -1, -1): T[i] = max(T[i], T[i + 1])
    for i in range(pk + 1, len(T)): T[i] = max(T[i], T[i - 1])
    pb = max(range(len(B)), key=lambda i: (B[i], -abs(i - len(B) * uc)))
    for i in range(pb - 1, -1, -1): B[i] = min(B[i], B[i + 1])
    for i in range(pb + 1, len(B)): B[i] = min(B[i], B[i - 1])
    for k, cap in enumerate((3, 5, 7)):                                    # a small rounded mouth: the front columns at most 3 / 5 / 7 px tall
        i = len(xs) - 1 - k
        while B[i] - T[i] + 1 > cap:
            if (B[i] - T[i]) % 2: T[i] += 1
            else: B[i] -= 1
    for E, sg in ((T, 1), (B, -1)):                                        # no 1 px crest / keel: a crest is >= 2 px wide
        for i in range(1, len(E) - 1):
            if sg * E[i] < sg * E[i - 1] and sg * E[i] < sg * E[i + 1]: E[i] = E[i - 1] if sg * E[i - 1] < sg * E[i + 1] else E[i + 1]
    cr.prof = {x: (t, max(t + 1, b)) for x, t, b in zip(xs, T, B)}
    cr.x0, cr.x1 = x0, x1
    return dict(x0=x0, x1=x1, L=len(xs), depth=max(b - t for t, b in cr.prof.values()))
