"""views_g.py <dir> <module> <production sprite> - the 5 required views (+ before/after) for any size of sprite."""
import sys, os, importlib
from PIL import Image, ImageDraw
d, mod, prod = sys.argv[1], sys.argv[2], sys.argv[3]
os.chdir(d); sys.path.insert(0, '.'); O = importlib.import_module(mod); W, H = O.W, O.H
P = Image.open(prod).convert('RGBA'); P = P.crop((0, 0, P.width // 4, P.height))
WATER = (54, 92, 108, 255); INK = (20, 20, 24, 255); GREY = (150, 160, 170, 255); PAPER = (236, 236, 232, 255)
fr = [O.render(i) for i in range(4)]
def sil(im, col):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0))
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y))[3]: o.putpixel((x, y), col)
    return o
bo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
for p in O.body_px():
    if 0 <= p[0] < W and 0 <= p[1] < H: bo.putpixel(p, INK)
S = 6; cw = W * S + 20; ch = H * S
sheet = Image.new('RGBA', (cw * 4 + 20, ch * 3 + 140), PAPER); dr = ImageDraw.Draw(sheet)
def put(im, x, y, sc=S, bg=WATER, w=None, h=None):
    t = Image.new('RGBA', (W * sc, H * sc), bg); t.alpha_composite(im.resize((im.width * sc, im.height * sc), Image.NEAREST)); sheet.paste(t, (x, y))
y0 = 20
dr.text((20, 4), '1 body-only silhouette', fill=INK); put(bo, 20, y0, bg=PAPER)
f2 = sil(fr[0], GREY); f2.alpha_composite(bo); dr.text((20 + cw, 4), '2 full silhouette (fins grey)', fill=INK); put(f2, 20 + cw, y0, bg=PAPER)
nb = Image.new('RGBA', (W * S, ch), WATER); nb.alpha_composite(fr[0], (16, 16)); nb.alpha_composite(fr[0].resize((W * 2, H * 2), Image.NEAREST), (W + 40, 16))
dr.text((20 + 2 * cw, 4), '3 native 1x (+2x)', fill=INK); sheet.paste(nb, (20 + 2 * cw, y0))
cm = Image.new('RGBA', (W * S, ch), WATER); cm.alpha_composite(P.resize((P.width * 3, P.height * 3), Image.NEAREST), (0, 0))
cm.alpha_composite(fr[0].resize((W * 3, H * 3), Image.NEAREST), (W * S - W * 3, ch - H * 3))
dr.text((20 + 3 * cw, 4), '6 before (production) / after (r3), 3x', fill=INK); sheet.paste(cm, (20 + 3 * cw, y0))
y1 = y0 + ch + 24
dr.text((20, y1 - 16), '4 enlarged 12x (frame 0)', fill=INK); put(fr[0], 20, y1, sc=12)
dr.text((40 + 2 * cw, y1 - 16), '5 four frames (0 rest, 1 tail up / pect back, 2 = 0, 3 tail down / pect fwd)', fill=INK)
for i in range(4): put(fr[i], 40 + 2 * cw + (i % 2) * (W * 5 + 12), y1 + (i // 2) * (H * 5 + 8), sc=5)
sheet = sheet.crop((0, 0, sheet.width, max(y1 + H * 12, y1 + 2 * (H * 5 + 8)) + 20))
sheet.save(mod + '_views.png')
big = []
for f in fr:
    b = Image.new('RGBA', (W * 8, H * 8), WATER); b.alpha_composite(f.resize((W * 8, H * 8), Image.NEAREST)); big.append(b)
big[0].save(mod + '_anim_8x.gif', save_all=True, append_images=big[1:], duration=180, loop=0, disposal=2); print('views ok')
