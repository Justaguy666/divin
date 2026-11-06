"""all 4 frames of each sheet on its biome water colour: frames_board.py out.png S file..."""
import sys, re
from PIL import Image, ImageDraw
from remake_board import BG
out, S = sys.argv[1], int(sys.argv[2]); files = sys.argv[3:]
rows = []
for f in files:
    n = f.split('/')[-1]; w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', n).groups())
    im = Image.open(f).convert('RGBA'); bg = BG[n[:2]]
    t = Image.new('RGBA', (4 * (w + 3) + 2, h + 2), bg + (255,))
    for i in range(4): t.alpha_composite(im.crop((i * w, 0, i * w + w, h)), (1 + i * (w + 3), 1))
    t = t.resize((t.width * S, t.height * S), Image.NEAREST)
    T = Image.new('RGB', (t.width, t.height + 12), (30, 30, 34)); T.paste(t, (0, 12)); ImageDraw.Draw(T).text((2, 0), n[:-4], fill=(230, 230, 230))
    rows.append(T)
W = max(r.width for r in rows); H = sum(r.height + 4 for r in rows)
B = Image.new('RGB', (W, H), (30, 30, 34)); y = 0
for r in rows: B.paste(r, (0, y)); y += r.height + 4
B.save(out); print(out, B.size)
