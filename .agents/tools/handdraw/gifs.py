"""Review GIFs for one species module on the biome's real background and floor.
usage: python gifs.py <biome> <prefix> <module>   e.g. python gifs.py clear_spring cs sp_e
Writes <module>_old_vs_new.gif/.png, <module>_tank.gif and one close-up gif per species into hd_paths.PREV."""
import sys, os, re, math, importlib, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from hd_paths import CRE, ENV, OUT, PREV
biome, pre, mod = sys.argv[1], sys.argv[2], sys.argv[3]
L = lambda p: Image.open(p).convert('RGBA')
E = os.path.join(ENV, biome)
bg = Image.new('RGBA', (640, 360), (0, 0, 0, 255))
for n in ['far', 'mid', 'near']:
    bg.alpha_composite(L(os.path.join(E, 'background', n, f'{pre}_bg_{n}.png')).crop((0, 0, 640, 360)))
at = L(os.path.join(E, 'tiles', 'ground', f'{pre}_substrate_atlas.png'))
tile = lambda c, r: at.crop((c * 32, r * 32, c * 32 + 32, r * 32 + 32))
FLOOR = 296
for x in range(0, 640, 32):
    bg.alpha_composite(tile(1, 0), (x, FLOOR - 18)); bg.alpha_composite(tile(1, 1), (x, FLOOR + 14)); bg.alpha_composite(tile(1, 2), (x, FLOOR + 46))


def frames(path):
    n = os.path.basename(path); w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', n).groups())
    im = L(path)
    return [im.crop((c * w, 0, c * w + w, h)) for c in range(4)], w, h


names = sorted(importlib.import_module(mod).SPECIES)
rows = []
for n in names:
    new, w, h = frames(os.path.join(OUT, n))
    oldp = os.path.join(CRE, biome, n)
    old = frames(oldp)[0] if os.path.exists(oldp) else new
    rows.append((n, old, new, w, h))
S = 4; CW = max(r[3] for r in rows) + 8; H = sum(r[4] + 6 for r in rows) + 12
gif = []
for k in range(4):
    c = bg.crop((40, 60, 40 + CW * 2 + 70, 60 + H)).copy(); d = ImageDraw.Draw(c)
    y = 12
    for n, old, new, w, h in rows:
        c.alpha_composite(old[k], (4, y)); c.alpha_composite(new[k], (CW + 70, y))
        d.text((CW + 8, y + h // 2 - 5), n[len(pre) + 1:len(pre) + 11], fill=(15, 35, 45, 255)); y += h + 6
    gif.append(c.resize((c.width * S, c.height * S), Image.NEAREST))
gif[0].save(os.path.join(PREV, mod + '_old_vs_new.gif'), save_all=True, append_images=gif[1:], duration=120, loop=0, disposal=2)
gif[0].convert('RGB').save(os.path.join(PREV, mod + '_old_vs_new.png'))
for n, old, new, w, h in rows:
    g = []
    for k in range(4):
        c = bg.crop((200, 120, 200 + w + 8, 120 + h + 8)).copy(); c.alpha_composite(new[k], (4, 4))
        g.append(c.resize((c.width * 8, c.height * 8), Image.NEAREST))
    g[0].save(os.path.join(PREV, n.replace('_4f.png', '.gif')), save_all=True, append_images=g[1:], duration=120, loop=0, disposal=2)
random.seed(4); actors = []
for i, (n, old, new, w, h) in enumerate(rows):
    crawl = '_move_' in n
    actors.append((new, w, h, crawl, random.randint(20, 560), FLOOR - h + 6 if crawl else 50 + (i * 23) % 200,
                   (0.6 if crawl else 1.6) * random.choice([-1, 1]), i))
scene = []
for t in range(48):
    c = bg.copy()
    for new, w, h, crawl, x0, y, sp, i in actors:
        x = (x0 + sp * t) % 700 - 40; fr = new[t % 4]
        if sp < 0: fr = fr.transpose(Image.FLIP_LEFT_RIGHT)                    # left = runtime flip_h
        if not crawl:
            ang = 8 * math.sin(t / 7 + i)                                          # pitch = runtime rotation
            fr = fr.rotate(ang if sp < 0 else -ang, resample=Image.NEAREST, expand=True); y2 = y + 4 * math.sin(t / 7 + i)
        else: y2 = y
        c.alpha_composite(fr, (int(x), int(y2)))
    scene.append(c.crop((0, 0, 640, 340)).resize((1280, 680), Image.NEAREST))
scene[0].save(os.path.join(PREV, mod + '_tank.gif'), save_all=True, append_images=scene[1:], duration=120, loop=0, disposal=2)
print('previews ->', PREV)
