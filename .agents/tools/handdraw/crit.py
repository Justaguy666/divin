"""Helpers for non-fish animals (limbs, gills, shells, claws) drawn as shaded pixel sets on top of a shapes.body() torso.
The set is painted into cr.extra (after the outline pass), so a 2-3 px limb keeps its own light top / mid / dark underside instead of
becoming all outline.  Colours come from a pal.ramp: tone 1 = lit top, 2 = mid, 3-4 = underside, 5 = darkest."""
import math
from finpoly import _raster


def seg(p0, p1, w=1.0, n=None):
    """pixels of a thick line from p0 to p1 (width w px)"""
    (x0, y0), (x1, y1) = p0, p1
    n = n or int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
    pts = set(); r = max(0.5, w / 2.0)
    if w <= 1:                                            # a clean 1 px line (crab legs, antennae): one pixel per sample
        for i in range(n + 1):
            t = i / n; pts.add((int(math.floor(x0 + (x1 - x0) * t + 0.5)), int(math.floor(y0 + (y1 - y0) * t + 0.5))))
        return pts
    for i in range(n + 1):
        t = i / n; cx = x0 + (x1 - x0) * t; cy = y0 + (y1 - y0) * t
        for dx in range(-int(r) - 1, int(r) + 2):
            for dy in range(-int(r) - 1, int(r) + 2):
                px, py = int(math.floor(cx + 0.5)) + dx, int(math.floor(cy + 0.5)) + dy
                if (px - cx) ** 2 + (py - cy) ** 2 <= r * r + 0.25: pts.add((px, py))
    return pts


def chain(joints, widths):
    """a limb: joints [(x, y), ...], widths per segment"""
    out = set()
    for a, b, w in zip(joints, joints[1:], widths): out |= seg(a, b, w)
    return out


def poly(cr, pts):
    return set(_raster(cr.w, cr.h, pts))


def paint(cr, pts, ramp, top=1, mid=2, under=4, edge=None, keep_inside=False):
    """shade a pixel set: lit top row, dark underside row, mid between; `edge` darkens the tip pixels; draws into cr.extra"""
    S = set(pts)
    if not keep_inside: S = {p for p in S if p not in cr.body or p in getattr(cr, '_overlay', set())}
    for (x, y) in S:
        above = (x, y - 1) in S; below = (x, y + 1) in S
        if not below: c = ramp[under]
        elif not above: c = ramp[top]
        else: c = ramp[mid]
        if 0 <= x < cr.w and 0 <= y < cr.h: cr.extra.append((x, y, tuple(c)))


def over(cr, pts, ramp, **kw):
    """same as paint() but may cover body pixels (a thigh or a raised eye over the torso)"""
    paint(cr, pts, ramp, keep_inside=True, **kw)


def dots(cr, pts, col):
    for (x, y) in pts:
        if 0 <= x < cr.w and 0 <= y < cr.h: cr.extra.append((x, y, tuple(col)))


def to_body(cr, pts, ramp, top=1, mid=2, under=3):
    """add a shaded part (claw palm, head, thick leg) to the BODY so the outline pass rings it like the torso (parts >= 3 px thick)"""
    S = set(pts)
    for (x, y) in S:
        if not (0 <= x < cr.w and 0 <= y < cr.h): continue
        above = (x, y - 1) in S; below = (x, y + 1) in S
        cr.body[(x, y)] = tuple(ramp[under] if not below else ramp[top] if not above else ramp[mid])
