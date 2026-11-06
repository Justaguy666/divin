"""Build sheets for one or more species modules and an old-vs-new board.
usage: python build.py <biome> <module> [<module> ...]      e.g. python build.py clear_spring sp_a sp_b
Sheets go to hd_paths.OUT; the board to hd_paths.PREV/<first module>_board.png. Nothing is written into assets/."""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from pfdraw import sheet
from hd_paths import CRE, OUT, PREV
BG = (84, 150, 146, 255)


def build(mod):
    m = importlib.import_module(mod)
    res = {}
    import pfdraw
    for name, (fn, w, h, rows) in m.SPECIES.items():
        pfdraw.SNOUT = int(os.environ.get('PFD_SNOUT', '0')) if '_swim_' in name else 0
        pfdraw.MONO = int(os.environ.get('PFD_MONO', '0')) if '_swim_' in name else 0
        if rows == 1:
            fr = [[fn(i) for i in range(4)]]
        else:
            fr = [[fn(i, md) for i in range(4)] for md in ['move', 'idle', 'wave'][:rows]]
        sh = sheet(fr, w, h); sh.save(os.path.join(OUT, name)); res[name] = (sh, w, h, rows)
    return res


def board(res, biome, path, S=6):
    tiles = []
    for name, (sh, w, h, rows) in res.items():
        old_p = os.path.join(CRE, biome, name)
        old = Image.open(old_p).convert('RGBA') if os.path.exists(old_p) else Image.new('RGBA', sh.size)
        t = Image.new('RGBA', (w * 5 + 30, h * rows + 12), BG)
        ImageDraw.Draw(t).text((1, 0), name[3:30], fill=(20, 40, 50, 255))
        for r in range(rows):
            t.alpha_composite(old.crop((0, r * h, w, r * h + h)), (0, 10 + r * h))
            for c in range(4):
                t.alpha_composite(sh.crop((c * w, r * h, c * w + w, r * h + h)), (w + 6 + c * (w + 2), 10 + r * h))
        tiles.append(t)
    W = max(t.width for t in tiles); H = sum(t.height + 4 for t in tiles)
    c = Image.new('RGBA', (W, H), (30, 30, 34, 255)); y = 0
    for t in tiles: c.alpha_composite(t, (0, y)); y += t.height + 4
    c.resize((c.width * S, c.height * S), Image.NEAREST).convert('RGB').save(path)


if __name__ == '__main__':
    biome, mods = sys.argv[1], sys.argv[2:]
    res = {}
    for m in mods: res.update(build(m))
    board(res, biome, os.path.join(PREV, mods[0] + '_board.png'))
    print('built', len(res), 'sheets ->', OUT)
