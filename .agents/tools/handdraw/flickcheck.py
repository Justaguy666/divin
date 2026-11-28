#!/usr/bin/env python3
# Khoi 27 Nov 2026: fin rays / spots must not jump between frames. Prints, per sheet, the share of inner fin pixels
# (fin in both frames, 4 neighbours fin too) whose colour changes frame to frame. usage: flickcheck.py <sheets...>
"""interior fin flicker: fin pixels (translucent) whose 4 neighbours are fin in both frames - share whose colour changes"""
import sys, re, numpy as np
from PIL import Image
def flick(p):
    w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', p).groups())
    a = np.array(Image.open(p).convert('RGBA')).astype(int); rows = a.shape[0] // h
    tot = ch = 0
    for r in range(rows):
        fr = [a[r*h:(r+1)*h, c*w:(c+1)*w] for c in range(4)]
        for i in range(4):
            A, B = fr[i], fr[(i + 1) % 4]
            fa = (A[..., 3] > 0) & (A[..., 3] < 250); fb = (B[..., 3] > 0) & (B[..., 3] < 250)
            m = fa & fb
            core = m.copy()
            for dy, dx in ((0,1),(0,-1),(1,0),(-1,0)):
                core &= np.roll(np.roll(m, dy, 0), dx, 1)
            tot += core.sum(); ch += (core & (np.abs(A[..., :3] - B[..., :3]).sum(-1) > 24)).sum()
    return ch / max(1, tot)

if __name__ == '__main__':
    for p in sys.argv[1:]: print('%.3f %s' % (flick(p), p.split('/')[-1]))
