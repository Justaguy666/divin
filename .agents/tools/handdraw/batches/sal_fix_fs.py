"""Preview of Khoi's fs hellbender / mudpuppy (Claude outputs/salamander_aseprite/build_salamanders.lua) with the two ms 6 fixes
(Khoi 25 Nov): the body 1 px deeper (amphib_ms.thick) and the legs nearly upright and thinner instead of splayed.  The Lua grids
are read as they are; only the Legs layer is replaced.
usage: python sal_fix_fs.py  -> sheets in hd_paths.OUT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from amphib_ms import thick, lift, compose, grid, AX_LEGS

LUA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'Claude outputs', 'salamander_aseprite',
                   'build_salamanders.lua')


def parse(src):
    tabs = {}
    for m in re.finditer(r'local (\w+) = \{(.*?)\n\}', src, re.S):
        rows = re.findall(r'"([^"]*)"', m.group(2))
        if rows and all(len(r) == len(rows[0]) for r in rows): tabs[m.group(1)] = rows
    pals = {}
    for m in re.finditer(r'local (\w+_PAL) = \{(.*?)\n\}', src, re.S):
        p = {}
        for k, h, a in re.findall(r'\["(.)"\]\s*=\s*hex\("(#[0-9a-fA-F]{6})"(?:,\s*(\d+))?\)', m.group(2)):
            p[k] = (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), int(a) if a else 255)
        pals[m.group(1)] = p
    return tabs, pals


def g_of(rows):
    return {(x, y): c for y, r in enumerate(rows) for x, c in enumerate(r) if c not in '. '}


HB_LEGS = {
    'A': [(9, 19, "nlln"), (10, 19, "unllu"), (11, 18, "unllu"), (12, 18, "unlsu"), (13, 17, "BsnBc"),
          (9, 35, "nlln"), (10, 35, "unllu"), (11, 35, "unllu"), (12, 36, "snllu"), (13, 36, "cnsBB")],
    'B': [(9, 19, "nlln"), (10, 18, "unllu"), (11, 17, "unllu"), (12, 16, "unlsu"), (13, 15, "BsnBc"),
          (9, 35, "nlln"), (10, 35, "unllu"), (11, 36, "snllu"), (12, 37, "snllu"), (13, 38, "cnsBB")],
    'C': [(9, 19, "nlln"), (10, 19, "unllu"), (11, 19, "unllu"), (12, 19, "unlsu"), (13, 19, "BsnBc"),
          (9, 35, "nlln"), (10, 35, "unllu"), (11, 35, "unllu"), (12, 34, "snllu"), (13, 33, "cnsBB")],
}
MP_LEGS = {k: [(11, 15, "nln"), (11, 29, "nln")] + [(y, x - 2 if x < 24 else x, s) for (y, x, s) in v] for k, v in AX_LEGS.items()}

SPEC = {
    'fs_hellbender_move_48x14_4f.png': (48, 14, 'HB_PAL', 7, HB_LEGS,
        [('HB_TAIL_A', 'HB_TAIL_B', 'HB_TAIL_A', 'HB_TAIL_C', 'HB_TAIL_A', 'HB_TAIL_IDLE_B', 'HB_TAIL_A', 'HB_TAIL_IDLE_C'),
         ('HB_BODY',) * 8, ('HB_FOLDS',) * 8, 'LEGS', ('HB_HEAD_DETAILS',) * 8]),
    'fs_mudpuppy_move_40x16_4f.png': (40, 16, 'MP_PAL', 9, MP_LEGS,
        [('MP_TAIL_A', 'MP_TAIL_B', 'MP_TAIL_A', 'MP_TAIL_C', 'MP_TAIL_A', 'MP_TAIL_IDLE_B', 'MP_TAIL_A', 'MP_TAIL_IDLE_C'),
         ('MP_BODY',) * 8, ('MP_SPOTS',) * 8, 'LEGS',
         ('MP_GILLS_A', 'MP_GILLS_B', 'MP_GILLS_A', 'MP_GILLS_C', 'MP_GILLS_A', 'MP_GILLS_B', 'MP_GILLS_A', 'MP_GILLS_C'),
         ('MP_HEAD_DETAILS',) * 8]),
}

if __name__ == '__main__':
    from hd_paths import OUT as out
    tabs, pals = parse(open(LUA, encoding='utf-8').read())
    for name, (W, H, palk, ys, legs, layers) in SPEC.items():
        sh = Image.new('RGBA', (W * 4, H * 2), (0, 0, 0, 0))
        for fi in range(8):
            key = 'ABAC'[fi % 4] if fi < 4 else 'A'
            ls = []
            for L in layers:
                if L == 'LEGS': ls.append(grid(W, H, legs[key]))
                elif any(k in L[fi] for k in ('FOLDS', 'SPOTS', 'HEAD')): ls.append(lift(g_of(tabs[L[fi]]), ys))
                else: ls.append(thick(g_of(tabs[L[fi]]), ys))
            sh.alpha_composite(compose(W, H, pals[palk], ls), ((fi % 4) * W, (fi // 4) * H))
        sh.save(os.path.join(out, name)); print('built', name)
