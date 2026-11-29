"""Muddy river (mr) shared fin sets: catfish (tail, dorsal spine, adipose, anal, pectoral) and barbels."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from shapes import at
import finpoly as fp
from finkit import adipose
from sp_a import BEND, FL
from remake_v3_fs2 import fx


def cat_fins(cr, f, tail, dors, anal, pect, col, tip, adi=None, adi_col=None, kind='forked', fork=0.5, tail_col=None):
    """tail (len, spread); dors (u0, u1, h); anal (u0, u1, h); pect (u, len); adi (u0, u1, h) or None"""
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], kind, bend=b, fork=fork),
            fp.edge(cr, dors[0], dors[1], dors[2], 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], 'low', up=False, lean=0.4, flut=-FL[f] * 0.5),
            fp.blade(cr, pect[0], pect[1], width=2, angle=55, flut=FL[f])]
    tc = tail_col or (col, tip)
    fx(fins, dict(col=tc[0], tip=tc[1], alpha=(222, 204)), *[dict(col=col, tip=tip, alpha=(222, 204))] * 3)
    if adi: fins.append(adipose(cr, at(cr, adi[0]), at(cr, adi[1]), adi_col or col, h=adi[2]))
    return fins


def barbels(cr, f, specs, col):
    """specs: [(root (dx from snout, 'top'|'bot'), control offsets)] - rooted at the snout"""
    for (dx, side), pts in specs:
        x = cr.x1 - dx; t, b = cr.prof[x]
        barbel(cr, (x + (1 if dx == 0 else 0), (t + 1) if side == 'top' else b), pts, col, sway=FL[f] * 0.5)


def scale_arcs(cr, u0, u1, v0, v1, vtop=None):
    """staggered scale margins: cups 4 px wide and 3 px tall ('X..X' over '.XX.'), each row of scales offset by half a scale (giant barb / grass carp / arapaima).  Returns the points; the caller marks them."""
    pts = []
    for x in range(at(cr, u0), at(cr, u1) + 1):
        t, b = cr.prof[x]
        for y in range(t + 1, b):
            v = (y - t) / max(1, b - t)
            if not (v0 <= v <= v1): continue
            cy, oy = y // 3, y % 3; k = (x + 2 * (cy % 2)) % 4                    # cells 4 wide x 3 tall, rows offset by half:
            if (oy == 1 and k in (0, 3)) or (oy == 2 and k in (1, 2)): pts.append((x, y))   # 'X..X' over '.XX.' = a scale's lower rim
    return pts
