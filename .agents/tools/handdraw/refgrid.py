"""Print a sprite frame as a symbol grid (one symbol per colour, most common first) with each colour's L / a / b and count.
usage: python refgrid.py <sheet.png> [frame]. The pixel-level tool used to study bw / pf / ac (Nov 2026)."""
import re,sys,numpy as np
from PIL import Image
from skimage import color
from collections import Counter
def grid(f,frame=0):
    m=re.search(r'_(\d+)x(\d+)_4f',f); w,h=int(m[1]),int(m[2])
    im=np.array(Image.open(f).convert('RGBA'))[:h,frame*w:frame*w+w]
    cols=Counter(tuple(p) for row in im for p in row if p[3]>0)
    pal=[c for c,_ in cols.most_common()]
    sym='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-+=[]{}<>?/|~'
    idx={c:sym[i] if i<len(sym) else '?' for i,c in enumerate(pal)}
    ys=[y for y in range(h) if any(im[y,x,3]>0 for x in range(w))]; xs=[x for x in range(w) if any(im[y,x,3]>0 for y in range(h))]
    print(f.split('/')[-1], 'colours',len(pal))
    for y in range(min(ys),max(ys)+1):
        print('%2d '%y+''.join(idx[tuple(im[y,x])] if im[y,x,3]>0 else '.' for x in range(min(xs),max(xs)+1)))
    for i,c in enumerate(pal[:40]):
        L,a,b=color.rgb2lab(np.array([[[c[0]/255,c[1]/255,c[2]/255]]]))[0,0]
        print('  %s #%02x%02x%02x a%3d  L%3.0f a%+4.0f b%+4.0f  n=%d'%(sym[i],c[0],c[1],c[2],c[3],L,a,b,cols[c]))
if __name__=='__main__': grid(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 0)
