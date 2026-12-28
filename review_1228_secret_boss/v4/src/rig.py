"""해골 관절 인형. 자세 = 골반 위치·기울기 + 팔·칼의 화면 각도(0 오른쪽, 90 아래, -90 위) + 두 발목 자리(다리는 역운동학)"""
import math
from PIL import Image
import loose as Z
from loose import *
TH="""
.KKKKKK.
KfhhhhgK
KehhhhgK
.KghhgK.
..KhhK..
..KghK..
..KghK..
..KghK..
..KghK..
..KghK..
.KfhhgK.
KfhhhhgK
KdghhgeK
.KKKKKK.""".strip('\n').split('\n')
FS_="""
.KKKKK.
KefffdK
.KeedK.
..KdcK.
..KecK.
..KecK.
..KecK.
..KdcK.
..KdcK.
.KdccK.
.KccbK.
.KKKKK.""".strip('\n').split('\n')
def add(n,raw):
    RAW[n]=raw; L[n]=strip(raw); C[n]=cen(L[n])
hd=merge('skull','jaw','helmet'); add('head',hd); add('head0',{k:(K if c==A['E'] else c) for k,c in hd.items()}); add('head2',{k:(A['F'] if c==A['E'] else c) for k,c in hd.items()})
jo={}                                                                    # 벌린 턱
for k,c in hd.items():
    if k in PT['jaw']: jo[k[0],k[1]+2]=c
    else: jo[k]=c
for k in PT['jaw']:
    for d in(0,1): jo.setdefault((k[0],k[1]+d),A['i'])
    if k[1]==95: jo[k]=A['i']; jo[k[0],96]=A['i']
add('headj',jo); add('headj0',{k:(K if c==A['E'] else c) for k,c in jo.items()})
add('nthigh',ascii_(TH,86,118)); add('nshin',{k:c for k,c in PT['near_leg'].items() if k[1]<=143}); add('nfoot',{k:c for k,c in PT['near_leg'].items() if k[1]>=142})
add('fshin',ascii_(FS_,100,126)); add('ffoot',PT['far_foot'])
add('fthigh',{k:c for k,c in PT['far_thigh'].items()})
fa=RAW['far_arm']; add('fup',{k:c for k,c in fa.items() if k[1]<=110}); add('ffo',{k:c for k,c in fa.items() if k[1]>=108})
ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def R2(v,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return v[0]*c-v[1]*s,v[0]*s+v[1]*c
J=dict(hip=(92,117),waist=(92,111),neck=(97,95),sh=(84,97),el=(76,107),ha=(80,121),fsh=(104,102),fel=(105,109),fwr=(115,119),nh=(90,119),fh=(100,118))
def limb(n,p,a0,pt,a):
    """부위 n의 관절 p(원래 자리)를 pt에 두고 원래 각도 a0에서 a로"""
    d=a-a0; v=R2((C[n][0]-p[0],C[n][1]-p[1]),d); return n,(pt[0]+v[0],pt[1]+v[1],d)
def ik(h,t,l1,l2,side=1):
    dx,dy=t[0]-h[0],t[1]-h[1]; d=max(min(math.hypot(dx,dy),l1+l2-.3),abs(l1-l2)+.5); b=math.degrees(math.atan2(dy,dx)); c=math.degrees(math.acos((l1*l1+d*d-l2*l2)/(2*l1*d)))
    a1=b-side*c; k=(h[0]+l1*math.cos(math.radians(a1)),h[1]+l1*math.sin(math.radians(a1))); return a1,k,ang(k,t)
def curve(x,x0,x1,sag): t=(x-x0)/(x1-x0); return round(sag*(2*t-1)**2)
RW,RD=(150,38,40,255),(84,26,34,255)   # 칼자루 끈: 뼈 색과 갈라지게 어두운 붉은색
SAG=6; LQ0,LQ1,LQ2=(18,18,28,255),(34,34,50,255),(118,124,150,255)   # 옻칠 검정 두 단 + 밝은 선
def saya_art(hilt):
    """칼집(오른쪽이 입구, 왼쪽이 끝) + 꽂힌 칼자루. 검은 옻칠 + 가는 밝은 선, 끝이 아래로 처지는 휨"""
    o={}; cv=lambda x: curve(x,0,60,SAG)
    for x in range(0,47):
        y=cv(x)
        for k,c in((-1,LQ1),(0,LQ2),(1,LQ0)):
            if not(x<1 and k!=0): o[x,y+k]=c
        if x<4: o[x,y-1]=A['w']; o[x,y]=A['u']; o[x,y+1]=A['s']                    # 끝 쇠 장식(고지리)
        if x in(27,28): o[x,y-1]=RW; o[x,y]=RD; o[x,y+1]=RD                        # 끈
        if x in(45,46): o[x,y-1]=A['w']; o[x,y]=A['u']; o[x,y+1]=A['s']            # 입구 쇠
    if hilt:
        y0=cv(48)
        for x,h in((47,3),(48,4),(49,3)):                                           # 둥근 쇠 코등이
            for k in range(-h,h+1): o[x,y0+k]=A['w'] if x==48 and k<0 else A['u'] if x==48 or k<0 else A['s']
        for x in range(50,67):
            y=cv(x)
            for k in(-1,0,1): o[x,y+k]=RW if (x+k)%4==0 else RD if (x+k)%4==1 else A['i']
        for k in(-1,0,1): o[67,cv(67)+k]=A['u']
    return o
def katana_art(f=1):
    """뽑은 카타나(왼쪽이 자루, 오른쪽이 끝). f=1 날이 아래, -1 날이 위. 길이 60px 고정, 끝으로 갈수록 등 쪽으로 휨"""
    o={}
    for x in range(0,14):
        for k in(-1,0,1): o[x,k*f]=A['u'] if x==0 else RW if (x+k)%4==0 else RD if (x+k)%4==1 else A['i']
    for x,h in((14,3),(15,4),(16,3)):
        for k in range(-h,h+1): o[x,k*f]=A['w'] if x==15 and k*f<0 else A['u'] if x==15 or k*f<0 else A['s']
    for x in range(17,60):
        y=-round(5*((x-16)/43)**2)
        for k,c in((-1,'s'),(0,'u'),(1,'w')):
            if x>=58 and k==1 or x>=59 and k==-1: continue
            o[x,(y+k)*f]=A[c]
    return o
def kat(a,f,cut=99):
    """손(0,0) 기준으로 각도 a의 칼. 안쪽 좌표로 되돌려 색을 정함. cut = 칼집에 들어간 앞쪽은 안 그림(자루부터의 길이)"""
    o={}; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); q=K if 'K' in globals() else (7,6,6,255)
    for Y in range(-60,61):
        for X in range(-60,61):
            u=X*ca+Y*sa+KG[0]; v=(-X*sa+Y*ca)*f
            if not -.5<=u<59.5 or u>cut: continue
            d=v+(5*((u-16)/43)**2 if u>16 else 0); x=round(u)
            if u<13.5:
                if abs(d)<=1.5: k=round(d); o[X,Y]=A['u'] if u<.5 else RW if (x+k)%4==0 else RD if (x+k)%4==1 else A['i']
            elif u<16.5:
                if abs(d)<=(4.3 if abs(u-15)<=.6 else 3.3): o[X,Y]=A['w'] if abs(u-15)<=.6 and v*f<0 else A['u'] if v*f<0 or abs(u-15)<=.6 else A['s']
            else:
                lo,hi=(-1.5,1.5) if u<56 else (-1.5,1.5-(u-56)*.8)
                if lo<=d<=hi: o[X,Y]=A['s'] if d<-.5 else A['u'] if d<.5 else A['w']
    for (X,Y) in list(o):
        for a_,b_ in((1,0),(-1,0),(0,1),(0,-1)):
            if (X+a_,Y+b_) not in o: o[X+a_,Y+b_]=q
    return o
KG=(8,0); KT=lambda f:(59,-5*f); add('katf',katana_art(-1))
add('saya1',saya_art(True)); add('saya0',saya_art(False)); add('katana',katana_art())
_s=saya_art(True); add('scab',_s); add('hilt',_s); L['hilt']={k:c for k,c in L['hilt'].items() if k[0]>=42}   # 같은 중심, 앞쪽 층(입구·코등이·자루)만
_f={k:c for k,c in RAW['ffo'].items() if k[1]<=118 and k[0]<=116}; _q=ascii_(['KKKKKK','KegfdK','KfgedK','KdedcK','KcdcbK','KKKKKK'],113,116); _f.update(_q); add('ffg',_f)
L_t={k:c for k,c in _s.items() if 47<=k[0]<=49}; add('tsuba',_s); L['tsuba']={k:c for k,c in L['tsuba'].items() if 47<=k[0]<=50 and k in _s or k[0] in(46,47,48,49,50) and k not in _s}
MOUTH=(47,curve(47,0,60,SAG)); GRIP=(59.5,curve(59.5,0,60,SAG))
DEF=dict(p=(0,0),pa=0,ta=0,ha=0,u=ang(J['sh'],J['el']),f=ang(J['el'],J['ha']),s=22,fu=ang(J['fsh'],J['fel']),ff=ang(J['fel'],J['fwr']),n=(82,144),na=0,fr=(102,137),fa=0,h='head',nk=1,fk=1,top=0)
def reach(h,t,r):
    """발목이 다리 길이보다 멀면 같은 높이에서 당겨 온다"""
    if math.dist(h,t)<=r: return t
    dy=t[1]-h[1]
    if abs(dy)>=r-1: dy=math.copysign(r-1,dy)
    return h[0]+math.copysign(math.sqrt(r*r-dy*dy),t[0]-h[0]),h[1]+dy
def lagged(d):
    """허리 옷자락을 아래로 갈수록 d px까지 늦게 끌리게 민 부위"""
    n=f'hip{d}'
    if n not in L:
        ys=[y for _,y in L['hip']]; y0,y1=min(ys)+6,max(ys); L[n]={(x+round(d*max(0,(y-y0)/(y1-y0))),y):c for (x,y),c in L['hip'].items()}; C[n]=C['hip']
    return n
def smear(sh,q):
    """칼이 지나간 부채꼴. sm=(시작 칼 각도, 시작 손(hr), 세로 눌림). 앞 가장자리 = 지금 칼, 칼날 바깥 65%에 걸침.
    지나온 쪽으로 갈수록 얇고 옅어져 뾰족하게 끝나고, 안쪽은 단계로 옅어짐. 돌려주는 값 = {자리: (색, 진하기)}"""
    a0,(ha0,hd0),ys=q['sm']; a1=q['cs']; ha1,hd1=q['hr']; I={}; N=420; f=1 if q.get('e',1)>0 else -1; U=51
    ty=q['tip'][1]; base=min(ty,146) if ty>136 else 146
    for i in range(N+1):
        t=i/N; a=a0+(a1-a0)*t; hh,d=ha0+(ha1-ha0)*t,hd0+(hd1-hd0)*t; hx,hy=sh[0]+d*math.cos(math.radians(hh)),sh[1]+d*math.sin(math.radians(hh)); y_=ys+(1-ys)*t**3
        ve=R2((U,-5*f),a)[1]*y_; lim=base-13*(1-t)**1.3
        if hy+ve>lim and ve>0: y_*=max(0,lim-hy)/ve                                  # 바닥에 잘리지 않게 호를 올림
        w=28*t**1.05; u0=U-w; u1=U-5*max(0,(t-.88)/.12)**2                             # 칼끝 쪽은 날 안으로 둥글게 말려 들어감
        u=u0
        while u<=u1:
            r=(u-u0)/max(w,1); g=t**1.15*min(1,.18+r/.6); v=R2((u,-5*max(0,(u-8)/43)**2*f),a); k=(round(hx+v[0]),round(hy+v[1]*y_)); I[k]=max(I.get(k,0),g); u+=.25
    o={}
    for k,g in I.items():
        for lo,c,al in((.84,(214,226,230),.80),(.68,(194,210,217),.70),(.52,(172,190,200),.59),(.37,(150,170,182),.47),(.23,(128,148,163),.35),(.12,(112,130,147),.24),(.05,(100,118,136),.15)):
            if g>=lo: o[k]=(c,al); break
    return o
def pose(**q):
    q={**DEF,**q}; dx,dy=q['p']; H=(J['hip'][0]+dx,J['hip'][1]+dy); B=[]
    at=lambda j,o,O,a:(lambda v:(O[0]+v[0],O[1]+v[1]))(R2((J[j][0]-J[o][0],J[j][1]-J[o][1]),a))
    Wt=at('waist','hip',H,q['pa']); t=q['ta']
    sh,fsh,neck=(at(j,'waist',Wt,t) for j in('sh','fsh','neck'))
    l=lambda a,b:math.dist(J[a],J[b])
    fp=lambda P,a,d:(P[0]+d*math.cos(math.radians(a)),P[1]+d*math.sin(math.radians(a)))
    if 'grip' in q:                                                          # 칼집 입구 자리(mouth)·칼집 각도(sa) → 두 손을 역운동학으로
        nm='scab'; g0=C[nm]; m=q['mouth']; v=R2((g0[0]-MOUTH[0],g0[1]-MOUTH[1]),q['sa']); say=(nm,(m[0]+v[0],m[1]+v[1],q['sa']))
        v=R2((GRIP[0]-MOUTH[0],GRIP[1]-MOUTH[1]),q['sa']); gp=(m[0]+v[0],m[1]+v[1]); q['gp']=gp
        q['u'],_,q['f']=ik(sh,gp,12.8,14.6,q.get('ek',-1)); v=R2((-7,1),q['sa']); q['fu'],_,q['ff']=ik(fsh,(m[0]+v[0],m[1]+v[1]),8.5,16.5,q.get('fek',-1)); hil=('hilt',say[1]); tsu=('tsuba',say[1])
    if 'cut' in q:                                                           # 뽑은 칼: hr=(어깨에서 손까지 각도, 거리), s=칼 각도, e=날 방향(1 아래, -1 위)
        if 'dep' in q and q.get('fix'):
            u_=59-q['dep']; q['cs']=q['sa']+180+math.degrees(10*(u_-16)/43**2)+12.8; q['cl']=u_+1; v=R2((u_-KG[0],-5*((u_-16)/43)**2),q['cs']); T_=(q['mouth'][0]-v[0],q['mouth'][1]-v[1]); q['hr']=(ang(sh,T_),math.dist(sh,T_)); q['miss']=max(0,q['hr'][1]-27.1)
        a_,d_=q['hr']; q['u'],k_,q['f']=ik(sh,fp(sh,a_,d_),12.8,14.6,q.get('ek',-1)); h_=fp(k_,q['f'],14.6)
        if 'dep' in q and not q.get('fix'): u_=59-q['dep']; q['cl']=u_+1; v=R2((u_-KG[0],-5*((u_-16)/43)**2),q['cs']); q['mouth']=(h_[0]+v[0],h_[1]+v[1]); q['sa']=q['cs']-180-math.degrees(10*(u_-16)/43**2)-12.8   # 칼과 칼집의 휨이 입구에서 이어지게
        m=q['mouth']; v=R2((C['saya0'][0]-MOUTH[0],C['saya0'][1]-MOUTH[1]),q['sa']); say=('saya0',(m[0]+v[0],m[1]+v[1],q['sa']))
        v=R2((-7,1),q['sa']); fg=q.get('fg',(m[0]+v[0],m[1]+v[1])); q['fu'],_,q['ff']=ik(fsh,fg,8.5,16.5,q.get('fek',-1))
    fh=at('fh','hip',H,q['pa']); q['fr']=reach(fh,q['fr'],23); a1,k,a2=ik(fh,q['fr'],12,11.5,q['fk']); B+=[limb('ffoot',(102,137),0,q['fr'],q['fa']),limb('fshin',(103.5,126.5),91,k,a2),limb('fthigh',J['fh'],ang((100,118),(109,125)),fh,a1)]
    fe=fp(fsh,q['fu'],8.5); fr=[limb('fup',J['fsh'],ang(J['fsh'],J['fel']),fsh,q['fu']),limb('ffg' if 'grip' in q or 'cut' in q else 'ffo',J['fel'],ang(J['fel'],J['fwr']),fe,q['ff'])]; B+=([] if 'grip' in q else fr)
    if 'grip' in q or 'cut' in q and (q.get('fix') or not q.get('in')): B.append(say)
    nh=at('nh','hip',H,q['pa']); q['n']=reach(nh,q['n'],27.4); a1,k,a2=ik(nh,q['n'],12.5,15.5,q['nk']); B+=[limb('nthigh',(90,119),90,nh,a1),limb('nfoot',(82,144),0,q['n'],q['na']),limb('nshin',(88,130),ang((88,130),(82,144)),k,a2)]
    hipc=limb('hip',J['hip'],0,H,q['pa']); B.append((lagged(q['lag']),hipc[1]) if q.get('lag') else hipc)
    e=fp(sh,q['u'],l('sh','el')); h=fp(e,q['f'],l('el','ha')); m=math.degrees(math.asin(max(-1,min(1,(149.5-h[1])/50)))); q['s']=min(q['s'],m) if 0<q['s']<=90 else q['s']; g=fp(h,q['s'],20.5)      # 칼끝은 바닥에서 멈춤
    sw=('sword',(g[0],g[1],q['s']))
    B.append(limb('torso',J['waist'],0,Wt,t)); hh=limb('head',J['neck'],0,neck,q['ha']); hh=(q['h'],hh[1]) if 'j' not in q['h'] else limb(q['h'],J['neck'],0,neck,q['ha'])
    arm=(([fr[0]] if 0 else [])+[fr[0],hil,fr[1]] if 'grip' in q else [sw])+[limb('uarm',J['sh'],ang(J['sh'],J['el']),sh,q['u']),limb('farm',J['el'],ang(J['el'],J['ha']),e,q['f'])]
    B+= arm+[hh] if q['top'] else [hh]+arm
    if 'grip' in q: B.append(tsu)
    if 'cut' in q:
        kn='katana' if q.get('e',1)>0 else 'katf'; v=R2((C[kn][0]-KG[0],C[kn][1]-KG[1]),q['cs']); sw=(kn,(h[0],h[1],q['cs'],q.get('cl',99))); B=[b for b in B if b[0]!='sword']; v=R2((KT(q.get('e',1))[0]-KG[0],KT(q.get('e',1))[1]),q['cs']); q['tip']=(h[0]+v[0],h[1]+v[1]); q['hand']=h
        i=0 if q.get('bk') else next(i for i,b in enumerate(B) if b[0]=='uarm'); 
        if 'sm' in q: B[i:i]=[('smear',(sh,q))]; i+=1
        if q.get('fix'): B=[b for b in B if b not in fr]; i=next(i for i,b in enumerate(B) if b[0]=='uarm'); B[i:i]=[sw]+fr
        else: B[i:i]=[sw]+([say]+(fr if q.get('in')==2 else []) if q.get('in') else [])
        return B,q
    q['hand']=h; q['tip']=fp(h,q['s'],49); return B,q
def draw(B):
    im=Image.new('RGBA',(W,H)); p=im.load()
    for n,z_ in B:
        if n=='smear':
            for (X,Y),(c,k) in smear(*z_).items():
                if 0<=X<W and 0<=Y<H:
                    b=p[X,Y]; p[X,Y]=tuple(round(c[i]*k+b[i]*(1-k)) for i in range(3))+(255,) if b[3] else c+(round(255*k),)
            continue
        x,y,a,*z=z_
        X,Y=round(x),round(y)
        for (dx,dy),c in (kat(a,1 if n=='katana' else -1,z[0]) if n in('katana','katf') else rot(n,round(a/3)*3%360)).items():
            if 0<=X+dx<W and 0<=Y+dy<H: p[X+dx,Y+dy]=c
    return im
def frame(**q): B,r=pose(**q); return draw(B),r
