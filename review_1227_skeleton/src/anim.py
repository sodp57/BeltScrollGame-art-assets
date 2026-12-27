"""무너짐·되살아남(생성 0). 부위마다: 떨어짐(중력) → 튐 → 멈춤 / 떨림 → 끌려옴 → 맞춰짐"""
import os,math,random
from PIL import Image
from loose import *
import idle
BODY=['far_low','far_thigh','far_arm','near_leg','hip','torso','helmet','skull','helmo','uarm','sword','farm']
# 무더기 자리: 중심 x, 바닥 줄(그림 맨 아래), 각도. PILE 차례 = 뒤에서 앞
REST=dict(far_low=(124,143,150),far_thigh=(72,142,20),far_arm=(116,143,-60),torso=(90,146,62),hip=(109,145,8),near_leg=(118,151,96),
  uarm=(97,152,38),farm=(84,151,-66),helmet=(70,147,-72),skull=(103,138,12),sword=(104,149,-8))
PILE=['far_low','far_thigh','far_arm','hip','torso','helmet','sword','skull','near_leg','farm','uarm']
def rest(n): x,b,a=REST[n]; return x,b-bottom(n,a),a
# ---- 무너짐: 풀리는 때, 처음 위로 튀는 빠르기, 튐 높이·시간, 도는 바퀴(도)
G=1000.
FALL=dict(near_leg=(.13,0,3,.12,0),far_low=(.13,0,3,.10,0),far_thigh=(.15,0,4,.12,0),hip=(.15,0,3,.12,0),torso=(.17,0,4,.14,0),
  uarm=(.18,-30,6,.16,0),farm=(.17,-10,5,.14,0),far_arm=(.18,-20,5,.14,0),sword=(.16,-10,7,.18,0),skull=(.20,-40,7,.18,0),helmet=(.19,-95,9,.20,-360))
HIT={0.:0,.05:-3,.10:-2,.13:-2}
def fall(n,t):
    x0,y0,a0=HOME[n]; x1,y1,a1=rest(n); tr,v,h,db,sp=FALL[n]; a1+=0
    if t<=tr: return None
    u=t-tr; D=y1-y0; T=(-v+math.sqrt(max(v*v+2*G*max(D,1),0)))/G; T0=T; T=max(T,.20); e=a1+sp
    if u<T:
        k=u/T; return x0-2+(x1-x0+2)*k*.82, (min(y0+v*u+.5*G*u*u,y1) if T==T0 else y0+D*k*k-10*k*(1-k)), a0+(e-a0)*k*.8
    u-=T
    if u<db: k=u/db; return x0-2+(x1-x0+2)*(.82+.18*k), y1-4*h*k*(1-k), a0+(e-a0)*(.8+.2*k)
    u-=db
    if u<db*.6: k=u/(db*.6); return x1, y1-h*k*(1-k), e
    return x1,y1,e
def draw(items):
    im=Image.new('RGBA',(W,H)); p=im.load()
    for n,(x,y,a),nm in items:
        X,Y=round(x),round(y)
        for (dx,dy),c in rot(nm,round(a/6)*6%360 if n!='sword' else round(a*2)/2%360).items():
            if 0<=X+dx<W and 0<=Y+dy<H: p[X+dx,Y+dy]=c
    return im
def eyes_off(o):
    for k in [k for k,c in o.items() if c==A['E']]: o[k]=K
def body(dx,dy,off=False,head=(0,0)):
    up=lambda x,y:(dx if y<118 else dx//2,dy)
    m={n:(dx,dy) for n in('torso','uarm','farm','hand','sword','far_arm')}
    m.update(skull=(dx+head[0],dy+head[1]),jaw=(dx+head[0],dy+head[1]+(1 if off else 0)),helmet=(dx+head[0],dy+head[1]),hip=(dx//2,dy))
    return compose(m,extra=eyes_off if off else None)
def collapse():
    F=[(body(-2,0,False,(-2,0)),60),(body(-1,1,True,(1,1)),70)]                 # 맞고 젖혀짐 → 눈빛이 꺼지며 고개가 떨어짐
    for t,ms in((.20,50),(.25,50),(.30,50),(.35,50),(.40,50),(.45,50),(.50,60),(.56,60),(.63,70),(.71,80),(.80,90),(1.2,600)):
        it=[]
        for n in (BODY if t<.33 else PILE):
            m='helmet' if n=='helmo' else n; s=fall(m,t) or HOME[m]; it.append((m,s,n))
        F.append((draw(it),ms))
    return F
# ---- 되살아남: 끌려 나서는 때, 맞는 때, 길의 솟음(음수 = 위로 휘어 감)
R=dict(near_leg=(.18,.38,0),far_low=(.20,.40,0),far_thigh=(.27,.45,0),hip=(.32,.50,-2),torso=(.37,.59,-3),far_arm=(.46,.68,-3),
  uarm=(.50,.70,-3),farm=(.55,.74,-2),skull=(.57,.79,-7),helmet=(.60,.90,0),sword=(.68,.90,-6))
def rise(n,t):
    x0,y0,a0=rest(n); x1,y1,a1=HOME[n]; s,e,arc=R[n]; a1=min((a1+360*k for k in(-1,0,1)),key=lambda v:abs(v-a0))
    q=random.Random(n+str(round(t*100)))
    if t<s:
        j=0 if t<.05 else 1                                                      # 무더기 떨림, 나서기 직전에는 몸 쪽으로 끌림
        pull=max(0,min(1,(t-(s-.14))/.14))**2*.22
        a=a0+q.choice((-6,0,6) if n!='sword' else (-1.5,0,1))*j
        return x0+(x1-x0)*pull+q.choice((-1,0,1))*j,min(y0-q.choice((0,0,1))*j,REST[n][1]-bottom(n,a)),a
    if n=='helmet':                                                             # 등 뒤로 올라 머리 위에 떴다가 내려와 씌워짐
        k=min(1,(t-s)/(e-s)); g=min(1,k/.68); g=g*g*(3-2*g); d=max(0,(k-.72)/.28)
        return x0+(x1-x0)*(.22+.78*g)-6*4*g*(1-g),y0+(y1-13-y0)*g+13*d*d,a0+(a1-a0)*g
    k=min(1,(t-s)/(e-s)); k2=k*k*(3-2*k); k2=k2 if k<1 else 1; g=.22+.78*k2
    return x0+(x1-x0)*g,y0+(y1-y0)*k2+4*arc*k*(1-k),a0+(a1-a0)*k2
def revive():
    F=[]
    for t,ms in((0,60),(.06,45),(.11,40),(.16,35))+tuple((.20+.05*i,50) for i in range(14))+((.90,35),):
        key=lambda n:'helmet' if n=='helmo' else n
        moving=[n for n in BODY if t>R[key(n)][0]+(R[key(n)][1]-R[key(n)][0])*(.45 if n not in('skull','helmet','helmo','sword') else .3)]
        still=[n for n in PILE if n not in moving]; front=[n for n in still if n in('sword','skull')] if t>.30 else []
        hk=(t-R['helmet'][0])/(R['helmet'][1]-R['helmet'][0]); moving=[n for n in moving if n not in('helmet','helmo')]; still=[n for n in still if n!='helmet' or hk<=0]
        back=['helmet'] if 0<hk<.55 else []
        if hk>=.55: moving.insert(moving.index('skull') if 'skull' in moving else len(moving),'helmet'); moving.insert(moving.index('skull')+1,'helmo')
        eye='skull' if t<.05 else 'skull1' if t<.10 else 'skull2' if t<.2 else 'skull1'
        P2=[(key(n),rise(key(n),t),eye if n=='skull' else n) for n in back+[n for n in still if n not in front]+moving+front]
        F.append((draw(P2),ms))
    F.append((compose(dict(helmet=(0,2),skull=(0,2),jaw=(0,2),torso=(0,1),uarm=(0,1),farm=(0,1),hand=(0,1),sword=(0,1),far_arm=(0,1))),65))   # 투구·칼 무게로 눌림
    F.append((compose(dict(helmet=(0,-1),jaw=(0,1))),60)); F.append((compose({}),60))
    return F
def sheet(F,path,cols=7,k=4,B=(44,58,152,154)):
    w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGBA',(cols*w,-(-len(F)//cols)*h),(60,64,80,255))
    for i,(f,_) in enumerate(F): S.alpha_composite(f.crop(B).resize((w,h),0),(i%cols*w,i//cols*h))
    S.convert('RGB').save(path)
if __name__=='__main__':
    for n,F in(('collapse',collapse()),('revive',revive())):
        os.makedirs(n,exist_ok=True)
        for f in os.listdir(n): os.remove(n+'/'+f)
        for i,(f,ms) in enumerate(F): f.save(f'{n}/f{i:02d}.png')
        sheet(F,n+'.png'); cols={c for f,_ in F for c in f.get_flattened_data() if c[3]}; print(n,len(F),'장',sum(m for _,m in F),'ms 색',len(cols),'맨 아래',[f.getbbox()[3]-1 for f,_ in F])
