"""가고일: 원본 대기 첫 장의 몸 픽셀 + 뼈 길이 고정 날개. 생성 0"""
import sys,math
sys.path.insert(0,'C:/temp/skel')
import loose as LO
from PIL import Image,ImageDraw
from collections import Counter
W,H=192,160
SRC=Image.open('C:/GameDev/BeltScrollGame/art_preview/enemy_v2/gargoyle/idle/f00.png').convert('RGBA'); P=SRC.load()
K=(8,8,18,255)
# 원본 21색을 밝기 순서로 9색에 묶음(색은 원본에서 고름)
RAMP=[(27,30,51,255),(38,41,72,255),(53,57,88,255),(69,77,104,255),(86,95,118,255),(108,120,138,255),(139,151,163,255),(176,186,191,255)]
RED,RED2=(178,40,34,255),(226,96,64,255)
def q(c):
    if c[0]>c[2]+25: return RED
    if sum(c[:3])<45: return K
    return min(RAMP,key=lambda r:sum((a-b)**2 for a,b in zip(r,c)))
XL={**{y:96 for y in range(86,99)},99:93,100:91,101:90,**{y:88 for y in range(102,109)},**{y:86 for y in range(109,116)},116:84,117:83,118:83,119:83,**{y:81 for y in range(120,126)},126:79,127:79}
XR={**{y:111 for y in range(89,91)},**{y:110 for y in range(80,89)},**{y:114 for y in range(91,96)},**{y:115 for y in range(96,105)},**{y:113 for y in range(105,136)}}
BODY={(x,y):q(P[x,y]) for y in range(86,H) for x in range(XL.get(y,70),XR.get(y,115)+1) if P[x,y][3]}
def clean(o,it=2):    # 혼자 튀는 점을 둘레 색으로
    for _ in range(it):
        n=dict(o)
        for (x,y),c in o.items():
            if c in(RED,K) or (y<=108 and x>=96) or (y>=129 and x<=113 and (88<=x<=96 or x>=108)) or y>=141: continue
            nb=[o.get((x+i,y+j)) for i in(-1,0,1) for j in(-1,0,1) if i or j]; nb=[b for b in nb if b in RAMP]
            if len(nb)<5: continue
            same=sum(abs(RAMP.index(b)-RAMP.index(c))<=1 for b in nb)
            if same<=1: n[x,y]=sorted(nb,key=RAMP.index)[len(nb)//2]
        o=n
    return o
def outline(o):
    o=dict(o)
    for (x,y) in list(o):
        for i,j in((1,0),(-1,0),(0,1),(0,-1)):
            if (x+i,y+j) not in o: o[x+i,y+j]=K
    return o
for h_ in((103,121),(104,121),(105,121),(104,122),(105,122),(104,123)): BODY.setdefault(h_,RAMP[0])
BODY=clean(BODY)
BODY[109,99]=BODY[110,99]=RED2; BODY[109,100]=RED
def rim(o):     # 바깥 줄은 순수한 외곽선 하나로
    return {k:(K if any((k[0]+i,k[1]+j) not in o for i,j in((1,0),(-1,0),(0,1),(0,-1))) and c in RAMP[:4] else c) for k,c in o.items()}
# ── 날개: 위팔 24, 손가락 뼈 셋(71·56·46), 막 갈래 셋. 각도 e: 90 위, 0 옆, -90 아래
ARM=22; FL=(70,56,46); BU=(.24,.12,.05)
def bez(a,b,c,n=40): return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/n for i in range(n+1)]]
def wing(root,anchor,side,sx,arm,f,far=0):
    """side -1 왼쪽, 1 오른쪽. sx 가로 원근"""
    v=lambda e,l:(side*sx*l*math.cos(math.radians(e)),-l*math.sin(math.radians(e))); ad=lambda p,d:(p[0]+d[0],p[1]+d[1])
    w=ad(root,v(arm,ARM)); tips=[ad(w,v(e,l)) for e,l in zip(f,FL)]
    cur=[]
    for e,l,b in zip(f,FL,BU):
        m=ad(ad(w,v(e,l*.45)),v(e+90,l*b*2)); cur.append(bez(w,m,ad(w,v(e,l))))
    # 위팔: 어깨에서 손목으로 살짝 휜 뼈
    mid=((root[0]+w[0])/2,(root[1]+w[1])/2); pv=v(arm-90,ARM*.22); el=(mid[0]+pv[0],mid[1]+pv[1]); armc=bez(root,el,w)
    # 넷째 줄: 손목 -> 어깨 -> 옆구리
    pl=armc[::-1]+[(root[0]+(anchor[0]-root[0])*i/20,root[1]+(anchor[1]-root[1])*i/20) for i in range(1,21)]
    L=[0]
    for a,b in zip(pl,pl[1:]): L.append(L[-1]+math.dist(a,b))
    def at(t):
        d=t*L[-1]; i=max(k for k in range(len(L)) if L[k]<=d); i=min(i,len(pl)-2); u=(d-L[i])/max(L[i+1]-L[i],1e-6); return (pl[i][0]+(pl[i+1][0]-pl[i][0])*u,pl[i][1]+(pl[i+1][1]-pl[i][1])*u)
    cur.append([at(i/40) for i in range(41)])
    o={}; sc=(.13,.16,.22)
    for z in (2,1,0):
        A,B_=cur[z],cur[z+1]
        for si in range(0,161):
            s_=si/160; tm=1-sc[z]*4*s_*(1-s_)
            for ti in range(0,241):
                t=ti/240
                if t>tm: break
                k=min(39,int(t*40)); u=t*40-k
                p0=(A[k][0]+(A[k+1][0]-A[k][0])*u,A[k][1]+(A[k+1][1]-A[k][1])*u); p1=(B_[k][0]+(B_[k+1][0]-B_[k][0])*u,B_[k][1]+(B_[k+1][1]-B_[k][1])*u)
                x,y=round(p0[0]+(p1[0]-p0[0])*s_),round(p0[1]+(p1[1]-p0[1])*s_)
                if far: c=(2 if s_<.35 else 1) if z==0 else (0 if t<.45 else 1 if t<.8 else 2)
                elif z==0: c=(5 if s_>.55 and t<.8 else 4 if s_>.25 else 3)-(1 if t>.9 else 0)
                else: c=0 if s_<.10 or t<.3 else 1 if t<.72 else 2
                o[x,y]=RAMP[c]
    def spar(ps,r0,r1,hi,lo,off=(-.5,-.5)):
        n=len(ps); D=[(x,y,r0+(r1-r0)*i/(n-1)) for i,(x,y) in enumerate(ps)]
        for x,y,r in D:
            for yy in range(math.floor(y-r),math.ceil(y+r)+1):
                for xx in range(math.floor(x-r),math.ceil(x+r)+1):
                    if math.hypot(xx-x,yy-y)<=r: o[xx,yy]=RAMP[lo]
        if hi is not None:
            for x,y,r in D[:int(n*.92)]: o[round(x+off[0]*r),round(y+off[1]*r)]=RAMP[hi]
    den=lambda c:[(c[i][0]+(c[i+1][0]-c[i][0])*k/4,c[i][1]+(c[i+1][1]-c[i][1])*k/4) for i in range(len(c)-1) for k in range(4)]
    if far: spar(den(cur[2]),.7,.5,None,2); spar(den(cur[1]),.9,.6,None,3); spar(den(cur[0]),1.5,.8,6,4,(.5,-.5)); spar(den(armc),1.8,1.7,5,3)
    else: spar(den(cur[2]),.7,.5,None,2); spar(den(cur[1]),1.4,.6,7,5,(.3,-.3)); spar(den(cur[0]),1.2,.7,None,4); spar(den(armc),2.4,1.8,6,4,(.6,0))
    cl=ad(w,v(arm-8,5)); spar(den([w,((w[0]+cl[0])/2,(w[1]+cl[1])/2),cl]),1.5,.6,7,5)
    return outline(o)
RN,AN=(90,103),(86,118); RF,AF=(110,103),(113,120)
def comp(*ls):
    im=Image.new('RGBA',(W,H)); p=im.load()
    for o in ls:
        for (x,y),c in o.items():
            if 0<=x<W and 0<=y<H: p[x,y]=c
    return im
IDLE=(80,(-64,-72,-80))
def show(ims,out,k,B,cols=4):
    w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(ims)//cols)*h),(92,92,108))
    for i,f in enumerate(ims): g=f.crop(B).resize((w,h),0); S.paste(g,(i%cols*w,i//cols*h),g)
    S.save(out)
if __name__=='__main__':
    b=outline(rim(BODY)) if 0 else rim(BODY)
    new=comp(wing(RF,AF,1,.5,80,(-66,-75,-84),1),wing(RN,AN,-1,.8,*IDLE),b)
    show([SRC,new,comp(b)],'t.png',9,(48,70,134,153),3)
