"""검객 피격·넘어짐(한쪽 무릎)·무너짐·되살아남. 생성 0. atk.py·ronin.py의 자세를 그대로 써서 몸이 바뀌면 다시 돌리면 됨"""
import random
from atk import *
k_=dict(n=(68,144),na=0,fr=(116,141))
HURT=[(with_(0,p=(-7,5),pa=-4,ta=-2,ha=-20,h='headj',mouth=(94,116),sa=-8),4),(with_(0,p=(-6,6),pa=0,ta=6,ha=-10,h='headj',mouth=(96,117.5),sa=-12),7),(with_(0,p=(-4,5),ta=15,ha=2,mouth=(99,117),sa=-15),6)]
LAUNCH=[(with_(0,p=(-8,2),pa=-8,ta=-10,ha=-24,h='headj',mouth=(92,113),sa=-4,n=(80,140),na=-10,fr=(112,136),fa=-14),6),(with_(0,p=(-9,1),pa=-6,ta=-4,ha=-16,h='headj',mouth=(92,112),sa=-6,n=(74,139),na=10,fr=(110,135),fa=-8),12)]
DOWN=[(with_(0,p=(-4,15.5),pa=8,ta=42,ha=30,mouth=(99,128),sa=-10,**k_),5),(with_(0,p=(-4,14.5),pa=8,ta=36,ha=26,mouth=(99,127),sa=-10,**k_),7),(with_(0,p=(-4,15.5),pa=8,ta=40,ha=32,mouth=(99,128),sa=-10,**k_),24)]
WAKE=[(with_(0,p=(-4,14.5),pa=8,ta=28,ha=4,h='head2',mouth=(99,127),sa=-10,**k_),9),(low(8),8),(low(4),8),(low(1),6)]
RE=dict(hurt=HURT,launched=LAUNCH,knockdown=DOWN,wake_up=WAKE)
# ---- 조각: 대기 f00의 부위 자리 = HOME. 칼은 칼집에 든 채 한 덩어리(saya1), 머리는 두개골+투구
def home(q=None):
    q=q or IDLE[0][0]; B,r=pose(**q); H={}; O=[]
    for n,(x,y,a,*_) in B:
        if n in('hilt','tsuba'): continue
        if n=='scab': n='saya1'
        if n.startswith('head'):
            for m in('helmet','skull','helmo'): v=R2((C[m][0]-C['head'][0],C[m][1]-C['head'][1]),a); H[m]=(x+v[0],y+v[1],a); O.append(m)
        else: H[n]=(x,y,a); O.append(n)
    O.remove('saya1'); O.insert(O.index('uarm')-2 if 'uarm' in O else 0,'saya1'); return H,O
H0,ORD=home()
REST=dict(ffoot=(128,150,4),fshin=(120,146,70),fthigh=(74,146,14),fup=(112,146,30),ffg=(118,150,-28),nthigh=(82,150,84),nfoot=(132,151,-10),nshin=(110,151,52),hip=(104,146,8),torso=(90,146,62),
  uarm=(96,151,30),farm=(80,151,-60),helmet=(69,147,-72),skull=(103,140,12),helmo=(69,147,-72),saya1=(98,151,-4))
PILE=['fthigh','fshin','fup','ffg','hip','torso','helmet','nthigh','ffoot','saya1','skull','nshin','farm','uarm','nfoot']
low_=lambda n,a: bottom(n,round(a/3)*3%360)
def rest(n): x,b,a=REST[n]; return x,b-low_(n,a),a
FALL=dict(nfoot=(.13,0,3,.10,0),nshin=(.13,0,3,.12,0),nthigh=(.15,0,3,.12,0),ffoot=(.13,0,3,.10,0),fshin=(.14,0,3,.10,0),fthigh=(.15,0,4,.12,0),hip=(.15,0,3,.12,0),torso=(.17,0,4,.14,0),
  uarm=(.18,-30,6,.16,0),farm=(.17,-10,5,.14,0),fup=(.18,-20,5,.14,0),ffg=(.18,-10,5,.12,0),saya1=(.16,-10,6,.18,0),skull=(.20,-40,7,.18,0),helmet=(.19,-95,9,.20,-360),helmo=(.19,-95,9,.20,-360)); GR=1000.
def fall(n,t):
    x0,y0,a0=H0[n]; x1,y1,a1=rest(n); tr,v,h,db,sp=FALL[n]
    if t<=tr: return None
    u=t-tr; D=y1-y0; T0=T=(-v+math.sqrt(max(v*v+2*GR*max(D,1),0)))/GR; T=max(T,.20); e=a1+sp
    if u<T: k=u/T; return x0+(x1-x0)*k*.82,(min(y0+v*u+.5*GR*u*u,y1) if T==T0 else y0+D*k*k-10*k*(1-k)),a0+(e-a0)*k*.8
    u-=T
    if u<db: k=u/db; return x0+(x1-x0)*(.82+.18*k),y1-4*h*k*(1-k),a0+(e-a0)*(.8+.2*k)
    u-=db
    if u<db*.6: k=u/(db*.6); return x1,y1-h*k*(1-k),e
    return x1,y1,e
def parts(it): return draw([(m,s) for m,s in it])
def collapse():
    F=[(frame(**with_(0,p=(-6,5),ta=6,ha=-14,h='headj',mouth=(95,116.5),sa=-10))[0],4),(frame(**with_(0,p=(-4,6),ta=24,ha=22,h='head0',mouth=(99,118),sa=-14))[0],6)]
    for t,ms in((.20,3),(.25,3),(.30,3),(.35,3),(.40,3),(.45,3),(.50,4),(.56,4),(.63,4),(.71,5),(.80,6),(1.2,40)):
        F.append((parts([(n,fall(n,t) or H0[n]) for n in (ORD if t<.33 else PILE)]),ms))
    return F
R_=dict(nfoot=(.16,.36,0),nshin=(.20,.40,0),nthigh=(.24,.44,0),ffoot=(.18,.38,0),fshin=(.22,.42,0),fthigh=(.27,.45,0),hip=(.32,.50,-2),torso=(.37,.59,-3),fup=(.44,.64,-3),ffg=(.46,.68,-3),
  uarm=(.50,.70,-3),farm=(.55,.74,-2),skull=(.57,.79,-7),helmet=(.60,.90,0),helmo=(.60,.90,0),saya1=(.68,.90,-5))
def rise(n,t):
    x0,y0,a0=rest(n); x1,y1,a1=H0[n]; s,e,arc=R_[n]; a1=min((a1+360*k for k in(-1,0,1)),key=lambda v:abs(v-a0)); q=random.Random(n+str(round(t*100)))
    if t<s:
        j=0 if t<.05 else 1; pull=max(0,min(1,(t-(s-.14))/.14))**2*.22; a=a0+q.choice((-6,0,6) if n!='saya1' else (0,0,0))*j
        return x0+(x1-x0)*pull+q.choice((-1,0,1))*j,min(y0-q.choice((0,0,1))*j,REST[n][1]-low_(n,a)),a
    k=min(1,(t-s)/(e-s))
    if n in('helmet','helmo'):
        g=min(1,k/.68); g=g*g*(3-2*g); d=max(0,(k-.72)/.28); return x0+(x1-x0)*(.22+.78*g)-24*g*(1-g),y0+(y1-13-y0)*g+13*d*d,a0+(a1-a0)*g
    k2=k*k*(3-2*k); return x0+(x1-x0)*(.22+.78*k2),y0+(y1-y0)*k2+4*arc*k*(1-k),a0+(a1-a0)*k2
def revive():
    F=[]
    for t,ms in((0,4),(.06,3),(.11,3),(.16,2))+tuple((.20+.05*i,3) for i in range(14)):
        mv=[n for n in ORD if t>R_[n][0]+(R_[n][1]-R_[n][0])*(.3 if n in('skull','helmet','helmo','saya1') else .45)]; st=[n for n in PILE if n not in mv]; fr=[n for n in st if n in('saya1','skull')] if t>.30 else []
        hk=(t-.6)/.3; mv=[n for n in mv if n not in('helmet','helmo')]; st=[n for n in st if n!='helmet' or hk<=0]; bk=['helmet'] if 0<hk<.55 else []
        if hk>=.55: i=mv.index('skull'); mv[i:i+1]=['helmet','skull','helmo']
        eye='skull' if t<.05 else 'skull1' if t<.10 else 'skull2' if t<.2 else 'skull1'
        F.append((parts([(eye if n=='skull' else n,rise(n,t)) for n in bk+[n for n in st if n not in fr]+mv+fr]),ms))
    return F+[(frame(**with_(0))[0],2),(frame(**low(3,h='head2'))[0],5),(frame(**with_(-1))[0],4),(frame(**with_(0))[0],4)]
def allf(): return {**{n:[(frame(**q)[0],t) for q,t in X] for n,X in RE.items()},'collapse':collapse(),'revive':revive()}
if __name__=='__main__':
    for n,F in allf().items():
        c=6; k=4; S=Image.new('RGB',(c*110*k,-(-len(F)//c)*92*k),(60,64,80))
        for i,(f,_) in enumerate(F):
            g=f.crop((40,62,150,154)).resize((110*k,92*k),0); S.paste(g,(i%c*110*k,i//c*92*k),g); b=f.getbbox()
            if b[3]>153 or b[0]<1: print(n,i,b)
        S.save('r_'+n+'.png'); print(n,len(F),sum(t for _,t in F),'틱')
    ims=[Image.open('r_%s.png'%n) for n in RE]; S=Image.new('RGB',(2640,1472)); [S.paste(m,(0,i*368)) for i,m in enumerate(ims)]; S.save('r_react.png')
