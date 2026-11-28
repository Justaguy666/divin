"""Body silhouettes built from each species' real proportions, the way the bw / pf / ac sprites are built (Nov 2026):
- body length ~0.65-0.88 of the canvas width (the rest is the tail fin), body depth from the species' real length / depth ratio,
  so a normal fish is 8-15 px deep and only true disc fish get deep;
- deepest point 0.33-0.55 from the tail, a real peduncle (0.2-0.5 of the depth), a narrowing snout (no wall);
- the back usually arches more than the belly; the contour is a clean pixel staircase (no 1 px bumps or reversals).
Every species passes its own numbers - nothing here is a default to apply blindly."""
import math


def _ease(u, a):
    return 1 - (1 - u) ** a if a >= 1 else u ** (1 / a)


def body(cr, W, H, L, depth, m=0.45, ped=0.32, snout=0.22, top_k=0.56, a_tail=1.6, a_head=1.8, bot_tail=None, bot_head=None,
         head_drop=0.0, x_head=None, yc=None, arch=0.0, arch_waves=1.0, arch_phase=0.0, arch_env=0.0):
    """L, depth: body length / max depth in px.  m: deepest point (0 tail .. 1 head).  ped / snout: heights at the ends as a
    fraction of the depth.  top_k: share of the depth above the axis.  a_tail / a_head: curvature toward the ends
    (bigger = fuller, rounder); bot_* override them for the belly.  head_drop: shift the snout down (+) or up (-) in px
    (upturned mouth -> negative).  Sets cr.prof / cr.x0 / cr.x1 and returns a helper dict."""
    x1 = x_head if x_head is not None else W - 2
    x0 = x1 - L + 1
    yc = yc if yc is not None else (H - 1) / 2.0
    bt, bh = bot_tail or a_tail, bot_head or a_head
    prof = {}
    for x in range(x0, x1 + 1):
        u = (x - x0) / max(1, L - 1)
        if u <= m:
            s = u / m
            ft = ped + (1 - ped) * _ease(s, a_tail); fb = ped + (1 - ped) * _ease(s, bt)
        else:
            s = (1 - u) / (1 - m)
            ft = snout + (1 - snout) * _ease(s, a_head); fb = snout + (1 - snout) * _ease(s, bh)
        shift = head_drop * max(0.0, (u - m) / (1 - m)) ** 2
        bendy = arch * math.sin(math.pi * arch_waves * u + arch_phase) * (1 - arch_env * u)   # a resting curve (eels); phase/env: a swimming wave
        top = yc - depth * top_k * ft + shift
        bot = yc + depth * (1 - top_k) * fb + shift
        prof[x] = [top, bot, bendy]
    # clean staircase: round, then make the back rise to its peak and fall after it (no reversals); same for the belly
    xs = sorted(prof)
    T = [int(math.floor(prof[x][0] + 0.5)) for x in xs]; B = [int(math.floor(prof[x][1] + 0.5)) for x in xs]
    pk = min(range(len(T)), key=lambda i: T[i])
    for i in range(1, pk + 1): T[i] = min(T[i], T[i - 1])
    for i in range(len(T) - 2, pk - 1, -1): T[i] = min(T[i], T[i + 1])
    pb = max(range(len(B)), key=lambda i: B[i])
    for i in range(1, pb + 1): B[i] = max(B[i], B[i - 1])
    for i in range(len(B) - 2, pb - 1, -1): B[i] = max(B[i], B[i + 1])
    if arch:
        # arched body: round the curved edges directly, then remove 1-column bumps / dents (no clean single peak exists)
        T = [int(math.floor(prof[x][0] + prof[x][2] + 0.5)) for x in xs]; B = [int(math.floor(prof[x][1] + prof[x][2] + 0.5)) for x in xs]
        for E in (T, B):
            for _ in range(2):
                for i in range(1, len(E) - 1):
                    if E[i - 1] == E[i + 1] != E[i]: E[i] = E[i - 1]
    cr.prof = {x: (t, max(t + 1, b)) for x, t, b in zip(xs, T, B)}
    cr.x0, cr.x1 = xs[0], xs[-1]
    return dict(x0=xs[0], x1=xs[-1], L=L, depth=depth, yc=yc)



def _pchip(xs, ys, x):
    """monotone cubic through (xs, ys): smooth, never overshoots a key point (no bumps between photo points)"""
    n = len(xs)
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]; d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0.0 if d[i - 1] * d[i] <= 0 else 2 / (1 / d[i - 1] + 1 / d[i]) for i in range(1, n - 1)] + [d[-1]]
    i = max(k for k in range(n - 1) if xs[k] <= x); t = (x - xs[i]) / h[i]
    h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
    return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1]


def outline(cr, x0, x1, top, bot):
    """Body from a silhouette traced off a photo, for shapes body() cannot make (its lens always ends in a point: a blunt-headed
    disc like the pacu came out as a lemon).  top / bot: [(u, y), ...] with u 0 tail .. 1 snout and y in px; a monotone curve
    runs through the points, then the edges get the same clean staircase as body() (one peak, no 1 px reversals)."""
    xs = list(range(x0, x1 + 1)); L = x1 - x0
    tu, ty = zip(*top); bu, by = zip(*bot)
    T = [int(math.floor(_pchip(tu, ty, (x - x0) / L) + 0.5)) for x in xs]
    B = [int(math.floor(_pchip(bu, by, (x - x0) / L) + 0.5)) for x in xs]
    pk = min(range(len(T)), key=lambda i: T[i])
    for i in range(1, pk + 1): T[i] = min(T[i], T[i - 1])
    for i in range(len(T) - 2, pk - 1, -1): T[i] = min(T[i], T[i + 1])
    pb = max(range(len(B)), key=lambda i: B[i])
    for i in range(1, pb + 1): B[i] = max(B[i], B[i - 1])
    for i in range(len(B) - 2, pb - 1, -1): B[i] = max(B[i], B[i + 1])
    cr.prof = {x: (t, max(t + 1, b)) for x, t, b in zip(xs, T, B)}
    cr.x0, cr.x1 = x0, x1
    return dict(x0=x0, x1=x1, L=L + 1, depth=max(b - t for t, b in cr.prof.values()))

def at(cr, u):
    """x at a fraction of the body length (0 tail .. 1 head)"""
    return int(round(cr.x0 + u * (cr.x1 - cr.x0)))


def ypos(cr, x, v):
    t, b = cr.prof[x]; return int(round(t + (b - t) * v))


def span(cr, u0, u1):
    return at(cr, u0), at(cr, u1)


def narrow_mouth(cr, h=3, step=2, drop=0.0):
    """Khoi: a normal fish's mouth / snout tip is at most 3 px tall (deep-sea oddities aside).  Cap the front columns: the tip column
    <= h, the next <= h + step, ... until the body is already narrower; each capped column keeps its centre (+drop px lower)."""
    k = 0
    for x in range(cr.x1, cr.x0, -1):
        t, b = cr.prof[x]; cap = h + step * k
        if b - t + 1 <= cap: break
        c = (t + b) / 2.0 + drop
        nt = int(math.floor(c - (cap - 1) / 2.0 + 0.5)); cr.prof[x] = (nt, nt + cap - 1); k += 1
