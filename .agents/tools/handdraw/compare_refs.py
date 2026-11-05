"""Board: one frame of every species in a module on the biome water, under pf/bw/ac exemplars on their own water.
usage: python compare_refs.py <biome> <prefix> <module>"""
import sys, os, re, importlib, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from hd_paths import CRE, ENV, OUT, PREV
biome, pre, mod = sys.argv[1], sys.argv[2], sys.argv[3]
REF = {'planted_freshwater': ('pf', ['boesemani_rainbow', 'zebra_danio', 'dwarf_gourami', 'scarlet_badis', 'german_blue_ram', 'neon_tetra']),
       'blackwater': ('bw', ['discus', 'diamond_tetra', 'marbled_hatchetfish', 'clown_pleco', 'festivum', 'eartheater']),
       'ancient_cold_lake': ('ac', ['frolikha_char', 'ohrid_spirlin', 'lenok', 'yellowfin_sculpin', 'taimen', 'longfin_sculpin'])}
def bg(b, p):
    im = Image.new('RGBA', (640, 360))
    for n in ['far', 'mid', 'near']:
        im.alpha_composite(Image.open(os.path.join(ENV, b, 'background', n, f'{p}_bg_{n}.png')).convert('RGBA').crop((0, 0, 640, 360)))
    return im
def f0(p):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', os.path.basename(p)).groups()); return Image.open(p).convert('RGBA').crop((0, 0, w, h))
def strip(B, ims, S=6):
    tiles = []
    for i in ims:
        t = B.crop((200, 140, 200 + i.width + 6, 140 + i.height + 6)).copy(); t.alpha_composite(i, (3, 3)); tiles.append(t)
    W = sum(t.width + 3 for t in tiles); H = max(t.height for t in tiles)
    c = Image.new('RGBA', (W, H), (30, 30, 34, 255)); x = 0
    for t in tiles: c.alpha_composite(t, (x, 0)); x += t.width + 3
    return c.resize((c.width * S, c.height * S), Image.NEAREST).convert('RGB')
parts = []
for b, (p, names) in REF.items():
    parts.append((b, strip(bg(b, p), [f0(glob.glob(os.path.join(CRE, b, f'{p}_{n}_*_4f.png'))[0]) for n in names])))
mine = [f0(os.path.join(OUT, n)) for n in sorted(importlib.import_module(mod).SPECIES)]
parts.append((biome + ' (new)', strip(bg(biome, pre), mine)))
W = max(p.width for _, p in parts); H = sum(p.height + 30 for _, p in parts)
out = Image.new('RGB', (W, H), (30, 30, 34)); d = ImageDraw.Draw(out); y = 0
for t, p in parts: d.text((6, y + 8), t, fill=(240, 240, 240)); out.paste(p, (0, y + 30)); y += p.height + 30
out.save(os.path.join(PREV, mod + '_vs_pf_bw_ac.png')); print('board ->', PREV)
