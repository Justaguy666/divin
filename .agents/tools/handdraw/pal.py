"""palette-first body painting (Nov 2026, from the bw pixel study):
- every body pixel takes its colour from a small ramp (5-6 tones, ~12-13 L apart, hue held, chroma held down to ~L40);
- shading and patterns move a pixel along its ramp (index), they never invent new colours;
- belly shadow: rows above the bottom outline, darkest first, thickness ~0.36 x column height (eartheater: 1 1 | 2 | 3 | 4 | outline 5);
- one rim row under the top outline (index 1); outline top / head = a warm dark, bottom = the darkest tone;
- fins: 2-3 colours of the species fin colour, translucency in steps by distance from the body (bw tail: 186 -> 162)."""
import math
from pfdraw import to_lab, from_lab, hx, mix


def lch(L, C, h):
    return from_lab(L, C * math.cos(math.radians(h)), C * math.sin(math.radians(h)))


def ramp(L0, C0, h0, n=6, hue_drift=0.0, hold_to=40.0, end_c=0.35, last_L=8.0, Ls=None):
    """lightest first, 6 tones like eartheater (79 66 54 41 24 8): 3 even ~12.5 L steps, then two bigger ones to near black.
    hue_drift: degrees added by the darkest tone (bw yellows drift warm)."""
    if Ls is None and L0 < 52:
        # dark materials: the fixed steps would cross (tone 3 = L0-38 fell below tone 4 = 14 and printed a near-black belly row);
        # keep the same shape compressed between L0 and the last tone so the ramp always darkens step by step (Nov 2026)
        Ls = [L0 - (L0 - last_L) * k for k in (0.0, 0.29, 0.52, 0.72, 0.86)] + [last_L]
    Ls = Ls or [L0, L0 - 13, L0 - 25, L0 - 38, max(14.0, L0 - 55), last_L]
    out = []
    for i in range(n):
        L = Ls[i]
        k = 1.0 if L >= hold_to else end_c + (1 - end_c) * max(0.0, (L - last_L) / (hold_to - last_L))
        out.append(tuple(int(max(0, min(255, round(v)))) for v in lch(L, C0 * k, h0 + hue_drift * i / (n - 1))))
    return out


class Paint:
    """index map over cr.prof; each pixel = [ramp name, shade index, mark offset]. final tone = ramp[shade + mark]:
    shading and pattern both move along the ramp, so a scale / bar stays readable inside the belly shadow (bw arowana)."""
    def __init__(self, cr, ramps, base='body'):
        self.cr = cr; self.R = ramps; self.m = {}
        for x, (t, b) in cr.prof.items():
            for y in range(t, b + 1): self.m[(x, y)] = [base, 0, 0]

    def v(self, x, y):
        t, b = self.cr.prof[x]; return (y - t) / max(1, b - t)

    def region(self, name, where):
        for (x, y), c in self.m.items():
            if where(x, y, self.v(x, y)): c[0] = name

    def mark(self, pts, d, name=None):
        for p in pts:
            if p in self.m:
                self.m[p][2] = max(self.m[p][2], d)
                if name: self.m[p][0] = name

    def top_rim(self, d=1):
        for x, (t, b) in self.cr.prof.items():
            if t + 1 < b: self.m[(x, t + 1)][1] = max(self.m[(x, t + 1)][1], d)

    def belly(self, seq=(4, 3, 2, 1, 1), frac=0.36, x0=None, x1=None, tail_bias=0.0, below=None):
        """seq: index for row 1, 2, 3.. above the bottom outline (darkest first). Rows used = frac x column height,
        so the shadow thins toward head and tail. tail_bias > 0 thickens it toward the tail (bw dwarf pike cichlid)."""
        span = max(1, self.cr.x1 - self.cr.x0)
        hs = {x: b - t for x, (t, b) in self.cr.prof.items()}
        for x, (t, b) in self.cr.prof.items():
            if (x0 is not None and x < x0) or (x1 is not None and x > x1): continue
            nb = [hs[xx] for xx in range(x - 3, x + 4) if xx in hs]
            h = sum(nb) / len(nb)                          # smoothed: the shadow must not jump between neighbour columns
            u = (x - self.cr.x0) / span
            n = max(1, int(h * (frac + tail_bias * (1 - u)) + 0.5))
            if below and x in below: n = max(0, b - 1 - below[x])     # fill exactly the rows under a stripe: no light gap
            for i in range(min(n, len(seq))):
                y = b - 1 - i
                if y <= t + 1: break
                c = self.m[(x, y)]; c[1] = max(c[1], seq[i])

    def apply(self):
        for p, (name, sh, mk) in self.m.items():
            r = self.R[name]; self.cr.body[p] = r[max(0, min(len(r) - 2, sh + mk))]   # the last tone is kept for the outline


def outlines(ramps, body='body', warm_h=55.0):
    """bw: lit top / head edge = one warm dark (#543221, L25 C21 h53); under the belly = the darkest tone of the body ramp"""
    r = ramps[body]
    L, a, b = to_lab(r[0]); h = math.degrees(math.atan2(b, a)); C = math.hypot(a, b)
    hw = h + ((warm_h - h + 180) % 360 - 180) * 0.5
    top = tuple(int(max(0, min(255, round(v)))) for v in lch(25, min(22.0, C * 0.6 + 8), hw))
    return {'top': top, 'seam': top, 'side': r[4], 'bottom': r[5]}


def fin_palette(col, tip=None, light=6.0):
    """bw: a fin is 2-3 colours; the tip is a little lighter / greyer. Returns (base, mid, tip)."""
    L, a, b = to_lab(col)
    tipc = tip if tip is not None else from_lab(min(92, L + light), a * 0.8, b * 0.8)
    return col, mix(col, tipc, 0.5), tipc


def stepped_fins(cr, fins, a_base=188, a_tip=162, steps=5, rim=None, rays=None):
    """rays: None, or dict(dl=L darker, every=2, depth=4) - 1 px ray streaks fanning from a root inside the body
    (pf congo tail: rays L49-54 in a L60-70 membrane; ac taimen: 42-47 in 52-59). A fin dict may override with
    'rays' / 'rim' / 'pal' keys, so every fin of every species can be decided on its own."""
    """replace each fin's pixels: colour from its own 3-colour palette, alpha in a few steps by distance from the body"""
    body = cr.body; out = []
    for f in fins:
        pts = [p for p in f['px'] if p not in body]
        if not pts or 'fx' in f: out.append(f); continue
        def colour(p):
            if 'pxc' in f: return f['pxc'][p][0]
            s_ = f['px'][p]; return mix(f['col'], f.get('edge', f['col']), 1 - s_)
        ps = set(pts); dist = {}; fr = []
        for (x, y) in pts:
            if any((x + dx, y + dy) in body for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): dist[(x, y)] = 0; fr.append((x, y))
        if not fr:
            for p in pts: dist[p] = 0
        while fr:
            nx = []
            for (x, y) in fr:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in ps and q not in dist: dist[q] = dist[(x, y)] + 1; nx.append(q)
            fr = nx
        for p in pts: dist.setdefault(p, 0)
        D = max(dist.values()) or 1
        base = f.get('pal') or getattr(cr, 'fin_pal', None) or fin_palette(sorted((colour(p) for p in pts if dist[p] <= max(1, D * 0.3)), key=sum)[len([p for p in pts if dist[p] <= max(1, D * 0.3)]) // 2], f.get('tip'))
        ry = f.get('rays', rays)
        if ry:
            base_pts = [p for p in pts if dist[p] == 0] or pts
            cx = sum(p[0] for p in base_pts) / len(base_pts); cy = sum(p[1] for p in base_pts) / len(base_pts)
            # root: pushed into the body, opposite to the fin's mean direction
            mx = sum(p[0] for p in pts) / len(pts) - cx; my = sum(p[1] for p in pts) / len(pts) - cy
            nrm = max(1e-6, (mx * mx + my * my) ** 0.5); dep = ry.get('depth', 4)
            rx, ryy = cx - mx / nrm * dep, cy - my / nrm * dep
            import math as _m
            ang = {p: _m.atan2(p[1] - ryy, p[0] - rx) for p in pts}
            a0 = min(ang.values()); a1 = max(ang.values()); span_a = max(1e-6, a1 - a0)
            nray = max(2, int(round(len(base_pts) / ry.get('every', 2))) + 1)
        pxc = {}
        for p in pts:
            t = dist[p] / D
            q = min(steps - 1, int(t * steps))
            c = base[0] if t < 0.45 else (base[1] if t < 0.75 else base[2])
            if ry and dist[p] >= 1:
                k = (ang[p] - a0) / span_a * (nray - 1)
                if abs(k - round(k)) < 0.22:
                    L_, a_, b_ = to_lab(c); c = tuple(int(max(0, min(255, v))) for v in from_lab(L_ - ry.get('dl', 10), a_, b_))
            a = a_base + (a_tip - a_base) * q / max(1, steps - 1)
            edge = any(qq not in ps and qq not in body for qq in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)))
            r = f.get('rim', rim)
            if r is not None and edge and dist[p] >= 2: c = r; a = max(a, 215)
            pxc[p] = (c, int(round(a)))
        g = dict(f); g['px'] = {p: f['px'][p] for p in pts}; g['pxc'] = pxc; g['norim'] = True
        out.append(g)
    return out


# ------------------------------------------------------------------ fins v2 (from the fin pixels of bw / pf / ac, Nov 2026)
# what the references do, fin by fin:
#  - ONE membrane colour (+ at most a lighter tip tone), not a gradient of many tones;
#  - rays are 1 px lines from the base outward: regular (pf congo: 66 54 66 54 across the dorsal), or broken / sparse
#    (bw festivum, eartheater: single darker pixels along the ray), or none (small ac fins);
#  - the free edge is defined: a light rim (congo L90 a242), a coloured rim (eartheater / ram, a222), a soft dark rim
#    (festivum: edge L42-49 on a L60 membrane) or nothing;
#  - alpha ~165-205, denser at the base and toward the rear of the fin, in a few steps.
def _rast(p0, p1):
    (x0, y0), (x1, y1) = p0, p1
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    return [(int(round(x0 + (x1 - x0) * i / max(1, n - 1))), int(round(y0 + (y1 - y0) * i / max(1, n - 1)))) for i in range(n)]


_FIN_REST = {}                                       # Khoi 27 Nov: per fin (keyed by its base on the still body), the ray root and
                                                    # length of its FIRST frame (frame 0, the rest pose) - every later frame reuses
                                                    # them, so the rays move with the fin instead of jumping


def fins_v2(cr, fins):
    import math as _m
    body = cr.body; out = []
    for f in fins:
        fx = f.get('fx')
        pts = [p for p in f['px'] if p not in body]
        if fx is None or not pts: out.append(f); continue
        ps = set(pts)
        sh = f.get('shear')                         # a bending tail: work in its rest shape, then shear back
        def s_of(x, sh=sh):
            if not sh or not sh[2]: return 0
            x0_, L_, bd = sh
            return int(bd * min(1.0, max(0.0, (x0_ - x) / max(1e-6, L_))))     # truncated: a 1 px swing moves only the tip
        # distance from the body and the base pixels
        dist = {}; fr = []
        for (x, y) in pts:
            if any((x + dx, y + dy) in body for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): dist[(x, y)] = 0; fr.append((x, y))
        base = list(fr) or pts[:1]
        if not fr: dist[pts[0]] = 0; fr = pts[:1]
        while fr:
            nx = []
            for (x, y) in fr:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in ps and q not in dist: dist[q] = dist[(x, y)] + 1; nx.append(q)
            fr = nx
        for p in pts: dist.setdefault(p, max(dist.values()))
        D = max(dist.values()) or 1
        rkey = (cr.w, cr.h, cr.x0, cr.x1, hash(tuple(sorted(cr.prof.items()))), frozenset(base))
        rest = _FIN_REST.get(rkey)
        mem = fx['col']; tip = fx.get('tip', mem)
        # rays: lines from a root behind the base through every k-th base pixel to the far edge
        rays = set()
        mode = fx.get('rays', 'none')
        if mode != 'none':
            bx = sum(p[0] for p in base) / len(base); by = sum(p[1] for p in base) / len(base)
            if rest is None or rest[0] is None:
                mx = sum(p[0] for p in pts) / len(pts) - bx; my = sum(p[1] - s_of(p[0]) for p in pts) / len(pts) - by
                nrm = max(1e-6, _m.hypot(mx, my)); rest = (mx / nrm, my / nrm, D); _FIN_REST[rkey] = rest
            ux, uy = rest[0], rest[1]
            spread = abs(ux) > abs(uy)                    # tail-like fin (grows sideways): rays fan from one root
            order = sorted(base, key=(lambda p: p[1]) if spread else (lambda p: p[0]))
            depth = fx.get('depth', 3 if spread else max(6, len(order) * 1.6))
            rx, ryy = bx - ux * depth, by - uy * depth
            k = fx.get('every', 2)
            starts = order[::k] if not spread else order[::k] + [order[-1]]
            for i, s in enumerate(starts):
                ddx, ddy = s[0] - rx, s[1] - ryy; dn = max(1e-6, _m.hypot(ddx, ddy))
                line = _rast(s, (s[0] + ddx / dn * (D + 3), s[1] + ddy / dn * (D + 3)))
                for j, q in enumerate(line):
                    q = (q[0], q[1] + s_of(q[0]))           # the ray bends with the tail
                    if q not in ps: continue
                    if mode == 'sparse' and (j + i) % 3 == 1: continue
                    rays.add(q)
        rim = fx.get('rim', 'none')
        front_x = min(p[0] for p in pts); rear_x = max(p[0] for p in pts)
        head_right = True                                  # head = high x in this project: the fin's rear is its LOW x side
        pxc = {}
        if rest is None: rest = (None, None, D); _FIN_REST[rkey] = rest
        D0 = rest[2] or D
        for p in pts:
            t = min(1.0, dist[p] / D0)                  # the rest-pose length: the tip colour does not slide with the flutter
            pr = (p[0], p[1] - s_of(p[0]))              # the pixel in the fin's rest shape (spots / bands stay on the fin)
            c = mem if t < fx.get('tip_from', 0.75) else tip
            if p in rays and dist[p] >= 1:
                c = tuple(int(max(0, min(255, v))) for v in from_lab(*_dl(c, fx.get('ray_dl', 12))))
            a0, a1 = fx.get('alpha', (204, 172))
            rear = (rear_x - p[0]) / max(1, rear_x - front_x) if head_right else 0
            a = a0 + (a1 - a0) * t + fx.get('rear_dense', 6) * rear
            a = round(a / 6) * 6                           # a few alpha steps, not a smear
            edge = any(q not in ps and q not in body for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)))
            lead = fx.get('lead')                          # coloured leading edge (ac char's white fin fronts, ram's black spine)
            if lead is not None and (p[0] + 1, p[1]) not in ps and (p[0] + 1, p[1]) not in body:
                c = lead; a = max(a, 220); pxc[p] = (c, int(a)); continue
            sp = fx.get('spots')                           # dots on the fin (bw eartheater / pf ram): (colour, dx, dy, from_dist)
            if sp is not None and dist[p] >= sp[3] and pr[0] % sp[1] == 0 and (pr[1] + (pr[0] // sp[1]) % 2) % sp[2] == 0:
                c = sp[0]
            bd = fx.get('bands')                           # dark bands across the fin (amur sleeper tail): (colour, step)
            if bd is not None and dist[p] >= 1 and dist[p] % bd[1] == bd[1] - 1 and (pr[0] + pr[1]) % 2 == 0:
                c = bd[0]
            if p in f.get('fil', ()):                       # 1 px trailing filament
                pxc[p] = (fx.get('fil_col', c), int(fx.get('fil_a', 230))); continue
            if edge and dist[p] >= 1:
                if rim == 'dark': c = tuple(int(max(0, min(255, v))) for v in from_lab(*_dl(c, fx.get('rim_dl', 12))))
                elif rim == 'light': c = fx.get('rim_col', mix(mem, (246, 246, 236), 0.75)); a = max(a, 236)
                elif isinstance(rim, tuple): c = rim; a = max(a, 222)
            pxc[p] = (c, int(max(0, min(255, a))))
        g = dict(f); g['px'] = {p: f['px'][p] for p in pts}; g['pxc'] = pxc; g['norim'] = True
        out.append(g)
    return out


def _dl(c, dl):
    L, a, b = to_lab(c); return (max(0, L - dl), a, b)
