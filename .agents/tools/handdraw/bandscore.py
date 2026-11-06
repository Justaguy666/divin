"""Banding metric: mean number of big vertical colour steps (Lab dE > T) inside the body per column (outline rows skipped)."""
import sys, re, glob, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props_tone import to_lab

def score(path, T=7.0):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', path).groups())
    im = np.array(Image.open(path).convert('RGBA')).astype(float)[:h, :w]
    lab = to_lab(im[..., :3]); a = im[..., 3]
    steps = []; cols = 0
    for x in range(w):
        ys = np.where(a[:, x] > 200)[0]
        if len(ys) < 10: continue
        ys = ys[2:-2]
        d = np.sqrt(((lab[ys[1:], x] - lab[ys[:-1], x]) ** 2).sum(-1))
        steps.append((d > T).sum()); cols += 1
    return float(np.mean(steps)) if steps else 0.0

if __name__ == '__main__':
    for p in sys.argv[1:]:
        for f in sorted(glob.glob(p)):
            if '_swim_' in f: print(f'{score(f):5.2f}  {os.path.basename(f)}')
