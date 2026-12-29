import numpy as np,sys
from PIL import Image
from scipy import ndimage as N
from masks import FAR
D='C:/temp/bsg_map/art_preview/maps/stage2/ridge_layers/'
def thin(g,ok):
    o=0
    for w in(1,2):
        p,b,c=g[:,:-w-1],g[:,1:-w],g[:,w+1:]; q=ok[:,:-w-1]&ok[:,1:-w]&ok[:,w+1:]
        for s in(1,-1): o+=int(N.binary_opening(((p-b)*s>7)&((c-b)*s>7)&(np.abs(p-c)<=4)&q,np.ones((5,1))).any(0).sum())
    return o
E_=np.ones((3,3))
for n,ox,oy,part in(('wb',48,116.0,'숲'),('wa',0,390.0,'땅')):
    A=np.stack([np.array(Image.open(f'{n}/{k:03d}.png').convert('RGB')).astype(np.int16) for k in range(440)])[:,34:225].sum(3); G=A-A.min(0)
    Y=((np.arange(34,225)*3+1+oy-102)//3).astype(int).clip(0,328); X=((np.arange(384)*3+1+ox)//3).astype(int); F=(N.binary_erosion(FAR,E_) if part=='숲' else (np.add.outer(np.arange(329),0*np.arange(768))>240))[Y][:,X]
    ok=(A.max(0)-A.min(0)>8)&F; ok&=N.uniform_filter(ok.astype(float),5)>.9
    v=[thin(g,ok) for g in G]; hit=t=0
    for k in range(0,440,20):
        g=G[k].copy(); s=[((((g[:,x-1:x+2]>9).all(1))&ok[:,x]).sum(),x) for x in range(2,382)]; c,x=max(s)
        if c>=8: t+=1; g[:,x]=0; hit+=thin(g,ok)>v[k]
    for k in [i for i,x in enumerate(v) if x]:
        g=G[k]
        for w in(1,2):
            p,b,c=g[:,:-w-1],g[:,1:-w],g[:,w+1:]; q=ok[:,:-w-1]&ok[:,1:-w]&ok[:,w+1:]
            for s in(1,-1):
                m=N.binary_opening(((p-b)*s>7)&((c-b)*s>7)&(np.abs(p-c)<=4)&q,np.ones((5,1)))
                if m.any(): ys,xs=np.nonzero(m); print('  ',k,'x',xs.min()+1,xs.max()+1,'y',ys.min()+34,ys.max()+34,'폭',w,'밝은 줄' if s<0 else '어두운 줄',g[ys[0],xs[0]-1:xs[0]+5])
    print(n,part,'검사 픽셀',int(ok.sum()),'틈 있는 장',sum(x>0 for x in v),[(i,x) for i,x in enumerate(v) if x][:6],'| 일부러 낸 틈',hit,'/',t)
