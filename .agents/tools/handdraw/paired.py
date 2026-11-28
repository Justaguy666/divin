"""Paired fins (Khoi 25 Nov 2026, after the muskellunge review): every fish keeps the fins it really has, and they must SHOW.
An audit of the remade cs / fs fish found pectoral blades swallowed by the body (placed on the sloping throat and swept back
into the deeper flank: 0 px drawn) and pelvics of 1-2 px.  Rules:
- pelvic: at least 3-4 px outside the body (grown until it reads); added where a species has none (darters: thoracic, under the
  pectoral; silverside, sleeper: abdominal).  Not for fish without pelvics (lampreys, knifefish).
- pectoral: only on fish with a frame >= 40 px (the pf / bw / ac refs leave it off the ~32 px fish): a translucent fan lying over
  the lower flank right behind the gill cover, rays alternating, flapping with the frame (finkit.pectoral_over).  Fish that
  already show one (pectoral_over, a blade of >= 4 px) keep theirs.
- fins that draw 0 px are dropped; crawlers (floor=True) never get fin pixels below their lowest body row.
usage, in a species function:  return cr.render(paired(cr, fins, f, ...))"""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import math, os
from shapes import at, ypos
import finpoly as fp
from finkit import pectoral_over, _line
from pfdraw import mix, to_lab, darken_lab
from sp_a import FL

_blade = fp.blade


def _tagged_blade(cr, u, length, width=2, angle=55, up=False, flut=0.0):
    d = _blade(cr, u, length, width=width, angle=angle, up=up, flut=flut); d['blade_u'] = u; d['blade_up'] = up
    return d


fp.blade = _tagged_blade


def _vis(cr, fin, floor=None):
    return [p for p in fin['px'] if p not in cr.body and 0 <= p[0] < cr.w and 0 <= p[1] < cr.h and (floor is None or p[1] <= floor)]


def _kind(cr, fin):
    vis = _vis(cr, fin)
    if not vis: return None
    if 'blade_u' in fin and not fin.get('blade_up'): return 'pectoral' if fin['blade_u'] >= 0.68 else 'pelvic'
    mx = sum(x for x, y in vis) / len(vis); my = sum(y for x, y in vis) / len(vis)
    u = (mx - cr.x0) / max(1, cr.x1 - cr.x0); xb = min(max(int(round(mx)), cr.x0), cr.x1); t, b = cr.prof[xb]
    if mx < cr.x0: return 'caudal'
    if my < t: return 'dorsal'
    if my > b: return 'pectoral' if u > 0.68 else ('pelvic' if u > 0.4 else 'anal')
    return 'flank'


def _clip(fin, ymax):
    if ymax is not None: fin['px'] = {p: v for p, v in fin['px'].items() if p[1] <= ymax}
    return fin


def _fan_col(cr, base, x, y):
    """pectoral colour: the fin colour pushed away from the body under it (lighter on dark bodies, darker on pale ones)"""
    bc = cr.body.get((x, y)) or base
    Lb = to_lab(bc)[0]
    return mix(base, (240, 242, 232), 0.45) if Lb < 62 else mix(base, (40, 44, 40), 0.4)


def fan(cr, x, y, length, spread, col, flap=0, a=0.86, floor=False):
    """pectoral fin lying over the lower flank: a clean wedge from a short root behind the gill cover, swept back and a little
    down, filled with a membrane lighter (or darker) than the body, its upper (leading) edge one ray darker, the free edge a
    touch darker; on swimmers the tip may hang 1-2 px under the belly as translucent fin pixels"""
    hw = max(1.0, spread / 2.0 - 0.5)
    tip = (x - length, y + length * 0.35 + flap * 0.6)
    poly = [(x, y - hw), (x - length * 0.55, y - hw * 0.4 + length * 0.12), tip, (x - length * 0.4, y + hw + length * 0.25), (x, y + hw)]
    px = fp._raster(cr.w, cr.h, poly)
    lead, rim = darken_lab(col, 18, 1.0), darken_lab(col, 10, 1.0)
    ymax = max(yy for xx, yy in cr.body)
    for (xx, yy) in px:
        top = (xx, yy - 1) not in px
        free = (xx - 1, yy) not in px or (xx, yy + 1) not in px
        c = lead if top else (rim if free else col)
        if (xx, yy) in cr.body:
            cr.extra.append((xx, yy, mix(cr.body[(xx, yy)], c, a)))
        elif not floor and yy <= ymax + 2:
            cr.extra.append((xx, yy, tuple(int(v_) for v_ in c) + (214,)))
    cr.has_pect = True


_DEC = {}                                                                          # Khoi 27 Nov: what paired() adds is decided ONCE
                                                                                   # per fish (on its first frame, the rest pose) and
                                                                                   # kept in every frame - a pectoral that hangs under
                                                                                   # the belly in one frame and lies over the flank in
                                                                                   # the next (the hampala) is gone


def paired(cr, fins, f, pelvic=True, pelvic_u=None, pect=None, pect_u=0.76, pect_v=0.6, floor=False, anal=None):
    if os.environ.get('PAIRED_OFF'): return list(fins)                             # review boards: the approved look before this pass
    dec = _DEC.setdefault((cr.w, cr.h, cr.x0, cr.x1, tuple(sorted(cr.prof.items())), pelvic, pelvic_u, pect, pect_u, pect_v, floor), {})
    ymax = max(y for x, y in cr.body) if floor else None
    had_pect = getattr(cr, 'has_pect', False)
    out, kinds = [], []
    for fn in fins:
        k = _kind(cr, fn)
        if k is None: continue                                                     # 0 px: swallowed by the body
        out.append(fn); kinds.append(k)
    fxs = [fn.get('fx') for fn, k in zip(out, kinds) if fn.get('fx') and k in ('pelvic', 'anal')] or \
          [fn.get('fx') for fn in out if fn.get('fx')]
    base_fx = dict(fxs[0]) if fxs else dict(col=(200, 200, 190), tip=(210, 210, 200), rays='none', rim='none', alpha=(214, 196))
    # anal (where the species has one but it does not read)
    if anal and dec.setdefault('anal', max([len(_vis(cr, fn, ymax)) for fn, k in zip(out, kinds) if k == 'anal'], default=0) < 3):
        u0, u1, h = anal
        a = _clip(fp.edge(cr, u0, u1, h, 'rounded', up=False, lean=0.5, flut=-FL[f]), ymax); a['fx'] = dict(base_fx, rays='none')
        if len(_vis(cr, a, ymax)) >= 3:
            out = [fn for fn, k in zip(out, kinds) if not (k == 'anal' and len(_vis(cr, fn, ymax)) < 3)] + [a]
            kinds = [_kind(cr, fn) for fn in out]
    # pelvic
    if pelvic:
        pel = [(fn, len(_vis(cr, fn, ymax))) for fn, k in zip(out, kinds) if k == 'pelvic']
        if dec.setdefault('pel_need', max([n for _, n in pel], default=0) < 3):
            old = pel[0][0] if pel else None
            u = pelvic_u or (old['blade_u'] if old is not None and 'blade_u' in old else 0.5)
            fx_ = dict(old['fx']) if old is not None and old.get('fx') else dict(base_fx)
            fx_['rays'] = 'none'
            new = None
            if 'pel_L' in dec:
                if dec['pel_L']: new = _clip(_blade(cr, u, dec['pel_L'], width=2, angle=38, flut=FL[f]), ymax)
            else:
                dec['pel_L'] = 0
                for L in range(3, 9):
                    cand = _clip(_blade(cr, u, L, width=2, angle=38, flut=FL[f]), ymax)
                    if len(_vis(cr, cand, ymax)) >= 4: new = cand; dec['pel_L'] = L; break
            out = [fn for fn in out if not (old is not None and fn is old)]
            if new is not None:
                new['fx'] = fx_; out.append(new)
            else:                                                                  # resting on the floor: spread over the low flank
                x = at(cr, u); pectoral_over(cr, x, ypos(cr, x, 0.84), 4, 2, _fan_col(cr, fx_['col'], x, ypos(cr, x, 0.84)), a=210, flap=FL[f])
    # pectoral
    if pect is None: pect = cr.w >= 40
    if pect and not had_pect:
        pec = [(fn, len(_vis(cr, fn, ymax))) for fn in out if _kind(cr, fn) == 'pectoral']
        if dec.setdefault('pect_need', max([n for _, n in pec], default=0) < 4):
            out = [fn for fn in out if fn not in [p for p, n in pec]]
            x = at(cr, pect_u); y = ypos(cr, x, pect_v)
            Lb = cr.x1 - cr.x0; dep = max(b - t for t, b in cr.prof.values())
            blade = None
            Lp = max(4, min(8, int(round(0.13 * Lb))))
            if 'pect_ang' in dec:
                if dec['pect_ang']: blade = _blade(cr, pect_u, Lp, width=3, angle=dec['pect_ang'], flut=-FL[f])
            else:
                dec['pect_ang'] = 0
                if dep < 0.3 * Lb and not floor:                                   # slim fish: the fin hangs under the belly (pike)
                    for ang in (48, 40, 32, 24):
                        cand = _blade(cr, pect_u, Lp, width=3, angle=ang, flut=-FL[f])
                        if len(_vis(cr, cand)) >= Lp: blade = cand; dec['pect_ang'] = ang; break
            if blade is not None:
                blade['fx'] = dict(base_fx, rays='lines', every=2, ray_dl=8); out.append(blade); cr.has_pect = True
            else:                                                                  # deep fish: a fan lying over the flank
                length = max(5, min(8, int(round(0.15 * Lb)))); spread = max(3, min(5, int(round(dep * 0.28))))
                fan(cr, x, y, length, spread, _fan_col(cr, base_fx['col'], x, y), flap=FL[f], floor=floor)
    return out
