"""무너짐·되살아남. 부위마다 떨어짐 -> 튐 -> 멈춤 / 떨림 -> 끌려옴 -> 맞춰짐. 지팡이는 따로 쓰러짐"""
import random
from mmove import *
import mrig
def bake(n,L,j):     # 소매를 대기 모습 그대로 한 부품으로
    mrig.OWN.clear(); px={}
    for it in L:
        if it[0]=='fn' and it[3:]==() and not(it[1] is cap and it[2][4]=='bone'): it[1](px,*it[2])
    add(n,px,j)
_q=pose(**M['idle'][0][0])[1]; _s=_q['sk']; bake('m_slv',_q['parts']['near'],_s['e']); bake('m_fslv',_q['parts']['far'],_s['fe'])
def bot(n,a): return max(y for _,y in LO.rot(n,round(a/3)*3%360))
B0,Q0=pose(**M['idle'][0][0]); HM={it[1][0]:it[1][1:] for it in B0 if it[0]=='part'}; so=Q0['sk']['o']; ss=Q0['s']
# 무더기: 중심 x, 바닥 줄, 각도
REST=dict(m_back=(116,149,60),m_ffo=(130,149,6),m_fsh=(124,148,70),m_fth=(82,146,-40),m_nfo=(82,149,0),m_nsh=(90,148,-70),m_skirt=(100,149,64),m_torso=(106,146,-18),m_ffist=(134,149,30),m_nhand=(74,149,60),m_head=(112,143,14),m_slv=(88,149,-62),m_fslv=(126,148,48))
PILE=['m_fth','m_back','m_fslv','m_fsh','m_nsh','m_skirt','m_ffo','m_torso','m_slv','m_nfo','m_nhand','m_ffist','staff','m_head']; STR=(116,146,-4)   # 지팡이 누운 자리
def rest(n):
    if n=='staff': return STR
    x,b,a=REST[n]; return x,b-bot(n,a),a
HM['m_slv']=(*_s['e'],0); HM['m_fslv']=(*_s['fe'],0); HM['staff']=(so[0],so[1],ss)
G=1000.; TR=dict(m_nsh=.10,m_nfo=.10,m_ffo=.10,m_fsh=.11,m_fth=.12,m_skirt=.14,m_back=.15,m_torso=.17,m_slv=.15,m_fslv=.16,m_nhand=.18,m_ffist=.18,staff=.16,m_head=.20)
def fall(n,t):
    x0,y0,a0=HM[n]; x1,y1,a1=rest(n); a0=(a0+180)%360-180; tr=TR[n]; h=6 if n=='m_head' else 3
    if t<=tr: return x0-1,y0+1,a0
    u=t-tr; T=max(math.sqrt(2*max(y1-y0,1)/G),.14)
    if u<T: k=u/T; return x0+(x1-x0)*k*.82,y0+(y1-y0)*k*k,a0+(a1-a0)*k*.8
    u-=T
    if u<.14: k=u/.14; return x0+(x1-x0)*(.82+.18*k),y1-4*h*k*(1-k),a0+(a1-a0)*(.8+.2*k)
    return x1,y1,a1
def put(st,order,head='m_head0',orb=0): return draw([('fn',staff,(st(n)[:2],st(n)[2],orb)) if n=='staff' else ('part',(head if n=='m_head' else n,*st(n))) for n in order])
ORD=[it[1][0] for it in B0 if it[0]=='part']; ORD.insert(0,'m_fslv'); ORD.insert(ORD.index('m_ffist'),'staff'); ORD.append('m_slv')
def collapse():
    F=[(draw(pose(**rel(cv(KN['idle'][0][0]),20,18,-50,ta=-6,ha=-9,u=130,f=88,fl=12,h='m_head2'))[0]),70),(draw(pose(**rel(cv(KN['idle'][0][0],p=(0,3)),60,17,-52,ta=8,ha=15,u=108,f=76,h='m_head0'))[0]),90)]
    for t,ms in((.18,50),(.23,50),(.28,50),(.33,50),(.38,60),(.44,60),(.50,70),(.57,80),(.66,90),(1.2,600)): F.append((put(lambda n:fall(n,t),ORD if t<.27 else PILE),ms))
    return F
RI=dict(m_nfo=(.14,.28,0),m_ffo=(.15,.29,0),m_nsh=(.18,.36,0),m_fsh=(.19,.37,0),m_fth=(.25,.43,0),m_skirt=(.32,.52,-2),m_back=(.33,.53,-1),m_torso=(.36,.58,-3),m_slv=(.44,.64,-3),m_fslv=(.45,.66,-3),m_nhand=(.48,.68,-3),m_ffist=(.50,.70,-3),staff=(.54,.78,-5),m_head=(.56,.82,-8))
def rise(n,t):
    x0,y0,a0=rest(n); x1,y1,a1=HM[n]; s,e,arc=RI[n]; a1=min((a1+360*k for k in(-1,0,1)),key=lambda v:abs(v-a0)); q=random.Random(n+str(round(t*100)))
    if t<s: j=t>=.05; return x0+q.choice((-1,0,1))*j,y0-q.choice((0,0,1))*j,a0+q.choice((-4,0,4))*j*(n!='staff')
    k=min(1,(t-s)/(e-s)); k2=k*k*(3-2*k); return x0+(x1-x0)*k2,y0+(y1-y0)*k2+4*arc*k*(1-k),a0+(a1-a0)*k2
def revive():
    F=[(put(lambda n:rise(n,t),PILE if t<.45 else ORD,'m_head2' if t>.12 else 'm_head0',2 if .3<t<.8 else 1),ms) for t,ms in((0,60),(.06,45),(.11,40),(.16,40))+tuple((.21+.05*i,50) for i in range(13))]
    F+=[(draw(pose(**{**M['idle'][0][0],'p':(0,2),'h':'m_head2','orb':2})[0]),60),(draw(pose(**M['idle'][0][0])[0]),60)]
    return F
if __name__=='__main__':
    L=[f for f,_ in collapse()+revive()]; print(len(collapse()),sum(m for _,m in collapse()),len(revive()),sum(m for _,m in revive()))
    show(L,'p.png',3,(56,56,156,154),8)
