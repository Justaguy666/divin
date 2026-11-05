"""Sheet checks for one species module: size equals the installed sheet, rows, floor contact (move sheets),
static body (opaque pixels shared by all 4 frames must not change), motion per row.
usage: python checks.py <biome> <module>"""
import sys, os, re, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from hd_paths import CRE, OUT
biome, mod = sys.argv[1], sys.argv[2]
bad = 0
for n in sorted(importlib.import_module(mod).SPECIES):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', n).groups())
    p = os.path.join(OUT, n); a = np.array(Image.open(p).convert('RGBA')).astype(float)
    inst = os.path.join(CRE, biome, n)
    size_ok = (not os.path.exists(inst)) or Image.open(p).size == Image.open(inst).size
    rows = a.shape[0] // h; low = []; info = []
    for r in range(rows):
        fr = [a[r * h:(r + 1) * h, c * w:(c + 1) * w] for c in range(4)]
        if '_move_' in n: low += [np.where(f[..., 3].max(1) > 0)[0].max() == h - 1 for f in fr]
        m = np.all([f[..., 3] == 255 for f in fr], 0)
        info.append((sum(int((fr[i][m] != fr[0][m]).any(-1).sum()) for i in range(1, 4)),
                     sum(int((fr[i] != fr[0]).any(-1).sum()) for i in range(1, 4))))
    ok = size_ok and all(low) and all(mv > 0 for _, mv in info)
    bad += not ok
    print(f"{n:44s} size {'ok' if size_ok else 'BAD'} rows {rows} floor {'ok' if all(low) else 'BAD'} "
          f"(body-changed, moving) per row {info} {'' if ok else '<-- check'}")
print('problems:', bad)
