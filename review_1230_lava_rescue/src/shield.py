"""용암에서 구해 주는 보호막(생성 0). 색 두 벌: sky(하늘빛) · gold(옅은 금빛)
이름: save_form_back/front(14장 50ms, 한 번) · save_loop_back/front(16장 80ms, 되풀이) · save_pop_back/front(10장 45ms, 한 번)
      save_motes(16장 80ms, 되풀이, 왼쪽으로 흘러감 → 오른쪽으로 떠갈 때. 반대면 flip) · lava_rise(12장 50ms, 용암 표면, 색 공통)
몸 이펙트 기준점 = 발(몸 캔버스 발 자리와 같음), save_motes = 보호막 가운데, lava_rise = 용암 표면"""
import numpy as np,json,os,sys
from PIL import Image
R='C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_rescue/'
C={'sky':['1c3f78','3f7fc4','7cc4f4','c4ecff','ffffff'],'gold':['7a5320','c79a3c','f0d070','fff2b8','ffffff']}
LP=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in('8d2610','c3380f','db4512','e76219','f08a24','ffc04a')]
W,H=144,132; CX,CY=78,64; FX,FY=66,99            # 보호막 가운데 / 발
RX,RY=45,49
yy,xx=np.mgrid[0:H,0:W]
def shell(t,grow=1.,dx=0.,amp=1.):              # 출렁이는 타원까지의 거리(음수 = 안). t = 0~1 되풀이
    X=xx-CX;Y=yy-CY; a=np.arctan2(Y,X); p=2*np.pi*t
    w=1+amp*(.014*np.sin(2*a+p)+.008*np.sin(3*a-p)+.010*np.sin(p))
    q=np.hypot(X/RX,Y/RY)/(w*grow); return (q-1)*np.hypot(X,Y).clip(1)/q.clip(.05),a
def put(g,x,y,c):
    x=int(round(x));y=int(round(y))
    if 1<=x<g.shape[1]-1 and 1<=y<g.shape[0]-1: g[y,x]=max(g[y,x],c)
def star(g,x,y,s,c=5):
    put(g,x,y,5)
    for k in range(1,s+1):
        for a,b in((k,0),(-k,0),(0,k),(0,-k)): put(g,x+a,y+b,c if k<s else max(c-2,1))
def ring(t,grow=1.):                             # 허리를 도는 글자 띠(앞 절반 / 뒤 절반)
    f=np.zeros((H,W),int);b=f.copy(); n=14
    for lane,(off,c) in enumerate(((0,3),(7,3))):
        for th in np.linspace(0,2*np.pi,900):
            x=CX+(RX-7)*grow*np.cos(th); y=CY+16+off+9*np.sin(th); g=f if np.sin(th)>0 else b; put(g,x,y,c if np.sin(th)>0 else 2)
    for i in range(n):                           # 띠 사이 룬 점
        th=2*np.pi*(i+t*2)/n; x=CX+(RX-7)*grow*np.cos(th);y=CY+19.5+9*np.sin(th); g=f if np.sin(th)>0 else b; c=5 if np.sin(th)>0 else 3
        for dx,dy in(((0,-1),(0,0),(0,1)) if i%2 else ((-1,0),(0,0),(1,0),(0,1))): put(g,x+dx*(abs(np.cos(th))<.8),y+dy,c)
    return f,b
def body(t,grow=1.,amp=1.):
    d,a=shell(t,grow,amp=amp); fr=np.zeros((H,W),int);bk=fr.copy()
    fr[(d>-1.2)&(d<=.8)]=4; fr[(d>.8)&(d<=1.8)]=2; fr[(d>-2.4)&(d<=-1.2)]=2
    up=(a>-2.75)&(a<-1.75); fr[(d>-7.5)&(d<-4.6)&up]=5; fr[(d>-6.5)&(d<-4.8)&(a>-1.55)&(a<-1.38)]=5      # 왼쪽 위 반짝임
    lo=(a>.45)&(a<1.25); fr[(d>-5.6)&(d<-4.2)&lo]=3
    fr[(d>-1.2)&(d<=.8)&(a>-2.6)&(a<-1.2)]=5; fr[(d>-1.2)&(d<=.8)&(a>.3)&(a<2.7)]=3
    # 뒤층: 안쪽 가장자리만 성긴 점(반투명 대신), 몸 뒤라 전신이 가려지지 않음
    bk[(d<-2.4)&(d>-9)&((xx+yy)%2==0)]=2; bk[(d<=-9)&(d>-15)&((xx+2*yy)%4==0)]=2
    f,b=ring(t,grow); fr=np.where(fr>0,fr,f); bk=np.maximum(bk,b); return fr,bk
def save(g,name,k,pal,op):
    o=np.zeros(g.shape+(4,),np.uint8); P=np.array([(0,0,0)]+pal,np.uint8); m=g>0; o[m,:3]=P[g[m]]; o[m,3]=255; Image.fromarray(o).save(f'{R}{name}/f{k:02d}.png'); op.append(int(m.sum()))
def write(name,F,ms,loop,org,pal):
    d=R+name; os.makedirs(d,exist_ok=True); [os.remove(d+'/'+f) for f in os.listdir(d) if f.endswith('.png')]; op=[]
    for k,g in enumerate(F): save(g,name,k,pal,op)
    n=len(F); json.dump({"animation":name.split('/')[-1],"fps":round(1000/ms),"speed_fps":round(1000/ms,3),"loop":loop,"durations":[1.0]*n,"duration_ms":ms*n,"frame_size":[F[0].shape[1],F[0].shape[0]],"origin_in_frame":list(org),"opaque_px":op,"scale":3,"recipe":"art-assets review_1230_lava_rescue/src/shield.py"},open(d+'/timing.json','w'),indent=1)
def form():
    F=[];B=[];rg=np.random.default_rng(4); S=[(rg.uniform(0,2*np.pi),rg.uniform(.9,1.5),rg.uniform(0,.3)) for _ in range(16)]
    for k in range(14):
        t=k/13; fr,bk=body(t*.5,.80+.20*min(1,t*1.5),1.6)
        a=np.arctan2(yy-CY,xx-CX); up=np.abs((np.degrees(a)-90+180)%360-180)     # 아래 끝 = 0, 위 끝 = 180
        edge=20+178*min(1,t/.72)**.8; m=up<=edge; fr=np.where(m,fr,0); bk=np.where(m&(t>.25),bk,0)
        d,_=shell(t*.5,.80+.20*min(1,t*1.5),amp=1.6)
        if edge<180: fr[(d>-2.5)&(d<=2)&(np.abs(up-edge)<7)]=5              # 감싸 올라가는 빛 끝
        for an,r,dl in S:                                                  # 모여드는 빛
            u=(t-dl)/.5
            if 0<u<1: q=r+(1.02-r)*u if r>1.02 else r; x=CX+RX*np.cos(an)*q*(1.5-.5*u);y=CY+RY*np.sin(an)*q*(1.5-.5*u); put(fr,x,y,4 if u<.6 else 5); put(fr,x+1,y,3)
        if .70<t<.95: star(fr,CX,CY-RY-1,4 if t<.85 else 2)                 # 위에서 맞물리는 반짝임
        F.append(fr);B.append(bk)
    return F,B
def loop():
    F=[];B=[]
    for k in range(16):
        t=k/16; f,b=body(t); s=(k%16)
        if s in(3,4,5,6): star(f,CX+27,CY-37,(1,3,2,1)[s-3])
        if s in(11,12,13): star(f,CX-37,CY+24,(1,2,1)[s-11])
        F.append(f);B.append(b)
    return F,B
def pop():
    F=[];B=[]; rg=np.random.default_rng(9); S=[(2*np.pi*(i+rg.uniform(-.3,.3))/22,rg.uniform(.7,1.25),rg.integers(0,3)) for i in range(22)]; Q=[(rg.uniform(-32,32),rg.uniform(-34,34),rg.uniform(9,22),rg.uniform(0,.35)) for _ in range(18)]
    for k in range(10):
        f=np.zeros((H,W),int);b=f.copy()
        if k==0: f,b=body(0,1.03)
        elif k==1:
            d,a=shell(0,1.06); f[(d>-2)&(d<=1.6)]=5; f[(d>1.6)&(d<=2.6)]=3
        elif k<9:
            u=(k-1)/8; d,a=shell(0,1.06+.17*(1-(1-u)**2),amp=2); seg=np.floor((a+np.pi)/(2*np.pi)*16)
            cut=np.abs(((a+np.pi)/(2*np.pi)*16)%1-.5)<.42*(1-u*1.05)                     # 조각이 점점 짧아짐
            f[(d>-1.0)&(d<=.8)&cut]=4 if u<.45 else 3
            for an,sp,z in S:
                r=1.0+.32*sp*(1-(1-u)**2); x=CX+RX*np.cos(an)*r; y=CY+RY*np.sin(an)*r-9*u*u
                if u<.3+.25*z+.2: star(f if z else b,x,y,2 if(z==2 and .15<u<.6) else 0 if u>.5 else 1,4)
            for x,y,v,dl in Q:                                     # 안쪽에서 위로 떠오르며 꺼지는 빛
                w=u-dl
                if 0<w<.62: star(b,CX+x*(1+.25*w),CY+y-v*w*1.6,2 if w<.2 else 1 if w<.4 else 0,4)
        F.append(f);B.append(b)
    return F,B
def motes():
    F=[];w,h=136,112; rg=np.random.default_rng(12); S=[(rg.uniform(-38,38),rg.uniform(0,1),rg.integers(0,3),rg.uniform(.7,1.1),rg.uniform(-5,5)) for _ in range(16)]
    for k in range(16):
        g=np.zeros((h,w),int)
        for y0,ph,z,sp,wv in S:
            u=(k/16+ph)%1; x=100-34*np.sqrt(max(0,1-(y0/50)**2))-u*52*sp; y=56+y0*(1-.25*u)+wv*np.sin(2*np.pi*u)-5*u
            if u>.92: continue
            c=5 if u<.35 else 4 if u<.6 else 3 if u<.8 else 2
            if z==2 and .1<u<.55: star(g,x,y,2 if u<.35 else 1,4)
            else:
                put(g,x,y,c)
                if u<.6: put(g,x+1,y,max(c-1,1))
                if z==1 and u<.4: put(g,x+2,y,2)
        F.append(g)
    return F
def rise():                                       # 용암이 불룩해졌다 갈라지며 흘러내림(보호막 앞, 용암 표면)
    F=[];w,h=128,44;cy=28; rg=np.random.default_rng(2); Y,X=np.mgrid[0:h,0:w]; D=[(rg.uniform(-1,1),rg.uniform(6,16),rg.uniform(.15,.4)) for _ in range(12)]
    for k in range(12):
        g=np.zeros((h,w),int); t=k/11
        if k<11:
            rx=24+20*min(1,t*1.4); ry=rx*.2; q=np.hypot((X-64)/rx,(Y-cy)/ry); th=.34*(1-t*.75)
            band=(np.abs(q-1)<th)&(Y>=cy-1); g[band]=3; g[band&(q<1)]=5 if t<.6 else 4; g[(np.abs(q-1.0-th)<.05)&(Y>=cy)]=1 if t<.7 else 2
            hgt=11*np.sin(np.pi*min(1,t*1.15))*(1-.3*t)                   # 앞쪽 솟은 턱
            for x in range(int(64-rx),int(64+rx)+1):
                e=np.sqrt(max(0,1-((x-64)/rx)**2)); yb=cy+e*ry; hh=int(round(hgt*(.35+.65*abs(np.sin(x*.33+t*3)))*(.4+.6*e)))
                for j in range(hh+1): put(g,x,yb-j,6 if j==hh and t<.6 else 5 if j>hh-2 else 4 if j>hh*.4 else 3)
            for a,v,dl in D:
                u=(t-dl)/.6
                if 0<u<1: x=64+a*rx*(.8+.4*u); y=cy+3-v*4*u*(1-u); put(g,x,y,6 if u<.4 else 5 if u<.7 else 3); put(g,x,y+1,3)
        F.append(g)
    return F
if __name__=='__main__':
    fo,lo,po,mo=form(),loop(),pop(),motes()
    for v,hx in C.items():
        pal=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in hx]
        for n,(f,b),ms,lp in(('form',fo,50,False),('loop',lo,80,True),('pop',po,45,False)): write(f'{v}/save_{n}_front',f,ms,lp,(FX,FY),pal); write(f'{v}/save_{n}_back',b,ms,lp,(FX,FY),pal)
        write(f'{v}/save_motes',mo,80,True,(100,56),pal)
    write('lava_rise',rise(),50,False,(64,28),LP)
    # 검사: 가장자리 닿음, 몸 전신이 안에 드는지, 앞층이 몸을 가리는 비율
    B='C:/GameDev/BeltScrollGame/art_preview/hero_v2/'; a=np.array(Image.open(B+'jump_se/f03.png').convert('RGBA'))[...,3]>0; a=np.pad(a,((0,40),(0,0))); m=a[148-FY:148-FY+H,96-FX:96-FX+W]; out=a.sum()-m.sum()
    for k in(0,4,8,12): d,_=shell(k/16); print('몸이 막 밖으로 나온 칸',int((m&(d>-1)).sum())+int(out),'앞층이 가린 몸 %',round(100*((lo[0][k]>0)&m).sum()/m.sum(),1))
    for n,L in(('form',fo[0]+fo[1]),('loop',lo[0]+lo[1]),('pop',po[0]+po[1]),('motes',mo)): print(n,'가장자리 닿음',any(g[0].any() or g[-1].any() or g[:,0].any() or g[:,-1].any() for g in L))
    df=[int((lo[0][k]!=lo[0][(k+1)%16]).sum()) for k in range(16)]; print('되풀이 장 사이 변화',min(df),max(df),'끝→처음',df[-1])
    o=Image.new('RGB',(144*7,132*4),(200,64,20)); h=Image.open(B+'jump_se/f03.png').convert('RGBA').crop((96-FX,148-FY,96-FX+W,148-FY+H))
    for i,(v,n,k) in enumerate([('sky','form',2),('sky','form',5),('sky','form',8),('sky','form',11),('sky','loop',0),('sky','loop',4),('sky','loop',9),('sky','pop',1),('sky','pop',2),('sky','pop',4),('sky','pop',6),('sky','pop',8)]+[('gold',n,k) for n,k in(('form',5),('form',9),('form',12),('loop',0),('loop',4),('loop',8),('pop',1),('pop',3),('pop',5))]):
        x,y=(i%7)*144,(i//7)*132
        for l in(Image.open(f'{R}{v}/save_{n}_back/f{k:02d}.png'),h,Image.open(f'{R}{v}/save_{n}_front/f{k:02d}.png')): o.paste(l,(x,y),l)
    for i in range(7): q=Image.open(f'{R}lava_rise/f{[0,2,4,6,8,9,10][i]:02d}.png');o.paste(q,(i*144,132*3+20),q)
    o.resize((o.width*3//2*1,o.height*3//2),0).save('C:/temp/lavafx/shield.png'); o.resize((o.width*2,o.height*2),0).save('C:/temp/lavafx/shield2.png')
