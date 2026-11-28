"""Re-fin the 60 hand-drawn cs / fs species with the finkit ray fins, keeping every body pixel.

How: the species function runs unchanged until it calls Creature.render(fins); a hook captures the Creature and the old
fins (they carry each fin's geometry per frame, flutter included). Each old fin is rebuilt as a ray fin on the same
columns / heights, and the SPEC table below gives the per-species character: tail shape, spiny front dorsal, adipose,
spots / bars, signature tip colour. Post-render fin marks of the old code are dropped (the SPEC re-creates the patterns).
"""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import functools
from pfdraw import Creature, mix, darken_lab, hx
from finkit import caudal, edge_fin, adipose, ray_fin
import sp_a, sp_b, sp_c, sp_d, sp_e, fs_a, fs_b

# tail: F forked, E emarginate, T truncate, R rounded, A fan, L lyre, P pointed
# S = first (front) dorsal is a spiny fin; ad = adipose fin; spt / bar = tail + soft dorsal spots / bars; mid = dark midline stripe in tail
# tipc = signature colour of the tail tip band (else the old rim colour); sail = lean the dorsal back strongly
SPEC = {
    'buenos_aires_tetra': dict(tail='F', ad=1), 'coastal_shiner': dict(tail='F'),
    'banded_knifefish': dict(tail='P'), 'chanchito': dict(tail='R', S=1, spt=1), 'common_snook': dict(tail='F', S=1),
    'curimbata': dict(tail='E', ad=0), 'cambeva': dict(tail='R'), 'cascarudo': dict(tail='R', S=1), 'cascudo': dict(tail='E'),
    'fat_sleeper': dict(tail='R', S=1, bar=1),
    'florida_flagfish': dict(tail='R', spt=1), 'florida_gar': dict(tail='R', spt=1), 'golden_dorado': dict(tail='F', ad=1, mid=1),
    'gulf_sturgeon': dict(tail='F'), 'ironcolor_shiner': dict(tail='F'), 'lake_chubsucker': dict(tail='E'),
    'moenkhausia_bonita': dict(tail='F', ad=1), 'pacu': dict(tail='E', ad=1),
    'pearl_cichlid': dict(tail='R', S=1, spt=1), 'pike_cichlid': dict(tail='R', S=1), 'pintado': dict(tail='F', ad=1, spt=1),
    'piracanjuba': dict(tail='F', ad=1), 'piraputanga': dict(tail='F', ad=1), 'redbreast_sunfish': dict(tail='E', S=1, spt=1),
    'sailfin_molly': dict(tail='A', spt=1, sail=1), 'seminole_killifish': dict(tail='R', bar=1),
    'spotted_pyrrhulina': dict(tail='R', ad=1), 'spotted_sunfish': dict(tail='E', S=1), 'striped_mullet': dict(tail='F', S=1),
    'suwannee_bass': dict(tail='E', S=1), 'swamp_darter': dict(tail='A', S=1, bar=1), 'three_spot_piau': dict(tail='F', ad=1),
    'tidewater_silverside': dict(tail='F', S=1), 'yellowtail_lambari': dict(tail='F', ad=1),
    'american_shad': dict(tail='F'), 'blacknose_dace': dict(tail='F'),
    'bluehead_chub': dict(tail='F'), 'central_mudminnow': dict(tail='R', spt=1), 'central_stoneroller': dict(tail='E'),
    'creek_chub': dict(tail='F'), 'fallfish': dict(tail='F'), 'fantail_darter': dict(tail='A', S=1, bar=1),
    'greenside_darter': dict(tail='A', S=1, bar=1), 'logperch': dict(tail='T', S=1, spt=1), 'longear_sunfish': dict(tail='E', S=1),
    'longnose_dace': dict(tail='F'), 'southern_flounder': dict(tail='R', spt=1),
}


class _Cap(Exception):
    pass


def _geom(fin):
    cols = {}
    for (x, y) in fin['px']: cols.setdefault(x, []).append(y)
    return cols


def convert(cr, fins, name, f):
    sp = SPEC[name]
    out, dors = [], []
    for fin in fins:
        cols = _geom(fin)
        if not cols: continue
        base = fin['col']; edge = fin.get('edge', base); rim = fin.get('rim')
        kw = dict(col=base, tip_col=edge)
        if rim: kw['band'] = (0.55, 1.0, rim, 0.85)
        if fin.get('ray_axis') == 'row':                                       # tail
            xs = sorted(cols); xb = xs[-1]
            ys = cols[xb]; yc = (min(ys) + max(ys)) / 2; h0 = max(1.5, (max(ys) - min(ys)) / 2)
            yf = cols[xs[0]]; h1 = max(h0, (max(yf) - min(yf)) / 2 + 0.5)
            far = (min(yf) + max(yf)) / 2 - yc
            kind = {'F': 'forked', 'E': 'emarginate', 'T': 'truncate', 'R': 'rounded', 'A': 'fan', 'L': 'lyre', 'P': 'pointed'}[sp['tail']]
            if kind == 'forked': h1 = max(h1, h0 * 2.2)
            if kind in ('rounded', 'fan'): h1 = max(h1, h0 * 1.5)
            t = dict(kw)
            if sp.get('spt'): t['spots'] = (darken_lab(base, 26, 1.0), 2, 2)
            if sp.get('bar'): t['bars'] = (darken_lab(base, 30, 1.0), 20)
            tail = caudal(xb, yc, len(xs), h0, h1, kind, bend=far * 0.8, **t)
            if sp.get('mid'):
                for (x, y), (c, a) in list(tail['pxc'].items()):
                    if abs(y - (yc + far * ((xb - x) / max(1, len(xs))) ** 1.5)) < 0.75: tail['pxc'][(x, y)] = (hx('3a2414'), 236)
            out.append(tail); continue
        xs = sorted(cols)
        up = sum(1 for x in xs for y in cols[x] if y < cr.prof[x][0]) > len(fin['px']) / 2 if all(x in cr.prof for x in xs) else True
        hs = [len(cols[x]) for x in xs]
        out.append(dict(_fin=(xs, hs, up, kw, fin)))
    # dorsal / anal / pelvic rebuild
    res = []
    dlist = [o for o in out if '_fin' in o and o['_fin'][2]]
    front = min(dlist, key=lambda o: sum(o['_fin'][0]) / len(o['_fin'][0])) if dlist else None
    for o in out:
        if '_fin' not in o: res.append(o); continue
        xs, hs, up, kw, fin = o['_fin']
        k = dict(kw)
        slant = 1.2 + (1.0 if sp.get('sail') and up else 0)
        if up and o is front and sp.get('S') and len(xs) >= 5:
            k['spiny'] = True; slant = 0.8
        elif up and sp.get('spt'):
            k['spots'] = (darken_lab(kw['col'], 24, 1.0), 2, 2)
        elif up and sp.get('bar') and len(xs) >= 4:
            k['bars'] = (darken_lab(kw['col'], 28, 1.0), 25)
        if not up: slant = 1.6
        res.append(edge_fin(cr, xs, hs, up=up, slant=slant, **k))
    if sp.get('ad'):
        tx = [x for o in fins if o.get('ray_axis') == 'row' for (x, y) in o['px']]
        if tx:
            xb = max(tx)
            if all(x in cr.prof for x in range(xb + 3, xb + 7)):
                res.append(adipose(cr, xb + 3, xb + 6, mix(fins[0]['col'], (60, 50, 40), 0.15)))
    return res


SMOOTH = {'common_snook', 'piraputanga', 'striped_mullet', 'piracanjuba', 'pacu', 'golden_dorado', 'tidewater_silverside', 'yellowtail_lambari',
          'buenos_aires_tetra', 'moenkhausia_bonita', 'curimbata', 'spotted_sunfish', 'redbreast_sunfish', 'lake_chubsucker'}


def refin(fn, name):
    @functools.wraps(fn)
    def g(f, *a):
        import pfdraw
        pfdraw.SMOOTH_ALL = name in SMOOTH
        orig = Creature.render

        def hook(self, fins, **kw):
            raise _Cap(self, fins, kw)
        Creature.render = hook
        try:
            fn(f, *a)
            raise RuntimeError(name + ': render not reached')
        except _Cap as c:
            cr, fins, kw = c.args
        finally:
            Creature.render = orig
            pfdraw.SMOOTH_ALL = False
        pfdraw.SMOOTH_ALL = False
        return cr.render(convert(cr, fins, name, f), **kw)
    return g


def wrap(mod):
    d = {}
    for fname, (fn, w, h, rows) in mod.SPECIES.items():
        nm = fname.split('_swim_')[0].split('_move_')[0][3:]
        d[fname] = (refin(fn, nm), w, h, rows) if nm in SPEC else (fn, w, h, rows)
    return d
