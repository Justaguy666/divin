"""round-6 sheet: the 7 required views"""
from PIL import Image, ImageDraw
import butterfly_koi_r6 as O
W, H = O.W, O.H; WATER = (54, 92, 108, 255); PAPER = (236, 236, 232, 255); INK = (20, 20, 24, 255); GREY = (150, 160, 170, 255)
fr = [O.render(i) for i in range(4)]
prod = Image.open('../../../../.agents/tools/handdraw/_out/kp_butterfly_koi_swim_64x28_4f.png').convert('RGBA').crop((0, 0, 64, 28))
r5 = Image.open('../butterfly_koi_r5/butterfly_koi_r5_swim_64x28_4f.png').convert('RGBA').crop((0, 0, 64, 28))
def mask_img(pts, col):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for p in pts:
        if 0 <= p[0] < W and 0 <= p[1] < H: im.putpixel(p, col)
    return im
B = O.body_px(); v1 = mask_img(B, INK)
v2 = mask_img([(x, y) for y in range(H) for x in range(W) if fr[0].getpixel((x, y))[3]], GREY); v2.alpha_composite(v1)
def big(im, sc, bg, crop=None):
    if crop: im = im.crop(crop)
    t = Image.new('RGBA', (im.width * sc, im.height * sc), bg); t.alpha_composite(im.resize((im.width * sc, im.height * sc), Image.NEAREST)); return t
P = []
n1 = Image.new('RGBA', (W * 5, H * 5), WATER); n1.alpha_composite(fr[0], (14, 14)); n1.alpha_composite(fr[0].resize((W * 2, H * 2), Image.NEAREST), (W + 40, 14))
P.append([('1 body-only silhouette', big(v1, 5, PAPER)), ('2 full anatomy silhouette', big(v2, 5, PAPER)), ('4 native 1x (+2x)', n1)])
cmp_ = Image.new('RGBA', (W * 3 * 3 + 40, H * 3), PAPER)
for i, im in enumerate((prod, r5, fr[0])): cmp_.paste(big(im, 3, WATER), (i * (W * 3 + 20), 0))
P.append([('7 before / after: production | round 5 (2.2) | round 6, 3x', cmp_)])
P.append([('5 enlarged 12x', big(fr[0], 12, WATER))])
P.append([('3 fin close-ups 10x: tail', big(fr[0], 10, WATER, (0, 2, 27, 28))), ('pectoral + shoulder', big(fr[0], 10, WATER, (31, 15, 54, 28))),
          ('dorsal', big(fr[0], 10, WATER, (23, 2, 48, 13))), ('pelvic + anal', big(fr[0], 10, WATER, (21, 15, 41, 25)))])
strip = Image.new('RGBA', (W * 4 * 4 + 30, H * 4), PAPER)
for i, f in enumerate(fr): strip.paste(big(f, 4, WATER), (i * (W * 4 + 10), 0))
P.append([('6 four frames (0 rest, 1, 2 = 0, 3), 4x', strip)])
Wt = max(sum(p.width + 20 for _, p in r) for r in P) + 20; Ht = sum(max(p.height for _, p in r) + 30 for r in P) + 10
sheet = Image.new('RGBA', (Wt, Ht), PAPER); d = ImageDraw.Draw(sheet); y = 10
for r in P:
    x = 20
    for t, p in r: d.text((x, y), t, fill=INK); sheet.paste(p, (x, y + 16)); x += p.width + 20
    y += max(p.height for _, p in r) + 30
sheet.save('butterfly_koi_r6_sheet.png')
bb = [big(f, 8, WATER) for f in fr]; bb[0].save('butterfly_koi_r6_anim_8x.gif', save_all=True, append_images=bb[1:], duration=180, loop=0, disposal=2)
print(sheet.size)
