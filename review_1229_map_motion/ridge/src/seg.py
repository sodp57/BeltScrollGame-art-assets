import numpy as np
from PIL import Image
from scipy import ndimage as N
a=np.array(Image.open('C:/temp/bsg_map/art_preview/maps/stage2/s2_tier_thornback_ridge_bg.png').convert('RGB')).astype(int); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]; E8=np.ones((3,3))
u,inv=np.unique(a.reshape(-1,3),axis=0,return_inverse=True); inv=inv.reshape(H,W)
if __name__=='__main__':
    print(len(u))
    for nm,b in(('위',(slice(0,25),slice(130,170))),('중',(slice(45,80),slice(290,330))),('아래',(slice(100,125),slice(320,345))),('나무먼',(slice(60,120),slice(372,384))),('왼',(slice(60,100),slice(75,95))),('오른',(slice(100,130),slice(560,590)))):
        k,c=np.unique(inv[b],return_counts=True); o=np.argsort(-c)[:12]; print(nm,[(tuple(int(v) for v in u[k[i]]),int(c[i])) for i in o])
