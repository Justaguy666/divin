"""handpix.py - hand-placed pixel sprites: parts written as character grids (one char = one pixel) + a palette.
Used when procedural geometry does not read well at small size (turtle head / limbs).  A part = (x, y, rows); '.' = empty.
layer(img, part, pal) pastes it; frames swap only the parts that move."""
from PIL import Image


def grid(rows):
    return [r.rstrip('\n') for r in rows.strip('\n').split('\n')]


def paste(im, x0, y0, rows, pal):
    px = im.load()
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch in '. ': continue
            x, y = x0 + dx, y0 + dy
            if 0 <= x < im.width and 0 <= y < im.height:
                c = pal[ch]; px[x, y] = tuple(c) + ((255,) if len(c) == 3 else ())


def sprite(W, H, layers, pal):
    """layers: [(x, y, rows), ...] back to front"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for (x, y, rows) in layers: paste(im, x, y, rows, pal)
    return im
