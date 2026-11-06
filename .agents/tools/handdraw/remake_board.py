"""Preview tiles for remake reviews: old | new | reference, each on its own biome water band colour.
import: tile(new, old, ref, S), board(rows, out)."""
import re,sys,glob,math,numpy as np
from PIL import Image, ImageDraw
from skimage import color
def lchc(L,C,h): return tuple(int(max(0,min(255,v*255))) for v in color.lab2rgb(np.array([[[L,C*math.cos(math.radians(h)),C*math.sin(math.radians(h))]]]))[0,0])
BG={'ms':lchc(33,26,129),'cs':lchc(49,21,-176),'fs':lchc(53,37,146),'bw':lchc(36,34,62),'pf':lchc(51,32,167),'ac':lchc(41,28,-102)}
def tile(f,old=None,ref=None,S=6):
    n=f.split('/')[-1]; b=n[:2]; m=re.search(r'_(\d+)x(\d+)_4f',n); w,h=int(m[1]),int(m[2])
    parts=[]
    for src,bg in ((old,BG[b]),(f,BG[b]),(ref,BG[ref.split('/')[-1][:2]] if ref else None)):
        if not src: continue
        mm=re.search(r'_(\d+)x(\d+)_4f',src); ww,hh=int(mm[1]),int(mm[2])
        im=Image.open(src).convert('RGBA').crop((0,0,ww,hh)); c=Image.new('RGBA',(ww+2,hh+2),bg+(255,)); c.alpha_composite(im,(1,1)); parts.append(c.resize(((ww+2)*S,(hh+2)*S),Image.NEAREST).convert('RGB'))
    W=sum(p.width for p in parts)+8*len(parts); H=max(p.height for p in parts)+14
    T=Image.new('RGB',(W,H),(30,30,34)); x=0
    for p in parts: T.paste(p,(x,14)); x+=p.width+8
    ImageDraw.Draw(T).text((2,1),n[:-4]+'   (old | new | ref)',fill=(230,230,230)); return T
def board(rows,out):
    W=max(t.width for t in rows); H=sum(t.height+6 for t in rows); B=Image.new('RGB',(W,H),(30,30,34)); y=0
    for t in rows: B.paste(t,(0,y)); y+=t.height+6
    B.save(out); print(out,B.size)
