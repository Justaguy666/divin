"""Restyle whole old-style biomes (pf / bw / ac, Khoi 28 Nov 2026: after the spritesig redraws they no longer matched the rest of
the game) into the v3 look with restyle.py: every sheet keeps its silhouette, colours and animation frame by frame; one-piece
bodies (every column one run) go through restyle() (house Vol + finish + v3 fin rays), split shapes (snails, crabs, shrimps with
legs) through restyle_mask().  The original sheet is kept once in src/<name>_src.png.
usage: python3 restyle_biome.py <sheet name prefix or file> ... -> sheets in hd_paths.OUT"""
import sys, os, re, glob, shutil
from PIL import Image
HD = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HD)
from restyle import restyle_v3 as restyle, restyle_mask
from hd_paths import OUT
ROOT = os.path.abspath(os.path.join(HD, '..', '..', '..'))


def one_piece(src, w, h, rows, tol=0.15):
    """True when (nearly) every column of the opaque body is one run - a fish; a few gapped columns (an opaque fin tip apart
    from the body) are fine.  Snails, crabs, legged shrimps have many gapped columns -> restyle_mask"""
    im = Image.open(src).convert('RGBA'); px = im.load(); bad = tot = 0
    for r in range(rows):
        for f in range(4):
            cols = {}
            for y in range(h):
                for x in range(w):
                    if px[f * w + x, r * h + y][3] == 255: cols.setdefault(x, []).append(y)
            for ys in cols.values():
                ys.sort(); tot += 1
                if any(b - a > 1 for a, b in zip(ys, ys[1:])): bad += 1
    return bad <= tol * max(1, tot)


def run(name):
    p = glob.glob(os.path.join(ROOT, 'assets', 'creatures', '*', '*', name if name.endswith('.png') else name + '*_4f.png'))[0]
    n = os.path.basename(p); w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', n).groups())
    src = os.path.join(HD, 'src', n.split('_swim_')[0].split('_move_')[0] + '_src.png')
    if not os.path.exists(src): shutil.copyfile(p, src)
    rows = Image.open(src).height // h
    sheet = Image.new('RGBA', (4 * w, rows * h), (0, 0, 0, 0))
    solid = one_piece(src, w, h, rows)
    for r in range(rows):
        for f in range(4):
            if solid:
                cr, fins = restyle(src, f, w, h, row=r); fr = cr.render(fins); P = fr.load()
                for fn in fins:                                                       # fin markings back over the v3 fin
                    for (x, y), c in fn.get('marks', {}).items():
                        if P[x, y][3] and P[x, y][3] < 255: P[x, y] = tuple(c) + (P[x, y][3],)
            else:
                fr = restyle_mask(src, r, f, w, h)
            sheet.paste(fr, (f * w, r * h))
    sheet.save(os.path.join(OUT, n)); return n, solid


if __name__ == '__main__':
    for a in sys.argv[1:]:
        n, solid = run(a); print('built', n, 'restyle' if solid else 'restyle_mask')
