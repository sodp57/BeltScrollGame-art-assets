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
def saya_art(hilt):
    """칼집(오른쪽이 입구, 왼쪽이 끝, 날은 위) + 꽂힌 칼자루. 가운데가 높은 휨 3px"""
    o={}
    for x in range(0,47):
        y=curve(x,0,60,3)
        for k,c in((-1,'b'),(0,'a'),(1,'i')): 
            if not(x<1 and k!=0): o[x,y+k]=A[c]
        if x<3 or x in(22,23): o[x,y-1]=A['e']; o[x,y]=A['c']; o[x,y+1]=A['b']       # 끝 쇠, 끈 고리
        if x in(45,46): o[x,y-1]=A['f']; o[x,y]=A['d']; o[x,y+1]=A['c']            # 입구 쇠
    if hilt:
        for x in(47,48):
            for k in range(-3,4): o[x,curve(x,0,60,3)+k]=A['c' if x==47 else 'e']
        for x in range(49,66):
            y=curve(x,0,60,3)
            for k in(-1,0,1): o[x,y+k]=RW if (x+k)%4==0 else RD if (x+k)%4==1 else A['i']
        for k in(-1,0,1): o[66,curve(66,0,60,3)+k]=A['e']
    return o
def katana_art():
    """뽑은 카타나(왼쪽이 자루, 오른쪽이 끝, 날은 아래)"""
    o={}
    for x in range(0,14):
        for k in(-1,0,1): o[x,k]=A['d'] if x==0 else RW if (x+k)%4==0 else RD if (x+k)%4==1 else A['i']
    for x in(14,15):
        for k in range(-3,4): o[x,k]=A['c' if x==14 else 'e']
    for x in range(16,59):
        y=-round(3*((x-16)/44)**2)
        for k,c in((-1,'s'),(0,'u'),(1,'w')):
            if x>=57 and k==1 or x>=58 and k==-1: continue
            o[x,y+k]=A[c]
    return o
add('saya1',saya_art(True)); add('saya0',saya_art(False)); add('katana',katana_art())
_s=saya_art(True); add('scab',_s); add('hilt',_s); L['hilt']={k:c for k,c in L['hilt'].items() if k[0]>=42}   # 같은 중심, 앞쪽 층(입구·코등이·자루)만
_f={k:c for k,c in RAW['ffo'].items() if k[1]<=118 and k[0]<=116}; _q=ascii_(['KKKKKK','KegfdK','KfgedK','KdedcK','KcdcbK','KKKKKK'],113,116); _f.update(_q); add('ffg',_f)
MOUTH=(47,1); GRIP=(56.5,2)
DEF=dict(p=(0,0),pa=0,ta=0,ha=0,u=ang(J['sh'],J['el']),f=ang(J['el'],J['ha']),s=22,fu=ang(J['fsh'],J['fel']),ff=ang(J['fel'],J['fwr']),n=(82,144),na=0,fr=(102,137),fa=0,h='head',nk=1,fk=1,top=0)
def reach(h,t,r):
    """발목이 다리 길이보다 멀면 같은 높이에서 당겨 온다"""
    if math.dist(h,t)<=r: return t
    dy=t[1]-h[1]
    if abs(dy)>=r-1: dy=math.copysign(r-1,dy)
    return h[0]+math.copysign(math.sqrt(r*r-dy*dy),t[0]-h[0]),h[1]+dy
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
        q['u'],_,q['f']=ik(sh,gp,12.8,14.6,q.get('ek',-1)); v=R2((-3,1),q['sa']); q['fu'],_,q['ff']=ik(fsh,(m[0]+v[0],m[1]+v[1]),8.5,16.5,q.get('fek',-1)); hil=('hilt',say[1])
    fh=at('fh','hip',H,q['pa']); q['fr']=reach(fh,q['fr'],23); a1,k,a2=ik(fh,q['fr'],12,11.5,q['fk']); B+=[limb('ffoot',(102,137),0,q['fr'],q['fa']),limb('fshin',(103.5,126.5),91,k,a2),limb('fthigh',J['fh'],ang((100,118),(109,125)),fh,a1)]
    fe=fp(fsh,q['fu'],8.5); fr=[limb('fup',J['fsh'],ang(J['fsh'],J['fel']),fsh,q['fu']),limb('ffg' if 'grip' in q else 'ffo',J['fel'],ang(J['fel'],J['fwr']),fe,q['ff'])]; B+=([] if 'grip' in q else fr)
    if 'grip' in q: B.append(say)
    nh=at('nh','hip',H,q['pa']); q['n']=reach(nh,q['n'],27.4); a1,k,a2=ik(nh,q['n'],12.5,15.5,q['nk']); B+=[limb('nthigh',(90,119),90,nh,a1),limb('nfoot',(82,144),0,q['n'],q['na']),limb('nshin',(88,130),ang((88,130),(82,144)),k,a2)]
    hipc=limb('hip',J['hip'],0,H,q['pa']); B.append(hipc)
    e=fp(sh,q['u'],l('sh','el')); h=fp(e,q['f'],l('el','ha')); m=math.degrees(math.asin(max(-1,min(1,(149.5-h[1])/50)))); q['s']=min(q['s'],m) if 0<q['s']<=90 else q['s']; g=fp(h,q['s'],20.5)      # 칼끝은 바닥에서 멈춤
    sw=('sword',(g[0],g[1],q['s']))
    B.append(limb('torso',J['waist'],0,Wt,t)); hh=limb('head',J['neck'],0,neck,q['ha']); hh=(q['h'],hh[1]) if 'j' not in q['h'] else limb(q['h'],J['neck'],0,neck,q['ha'])
    arm=(([fr[0]] if 0 else [])+[fr[0],hil,fr[1]] if 'grip' in q else [sw])+[limb('uarm',J['sh'],ang(J['sh'],J['el']),sh,q['u']),limb('farm',J['el'],ang(J['el'],J['ha']),e,q['f'])]
    B+= arm+[hh] if q['top'] else [hh]+arm
    q['hand']=h; q['tip']=fp(h,q['s'],49); return B,q
def draw(B):
    im=Image.new('RGBA',(W,H)); p=im.load()
    for n,(x,y,a) in B:
        X,Y=round(x),round(y)
        for (dx,dy),c in rot(n,round(a/3)*3%360).items():
            if 0<=X+dx<W and 0<=Y+dy<H: p[X+dx,Y+dy]=c
    return im
def frame(**q): B,r=pose(**q); return draw(B),r
