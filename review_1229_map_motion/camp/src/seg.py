import numpy as np
from PIL import Image
from scipy import ndimage as N
a=np.array(Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/stage2/s2_camp_slope_bg.png').convert('RGB')).astype(int); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]; E8=np.ones((3,3)); E4=None
u,inv=np.unique(a.reshape(-1,3),axis=0,return_inverse=True); inv=inv.reshape(H,W)
if __name__=='__main__':
    for nm,b in(('숲',(slice(0,60),slice(160,190))),('숲2',(slice(0,60),slice(64,130))),('하늘',(slice(0,20),slice(390,520))),('골짜기',(slice(80,140),slice(415,450))),('바위',(slice(60,110),slice(200,260)))):
        k,c=np.unique(inv[b],return_counts=True); o=np.argsort(-c)[:9]; print(nm,[(tuple(int(v) for v in u[k[i]]),int(c[i])) for i in o])
    red=(a[...,0]>70)&(a[...,1]<45)&(a[...,2]<50); l,n=N.label(N.binary_dilation(red,E8)); 
    for i,s in enumerate(N.find_objects(l),1):
        z=int((red&(l==i)).sum())
        if z>25: print('붉은 천',i,z,'x',s[1].start,s[1].stop,'y',s[0].start,s[0].stop)
