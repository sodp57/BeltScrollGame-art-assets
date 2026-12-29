import glob,os
import numpy as np
from PIL import Image,ImageDraw
R=[]
for s in('main','stage2','stage3','stage4','stage5','stage6'):
    for b in sorted((glob.glob(f'{s}/*_big.png')+glob.glob(f'c/{s}/*_big.png')),key=os.path.getmtime):
        k=os.path.basename(b)[:-8]; D=os.path.dirname(b); F=sorted(glob.glob(f'{D}/{k}_??.png'));
        if D==s and os.path.exists(f'c/{s}/{k}_59.png'): continue
        if len(F)<60: print('부족',s,k,len(F)); continue
        A=np.stack([np.array(Image.open(f).convert('RGB')) for f in F]).astype(int); rng=(A.max(0)-A.min(0)).max(2); m=rng>24
        m[:, :][0:44]=0 if False else m[0:44]
        sh=np.abs(np.diff(A,axis=0)).max(3)>24
        R.append((s,k,A[0].astype(np.uint8),m)); top=m[34:120]; print(s,k,'위쪽(34~120줄) 움직인 픽셀 %.1f%%'%(100*top.mean()),'매 장 평균 %.2f%%'%(100*sh[:,34:120].mean()))
c=6; W,H=384,216; S=Image.new('RGB',(c*W,-(-len(R)//c)*H)); 
for i,(s,k,a,m) in enumerate(R):
    o=a.copy(); o[m]=(o[m]*.35+np.array((255,40,200))*.65).astype(np.uint8); t=Image.fromarray(o); ImageDraw.Draw(t).text((90,2),f'{s} {k}',fill='yellow'); S.paste(t,(i%c*W,i//c*H))
n=5; S.crop((0,0,c*W,n*H)).save('m1.png'); S.crop((0,n*H,c*W,S.height)).save('m2.png'); print(len(R),S.size)
