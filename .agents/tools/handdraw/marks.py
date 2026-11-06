"""Body-mark helpers added for forest stream batch 4 (features the first modules could not draw):
ringed_spots (red spot with a pale blue halo - brook trout), vermiculate (wavy pale worm marks on the back),
barbels (whiskers that flick - catfish), crosshatch (tessellated W / X marks - darters), pale_spots (small light dots)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pfdraw import mix, darken_lab


def ringed_spots(cr, centres, core, ring):
    """centres: [(x, y)]. Core pixel in `core`, the 4 neighbours that are body (and not already a spot) in `ring`."""
    for (x, y) in centres:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q in cr.body and q not in cr.marks: cr.mark([q], ring, keep_shade=True, halo=False)
    for (x, y) in centres:
        if (x, y) in cr.body: cr.mark([(x, y)], core, keep_shade=False, halo=False)


def vermiculate(cr, x0, x1, rows, col_dl=-22, seed=0):
    """Wavy pale dashes (lighter than the back): rows = fractions of the body depth, drawn as 2-3 px up/down wiggles."""
    pts = []
    for ri, frac in enumerate(rows):
        for x in range(x0 + (ri * 2) % 3, x1, 4):
            t, b = cr.prof[x]
            y = int(round(t + (b - t) * frac)) + (1 if (x // 4 + ri + seed) % 2 else 0)
            for k in range(2): pts.append((x + k, y + (k if (x // 4 + seed) % 2 else 0)))
    cr.mark_rel([p for p in pts if p in cr.body], col_dl, 0.9)


def barbels(im, root, n, length, flick, col=(226, 214, 168, 255), spread=1):
    """n barbels from the mouth at `root` (x, y): they fan out (upper ones up-forward, lower ones down-forward), 1 px wide and
    separated; flick = 0..2 swings the tips."""
    px = im.load(); W, H = im.size
    rx, ry = root
    for i in range(n):
        s = (i - (n - 1) / 2) / max(1, (n - 1) / 2)                    # -1 .. +1
        for k in range(1, length + 1):
            t = k / length
            x = rx + k
            y = int(round(ry + s * (0.6 + 2.4 * t) * spread + flick * (1 if i % 2 else -1) * 0.7 * t))
            if 0 <= x < W and 0 <= y < H and px[x, y][3] == 0: px[x, y] = col
def crosshatch(cr, x0, x1, row_fracs, dl=24):
    """Small X / W shaped marks, one per cell, staggered rows (tessellated darter)."""
    pts = []
    for ri, frac in enumerate(row_fracs):
        for x in range(x0 + (ri % 2) * 2, x1, 4):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac))
            pts += [(x, y), (x + 2, y), (x + 1, y + 1), (x, y + 2), (x + 2, y + 2)]
    cr.mark_rel([p for p in pts if p in cr.body], dl, 0.9)


def pale_spots(cr, centres, col, keep_shade=True):
    cr.mark([c for c in centres if c in cr.body], col, keep_shade=keep_shade, halo=False)


def barbel_lines(im, specs, flick=0, col=(60, 56, 40, 255)):
    """catfish-style barbels as drawn lines: specs = [(root_x, root_y, dx, dy, bend), ...]; each barbel runs from the root by
    (dx, dy) (negative dx = trailing back along the head), bending its tip by `bend` px; `flick` (0..2) sways the tips.
    Drawn only on empty pixels so they never cover the head."""
    px = im.load(); W, H = im.size
    for i, (rx, ry, dx, dy, bend) in enumerate(specs):
        n = int(max(abs(dx), abs(dy))) + 1
        sway = (flick - 1) * (1 if i % 2 else -1) * 0.6
        for k in range(1, n):
            t = k / (n - 1)
            x = int(round(rx + dx * t))
            y = int(round(ry + dy * t + (bend + sway) * t * t))
            if 0 <= x < W and 0 <= y < H and px[x, y][3] == 0: px[x, y] = col
