"""pectoral.py - the flapping pectoral of the reef 'labriform' swimmers (Khoi 27 Nov: 'the fins must be more accurate - watch videos
of these species').  Learned from Wikimedia Commons videos (Claude outputs/pipeline_study/refs_ce3/video, frame sheets _d_*.jpg):
yellow tang (uShaka Sea World), blue tang (Paracanthurus, Aug 2021), orangespine unicornfish (DSCF8849), coral rabbitfish:
  * surgeons, rabbitfish, angelfish and batfish CRUISE ON THEIR PECTORALS - the clear fan behind the gill cover rows back and forth
    (about two strokes a second), turning about its root from lying back along the flank to swept down and back; the body stays
    level, the tail only flexes a little, the tall dorsal / anal stay up and only their rear edges stir;
  * the fan is a translucent paddle, narrow at the root and wider at the tip, its upper (leading) ray darker, the rays fine.
The paddle is written to cr.extra like paired.fan (drawn over the body after the outline) and sets cr.has_pect so paired() does
not add another.  A-B-A-C: frame 0 = mid stroke, 1 = pressed back, 2 = mid (= 0), 3 = swept down.

    flap_pectoral(cr, (x, y), length=5, width=3, col=C(...), f=f, tip=C(...))"""
import math
import finpoly as fp
from pfdraw import mix, darken_lab

ANG = (30, 12, 30, 52)                       # degrees below 'straight back', per frame (A-B-A-C)


def flap_pectoral(cr, root, length, width, col, f, tip=None, tip_from=0.7, angles=ANG, root_w=1.6, a_in=0.82, a_out=205,
                  lead_dl=16, rim_dl=8, ymax_out=2):
    x0, y0 = root
    th = math.radians(angles[f])
    dx, dy = -math.cos(th), math.sin(th)                  # along the fin (back and down)
    nx, ny = -dy, dx                                      # across (toward the leading / upper edge when negated)
    def P(t, s): return (x0 + dx * t + nx * s, y0 + dy * t + ny * s)
    hw0, hw1 = root_w / 2.0, width / 2.0
    poly = [P(0, -hw0), P(length * 0.55, -hw1 * 0.95), P(length, -hw1 * 0.55), P(length + 0.4, 0), P(length, hw1 * 0.6),
            P(length * 0.5, hw1), P(0, hw0)]
    px = fp._raster(cr.w, cr.h, poly)
    if not px: return
    lead, rim = darken_lab(col, lead_dl, 1.0), darken_lab(col, rim_dl, 1.0)
    ymax = max(y for x, y in cr.body)
    S = set(px)
    for (x, y) in px:
        rx, ry = x - x0, y - y0
        t = (rx * dx + ry * dy) / max(0.5, length)        # 0 root .. 1 tip
        s = rx * nx + ry * ny                             # < 0 upper / leading side
        c = tip if (tip is not None and t >= tip_from) else col
        top = (x - round(nx), y - round(ny)) not in S if abs(s) > 0.2 else False
        upper = s <= -hw1 * 0.35 and ((x, y - 1) not in S or (x + 1, y - 1) not in S)
        free = t > 0.85 and ((x - 1, y) not in S or (x, y + 1) not in S)
        if upper: c = lead if not (tip is not None and t >= tip_from) else darken_lab(tip, 8, 1.0)
        elif free: c = rim if tip is None or t < tip_from else tip
        if (x, y) in cr.body:
            cr.extra.append((x, y, tuple(int(v) for v in mix(cr.body[(x, y)], c, a_in))))
        elif y <= ymax + ymax_out:
            cr.extra.append((x, y, tuple(int(v) for v in c[:3]) + (a_out,)))
    cr.has_pect = True
