"""해골 법사 관절 인형. 원본 대기 첫 장 픽셀 + 치수가 정해진 지팡이 하나. 생성 0"""
import sys,math; sys.path.insert(0,'C:/temp/skel')
import rig as SK, loose as LO
from rig import R2,ik,reach
from PIL import Image,ImageDraw
W,H=192,160; K=(1,1,1,255); SK.K=LO.K=K; RAW,LL,C=LO.RAW,LO.L,LO.C
SRC=Image.open('C:/GameDev/BeltScrollGame/art_preview/enemy_v2/skel_mage/idle/f00.png').convert('RGBA'); P=SRC.load()
PAL={k:(*v,255) for k,v in dict(g=(22,16,37),h=(30,21,50),i=(46,32,66),j=(60,41,81),k=(77,66,58),l=(83,57,107),m=(126,112,95),n=(119,51,185),o=(162,149,125),p=(200,190,159),q=(200,127,235),r=(241,233,208),s=(241,204,253)).items()}
INV={v:k for k,v in PAL.items()}
def ch(x,y): c=P[x,y]; return None if not c[3] else INV.get(c,'#')
CL='ghijl'; BO='kmopr'
def grab(f,only=None):
    o={}
    for y in range(70,151):
        for x in range(80,146):
            c=ch(x,y)
            if c and f(x-83,y) and (only is None or c in only): o[x,y]=PAL.get(c,K)
    return o
def strip(o): return {k:c for k,c in o.items() if not(c==K and any((k[0]+a,k[1]+b) not in o for a,b in((1,0),(-1,0),(0,1),(0,-1))))}
def add(n,o,pv):
    LL[n]=strip(o); C[n]=pv
    if K not in o.values():
        o=dict(o)
        for (x,y) in list(o):
            for i,j in((1,0),(-1,0),(0,1),(0,-1)): o.setdefault((x+i,y+j),K)
    RAW[n]=o
# ── 머리(두건+해골)
hd=grab(lambda i,y:y<=90 or (y==91 and i>=15) or (92<=y<=97 and 20<=i<=39) or (y==98 and 26<=i<=31)); NECK=(107,96)
def eyes(m): return {k:({0:K,2:PAL['s'] if c==PAL['q'] else PAL['q']}[m] if c in(PAL['n'],PAL['q']) else c) for k,c in hd.items()}
add('m_head',hd,NECK); add('m_head0',eyes(0),NECK); add('m_head2',eyes(2),NECK)
# ── 몸통: 두건 자락·갈비·끈. 머리와 소매에 가렸던 자리는 천으로 채움
def tb(i,y):
    lo=9 if y<96 else 8 if y<99 else 9 if y<102 else 10
    hi=30 if y<92 else 33 if y<101 else 32 if y<105 else 30 if y<109 else 25 if y<113 else 27
    return 91<=y<=117 and lo<=i<=hi
to=grab(tb)
for y in range(92,99):
    for x in range(97,117):
        if ((x-105.5)/12.5)**2+((y-100.5)/8.6)**2>1 and (x>104 or y<95):
            if (x,y) in hd: to.pop((x,y),None)
            continue
        if tb(x-83,y) and ((x,y) in hd or (x,y) not in to): to[x,y]=PAL['i' if (x+y)%5 else 'h']
for y in range(99,118):
    for x in range(93,98):
        if (x,y) not in to: to[x,y]=PAL['h']
for y in range(112,118):
    for x in range(93,111): to.setdefault((x,y),PAL['g'])
add('m_torso',to,(103,114))
# ── 치마: 손·다리에 가렸던 자리는 천. 무릎 앞은 원래처럼 트임
sk=grab(lambda i,y:115<=y<=138 and 8<=i<=26 and (y>=118 or i>=13),CL+'#')
sk={k:c for k,c in sk.items() if not(k[1]>=128 and 12<=k[0]-83<=18 and k[0]-83>=12+(k[1]<130)*2) and not(k[1]>=126 and k[0]-83<8)}
for y in range(116,129):
    for x in range(93-(y>120),108):
        if (x,y) not in sk or (x<=95 and sk[x,y]==K): sk[x,y]=PAL['j' if x%7==0 else 'i' if x%4 else 'h']
add('m_skirt',sk,(102,116))
bk={(x,y):PAL['h' if (x+y)%4==0 else 'g'] for y in range(116,132) for x in range(97+(y>127),114-(y>128)*(y-128)) }; add('m_back',bk,(104,116))
# ── 다리
add('m_fth',grab(lambda i,y:119<=y<=128 and 28<=i<=38 and not(i>=36 and y>=127) and i>=29+(y-121)*.5,BO),(109,118))
add('m_fsh',grab(lambda i,y:127<=y<=138 and 28<=i<=35 and i<=35-(y-127)*.25,BO),(119,126))
add('m_ffo',grab(lambda i,y:138<=y<=143 and 26<=i<=38,BO),(112.5,139))
add('m_nsh',grab(lambda i,y:128<=y<=142 and 8<=i<=19,BO),(100,130))
add('m_nfo',grab(lambda i,y:y>=142 and i<=20,BO),(94,143))
# ── 손: 앞손(뼈), 먼 손(아래팔 뼈 + 주먹)
add('m_nhand',grab(lambda i,y:115<=y<=125 and 5<=i<=11 and not(i>=10 and y<119),BO),(92,121))
add('m_ffist',grab(lambda i,y:113<=y<=119 and 37<=i<=47 and not(i>=45 and y<=113),BO+'g'),(127,117))
J=dict(hip=(104,118),waist=(103,114),neck=NECK,sh=(92.5,99),fsh=(114.5,104),nh=(102.5,118),fh=(109,118))
A1,A2,B1,B2=11,13,10,9.8; N1,N2,F1,F2=12.4,14.3,12.8,14.5
DEF=dict(p=(0,0),pa=0,ta=0,ha=0,u=118,f=70,s=-57,FH=(127,117),n=(94,143),na=0,fr=(112.5,139),fa=0,h='m_head',nk=1,fk=1,k=0,hp=(0,0),H=None,two=0,tw=0,su=0,fsu=0,es=-1,fs=-1,fl=0,L=16,orb=0,hold=1,top=0)
GRIP=10   # 두 손 간격
def staff(px,o,a,orb=0):
    """자루 치수 고정: 손에서 구슬까지 24, 자루 끝까지 22. orb 0 보통 1 모음 2 밝음 3 하얗게"""
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); x0,y0=o; out={}
    def seg(u,w,a_,b_,r0,r1):
        ux,wy=b_[0]-a_[0],b_[1]-a_[1]; L=ux*ux+wy*wy; t=max(0,min(1,((u-a_[0])*ux+(w-a_[1])*wy)/L)); return math.hypot(u-a_[0]-ux*t,w-a_[1]-wy*t)<=r0+(r1-r0)*t
    fl=-1 if c<0 else 1
    for y in range(int(y0-34),int(y0+35)):
        for x in range(int(x0-34),int(x0+35)):
            u=(x-x0)*c+(y-y0)*s; w=(-(x-x0)*s+(y-y0)*c)*fl; q=None
            sh=lambda r:'r' if w<-r*.55 else 'p' if w<.1*r else 'o' if w<r*.6 else 'm'
            if seg(u,w,(-22,0),(9,0),.75,1.3): q='o' if w<0 else 'm'
            if seg(u,w,(8,0),(18,0),1.35,1.75): q='p' if w<.2 else 'o'
            if seg(u,w,(18,-.4),(21,-3.4),1.5,1.2) or seg(u,w,(21,-3.4),(25,-4.2),1.2,.6): q='p' if w<-2.4 else 'o'
            if seg(u,w,(18,.4),(20.5,3.6),1.3,.9) or seg(u,w,(20.5,3.6),(23,4.6),.9,.5): q='p' if u>20 else 'o'
            d=math.hypot(u-25,w-.4)
            if d<=4.1 and d>3.2 and u>21.2 and abs(w-.4)<3.4: q='K'
            if d<=3.2:
                q={0:'n',1:'n',2:'q',3:'s'}[orb]; hl=math.hypot(x-(x0+25*c-.4*s*fl)-.8,y-(y0+25*s+.4*c*fl)+.9)
                if hl<(.8,1.5,2.0,2.4)[orb]: q=('q','s','s','r')[orb]
            elif orb>1 and 4.1<d<=4.1+(orb-1)*.9: q='n' if orb==2 else 'q'
            if q: out[x,y]=K if q=='K' else PAL[q]
    for (x,y) in list(out):
        for i,j in((1,0),(-1,0),(0,1),(0,-1)): out.setdefault((x+i,y+j),K)
    px.update(out)
OWN={}
def cap(px,a,b,r0,r1,st):
    own=OWN.setdefault(st,set()); new=[]
    (x0,y0),(x1,y1)=a,b; D=math.hypot(x1-x0,y1-y0) or .01; ux,uy=(x1-x0)/D,(y1-y0)/D; R=max(r0,r1)+1.5
    for y in range(int(min(y0,y1)-R),int(max(y0,y1)+R)+1):
        for x in range(int(min(x0,x1)-R),int(max(x0,x1)+R)+1):
            t=(x-x0)*ux+(y-y0)*uy; k=max(0,min(D,t)); r=r0+(r1-r0)*k/D; ex,ey=x-x0-ux*k,y-y0-uy*k; d=math.hypot(ex,ey)
            if d>r+.5: continue
            if d>r-.55:
                if (x,y) not in own: px[x,y]=K
                continue
            if st in('robe','far'): new.append((x,y))
            lit=(-ex*.9-ey*.6)/max(r,1)
            if st=='robe': q='l' if lit>.12 and lit<.62 else 'j' if lit>=.62 or lit>-.1 else 'i' if lit>-.5 else 'h'
            elif st=='far': q='j' if .2<lit<.6 else 'i' if lit>-.1 else 'h' if lit>-.5 else 'g'
            else: q='r' if lit>.2 else 'p' if lit>-.15 else 'o' if lit>-.5 else 'm'
            if st=='fbone': q={'r':'o','p':'o','o':'m','m':'k'}[q]
            px[x,y]=PAL[q]
    own.update(new)
def flap(px,ps,far=0):
    im=Image.new('L',(W+80,H+80),0); ImageDraw.Draw(im).polygon([(x+40,y+40) for x,y in ps],fill=1); g=im.load(); o={}
    x0=min(p[0] for p in ps); x1=max(p[0] for p in ps)
    for y in range(H+80):
        for x in range(W+80):
            if g[x,y]: t=(x-40-x0)/max(1,x1-x0); o[x-40,y-40]=PAL[('i' if t<.35 else 'h' if t<.7 else 'g') if far else ('j' if t<.2 else 'l' if t<.5 else 'i' if t<.75 else 'h')]
    for (x,y) in list(o):
        for i,j in((1,0),(-1,0),(0,1),(0,-1)): o.setdefault((x+i,y+j),K)
    px.update(o); OWN.setdefault('far' if far else 'robe',set()).update(k for k,c in o.items() if c!=K)
def limb(n,p,a0,pt,a):
    d=a-a0; v=R2((C[n][0]-p[0],C[n][1]-p[1]),d); return n,pt[0]+v[0],pt[1]+v[1],d
fp=lambda Q,a,d:(Q[0]+d*math.cos(math.radians(a)),Q[1]+d*math.sin(math.radians(a)))
def pose(**q):
    q={**DEF,**q}; dx,dy=q['p']; Hp=(J['hip'][0]+dx,J['hip'][1]+dy)
    at=lambda j,o,O,a:(lambda v:(O[0]+v[0],O[1]+v[1]))(R2((J[j][0]-J[o][0],J[j][1]-J[o][1]),a))
    Wt=at('waist','hip',Hp,q['pa']); t=q['ta']; sh,fsh,neck=(at(j,'waist',Wt,t) for j in('sh','fsh','neck')); sh=(sh[0],sh[1]-q['su']); fsh=(fsh[0],fsh[1]-q['fsu'])
    m=((sh[0]+fsh[0])/2,(sh[1]+fsh[1])/2); sh,fsh=[(a[0]+(m[0]-a[0])*q['tw'],a[1]+(m[1]-a[1])*q['tw']) for a in(sh,fsh)]
    if not q['two'] and -90<=q['s']<0: q['s']=max(q['s'],-math.degrees(math.asin(max(0,min(1,(147.5-q['FH'][1])/22.5)))))
    fh=q['FH']; q['gap']=max(0,math.dist(fsh,fh)-B1-B2); q['fu'],_,q['ff']=ik(fsh,fh,B1,B2,q['fs']); fe=fp(fsh,q['fu'],B1); fh=fp(fe,q['ff'],B2); o=fh
    if q['two']: q['H']=fp(o,q['s'],-GRIP)
    if q['H']: q['gap']+=max(0,math.dist(sh,q['H'])-A1-A2); q['u'],_,q['f']=ik(sh,q['H'],A1,A2,q['es'])
    e=fp(sh,q['u'],A1); h=fp(e,q['f'],A2); B=[]
    part=lambda *a:B.append(('part',a)); fn=lambda f,*a:B.append(('fn',f,a))
    fl=lambda p,L:(p[0]+L*math.sin(math.radians(-q['fl'])),p[1]+L*math.cos(math.radians(q['fl'])))
    part(*limb('m_back',(104,116),0,Wt,q['pa']+q['k']*.7))
    far=[('fn',flap,([(fe[0]-3.5,fe[1]-1),(fe[0]+3,fe[1]+1),fp(fe,q['ff'],B2*.45),fl(fp(fe,q['ff'],1),min(9,q['L']))],1)),('fn',cap,(fsh,fe,4.6,4.4,'far'))]
    ffo=[('fn',cap,(fe,fp(fe,q['ff'],B2*.4),4.3,4.6,'far'))]
    B+=far
    F_=at('fh','hip',Hp,q['pa']); q['fr']=reach(F_,q['fr'],F1+F2-.4); a1,k,a2=ik(F_,q['fr'],F1,F2,q['fk'])
    part(*limb('m_ffo',(112.5,139),0,q['fr'],q['fa'])); fn(cap,k,fp(k,a2,F2-1),2.0,1.8,'fbone'); part(*limb('m_fsh',(119,126),116.5,k,a2)); fn(cap,F_,k,2.2,2.2,'bone'); part(*limb('m_fth',(109,118),38.7,F_,a1)); fk_=a1
    N_=at('nh','hip',Hp,q['pa']); q['n']=reach(N_,q['n'],N1+N2-.4); b1,k2,b2=ik(N_,q['n'],N1,N2,q['nk'])
    part(*limb('m_nfo',(94,143),0,q['n'],q['na'])); fn(cap,N_,k2,2.6,2.4,'bone'); part(*limb('m_nsh',(100,130),114.8,k2,b2))
    sw=max(-30,min(30,q['k']+.35*((b1-104)+(fk_-39))/2)); part(*limb('m_skirt',(102,116),0,(Wt[0]-1,Wt[1]+2),q['pa']+sw))
    part(*limb('m_torso',J['waist'],0,Wt,t)); hx,hy=q['hp']; head=('part',limb(q['h'],NECK,0,(neck[0]+hx,neck[1]+hy),q['ha']))
    st=[('fn',staff,(o,q['s'],q['orb']))]+ffo+[('part',limb('m_ffist',(127,117),25,fh,q['ff']-q.get('fw',0)))]
    near=[('fn',flap,([fp(e,q['u']+90,4.2),fp(e,q['f'],3),fp(e,q['f'],A2*.55),fl(fp(e,q['f'],2),q['L'])],)),('fn',cap,(sh,e,4.4,4.5,'robe')),('fn',cap,(fp(e,q['f'],A2*.4),fp(e,q['f'],A2-2),1.7,1.6,'bone')),('part',limb('m_nhand',(92,121),70,h,q['f'])),('fn',cap,(e,fp(e,q['f'],A2*.42),4.4,4.5,'robe'))]
    B+=[head]+st+near if not q['top'] else st+near+[head]
    q['parts']=dict(near=near,far=far+ffo); q['sk']=dict(sh=sh,e=e,h=h,fsh=fsh,fe=fe,fh=fh,o=o); q['tip']=fp(o,q['s'],25); return B,q
FLOOR=149; UP=[0]
def rotate(px,n,x,y,a):
    X,Y=round(x),round(y)
    if round(a/3)*3%360==0:
        cx,cy=C[n]; X,Y=round(x-cx),round(y-cy)
        for (i,j),c in RAW[n].items(): px[X+i,Y+j]=c
        return
    for (i,j),c in LO.rot(n,round(a/3)*3%360).items(): px[X+i,Y+j]=c
def draw(B):
    px={}; OWN.clear()
    for it in B:
        if it[0]=='part': rotate(px,*it[1])
        else: it[1](px,*it[2])
    up=UP[0]=max(0,max(y for _,y in px)-FLOOR); im=Image.new('RGBA',(W,H)); p=im.load()
    for (x,y),c in px.items():
        if 0<=x<W and 0<=y-up<H: p[x,y-up]=c
    return clean(im)
def clean(im,lim=9):
    import numpy as np; from scipy import ndimage as nd
    a=np.array(im); L,n=nd.label(a[...,3]==0); z=nd.sum(a[...,3]==0,L,range(1,n+1))
    for i,v in enumerate(z):
        if v<=lim: a[L==i+1]=PAL['g']
    return Image.fromarray(a)
def show(ims,out,k,B,cols=4):
    w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(ims)//cols)*h),(92,92,108))
    for i,f in enumerate(ims): g=f.crop(B).resize((w,h),0); S.paste(g,(i%cols*w,i//cols*h),g)
    S.save(out)
if __name__=='__main__':
    f=draw(pose()[0]); g=draw(pose(two=1,FH=(126,104),s=-95,orb=2,h='m_head2',ta=-4)[0]); print(pose()[1]['gap'])
    show([SRC,f,g],'t.png',8,(74,62,160,154),3)
