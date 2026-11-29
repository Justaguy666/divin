import sys; sys.path.insert(0, '.')
from PIL import Image, ImageDraw
import ryukin_r3 as O
R2 = Image.open('../../../../.agents/tools/handdraw/_out/art2/kp_ryukin_swim_48x32_4f.png').convert('RGBA')
WATER = (54, 92, 108, 255); INK = (20, 20, 24, 255); GREY = (150, 160, 170, 255)
def sil(im, col):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); a = im.load(); b = o.load()
    for y in range(im.height):
        for x in range(im.width):
            if a[x, y][3] > 0: b[x, y] = col
    return o
def body_only():
    o = Image.new('RGBA', (48, 32), (0, 0, 0, 0)); b = o.load()
    for p in O.body_px(): b[p] = INK
    return o
fr = [O.render(i) for i in range(4)]
S = 6; cw = 48 * S + 20
sheet = Image.new('RGBA', (cw * 4 + 20, 32 * S * 3 + 200), (236, 236, 232, 255)); d = ImageDraw.Draw(sheet)
def put(im, x, y, sc=S, bg=WATER):
    t = Image.new('RGBA', (48 * sc, 32 * sc), bg); t.alpha_composite(im.resize((48 * sc, 32 * sc), Image.NEAREST)); sheet.paste(t, (x, y))
y0 = 20
d.text((20, 4), '1 body-only silhouette', fill=INK); put(body_only(), 20, y0, bg=(236, 236, 232, 255))
d.text((20 + cw, 4), '2 full silhouette (fins grey)', fill=INK)
t = sil(fr[0], GREY); t.alpha_composite(body_only()); put(t, 20 + cw, y0, bg=(236, 236, 232, 255))
d.text((20 + 2 * cw, 4), '3 native 1x  (+2x)', fill=INK)
nb = Image.new('RGBA', (48 * S, 32 * S), WATER); nb.alpha_composite(fr[0], (20, 20)); nb.alpha_composite(fr[0].resize((96, 64), Image.NEAREST), (90, 20))
sheet.paste(nb, (20 + 2 * cw, y0))
d.text((20 + 3 * cw, 4), '6 before (r2)  /  after (r3), 4x', fill=INK)
cmp_ = Image.new('RGBA', (48 * S, 32 * S), WATER)
cmp_.alpha_composite(R2.crop((0, 0, 48, 32)).resize((144, 96), Image.NEAREST), (0, 0))
cmp_.alpha_composite(fr[0].resize((144, 96), Image.NEAREST), (144, 96))
sheet.paste(cmp_, (20 + 3 * cw, y0))
y1 = y0 + 32 * S + 24
d.text((20, y1 - 16), '4 enlarged 12x (frame 0)', fill=INK)
put(fr[0], 20, y1, sc=12)
d.text((20 + 2 * cw + 20, y1 - 16), '5 four frames (0 rest, 1 tail up / pect back, 2 = 0, 3 tail down / pect fwd)', fill=INK)
for i in range(4):
    put(fr[i], 40 + 2 * cw + (i % 2) * (cw - 6), y1 + (i // 2) * (32 * S + 6), sc=S - 1)
sheet.save('ryukin_r3_views.png')
# animated preview
big = [Image.new('RGBA', (48 * 8, 32 * 8), WATER) for _ in range(4)]
for b, f in zip(big, fr): b.alpha_composite(f.resize((384, 256), Image.NEAREST))
big[0].save('ryukin_r3_anim_8x.gif', save_all=True, append_images=big[1:], duration=180, loop=0, disposal=2)
print(sheet.size)
