"""정예 기사 무너짐·되살아남. 해골 병사 anim.py의 방식(부위마다 떨어짐→튐→멈춤 / 떨림→끌려옴→맞춰짐)"""
import random
from kmove import *
bot=lambda n,a:max(y for _,y in LO.rot(n,round(a/3)*3%360))
HM={n:v for n,v in pose()[0] if n!='*'}
ORD=[n for n,_ in pose()[0] if n!='*']
# 무더기: 중심 x, 바닥 줄, 각도 — 아래 = 다리·천, 가운데 = 흉갑, 앞 = 투구·칼
REST=dict(e_fsh=(133,144,78),e_ffo=(141,146,10),e_fth=(76,143,-70),e_fup=(125,143,70),e_ffa=(74,149,80),e_fpa=(130,140,25),e_cape=(84,146,72),e_hip=(113,146,-82),e_skirt=(121,147,-70),
 e_torso=(103,143,-16),e_nth=(112,148,84),e_nsh=(90,148,-84),e_nfo=(86,151,0),e_uarm=(68,147,60),e_paul=(80,144,-24),e_head=(131,150,62),e_farm=(66,151,82),e_sword=(72,151,-3))
PILE=['e_fth','e_fsh','e_fup','e_cape','e_uarm','e_fpa','e_hip','e_skirt','e_torso','e_ffo','e_ffa','e_nth','e_paul','e_nsh','e_nfo','e_sword','e_farm','e_head']
def rest(n):
    x,b,a=REST[n]; return (x,b-bot(n,a),a)
G=1000.; FALL=dict(e_nsh=(.13,0,3,.12),e_nfo=(.12,0,2,.10),e_nth=(.15,0,3,.12),e_ffo=(.12,0,2,.10),e_fsh=(.13,0,3,.10),e_fth=(.15,0,3,.12),e_hip=(.16,0,3,.12),e_skirt=(.17,0,1,.10),e_cape=(.17,0,1,.10),
 e_torso=(.18,0,4,.16),e_paul=(.17,-15,5,.16),e_uarm=(.16,-5,4,.14),e_farm=(.17,-10,4,.14),e_fpa=(.17,-15,4,.14),e_fup=(.18,-10,4,.14),e_ffa=(.18,-10,4,.14),e_head=(.17,-15,6,.18),e_sword=(.16,-10,6,.18))
def fall(n,t):
    x0,y0,a0=HM[n]; x1,y1,a1=rest(n); tr,v,h,db=FALL[n]; a0=(a0+180)%360-180
    if t<=tr: return (x0-2,y0+2,a0)
    u=t-tr; D=y1-y0; T0=(-v+math.sqrt(max(v*v+2*G*max(D,1),0)))/G; T=max(T0,.18)
    if u<T: k=u/T; return x0-2+(x1-x0+2)*k*.82,(min(y0+v*u+.5*G*u*u,y1) if T==T0 else y0+D*k*k-8*k*(1-k)),a0+(a1-a0)*k*.8
    u-=T
    if u<db: k=u/db; return x0-2+(x1-x0+2)*(.82+.18*k),y1-4*h*k*(1-k),a0+(a1-a0)*(.8+.2*k)
    return x1,y1,a1
def put(it): return draw(it)
def collapse():
    F=[(draw(pose(p=(-2,0),pa=-2,ta=-6,ha=-10,u=116,h='e_head3')[0]),70),(draw(pose(p=(-1,3),pa=2,ta=8,ha=16,u=100,f=80,h='e_head0')[0]),90)]
    for t,ms in((.20,50),(.25,50),(.30,50),(.35,50),(.40,50),(.45,50),(.50,60),(.56,60),(.63,70),(.71,80),(.80,90),(1.2,600)):
        F.append((draw([('e_head0' if n=='e_head' else n,fall(n,t)) for n in (ORD if t<.33 else PILE)]),ms))
    return F
R=dict(e_nfo=(.16,.30,0),e_ffo=(.17,.31,0),e_nsh=(.20,.38,0),e_fsh=(.21,.39,0),e_nth=(.27,.45,-1),e_fth=(.27,.45,0),e_hip=(.32,.51,-2),e_skirt=(.36,.56,-1),e_cape=(.36,.56,-1),e_torso=(.38,.60,-3),
 e_fup=(.46,.66,-3),e_ffa=(.50,.70,-3),e_fpa=(.52,.72,-4),e_uarm=(.50,.68,-3),e_farm=(.55,.74,-2),e_paul=(.58,.78,-6),e_head=(.60,.84,-8),e_sword=(.68,.90,-6))
def rise(n,t):
    x0,y0,a0=rest(n); x1,y1,a1=HM[n]; s,e,arc=R[n]; a1=min((a1+360*k for k in(-2,-1,0,1,2)),key=lambda v:abs(v-a0)); q=random.Random(n+str(round(t*100)))
    if t<s:
        j=0 if t<.05 else 1; pull=max(0,min(1,(t-(s-.14))/.14))**2*.22; a=a0+q.choice((-4,0,4) if n!='e_sword' else (-1.5,0,1))*j
        return x0+(x1-x0)*pull+q.choice((-1,0,1))*j,y0-q.choice((0,0,1))*j,a
    k=min(1,(t-s)/(e-s)); k2=k*k*(3-2*k); g=.22+.78*k2
    return x0+(x1-x0)*g,y0+(y1-y0)*k2+4*arc*k*(1-k),a0+(a1-a0)*k2
def revive():
    F=[]
    for t,ms in((0,60),(.06,45),(.11,40),(.16,35))+tuple((.20+.05*i,50) for i in range(14))+((.90,35),):
        mov=[n for n in ORD if t>R[n][0]+(R[n][1]-R[n][0])*.45]; st=[n for n in PILE if n not in mov]
        fr=[n for n in st if n in('e_sword','e_head')] if t>.30 else []; eye='e_head0' if t<.05 else 'e_head3' if t<.1 or t>.2 else 'e_head2'
        F.append((draw([(eye if n=='e_head' else n,rise(n,t)) for n in [n for n in st if n not in fr]+mov+fr]),ms))
    F+=[(draw(pose(p=(0,2),ta=4,ha=4,f=72)[0]),65),(draw(pose(ta=-1,ha=-2,h='e_head2')[0]),60),(draw(pose()[0]),60)]
    return F
if __name__=='__main__':
    B=(48,58,166,154); k=4; F=collapse()+revive(); w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGBA',(6*w,-(-len(F)//6)*h),(84,84,100,255))
    for i,(f,_) in enumerate(F): S.alpha_composite(f.crop(B).resize((w,h),0),(i%6*w,i//6*h))
    S.convert('RGB').save('p.png'); print(len(collapse()),sum(m for _,m in collapse()),len(revive()),sum(m for _,m in revive()),S.size)
