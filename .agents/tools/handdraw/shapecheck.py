"""Body proportions of swim sheets: body length / depth, length / depth ratio, deepest point, canvas fill, fin / body area,
height profile tail -> head. usage: python shapecheck.py <sheets..> (compare with the bw / pf / ac sheets)."""
import re,glob,os,sys,numpy as np
from PIL import Image
def prof(f):
    m=re.search(r'_(\d+)x(\d+)_4f',f); w,h=int(m[1]),int(m[2]); a=np.array(Image.open(f).convert('RGBA'))[:h,:w,3]
    body=a>=250; cols=[x for x in range(w) if body[:,x].sum()>=2]
    x0,x1=min(cols),max(cols); L=x1-x0+1
    hs=np.array([body[:,x].sum() for x in range(x0,x1+1)]); H=hs.max()
    tops=np.array([np.where(body[:,x])[0].min() if body[:,x].any() else 0 for x in range(x0,x1+1)])
    bots=np.array([np.where(body[:,x])[0].max() if body[:,x].any() else 0 for x in range(x0,x1+1)])
    xm=(np.argmax(hs))/L
    # height profile sampled at 10 points (tail->head)
    samp=[hs[min(L-1,int(i*(L-1)/9))]/H for i in range(10)]
    # top contour run lengths (staircase)
    runs=[];r=1
    for i in range(1,L):
        if tops[i]==tops[i-1]: r+=1
        else: runs.append(r); r=1
    runs.append(r)
    fins=((a>0)&(a<250)).sum(); bodyn=body.sum()
    return dict(L=L,H=H,ar=L/H,xm=xm,samp=samp,fill=L/w,runs=runs,finratio=fins/bodyn,canvas=(w,h))
if __name__=='__main__':
    for f in sys.argv[1:]:
        p=prof(f); print('%-30s L%2d H%2d L/H %.2f maxdepth@%.2f fill %.2f fin/body %.2f prof %s'%(os.path.basename(f)[:30],p['L'],p['H'],p['ar'],p['xm'],p['fill'],p['finratio'],' '.join('%.1f'%v for v in p['samp'])))
