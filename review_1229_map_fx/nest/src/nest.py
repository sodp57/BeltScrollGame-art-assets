"""거미 둥지 뒷벽 거미줄 흔들림 시안(12/30, 생성 0). usage: python nest.py <출력 폴더> [1|2 = 흔들림 px]
배경 그림에서 뒷벽의 큰 거미줄 둘의 줄만 떼어, 바위에 붙은 끝은 두고 가운데만 1px 흔든다. 바닥 거미줄은 여왕의 바닥 그물과 비슷해 두고, 고치도 두고 그 뒤에 그린다."""
import sys,os,math
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
BG='C:/GameDev/BeltScrollGame/art_preview/maps/stage2/s2_nest_deep_bg.png'; FPS,SEC=8,16; N=FPS*SEC
# 영역 = 줄을 찾는 곳, 붙은 곳 = 안 움직이는 점·선(원본 px)
WEB=[dict(poly=[(155,118),(190,92),(222,52),(238,42),(248,58),(255,73),(254,92),(246,112),(228,129),(213,139),(197,142),(177,137)],
          pin=[[(157,122)]*2,[(238,44)]*2,[(246,56),(255,73),(256,92),(248,115),(228,130),(213,140),(197,142),(177,137)]],amp=1.45,ph=0.),
     dict(poly=[(271,50),(290,68),(305,80),(345,86),(357,66),(362,92),(342,117),(330,127),(312,141),(283,135),(274,128),(274,88)],
          pin=[[(271,53)]*2,[(274,88),(272,131),(283,133),(300,142),(315,140),(330,127),(342,117),(357,97),(364,67)]],amp=1.45,ph=2.1)]
def layers():
    a=np.array(Image.open(BG).convert('RGB')); lum=a.astype(float)@[.3,.59,.11]; op=nd.grey_opening(lum,(3,3)); g=a.astype(int)
    thin=(lum-op>9)&(lum>56)&(g[...,1]-g[...,2]<33)          # 가는 줄만, 이끼의 진한 초록은 뺌
    return a,thin
def webs(px=1):
    """거미줄마다 (x, y, [RGBA 장], 줄, [옮긴 줄]). px = 가운데가 가장 크게 움직이는 폭(1 또는 2)"""
    a,thin=layers(); H,W=thin.shape; yy,xx=np.mgrid[:H,:W]; out=[]
    for w in WEB:
        p=Image.new('1',(W,H)); ImageDraw.Draw(p).polygon(w['poly'],fill=1); m=thin&np.array(p)
        l,n=nd.label(m,np.ones((3,3))); s=nd.sum(m,l,range(1,n+1)); m=np.isin(l,[i+1 for i in range(n) if s[i]>=12])     # 외딴 점은 바위 무늬
        _,(iy,ix)=nd.distance_transform_edt(m|thin,return_indices=True); bare=a.copy(); bare[m]=a[iy[m],ix[m]]
        q=Image.new('1',(W,H),1); d=ImageDraw.Draw(q); [d.line(k,fill=0) if k[0]!=k[1] else d.point(k[0],fill=0) for k in w['pin']]
        k=np.clip((nd.distance_transform_edt(np.array(q))-3)/20,0,1); k=k*k*(3-2*k); fr=[]; mv=[]
        for t in range(N):
            s=t/N*2*math.pi; env=.55+.45*math.sin(s+w['ph'])     # 바람이 일었다 잦아듦
            dy=np.rint((w['amp']+px-1)*env*k*np.sin(4*s+w['ph']-xx/26)).astype(int); dx=np.rint((.8 if px==1 else 1.2)*env*k*np.sin(4*s+w['ph']+1.3-yy/24)).astype(int)
            sy,sx=np.clip(yy-dy,0,H-1),np.clip(xx-dx,0,W-1); mm=m[sy,sx]&~(thin&~m); mv.append(mm); f=bare.copy(); f[mm]=a[sy,sx][mm]
            diff=(f!=a).any(-1); o=np.zeros((H,W,4),np.uint8); o[diff,:3]=f[diff]; o[diff,3]=255; fr.append(o)
        z=np.array(fr)[...,3].any(0); y,x=np.where(z); b=(x.min(),y.min(),x.max()+1,y.max()+1)
        out.append((int(b[0]),int(b[1]),[Image.fromarray(o[b[1]:b[3],b[0]:b[2]]) if o[...,3].any() else None for o in fr],m,mv))
    return out
def anims(px=1,z=-8): return [(f'nest_web_{i}',FPS,x+25000/3,y,fr,z,'') for i,(x,y,fr,*_) in enumerate(webs(px))]
if __name__=='__main__':
    O=sys.argv[1].rstrip('/')+'/'; os.makedirs(O,exist_ok=True); V=webs(int(sys.argv[2]) if len(sys.argv)>2 else 1); bg=Image.open(BG).convert('RGBA')
    mk=bg.copy(); q=np.array(mk)
    for v in V: q[v[3]]=(255,0,255,255)
    F=[]
    for t in range(N):
        im=bg.copy()
        for x,y,fr,*_ in V:
            if fr[t]: im.alpha_composite(fr[t],(x,y))
        F.append(im)
    A=[np.array(f)[...,:3].astype(int) for f in F]; b=np.array(bg)[...,:3].astype(int)
    L=[(np.abs(p-r).max(-1)>0).sum() for p,r in zip(A,A[1:]+A[:1])]
    print('줄 px',[int(v[3].sum()) for v in V],'크기',[(v[2][20] or v[2][30]).size for v in V],'서로 다른 장',[len({f.tobytes() if f else 0 for f in v[2]}) for v in V],'장 사이 바뀐 px 평균 %.0f 최대 %d, 마지막→처음 %d'%(np.mean(L),max(L),L[-1]),'새 색',len({tuple(c) for p in A for c in np.unique(p.reshape(-1,3),axis=0)}-{tuple(c) for c in np.unique(b.reshape(-1,3),axis=0)}))
    # 끊김·뭉개짐: 줄 덩어리 수(늘면 끊김), 줄 px(줄면 겹침), 2x2로 꽉 찬 곳(늘면 뭉개짐)
    E=np.ones((3,3)); sq=lambda m:int(nd.binary_erosion(m,np.ones((2,2))).sum())
    for i,v in enumerate(V):
        c=[nd.label(m,E)[1] for m in v[4]]; n=[int(m.sum()) for m in v[4]]; q2=[sq(m) for m in v[4]]
        print('거미줄',i,'덩어리 원본',nd.label(v[3],E)[1],'최대',max(c),'| 줄 px 원본',int(v[3].sum()),'최소',min(n),'최대',max(n),'| 2x2 원본',sq(v[3]),'최대',max(q2))
    box=(150,36,366,148); S=Image.new('RGB',(1296,1344)); S.paste(Image.fromarray(q).crop(box).resize((1296,672),0).convert('RGB')); k=max(range(N),key=lambda t:(np.abs(A[t]-b).max(-1)>0).sum()); S.paste(F[k].crop(box).resize((1296,672),0).convert('RGB'),(0,672)); S.save(O+'_chk.png'); print('가장 많이 움직인 장',k)
