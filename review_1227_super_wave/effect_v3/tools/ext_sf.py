"""super_finisher_sheet.png(3배, 168x120 칸) -> 192x160 몸 장 body_sf/"""
import numpy as np, os
from PIL import Image
S=np.array(Image.open('C:/GameDev/BeltScrollGame-art-assets/review_1227_super_wave/super_finisher_sheet.png').convert('RGB'))[1::3,1::3];bg=S[60,5].copy();os.makedirs('body_sf',exist_ok=True)
cell=lambda k:S[k//4*120:k//4*120+120,k%4*168:k%4*168+168]
H='C:/GameDev/BeltScrollGame/art_preview/hero_v2/';best=[]
for k in (9,10,11):
    c=cell(k).astype(int);b=None
    for m in ('super_finisher_se','command_wave_se','dash_attack_se','idle_se'):
        for q in range(12):
            p=f'{H}{m}/f{q:02d}.png'
            if not os.path.exists(p): continue
            o=np.array(Image.open(p).convert('RGBA'))
            for oy in range(28,46):
                for ox in range(14,25):
                    w=o[oy:min(160,oy+120),ox:ox+168];a=w[...,3]>0;a[:9]=0
                    e=np.abs(w[a][:,:3].astype(int)-c[:w.shape[0]][a]).mean()
                    if b is None or e<b[0]: b=(round(float(e),2),m,q,ox,oy)
    print(k,b);best.append(b)
_,_,_,ox,oy=min(best)
for k in range(12):
    c=cell(k).astype(int);sh=(c[...,1]>c[...,0]+8)&(c[...,1]>c[...,2]+8);f=sh.copy();f[:7]|=True
    a=np.zeros((160,192,4),np.uint8);h=min(120,160-oy);q=np.dstack([c,np.where(f,0,255)]).astype(np.uint8);q[f]=0;a[oy:oy+h,ox:ox+168]=q[:h];Image.fromarray(a).save(f'body_sf/f{k:02d}.png')
    A=a[...,3]>0;xs=np.where(A.any(0))[0];print(k,'앞끝',xs.max()-96,'뒤끝',xs.min()-96,'바닥',np.where(A.any(1))[0].max()-148)
