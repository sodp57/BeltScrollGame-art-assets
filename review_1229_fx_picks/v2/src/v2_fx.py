"""12/29 물약·버프·레어 무기 이펙트. usage: python v2_fx.py <출력 폴더(BSG 밖)>. 기준점 = 발(무기는 무기 가운데), 1px = 화면 3px, 반투명 없음, 오른쪽 보기
_back = 몸 뒤, _front = 몸 앞. 몸 그림의 빛남은 여기 없음(셰이더, buff_look()이 합성용 기준)"""
import sys,os,json,math,random
import numpy as np
from PIL import Image
P={'hp':('f4ffe0','b8f58a','5fd35a','1f7a46'),'mp':('ecf7ff','9ad4ff','4a90ff','2348b0'),'power':('fffbe0','ffe27a','f2a030','a8481a'),'haste':('effffa','8ff5dc','2fc9b4','12707a'),'rare':('dcecff','badcff','6eb0ff','7c60e6')}
P={k:[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in v] for k,v in P.items()}; TAU=math.tau
def new(w,h): return np.zeros((h,w,4),np.uint8)
def px(a,x,y,c):
    x,y=int(round(x)),int(round(y))
    if 0<=y<a.shape[0] and 0<=x<a.shape[1]: a[y,x]=(*c,255)
def save(O,n,F,D,o,loop,note):
    d=f'{O}/{n}'; os.makedirs(d,exist_ok=True); [os.remove(f'{d}/{q}') for q in os.listdir(d) if q.endswith('.png')]; h,w=F[0].shape[:2]
    for a in F: assert not(a[0,:,3].any() or a[-1,:,3].any() or a[:,0,3].any() or a[:,-1,3].any()),(n,'가장자리 잘림')
    for i,f in enumerate(F): Image.fromarray(f,'RGBA').save(f'{d}/f{i:02d}.png')
    json.dump({'animation':n,'fps':60,'speed_fps':60.0,'loop':loop,'durations':D,'duration_ms':round(sum(D)*1000/60,1),'frame_size':[w,h],'origin_in_frame':list(o),'opaque_px':[int((f[...,3]>0).sum()) for f in F],'scale':3,'facing':'east; flip_h with the body','recipe':'v2_fx.py (art-assets review_1229_fx_picks/v2)','note':note},open(d+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
def plus(a,x,y,r,p):
    x,y=round(x),round(y)
    if r==1: [px(a,x+i,y+j,p[1]) for i,j in((0,0),(1,0),(-1,0),(0,1),(0,-1))]    
    if r>1:                                                                            # 굵은 십자 + 어두운 테두리
        for i in range(-r-1,r+2):
            for j in range(-r-1,r+2):
                q=min(abs(i),abs(j)); m=max(abs(i),abs(j))
                if q<=(1 if r>2 else 0) and m<=r: px(a,x+i,y+j,p[0] if q==0 and m<r else p[1])
                elif q<=(2 if r>2 else 1) and m<=r+1: px(a,x+i,y+j,p[3])
def star(a,x,y,r,p):
    for i in range(-r,r+1):
        c=p[0] if abs(i)<r*.6 else p[1]; px(a,x+i,y,c); px(a,x,y+i,c)
def arc(a,o,cy,rx,ry,front,cols,gap=0,ph=0.0):
    """고리의 앞 절반(아래쪽)이나 뒤 절반. gap>0이면 점선"""
    n=int(rx*7)
    for i in range(n):
        t=math.pi*i/n+(0 if front else math.pi)
        if gap and int((t+ph)*rx/gap)%2: continue
        s=abs(math.cos(t)); px(a,o[0]+rx*math.cos(t),o[1]+cy+ry*math.sin(t),cols[0] if s<.55 else cols[1])
def potion(O,name,p):
    W,H,o=60,112,(30,100); N=20; B,Fr=[],[]; R=random.Random(7); PL=[(x,.04+i*.062,z,fr) for i,(x,z,fr) in enumerate(((-15,3,1),(13,2,1),(-3,2,1),(19,3,0),(-20,2,0),(7,3,1),(-11,2,1),(17,2,1),(-18,3,0)))]
    for f in range(N):
        t=f/(N-1); b,g=new(W,H),new(W,H)
        r=20*min(1,t/.18)*(1 if t<.72 else max(0,1-(t-.72)/.2))                        # 발밑 빛(몸 너비만큼)
        if r>3:
            for y in range(-6,7):
                for x in range(-22,23):
                    e=(x/r)**2+(y/(r*.27))**2
                    if e<=1 and (t<.2 or (x+y)%2==0 or e>.72): px(b,o[0]+x,o[1]+y,p[1] if e<.35 and t<.4 else p[2] if e<.8 else p[3])
        for i in range(2):                                                             # 몸을 감고 오르는 고리 둘
            u=(t-.04-i*.24)/.46
            if 0<=u<=1:
                y=-3-74*u**.85; rx=20-5*u; ry=5-1.5*u
                for lay,fr in((b,False),(g,True)):
                    arc(lay,o,y+4,rx,ry,fr,(p[3],p[3]),2,u*3); arc(lay,o,y+1,rx,ry,fr,(p[2],p[3])); arc(lay,o,y,rx,ry,fr,(p[0],p[1]) if u<.85 else (p[1],p[2]))
        for x,s,z,fr in PL:
            u=(t-s)/.5
            if 0<=u<=1: k=z if .15<u<.75 else z-1; q=(x+1.5*math.sin(u*6+s*20),-8-66*u); (plus(g if fr else b,o[0]+q[0],o[1]+q[1],k,p) if k else px(g if fr else b,o[0]+q[0],o[1]+q[1],p[2]))
        u=(t-.66)/.3
        if 0<=u<=1: star(g,o[0]+1,o[1]-80,max(1,round(5*math.sin(u*math.pi))),p)
        if f==N-1: b,g=new(W,H),new(W,H)
        B.append(b); Fr.append(g)
    save(O,name+'_back',B,[3]*N,o,False,'한 번. 몸 너비(좌우 22px) 안에서 끝남'); save(O,name+'_front',Fr,[3]*N,o,False,'한 번. _back과 같이 시작')
def power(O):
    """금빛 알갱이: 몸 둘레에서 천천히 떠오르며 반짝임. 주황·불꽃 꼴 없음(화상과 구분, 사용자 12/29)"""
    p=[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in('fffbe0','ffe27a','e8c04a','8a6a24')]; W,H,o=72,112,(36,102); N=24; B,Fr=[],[]; R=random.Random(5)
    L=[(sx*(11+14*((i*.618)%1)),(i*.382+(.5 if sx>0 else 0))%1,2+((i*29)%62),R.uniform(16,30),(2,2,1,3,2,1,2,3,2,1,2,2,3,1)[i],R.random()*TAU) for sx in(-1,1) for i in range(14)]
    M=[(x,s,y,R.uniform(14,22),z,R.random()*TAU) for x,s,y,z in((-9,.1,12,2),(8,.45,34,1),(-3,.75,52,2),(12,.3,20,1),(3,.6,8,1))]
    def mote(a,x,y,z,u,ph):
        k=math.sin(u*math.pi); z=min(z,1+int(k*3)) if k>.25 else 0; tw=math.sin(u*TAU*2+ph)>.3      # 커졌다 작아지고 두 번 반짝임
        x,y=round(x),round(y)
        if z>=2: [px(a,x+i,y+j,p[3]) for i,j in((1,1),(-1,1),(1,-1),(-1,-1))] if z>2 else None; [px(a,x+i,y+j,p[1] if tw else p[2]) for i,j in((1,0),(-1,0),(0,1),(0,-1))]
        if z>2 and tw: [px(a,x+i,y+j,p[1]) for i,j in((2,0),(-2,0),(0,2),(0,-2))]; [px(a,x+i,y+j,p[2]) for i,j in((0,3),(0,-3))]
        px(a,x,y,p[0] if z>=2 or tw else p[1] if z else p[2])
    for f in range(N):
        t=f/N; b,g=new(W,H),new(W,H)
        for a,Q in((b,L),(g,M)):
            for x,s,y0,h,z,ph in Q: u=(t+s)%1; mote(a,o[0]+x+1.5*math.sin(u*TAU+ph),o[1]-y0-h*u,z,u,ph)
        B.append(b); Fr.append(g)
    save(O,'buff_power_back',B,[3]*N,o,True,'지속되는 동안 반복. 몸을 따라감'); save(O,'buff_power_front',Fr,[3]*N,o,True,'지속되는 동안 반복')
def haste(O):
    p=P['haste']; W,H,o=128,104,(82,94); N=16; B,Fr=[],[]; R=random.Random(11)
    S=[(-15-8*i+R.uniform(-2,2),(i*.37)%1,R.uniform(34,48),i%3==2) for i in range(8)]
    for f in range(N):
        t=f/N; b,g=new(W,H),new(W,H)
        for y,s,l,fr in S:                                                             # 앞에서 뒤로 몸을 스쳐 흐르는 바람 줄
            u=(t+s)%1; hx=24-86*u; L=l*math.sin(math.pi*min(1,u*1.15)) if u<.87 else 0; a=g if fr else b
            for i in range(int(L)):
                v=i/L; x=hx+i; bow=-4*math.cos(max(-1,min(1,x/26))*math.pi/2)*(1 if y<-36 else -.6); c=p[0] if v<.3 else p[1] if v<.65 else p[2] if v<.88 else p[3]
                px(a,o[0]+x,o[1]+y+bow,c); .06<v<.7 and px(a,o[0]+x,o[1]+y+bow+1,p[1] if v<.3 and not fr else p[2]); .2<v<.5 and not fr and px(a,o[0]+x,o[1]+y+bow+2,p[3])
        for i in range(2):                                                             # 발 뒤 바람: 말렸다가 풀리며 밀려남
            u=(t+i*.5)%1; cx=-15-26*u; r=2+5*u
            for k in range(70):
                v=k/70
                if v<u*.75: continue
                q=v*TAU*1.25-1.2; px(b,o[0]+cx+r*math.cos(q)*(1.5-.5*v),o[1]-3-r*.75+r*.75*math.sin(q),p[0] if v>.75 else p[1] if v>.5 else p[2])
            for k in range(int(12*(1-u))): px(b,o[0]+cx-4-k,o[1]-(1 if i else 0),p[2] if k<6 else p[3])
        B.append(b); Fr.append(g)
    save(O,'buff_haste_back',B,[2]*N,o,True,'지속되는 동안 반복. 바람이 뒤로 흐름, 왼쪽 보기는 flip'); save(O,'buff_haste_front',Fr,[2]*N,o,True,'지속되는 동안 반복')
def rare(O):
    p=P['rare']; W,H,o=40,58,(20,48); N=16; F=[]
    for f in range(N):
        t=f/N; a=new(W,H); h=31+4*math.sin(t*TAU)
        for y in range(int(h)):
            v=y/h; w=3.2*(1-v)**.6
            for x in range(-4,5):
                if abs(x)<=w:
                    c=p[1] if abs(x)<w*.4 else p[2]
                    if v>.6 and (x+y)%2: continue
                    if v>.85: c=p[3]
                    px(a,o[0]+x,o[1]-y,c)
        for i in range(3): u=(t+i/3)%1; px(a,o[0]+(-7,6,-3)[i],o[1]-4-30*u,p[1] if u<.6 else p[3])
        F.append(a)
    save(O,'loot_beam_rare',F,[5]*N,o,True,'레어 무기 바닥 빛. 지금 등급 빛 위에 더함. 전설(높이 135px)의 1/4')
def recolor(im,p):
    """통과한 축복 빛기둥(holy_pillar)의 색만 바꿈: 흰색은 그대로, 노랑 쪽만 새 색으로"""
    a=np.array(im); c=a[...,:3].astype(float); s=c.max(-1)-c.min(-1); y=c.mean(-1); on=(a[...,3]>0)&(s>14); L=np.array(p[::-1],float)
    q=np.clip((y-70)/(245-70),0,1)*3; i=np.clip(q.astype(int),0,3); a[...,:3][on]=L[np.clip(np.round(q),0,3).astype(int)][on]; return Image.fromarray(a,'RGBA')
def buff_look(im,cols,k,on=True):
    """합성용 기준(게임에서는 셰이더): 몸 윤곽 1px + 안쪽 물들임 k(0~1). cols=(윤곽 색, 물들임 색)"""
    a=np.array(im); m=a[...,3]>127; o=np.zeros_like(m); o[1:]|=m[:-1]; o[:-1]|=m[1:]; o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; o&=~m
    if k>0: a[...,:3][m]=(a[...,:3][m]*(1-k)+np.array(cols[1])*k).astype(np.uint8)
    if on: a[o]=(*cols[0],255)
    return Image.fromarray(a,'RGBA')
if __name__=='__main__':
    O=sys.argv[1]; assert 'GameDev/BeltScrollGame/' not in O.replace('\\','/')+'/'
    potion(O,'potion_hp',P['hp']); potion(O,'potion_mp',P['mp']); power(O); haste(O); rare(O); print(sorted(os.listdir(O)))
