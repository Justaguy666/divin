"""Rocky river (rr) shared helpers.  traced(): the body outline straight from a photo measured on a 40 px / 20 px grid
(Claude outputs/pipeline_study/ruler.py, ruler2.py): give the photo x of the tail base (u 0) and the snout tip (u 1) and the
photo y of the body axis; the points are photo (x, y) and are scaled by body length into sprite px.  A fish photographed
facing left just has snout < tail."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shapes import outline


def traced(cr, x0, x1, tail, snout, mid, yc, top, bot, tilt=0.0):
    """tilt: photo px the axis drops from tail to snout (a fish held a little head-down) - removed so the sprite swims level."""
    s = (x1 - x0) / abs(snout - tail)
    def cv(pts):
        out = []
        for x, y in pts:
            u = (x - tail) / (snout - tail); out.append((round(u, 3), round(yc + (y - mid - tilt * u) * s, 2)))
        return sorted(out)
    return outline(cr, x0, x1, cv(top), cv(bot))


def hd(u, k=0.4, u0=0.74):
    """the dark back carried forward over the head: the back band's v limit grows toward the snout (Khoi 28 Nov: the
    forehead must not turn silver - in the photos the back colour runs over the head to the snout)"""
    return k * max(0.0, (u - u0) / (1.0 - u0))
