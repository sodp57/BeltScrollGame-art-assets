"""8~13번 손질 + 용암 이음새 조각. → out3/"""
import prep,numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from concurrent.futures import ThreadPoolExecutor
O='C:/temp/s6art/out3/'; save=lambda a,n:Image.fromarray(a.astype(np.uint8)).save(O+n+'.png')
rd=lambda n:np.asarray(Image.open(prep.I+n+'.png').convert('RGB')).astype(np.float32)
def plate(n,out,w,box,k):
    r=rd(n);H,W=r.shape[:2];h=round(H*w/W)
    if n[:2]=='08': c=prep.reduce(r,w,h);m=np.ones((h,w),bool)
    else:
        c,m=prep.key(r,w,h)
        if n[:2]=='09':   # 창의 초록 유리: 원본에서 초록 기운이 조금이라도 있으면 어두운 붉은 회색으로
            g=prep.reduce(np.maximum(0,r[...,1]-np.maximum(r[...,0],r[...,2]))[...,None],w,h)[...,0]; t=m&(g>5)&(np.mgrid[0:h,0:w][0]<h*.5); L=c[t].mean(1,keepdims=True); c[t]=L*np.array([.95,.62,.62]); print('glass px',t.sum())
    e=prep.star(c,box,W,H); save(prep.quant(c,m,56),out); return out,(w,h),'star',round(float(e[0]))
def sky():
    r=rd('11_sky');H,W=r.shape[:2];c=prep.reduce(r,768,329); x0=700; c[:,x0:]=c[:,x0-200:x0-200+68]
    q=prep.quant(c,np.ones((329,768),bool),24)[...,:3]; rng=np.random.default_rng(4); out=q.copy()
    # 가로 띠 경계를 불규칙하게: 토막마다 1~5칸 위아래로. 좌우가 이어지게 끝은 0
    for lay in (1,):
        x=0; off=np.zeros(768,int); v=0
        while x<768: n=int(rng.integers(10,46)); v=int(np.clip(v+rng.integers(-3,4),-6,6)); off[x:x+n]=v; x+=n
        off[:14]=0; off[-14:]=0
        # 띠마다 다른 어긋남
        for y in range(329):
            b=y//37; sh=np.roll(off,b*131)*(1 if b%2 else -1); out[y]=q[np.clip(y+sh,0,328),np.arange(768)]
    save(out,'sky'); return 'sky',len(np.unique(out.reshape(-1,3),axis=0))
def clouds():
    c,m=prep.key(rd('12_clouds'),768,329); m[int(329*.8):]=False; d=[(int((m[:,:300]!=m[:,p:p+300]).sum()),p) for p in range(370,400)]; p=min(d)[1]
    ys=np.flatnonzero(m.any(1)); s=(slice(ys[0],ys[-1]+1),slice(0,p)); q=prep.quant(c[s],m[s],6); save(q,'clouds'); return 'clouds',q.shape,'period',min(d),'edge mismatch',int((m[s][:,0]!=m[ys[0]:ys[-1]+1,p]).sum())
def props():
    r=rd('13_props');H,W=r.shape[:2]; out=[]
    for n,(y0,y1,x0,x1) in dict(gate=(0,.48,0,.5),vent=(0,.48,.5,1),plank=(.5,1,0,.5),hole=(.5,1,.5,.94)).items():
        s=r[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]; w=192 if n=='gate' else round(54/1100*s.shape[1]) if n!='vent' else round(60/1075*s.shape[1]); h=round(s.shape[0]*w/s.shape[1])
        c,m=prep.key(s,w,h); lb,_=nd.label(m,np.ones((3,3))); m=lb==np.bincount(lb[m]).argmax()
        if n!='gate': c=c+.6*(c-nd.uniform_filter(c,(3,3,1)))   # 크게 줄인 것은 윤곽을 조금 살린다
        ys,xs=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0)); z=(slice(ys[0],ys[-1]+1),slice(xs[0],xs[-1]+1)); q=prep.quant(c[z],m[z],28); save(q,n); out.append((n,q.shape[1],q.shape[0]))
    return out
def seam():
    a=np.asarray(Image.open('C:/temp/s6art/out/lava.png')).copy(); X0,X1,Y0,Y1=640,740,40,176; p=np.zeros((Y1-Y0,X1-X0,4),np.uint8)
    b=a[Y0+16:Y1+16,335:435].copy(); p[:]=b                       # 뒤: 가운데 골짜기의 낮은 산을 16칸 올려서
    line=np.interp(np.arange(X0,X1),[640,646,651,657,662,669,675,684,691,698,706,713,721,729,740],[0,0,142,136,147,143,154,150,160,157,166,163,170,166,172]).round().astype(int)
    for i,x in enumerate(range(X0,X1)):
        y=max(Y0,line[i]); f=a[y:Y1,x]; k=f[:,3]>0; p[y-Y0:,i][k]=f[k]
    # 푸른 봉우리 왼쪽 비탈은 남긴다
    for x in range(730,740):
        col=a[Y0:Y1,x]; blue=(col[:,3]>0)&(col[:,2].astype(int)>col[:,0].astype(int)+12); p[blue,x-X0]=col[blue]
    Image.fromarray(p).save(O+'seam_patch.png'); f=a.copy(); f[Y0:Y1,X0:X1]=p; w=np.concatenate([a,f[:,::-1]],1); Image.fromarray(w).save(O+'_lava_joined.png'); return 'seam',(X0,X1,Y0,Y1)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        F=[ex.submit(plate,'08_under','under',384,(2518,1342,2634,1458),48),ex.submit(plate,'09_corridor','corridor',768,(2815,1110,2930,1225),56),ex.submit(plate,'10_throne','throne',384,(2134,1558,2250,1674),56),ex.submit(sky),ex.submit(clouds),ex.submit(props),ex.submit(seam)]
        for f in F: print(f.result())
    S=Image.open(O+'sky.png').convert('RGBA'); C=Image.open(O+'clouds.png'); J=Image.open(O+'_lava_joined.png'); t=Image.new('RGBA',(1536,329))
    for x in (0,768): t.paste(S,(x,0))
    for x in range(0,1536,C.width): t.alpha_composite(C,(x,60)) if x+C.width<=1536 else None
    t.alpha_composite(J); G=Image.open(O+'gate.png'); t.crop((520,20,1040,300)).resize((1560,840),0).save('s1.png')
    v=Image.new('RGBA',(1560,1010),(120,120,140,255)); x=0
    for n,z in (('corridor',1),('under',1),('throne',1)): i=Image.open(O+n+'.png'); v.paste(i,(x,0),i); x+=i.width+8
    i=Image.open(O+'corridor.png').crop((90,30,290,170)).resize((800,560),0); v.paste(i,(0,340),i); x=810
    for n in ('gate','vent','plank','hole'): i=Image.open(O+n+'.png'); k=3 if n!='gate' else 2; i=i.resize((i.width*k,i.height*k),0); v.paste(i,(x if n in('gate','vent') else x-520 if n=='plank' else x-520,340 if n in('gate','vent') else 640),i); x+=i.width+12
    v.save('s2.png')
