"""정예 기사 관절 인형. 해골 병사(C:/temp/skel)의 회전·관절 셈과 자세 자료를 가져다 씀. 생성 0"""
import sys,math,os; sys.path.insert(0,'C:/temp/skel')
import rig as SK, loose as LO
from rig import R2,ik,reach,ang
from PIL import Image
RAW,LL,C=LO.RAW,LO.L,LO.C; W,H=192,160; K=(0,0,0,255); SK.K=LO.K=K
SRC=Image.open('C:/GameDev/BeltScrollGame/art_preview/enemy_v2/elite_knight/idle/f00.png').convert('RGBA'); P=SRC.load()
PAL=dict(K=K,a=(16,14,20,255),b=(27,25,32,255),c=(39,36,43,255),d=(49,47,52,255),e=(64,62,69,255),f=(82,79,85,255),g=(100,98,102,255),h=(129,127,127,255),
 R=(97,43,46,255),S=(74,31,36,255),T=(59,25,32,255),U=(49,25,32,255),B=(203,183,151,255),N=(145,125,91,255),w=(246,247,248,255),x=(213,216,221,255),y=(171,175,180,255),O=(158,76,61,255),Y=(219,173,137,255))
def strip(o):   # 이 그림의 외곽선은 순검정
    out={k for k,c in o.items() if c==K and any((k[0]+a,k[1]+b) not in o for a,b in((1,0),(-1,0),(0,1),(0,-1)))}
    return {k:c for k,c in o.items() if k not in out}
def add(n,o,c=None): RAW[n]=o; LL[n]=strip(o); C[n]=c or LO.cen(LL[n])
def art(t,ox=0,oy=0): return {(ox+x,oy+y):PAL[c] for y,r in enumerate(t.strip('\n').split('\n')) for x,c in enumerate(r) if c in PAL}
def px(f): return {(x,y):P[x,y] for y in range(H) for x in range(W) if P[x,y][3] and f(x,y)}
# ── 머리: 투구·해골 얼굴·목가리개
hd=px(lambda x,y:(y<=97 and 103<=x<=120 and not(y>=85 and x<=103)) or (98<=y<=101 and 105<=x<=119 and not P[x,y][:3] in((97,43,46),(59,25,32),(74,31,36),(49,25,32))) or (x==121 and 80<=y<=88))
add('e_head',hd)
E1,E2=PAL['O'],PAL['Y']
def eyes(o,m):
    r={}
    for k,c in o.items():
        if c==E1: c={0:PAL['b'],2:E2,3:(190,96,70,255)}.get(m,c)
        elif c==E2: c={0:K,2:(250,226,190,255)}.get(m,c)
        r[k]=c
    return r
add('e_head0',eyes(hd,0)); add('e_head2',eyes(hd,2)); add('e_head3',eyes(hd,3))
C['e_head0']=C['e_head2']=C['e_head3']=C['e_head']
# ── 어깨 갑옷 / 위팔 / 아래팔+주먹
add('e_paul',px(lambda x,y:85<=y<=99 and 87<=x<=103 and not(x>=103 and y>=96) and not(y<=87 and x>=102)))
add('e_uarm',art('''
.KKKKKKKK.
.KdeeddcK.
.KbccccbK.
.KdeeddcK.
.KbccccbK.
.KdeeddcK.
.KbccccbK.
.KKKKKKKK.
KgfeBBecbK
KhgfeedcbK
KgfeedcbaK
.KeddcbaK.
..KKKKKK..''',91,94))
add('e_farm',art('''
..KKKKKK..
.KhggfedK.
.KgfhfedK.
.KefhgedK.
.KefhfecK.
.KefgfecK.
.KdeffdcK.
.KKbbbbKK.
KeffggfedK
KgfffeeddK
KghgfeedcK
KefeefedcK
.KdeddcbK.
..KKKKKK..''',86,108))
# ── 몸통: 원래 픽셀 + 어깨·머리에 가렸던 자리
to=art('''
.....KKKKKKKKKKK......
...KKbbbcccTSSUTKK....
..KbbccbcTTSSSUUTbK...
.KabccdbTSRSSSSTUabK..
.KabcddbSRRRSRRSSTbaK.
.KaabcdcSRRRRRRRSSTbK.
.KabacdcSRRSSRRSSSTbK.
.KaabcdbSRSSSRSSRSTaK.
..KabcdcSSRRRSRRSTbaK.
..KaabcSRRSSRRRSTTaK..
..KaabTSSRRRSRRSTbaK..
...KabTTSSRRRSSTTbK...
...KaabTTTSSSTTTbaK...
...KKKKKKKKKKKKKKKK...
...KdeeedefgeddcbbK...
...KcddddcdedccbbaK...
....KKKKKKKKKKKKKK....''',97,98)
for k in list(to):
    if k in {} : pass
add('e_torso',to)
# ── 엉덩이와 앞자락
add('e_hip',art('''
.KKKKKKKKKKKKK.
KedKSTTSTTTTKdK
KfeKSSRSSTRRKeK
KgeKTRRSSRRSKdK
KfdKTRRSSRRSKcK
.KK.KKKKKKKKKK.''',100,115))
# 앞자락: 무릎까지, 다리를 따라 흔들림
add('e_skirt',art('''
KSTTSTTTTUTK
KSSRSSTRRTUK
KTRRSSRRSTUK
KTRRSSRRSSTK
KSRRSRRRSSTK
KTRRSSRRRSTK
KTRRSSRRRSUK
KTSRRSRRRSTK
KTSRRSRRSSTK
KTTRRSSRRSUK
KTTRRRSRRSTK
KUSRRRSRRSUK
KUSRRRSRSSTK
.KTRRRSKSRTK
.KTSRRK.KRSK
.KUSRSK.KTSK
..KSRK...KK.
...KK.......''',102,116))
# ── 허리 뒤 천
add('e_cape',art('''
.KKKKKK.
KTSRSTUK
KSRRSTUK
KSRRSSTK
KSRRRSTK
KSRRRSTK
KTSRRSTK
KTSRRSTK
KTSRRRTK
KSSRRRTK
KSRRSRSK
KSRRSRSK
KSRSTRSK
KRRSKRSK
KRSK.KRK
KSK...K.
.K......''',90,114))
# ── 다리: 허벅지·정강이(무릎 갑옷)·발. n = 앞, f = 뒤(어두움)
TH='''
..KKKKKK..
.KfgfedcK.
KegfhfedcK
KefghfedcK
KdfghfedcK
KdefgfedbK
.KdfgfecK.
.KdefedcK.
.KcdeddbK.
.KbcddcbK.
.KabccbaK.
.KabccbaK.
..KKKKKK..'''
SH='''
.KKKKKKKK.
.KfghgfeK.
KeghhgfedK
KefghgfedK
KdefggfecK
.KKbbbbKK.
.KdeggfdK.
.KdehgfcK.
.KdehgfcK.
.KdeggfcK.
.KcdggecK.
.KcdgfecK.
.KcdfeebK.
.KbcdedbK.
.KbcdedbK.
..KKKKKK..'''
FO='''
.KKKKKKK...
.KdefedcK..
.KKbbbbKK..
.KcdfgfdK..
KbdfgggfdK.
KcdefhhgedK
KbbcccccbbK
.KKKKKKKKK.'''
dk=str.maketrans('hgfedcb','fedcbba')
add('e_nth',art(TH,96,116)); add('e_nsh',art(SH,92,128)); add('e_nfo',art(FO,90,142))
TF=TH.translate(dk).split('\n'); TF[6]='.KBBdcbaK.'; TF[7]='.KcBNcbaK.'
add('e_fth',art('\n'.join(TF),108,115)); _a=SH.strip('\n').split('\n'); _b=SH.translate(dk).strip('\n').split('\n'); add('e_fsh',art('\n'.join([r.translate(str.maketrans('hg','gf')) for r in _a[:5]]+_b[5:]),112,125)); add('e_ffo',art(FO.translate(dk),111,135))
FU='''
.KKKKKKK.
KabccdcbK
KbaabbbaK
KabcdccbK
KbaabbbaK
KabcdccbK
KaabbbaaK
KabccdcbK
.KKKKKKK.'''
FF='''
.KKKKKKK.
.KacdcbK.
.KabcbaK.
.KacdcbK.
.KabcbaK.
KKccccbKK
KcdeddcbK
KbeddecbK
KcdcddcaK
.KbccbaK.
..KKKKK..'''
add('e_fpa',art('''
..KKKK...
.KefedKK.
KdefgfdcK
KcdfgfecK
KbcdefecK
KabcdedbK
.KabbccK.
..KKKKK..''',115,95))
_pr=lambda x,y:(x-118)*.69+(y-102)*.72
_fa=lambda x,y:101<=y<=118 and x>=118 and not(y<=104 and x<=118) and abs(-(x-118)*.72+(y-102)*.69)<=6.6 and (y<109 or x>=119)
add('e_fup',px(lambda x,y:_fa(x,y) and _pr(x,y)<=11)); add('e_ffa',px(lambda x,y:_fa(x,y) and _pr(x,y)>=7.5))
# ── 칼(눕혀 그림, 손 = (0,0))
def sword():
    o={}
    def r(x0,x1,y0,y1,c):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): o[x,y]=PAL[c]
    r(-9,-7,-2,1,'f'); r(-8,-7,-2,-1,'h'); r(-6,4,-1,0,'c'); 
    for x in(-5,-2,1): o[x,-1]=o[x,0]=PAL['e']
    r(5,7,-6,5,'f'); r(5,5,-6,5,'h'); r(7,7,-5,5,'d')
    for x in range(8,46):
        for y,c in zip(range(-3,3),'wyyfee'):
            t=max(0,(x-36)/9); lo=-3+t*4; hi=1-t*1.2
            if x>36 and not(lo-.3<=y<=hi+.3): continue
            if c=='w' and x<16: c='y'
            o[x,y]=PAL[c]
        if x>36:
            ys=[y for y in range(-3,3) if (x,y) in o]
            if ys: o[x,ys[0]]=PAL['w']
    return o
add('e_sword',sword()); C['e_sword']=(0.,0.); LL['e_sword']=sword()
J=dict(hip=(107,116),waist=(108,113),neck=(111,100),sh=(96,95),fsh=(118,102),nh=(101,119),fh=(112,118),cape=(97,115))
A1,A2,B1,B2=12,15,9,9; N1,N2,F1,F2=12,14,11,10.5
DEF=dict(p=(0,0),pa=0,ta=0,ha=0,u=112,f=68,s=26,fu=52,ff=52,n=(96,143),na=0,fr=(117,137),fa=0,h='e_head',nk=1,fk=1,top=0,c=14,k=0,hp=(0,0),pr=.45)
def cap(p0,p1,r0,r1,st='mail',far=0): return '*',(p0,p1,r0,r1,st,far)
def paint(px_,v):
    (x0,y0),(x1,y1),r0,r1,st,far=v; D=math.hypot(x1-x0,y1-y0) or .01; ux,uy=(x1-x0)/D,(y1-y0)/D; R=max(r0,r1)+1.5
    for y in range(int(min(y0,y1)-R),int(max(y0,y1)+R)+1):
        for x in range(int(min(x0,x1)-R),int(max(x0,x1)+R)+1):
            t=(x-x0)*ux+(y-y0)*uy; k=max(0,min(D,t)); r=r0+(r1-r0)*k/D; ex,ey=x-x0-ux*k,y-y0-uy*k; d=math.hypot(ex,ey)
            if d>r+.5: continue
            if d>r-.55: px_[x,y]=K; continue
            c=(x-x0)*-uy+(y-y0)*ux; lit=(-ex-ey)/max(r,1)      # 왼쪽 위에서 빛
            if st=='bone':     # 갑옷 틈의 뼈: 가운데 뼈, 위아래로 갑옷 단
                s_=t-D/2
                if abs(s_)<=1.1 and abs(c)<=r-1.2: q='B' if s_<=0 and not far else 'N'
                elif abs(s_)<=1.1: q='a'
                else: q='f' if lit>.3 else 'e' if lit>-.4 else 'c'
            else:              # 겹친 판: 두 줄마다 밝은 단과 그늘
                q=('e' if lit>.35 else 'd' if lit>-.35 else 'b') if int(t+40)%3 else ('b' if lit>-.2 else 'a')
            if far: q={'f':'d','e':'c','d':'b','c':'a','b':'a'}.get(q,q)
            px_[x,y]=PAL[q]
def band(o,a,r,far=0,h=2.6): return cap((o[0]-h*math.cos(math.radians(a)),o[1]-h*math.sin(math.radians(a))),(o[0]+h*math.cos(math.radians(a)),o[1]+h*math.sin(math.radians(a))),r,r,'bone',far)
def mid(a,b): return a+((b-a+180)%360-180)/2
def limb(n,p,a0,pt,a): 
    d=a-a0; v=R2((C[n][0]-p[0],C[n][1]-p[1]),d); return n,(pt[0]+v[0],pt[1]+v[1],d)
def pose(**q):
    q={**DEF,**q}; dx,dy=q['p']; Hp=(J['hip'][0]+dx,J['hip'][1]+dy); B=[]
    at=lambda j,o,O,a:(lambda v:(O[0]+v[0],O[1]+v[1]))(R2((J[j][0]-J[o][0],J[j][1]-J[o][1]),a))
    fp=lambda Q,a,d:(Q[0]+d*math.cos(math.radians(a)),Q[1]+d*math.sin(math.radians(a)))
    Wt=at('waist','hip',Hp,q['pa']); t=q['ta']; sh,fsh,neck,cp=(at(j,'waist',Wt,t) for j in('sh','fsh','neck','cape'))
    cp=at('cape','hip',Hp,q['pa'])
    B.append(limb('e_cape',(94,115),90,cp,90+q['c']))
    fe=fp(fsh,q['fu'],B1); B+=[cap(fsh,fe,3.6,3.2,far=1),limb('e_fup',(118,102),46,fsh,q['fu']),limb('e_ffa',(124.2,108.5),46,fe,q['ff'])]
    B.append(cap(Wt,(Hp[0]+1,Hp[1]+5),6.5,7)); fh=at('fh','hip',Hp,q['pa']); q['fr']=reach(fh,q['fr'],F1+F2-.4); a1,k,a2=ik(fh,q['fr'],F1,F2,q['fk']); af=a1
    B+=[limb('e_ffo',(116,137),0,q['fr'],q['fa']),cap(fh,k,5,4.2,far=1),limb('e_fsh',(116.5,127),90,k,a2),limb('e_fth',(112.5,117),90,fh,a1),band(fp(k,a1,-2.5),a1,3.4,1)]
    nh=at('nh','hip',Hp,q['pa']); q['n']=reach(nh,q['n'],N1+N2-.3); a1,k,a2=ik(nh,q['n'],N1,N2,q['nk']); an=a1
    B+=[limb('e_nfo',(95,143),0,q['n'],q['na']),cap(nh,k,5.4,4.4),limb('e_nth',(100.5,118),90,nh,a1),limb('e_nsh',(96.5,130),90,k,a2),band(fp(k,a1,-2.5),a1,3.6)]
    B.append(limb('e_fpa',(118.5,98.5),0,fsh,t+(q['fu']-52)*.3)); B.append(limb('e_hip',(107,116),0,Hp,q['pa']+q['k'])); sw=max(-34,min(34,q['k']+.45*((an-90+180)%360-180+(af-90+180)%360-180)/2)); B.append(limb('e_skirt',(107.5,117),0,at('waist','hip',Hp,q['pa']) if 0 else (Hp[0]+.5,Hp[1]+1),q['pa']*.6+sw)); B.append(cap(at('sh','waist',Wt,t) if 0 else (sh[0]+5*math.cos(math.radians(t)),sh[1]+4+5*math.sin(math.radians(t))),(Wt[0]-4,Wt[1]-2),4.2,3.4)); B.append(limb('e_torso',J['waist'],0,Wt,t))
    e=fp(sh,q['u'],A1); h=fp(e,q['f'],A2)
    m=math.degrees(math.asin(max(-1,min(1,(148-h[1])/46)))); q['s']=min(q['s'],m) if 0<q['s']<=90 else q['s']
    hx,hy=q['hp']; hh=limb(q['h'],J['neck'],0,(neck[0]+hx,neck[1]+hy),q['ha'])
    arm=[cap(sh,e,5,4.4),limb('e_uarm',(96,96),90,sh,q['u']),('e_sword',(h[0],h[1],q['s'])),limb('e_farm',(91,110.5),90,e,q['f']),band(fp(e,mid(q['u'],q['f']),0),mid(q['u'],q['f']),3.5,h=2)]
    up=(1-math.sin(math.radians(q['u'])))/2; du=((q['u']-DEF['u']-t)+180)%360-180; ang_=t+max(-75,min(75,du*(q['pr']+.15*up)))   # 팔을 들면 갑옷도 따라 올라가고 기욺
    pa=limb('e_paul',(96,94),0,(sh[0]+4*up,sh[1]-6*up),ang_)
    B+= [hh]+arm+[pa] if not q['top'] else arm+[pa,hh]
    q['hand']=h; q['tip']=fp(h,q['s'],46); return B,q
FLOOR=150
def draw(B):
    px_={}
    for n,v in B:
        if n=='*': paint(px_,v); continue
        x,y,a=v
        X,Y=round(x),round(y); st=3
        for (dx,dy),c in LO.rot(n,round(a/st)*st%360).items(): px_[X+dx,Y+dy]=c
    up=max(0,max(y for _,y in px_)-FLOOR); im=Image.new('RGBA',(W,H)); p=im.load()   # 누운 몸은 바닥 줄에 얹음
    for (x,y),c in px_.items():
        if 0<=x<W and 0<=y-up<H: p[x,y-up]=c
    return holes(im)
def holes(im,lim=25):   # 몸 안에 배경이 비치는 작은 칸을 그늘로 메움
    import numpy as np; from scipy import ndimage as nd
    a=np.array(im); L,n=nd.label(a[...,3]==0); z=nd.sum(a[...,3]==0,L,range(1,n+1))
    for i,v in enumerate(z):
        if v<=lim: m=L==i+1; a[m]=PAL['a']
    L,n=nd.label(a[...,3]>0,np.ones((3,3))); z=nd.sum(a[...,3]>0,L,range(1,n+1))
    for i,v in enumerate(z):
        if v<=8: a[L==i+1]=0
    return Image.fromarray(a)
def frame(**q): B,r=pose(**q); return draw(B),r
if __name__=='__main__':
    sys.path.insert(0,'C:/temp/fix0'); from grid import grid
    frame()[0].save('d0.png'); SRC.save('s0.png')
    grid(['C:/temp/ek2/s0.png','C:/temp/ek2/d0.png'],'d.png',9,2,(78,66,150,152))
