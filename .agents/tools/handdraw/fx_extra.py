"""Hand-built ray fins for the three fish the generic re-fin could not take: american brook lamprey, mottled sculpin
(fs) - the southern flounder goes through refin.py. Bodies are untouched (the species code runs up to render)."""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import functools
from pfdraw import Creature, mix, darken_lab, hx
from finkit import caudal, edge_fin, ray_fin
import fs_a, fs_b
from refin import _Cap


def _capture(fn, f, *a):
    orig = Creature.render
    def hook(self, fins, **kw): raise _Cap(self, fins, kw)
    Creature.render = hook
    try:
        fn(f, *a)
    except _Cap as c:
        return c.args
    finally:
        Creature.render = orig


def _cols(fin):
    d = {}
    for (x, y) in fin['px']: d.setdefault(x, []).append(y)
    return d


def lamprey(f):
    cr, fins, kw = _capture(fs_a.american_brook_lamprey.__wrapped__ if hasattr(fs_a.american_brook_lamprey, '__wrapped__') else fs_a.american_brook_lamprey, f)
    fc = fins[0]['col']; band = hx('d8c890')
    up = _cols(fins[0]); lo = _cols(fins[1])
    xs = [x for x in sorted(up) if x in cr.prof]; hs = [len(up[x]) for x in xs]
    xl = [x for x in sorted(lo) if x in cr.prof]; hl = [len(lo[x]) for x in xl]
    out = [edge_fin(cr, xs, hs, up=True, slant=2.2, col=fc, tip_col=hx('c4ba90'), band=(0.6, 1.0, band, 0.6), ray_every=1),
           edge_fin(cr, xl, hl, up=False, slant=2.0, col=fc, tip_col=hx('c4ba90')),
           caudal(4, 8, 4, 1.5, 1.5, 'pointed', bend=0, col=fc, tip_col=hx('c4ba90'), ray_every=1)]
    return cr.render(out, **kw)


def sculpin(f, mode):
    cr, fins, kw = _capture(fs_b.mottled_sculpin, f, mode)
    fc = fins[0]['col'] if 'col' in fins[0] else hx('8a7c50')
    base = hx('9a8c5c'); tip = hx('b4a47a'); orange = hx('e0903c'); dk = darken_lab(base, 30, 1.0)
    tl = fins[0]; d1 = _cols(fins[1]); d2 = _cols(fins[2]); pc = fins[3]
    tc = _cols(tl); xb = max(tc); ys = tc[xb]
    tail = caudal(xb, (min(ys) + max(ys)) / 2, len(tc), max(1.5, (max(ys) - min(ys)) / 2), 3.2, 'rounded', bend=0.8 * (tl['px'] and 0) , col=base, tip_col=tip, bars=(dk, 25))
    x1 = [x for x in sorted(d1) if x in cr.prof]; x2 = [x for x in sorted(d2) if x in cr.prof]
    fins2 = [tail,
             edge_fin(cr, x1, [len(d1[x]) + 1 for x in x1], up=True, slant=0.6, col=base, tip_col=tip, band=(0.85, 1.0, orange, 0.85)),
             edge_fin(cr, x2, [len(d2[x]) for x in x2], up=True, slant=1.4, col=base, tip_col=tip, bars=(dk, 25)),
             pc]
    im = cr.render(fins2, **kw)
    px = im.load()
    W, H = im.size
    for (x, y) in pc['px']:                                   # pectoral: dark rays fanning from the root, bars across
        if 0 <= y < H and px[x, y][3] and (x + 2 * y) % 3 == 0:
            px[x, y] = darken_lab(px[x, y][:3], 24, 1.0) + (px[x, y][3],)
    d1x = [x for x in x1]
    for (x, y) in [(23, 4), (24, 4)]:
        if px[x, y][3]: px[x, y] = (40, 34, 24, px[x, y][3])
    return im


SPECIES = {
    'fs_american_brook_lamprey_swim_48x16_4f.png': (lamprey, 48, 16, 1),
    'fs_mottled_sculpin_move_38x16_4f.png': (sculpin, 38, 16, 2),
}
