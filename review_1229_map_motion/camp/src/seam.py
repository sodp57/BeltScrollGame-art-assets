import numpy as np
from PIL import Image
from scipy import ndimage as N
A=np.stack([np.array(Image.open(f'wr/{k:03d}.png').convert('RGB')).astype(np.int16) for k in range(440)])[:,34:175].sum(3); G=A-A.min(0)
ok=(A.max(0)-A.min(0)>15); ok&=N.uniform_filter(ok.astype(float),5)>.95
def thin(g,ok):
    o=0
    for w in(1,2):
        p,b,c=g[:,:-w-1],g[:,1:-w],g[:,w+1:]; q=ok[:,:-w-1]&ok[:,1:-w]&ok[:,w+1:]
        for s in(1,-1): o+=int(N.binary_opening(((p-b)*s>12)&((c-b)*s>12)&(np.abs(p-c)<=6)&q,np.ones((5,1))).any(0).sum())
    return o
v=[thin(g,ok) for g in G]; hit=0
rng=np.random.default_rng(0)
for k in range(0,440,20):                                       # 일부러 안개 한 줄을 지움
    g=G[k].copy(); s=[(N.binary_opening((g[:,x-1:x+2]>15).all(1)[:,None]&ok[:,[x]],np.ones((5,1))).sum(),x) for x in range(2,g.shape[1]-2)]; n,x=max(s); g[:,x]=0; hit+=thin(g,ok)>v[k]
print('안개 자리 픽셀',int(ok.sum()),'틈 있는 장',sum(x>0 for x in v),[(i,x) for i,x in enumerate(v) if x][:8],'| 일부러 낸 틈 검출',hit,'/ 22')
from collections import Counter
C=Counter()
for k in [i for i,x in enumerate(v) if x]:
    g=G[k]
    for w in(1,2):
        p,b,c=g[:,:-w-1],g[:,1:-w],g[:,w+1:]; q=ok[:,:-w-1]&ok[:,1:-w]&ok[:,w+1:]
        for s in(1,-1):
            for x in np.nonzero(N.binary_opening(((p-b)*s>12)&((c-b)*s>12)&(np.abs(p-c)<=6)&q,np.ones((5,1))).any(0))[0]: C[int(x)+1]+=1
print('걸린 x 자리와 횟수',C.most_common(12))
