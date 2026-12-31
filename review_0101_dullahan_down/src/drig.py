"""듀라한 관절 인형. 원본 대기 첫 장 픽셀 + 치수가 정해진 창 하나 + 목의 불꽃. 생성 0"""
import sys,math; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/smage')
from mrig import R2,ik,reach,LO,Image,ImageDraw,W,H,K,strip,add,rotate,show,limb,fp,RAW,LL,C
import mrig; from rev import tres
OLD=tres('../../temp/dull/src_dullahan.tres')   # 설치 전 원본(지금 게임 것은 새 그림이라 쓰면 안 됨)
OLD=OLD; SRC=OLD['idle'][0][0]; P=SRC.load()
PAL={k:(*v,255) for k,v in dict(e=(11,12,25),f=(23,22,38),g=(32,31,45),h=(39,39,51),i=(53,48,57),j=(57,58,68),k=(69,72,82),l=(102,80,72),m=(87,84,96),n=(70,102,105),o=(95,137,134),p=(120,122,132),q=(71,228,236),r=(179,188,201),s=(207,251,252)).items()}
INV={v:k for k,v in PAL.items()}
SY=lambda x:109.6+(x-75)*.458     # 원본 창대 줄
def raw(x,y): c=P[x,y]; return None if not c[3] else INV.get(c,'#')
def ch(x,y,fix):     # 창이 지나간 자리는 위 픽셀로 메움
    if fix and abs(y-SY(x))<=2.3:
        for d in(4,5,6): 
            c=raw(x,y-d)
            if c and c not in'l#': return c
        return 'g'
    return raw(x,y)
def grab(f,fix=1):
    o={}
    for y in range(84,151):
        for x in range(73,150):
            if f(x-73,y):
                c=ch(x,y,fix)
                if c: o[x,y]=PAL.get(c,K)
    return o
def fill(o,cells,c):
    for k in cells: 
        if k not in o or o[k]==K: o[k]=PAL[c]
    return o
R=lambda x0,x1,y0,y1:[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
add('d_paul',grab(lambda i,y:86<=y<=99 and 14<=i<=28 and not(y<=88 and i>=27)),(95,93))
add('d_uarm',grab(lambda i,y:99<=y<=108 and 12<=i<=22 and not(i>=20 and y>=104)),(89,105))
add('d_farm',grab(lambda i,y:107<=y<=121 and 13<=i<=25 and i<=22+(y-107)*.35 and i>=13+(y-107)*.42),(96,118))
to=grab(lambda i,y:85<=y<=112 and 24<=i<=43 and not(i>=41 and y>=104))
fill(to,[c for c in R(95,101,88,110) if (c[0]-101)**2/40+(c[1]-99)**2/130<=1 or (c[0]>=97 and c[1]>98)],'g'); fill(to,R(113,115,90,110),'f'); add('d_torso',to,(105,111))
hp=grab(lambda i,y:111<=y<=130 and 22<=i<=44 and not(i<=31 and y>=121) and not(i>=40 and y>=124) and not(y>=126 and i<32)); fill(hp,R(98,104,113,120),'g'); add('d_hip',hp,(106,113))
add('d_fpaul',grab(lambda i,y:85<=y<=98 and 38<=i<=47),(115,92))
add('d_fuarm',grab(lambda i,y:97<=y<=108 and 41<=i<=48),(117,106))
add('d_ffarm',grab(lambda i,y:107<=y<=121 and 40<=i<=51 and i>=40+(y-107)*.4),(121,117))
nt=grab(lambda i,y:120<=y<=134 and 20<=i<=31); fill(nt,R(97,103,120,126),'g'); add('d_nth',nt,(100,119))
add('d_nsh',grab(lambda i,y:131<=y<=143 and 18<=i<=28,0),(99,131)); add('d_nfo',grab(lambda i,y:142<=y<=149 and 18<=i<=28,0),(96,143))
add('d_fsh',grab(lambda i,y:128<=y<=140 and 34<=i<=43),(112,130)); add('d_ffo',grab(lambda i,y:138<=y<=144 and 34<=i<=48,0),(112,140))
J=dict(hip=(105,118),waist=(105,111),neck=(105,87),sh=(95,94),fsh=(115,94),nh=(100,119),fh=(111,119))
A1,A2,B1,B2=12.5,14.5,12.5,12; N1,N2,F1,F2=12.5,12.8,11.5,10.5
DEF=dict(p=(0,0),pa=0,ta=0,u=117,f=62,s=24.6,gp=0,fu=80,ff=70,n=(96,143),na=0,fr=(112,140),fa=0,nk=1,fk=1,k=0,H=None,FH=None,two=0,gd=16,tw=0,su=0,fsu=0,es=-1,fs=-1,fire=2,fi=0,sh=0,fd=(0,0))
TIP,BUTT=57,23; CONTACT=0
OWN={}
def cap(px,a,b,r0,r1,far=0,g='x'):
    own=OWN.setdefault(g,set()); (x0,y0),(x1,y1)=a,b; D=math.hypot(x1-x0,y1-y0) or .01; ux,uy=(x1-x0)/D,(y1-y0)/D; Rr=max(r0,r1)+1.5
    for y in range(int(min(y0,y1)-Rr),int(max(y0,y1)+Rr)+1):
        for x in range(int(min(x0,x1)-Rr),int(max(x0,x1)+Rr)+1):
            t=(x-x0)*ux+(y-y0)*uy; k=max(0,min(D,t)); r=r0+(r1-r0)*k/D; ex,ey=x-x0-ux*k,y-y0-uy*k; d=math.hypot(ex,ey)
            if d>r+.5: continue
            if d>r-.55: px[x,y]=K; continue
            lit=(-ex*.9-ey*.6)/max(r,1); q='j' if lit>.35 else 'h' if lit>-.2 else 'f'
            if int(t+40)%4==0: q={'j':'n','h':'f','f':'e'}[q]
            px[x,y]=PAL[{'j':'h','n':'i','h':'g','f':'e'}.get(q,q) if far else q]
def spear(px,o,a,gp=0):
    """o = 앞손. gp = 앞손이 창 기준점에서 자루 끝 쪽으로 미끄러진 칸(0~-19). 창 길이는 늘 80"""
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); x0,y0=o[0]-gp*c,o[1]-gp*s; out={}; fl=-1 if c<-.05 else 1
    for y in range(int(y0-62),int(y0+63)):
        for x in range(int(x0-62),int(x0+63)):
            u=(x-x0)*c+(y-y0)*s; w=(-(x-x0)*s+(y-y0)*c)*fl; q=None
            if -BUTT<=u<=-BUTT+2.6 and abs(w)<=1.3: q='p'
            elif -BUTT+2.6<u<34 and abs(w)<=1.05: q='l'
            elif 34<=u<41 and abs(w)<=1.5: q='o' if u<35.4 else 'r' if w<-.4 else 'p' if w<.6 else 'k'
            elif 40.5<=u<=TIP:
                hw=1.4+(u-40.5)*1.0 if u<43.2 else 4.0*(TIP-u)/(TIP-43.2)
                if abs(w)<=hw: q='s' if -1.4<w<=-.4 and u>46 else 'r' if w<=-.4 else 'p' if w<1.4 else 'm'
            if q: out[x,y]=PAL[q]
    for (x,y) in list(out):
        for i,j in((1,0),(-1,0),(0,1),(0,-1)): out.setdefault((x+i,y+j),K)
    px.update(out)
FIRE=[]
for f,_ in OLD['idle']:
    pp=f.load(); o={(x,y):pp[x,y] for y in range(60,86) for x in range(92,120) if pp[x,y][3] and pp[x,y][:3] in((71,228,236),(207,251,252))}; FIRE.append(o)
def fire(px,o,i,lv,sh,d):     # 뿌리는 목, 위로 갈수록 늦게 따라옴
    if lv<=0: return
    src=FIRE[i%len(FIRE)]
    src={(x+a,y+b):c for (x,y),c in src.items() for a in(0,.5) for b in(0,.5)}     # 촘촘히 찍어 줄이 안 끊기게
    k={1:.6,2:1,3:1.25}[lv]; w={1:.7,2:1,3:1.15}[lv]
    for (x,y),c in src.items():
        h=max(0,84-y); u=min(1,h/8)
        px[math.floor(o[0]+(x-105)*w+d[0]*u+sh*k*(h/10)**1.3+.01),math.floor(o[1]-h*k+d[1]*u*.6*k+.01)]=c
def pose(**q):
    q={**DEF,**q}; dx,dy=q['p']; Hp=(J['hip'][0]+dx,J['hip'][1]+dy)
    at=lambda j,o,O,a:(lambda v:(O[0]+v[0],O[1]+v[1]))(R2((J[j][0]-J[o][0],J[j][1]-J[o][1]),a))
    Wt=at('waist','hip',Hp,q['pa']); t=q['ta']; sh,fsh,neck=(at(j,'waist',Wt,t) for j in('sh','fsh','neck')); sh=(sh[0],sh[1]-q['su']); fsh=(fsh[0],fsh[1]-q['fsu'])
    m=((sh[0]+fsh[0])/2,(sh[1]+fsh[1])/2); sh,fsh=[(a[0]+(m[0]-a[0])*q['tw'],a[1]+(m[1]-a[1])*q['tw']) for a in(sh,fsh)]; q['gap']=0
    if q['H']: q['gap']+=max(0,math.dist(sh,q['H'])-A1-A2); q['u'],_,q['f']=ik(sh,q['H'],A1,A2,q['es'])
    e=fp(sh,q['u'],A1); h=fp(e,q['f'],A2); 
    if q['two']: q['FH']=fp(h,q['s'],q['gd'])
    if q['FH']: q['gap']+=max(0,math.dist(fsh,q['FH'])-B1-B2); q['fu'],_,q['ff']=ik(fsh,q['FH'],B1,B2,q['fs'])
    fe=fp(fsh,q['fu'],B1); fh=fp(fe,q['ff'],B2); B=[]
    part=lambda *a:B.append(('part',a)); fn=lambda f,*a:B.append(('fn',f,a))
    F_=at('fh','hip',Hp,q['pa']); q['fr']=reach(F_,q['fr'],F1+F2-.3); a1,k,a2=ik(F_,q['fr'],F1,F2,q['fk'])
    fa_=[('fn',cap,(fsh,fe,3.8,3.6,1)),('part',limb('d_fuarm',(117,106),82,fe,q['fu'])),('fn',cap,(fe,fp(fe,q['ff'],B2*.6),3.8,3.6,1)),('part',limb('d_ffarm',(121,117),70,fh,q['ff']))]
    if not q['two']: B+=fa_
    fn(cap,F_,k,4.6,4.2,1); part(*limb('d_ffo',(112,140),0,q['fr'],q['fa'])); part(*limb('d_fsh',(112,130),90,k,a2)); fk_=a1
    N_=at('nh','hip',Hp,q['pa']); q['n']=reach(N_,q['n'],N1+N2-.3); b1,k2,b2=ik(N_,q['n'],N1,N2,q['nk'])
    part(*limb('d_nfo',(96,143),0,q['n'],q['na'])); fn(cap,N_,k2,5,4.6); fn(cap,k2,fp(k2,b2,8),4,3.6); part(*limb('d_nsh',(99,131),104,k2,b2)); part(*limb('d_nth',(100,119),95,N_,b1))
    fn(cap,(Wt[0],Wt[1]-3),(Hp[0]+1,Hp[1]+1),8,8.5); sw=max(-22,min(22,q['k']+.25*((b1-97)+(fk_-87))/2)); part(*limb('d_hip',(106,113),0,(Wt[0]+1,Wt[1]+2),q['pa']+sw))
    dv=((q['fu']-80+180)%360-180); part(*limb('d_fpaul',(115,94),0,fsh,t+max(-50,min(30,dv*.35))))
    part(*limb('d_torso',J['waist'],0,Wt,t))
    _v=R2((0,-3-min(3,abs(t)*.04)),t); fn(fire,(neck[0]+_v[0],neck[1]+_v[1]),q['fi'],q['fire'],q['sh'],q['fd'])
    sp=[('fn',spear,(h,q['s'],q['gp']))]
    ds=((q['u']-117+180)%360-180)
    near=[('fn',cap,(sh,e,4.4,4.2)),('part',limb('d_uarm',(89,105),117,e,q['u'])),('fn',cap,(e,fp(e,q['f'],A2*.6),4.2,3.8)),('part',limb('d_farm',(96,118),62,h,q['f'])),('part',limb('d_paul',(95,94),0,fp(sh,q['u'],min(4,abs(ds)*.07)),t+max(-60,min(40,ds*.4))))]
    B+=sp+(fa_ if q['two'] else [])+near
    if q['two']: B.append(('part',limb('d_fpaul',(115,94),0,fsh,t+max(-50,min(30,dv*.35))))) if q['tw']<.35 else None
    B=[b for b in B if b]; o=fp(h,q['s'],-q['gp'])
    q['sk']=dict(sh=sh,e=e,h=h,fsh=fsh,fe=fe,fh=fh,o=o,neck=neck); q['tip']=fp(o,q['s'],TIP); q['butt']=fp(o,q['s'],-BUTT); return B,q
UP=mrig.UP
def draw(B,wide=0):     # wide: 256칸 그림(왼쪽 32칸 여백)
    if not wide: return mrig.draw(B)
    px={}; mrig.OWN.clear(); OWN.clear()
    for it in B: rotate(px,*it[1]) if it[0]=='part' else it[1](px,*it[2])
    up=UP[0]=max(0,max(y for _,y in px)-mrig.FLOOR); im=Image.new('RGBA',(256,H)); p=im.load()
    for (x,y),c in px.items():
        if 0<=x+32<256 and 0<=y-up<H: p[x+32,y-up]=c
    return mrig.clean(im)
if __name__=='__main__':
    B_,q=pose(); show([SRC,draw(B_)],'t.png',7,(64,64,176,154),3)
