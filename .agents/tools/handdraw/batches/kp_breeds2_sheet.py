"""validation sheet for kp_breeds2: body-only silhouettes, full silhouettes with fins, frames 0-3, native 1x / 2x, fin close-ups"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw
import kp_breeds2 as K
out = sys.argv[1]
NAMES = ['ryukin', 'ranchu', 'black_moor', 'oranda']
BG = (36, 52, 78, 255); INK = (230, 230, 230, 255); GOLD = (255, 220, 150, 255)
S = 5
frames = {n: [K.BREEDS[n](i) for i in range(4)] for n in NAMES}
parts = {}
for n in NAMES:
    d = {}; K.BREEDS[n](0, parts=d); parts[n] = d
def sil(mask, scale, fg=(14, 16, 22, 255), bg=(205, 208, 212, 255)):
    a = np.zeros(mask.shape + (4,), np.uint8); a[...] = bg; a[mask] = fg
    return Image.fromarray(a).resize((mask.shape[1] * scale, mask.shape[0] * scale), Image.NEAREST)
Wd = 1500; Hd = 2200
img = Image.new('RGBA', (Wd, Hd), BG); d = ImageDraw.Draw(img); y = 10
d.text((10, y), 'GOLDFISH BREEDS - round 2 (hand-drawn, 48x32, house style)  -  rows: ryukin / ranchu / black moor / oranda', fill=GOLD); y += 22
# 1+2: body-only and full silhouettes
d.text((10, y), '1. body-only silhouettes (4x)', fill=INK); d.text((760, y), '2. full anatomical silhouettes with all fins, frame 0 (4x)', fill=INK); y += 16
for i, n in enumerate(NAMES):
    t, b = K.SHAPES[n]; m = np.zeros((32, 48), bool)
    for x in t: m[t[x]:b[x] + 1, x] = True
    img.alpha_composite(sil(m, 4), (10 + (i % 2) * 200, y + (i // 2) * 136))
    full = np.array(frames[n][0])[:, :, 3] > 0
    img.alpha_composite(sil(full, 4), (760 + (i % 2) * 200, y + (i // 2) * 136))
y += 2 * 136 + 10
# 3: frames
d.text((10, y), '3. frames 0-3 (5x): frame 1 tail up + pectorals back, frame 2 = frame 0, frame 3 tail down + pectorals forward', fill=INK); y += 16
for n in NAMES:
    d.text((10, y), n, fill=GOLD)
    for k in range(4): img.alpha_composite(frames[n][k].resize((48 * S, 32 * S), Image.NEAREST), (10 + k * (48 * S + 8), y + 12))
    y += 32 * S + 18
# 4: native
d.text((10, y), '4. native 1x and 2x, frame 0', fill=INK); y += 16
for i, n in enumerate(NAMES):
    img.alpha_composite(frames[n][0], (10 + i * 56, y)); img.alpha_composite(frames[n][0].resize((96, 64), Image.NEAREST), (260 + i * 106, y))
y += 80
# 5: fin close-ups
d.text((10, y), '5. fin close-ups (8x): caudal / dorsal / pectoral / pelvic / anal, frame 0 colours', fill=INK); y += 16
for n in NAMES:
    d.text((10, y), n, fill=GOLD); x = 10; rowh = 0
    for k in ('caudal', 'dorsal', 'pectoral', 'pelvic', 'anal'):
        pts = parts[n].get(k)
        if not pts: continue
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        box = (max(0, min(xs) - 1), max(0, min(ys) - 1), min(48, max(xs) + 2), min(32, max(ys) + 2))
        crop = frames[n][0].crop(box); Z = 8 if k != 'caudal' else 6
        crop = crop.resize((crop.width * Z, crop.height * Z), Image.NEAREST)
        img.alpha_composite(crop, (x, y + 12)); d.text((x, y + 12 + crop.height + 2), k, fill=INK)
        x += crop.width + 14; rowh = max(rowh, crop.height)
    y += rowh + 34
img = img.crop((0, 0, Wd, y + 10)); img.convert('RGB').save(out); print(img.size)
