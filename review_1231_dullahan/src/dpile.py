"""무너짐·되살아남. 갑옷 조각마다 떨어짐 -> 튐 -> 멈춤 / 떨림 -> 끌려옴 -> 맞춰짐. 창은 따로 쓰러짐, 불꽃은 꺼졌다 다시 켜짐"""
import random; from dmove import *
B0,Q0=pose(**M['idle'][0][0]); HM={it[1][0]:it[1][1:] for it in B0 if it[0]=='part'}
so=Q0['sk']['o']; HM['spear']=(so[0],so[1],Q0['s']); NK=Q0['sk']['neck']
def bot(n,a): return max(y for _,y in LO.rot(n,round(a/3)*3%360))
# 무더기: 중심 x, 바닥 줄, 각도
REST=dict(d_hip=(108,149,82),d_ffo=(128,149,0),d_fsh=(126,145,70),d_nth=(86,147,-60),d_nfo=(80,149,0),d_nsh=(88,149,-75),d_torso=(106,147,-66),d_ffarm=(126,149,-62),d_fuarm=(114,147,60),d_fpaul=(115,139,48),d_uarm=(90,143,-40),d_farm=(78,146,64),d_paul=(97,135,-30))
PILE=['d_nth','d_fuarm','d_fsh','d_hip','d_nsh','d_ffo','d_torso','d_fpaul','d_ffarm','d_uarm','d_nfo','spear','d_farm','d_paul']; SPR=(100,147,-2)
def rest(n):
    if n=='spear': return SPR
    x,b,a=REST[n]; return x,b-bot(n,a),a
G=1000.; TR=dict(d_nfo=.10,d_ffo=.10,d_nsh=.10,d_fsh=.11,d_nth=.12,d_hip=.14,d_torso=.17,d_uarm=.16,d_fuarm=.16,d_farm=.18,d_ffarm=.18,d_paul=.20,d_fpaul=.20,spear=.16)
def fall(n,t):
    x0,y0,a0=HM[n]; x1,y1,a1=rest(n); a0=(a0+180)%360-180; tr=TR[n]; h=6 if 'paul' in n else 3
    if t<=tr: return x0-1,y0+1,a0
    u=t-tr; T=max(math.sqrt(2*max(y1-y0,1)/G),.14)
    if u<T: k=u/T; return x0+(x1-x0)*k*.82,y0+(y1-y0)*k*k,a0+(a1-a0)*k*.8
    u-=T
    if u<.14: k=u/.14; return x0+(x1-x0)*(.82+.18*k),y1-4*h*k*(1-k),a0+(a1-a0)*(.8+.2*k)
    return x1,y1,a1
def put(st,order,fl=None): return draw([('fn',spear,(st(n)[:2],st(n)[2])) if n=='spear' else ('part',(n,*st(n))) for n in order]+([('fn',fire,fl)] if fl else []))
ORD=[it[1][0] for it in B0 if it[0]=='part']; ORD.insert(ORD.index('d_uarm'),'spear')
def collapse():
    F=[(draw(pose(ta=-6,p=(-1,0),u=124,f=66,s=22,fu=60,ff=40,fire=1,sh=-3)[0]),70),(draw(pose(ta=8,p=(0,4),u=112,f=66,s=26,fu=92,ff=84,fire=1,fi=2,sh=4)[0]),90)]
    for t,ms in((.18,50),(.23,50),(.28,50),(.33,50),(.38,60),(.44,60),(.50,70),(.57,80),(.66,90),(1.2,600)):
        fl=((NK[0]+2,NK[1]-3-(t-.18)*90),round(t*20)%4,1,3,(0,0)) if t<.3 else None     # 불꽃은 갑옷을 놓치고 떠올라 꺼짐
        F.append((put(lambda n:fall(n,t),ORD if t<.27 else PILE,fl),ms))
    return F
RI=dict(d_nfo=(.14,.28,0),d_ffo=(.15,.29,0),d_nsh=(.18,.36,0),d_fsh=(.19,.37,0),d_nth=(.25,.43,0),d_hip=(.31,.51,-2),d_torso=(.36,.58,-3),d_uarm=(.44,.63,-3),d_fuarm=(.44,.64,-3),d_farm=(.49,.69,-3),d_ffarm=(.50,.70,-3),d_paul=(.55,.74,-6),d_fpaul=(.56,.75,-6),spear=(.54,.78,-5))
def rise(n,t):
    x0,y0,a0=rest(n); x1,y1,a1=HM[n]; s,e,arc=RI[n]; a1=min((a1+360*k for k in(-1,0,1)),key=lambda v:abs(v-a0)); q=random.Random(n+str(round(t*100)))
    if t<s: j=t>=.05; return x0+q.choice((-1,0,1))*j,y0-q.choice((0,0,1))*j,a0+q.choice((-4,0,4))*j*(n!='spear')
    k=min(1,(t-s)/(e-s)); k2=k*k*(3-2*k); return x0+(x1-x0)*k2,y0+(y1-y0)*k2+4*arc*k*(1-k),a0+(a1-a0)*k2
def revive():
    F=[]
    for t,ms in((0,60),(.06,45),(.11,40),(.16,40))+tuple((.21+.05*i,50) for i in range(13)):
        x,y,a=rise('d_torso',t); v=R2((NK[0]-105,NK[1]-111-4),a); fl=((x+v[0],y+v[1]),round(t*20)%4,1 if t<.5 else 2 if t<.72 else 3,0,(0,0)) if t>.1 else None   # 갑옷 속에서 다시 켜짐
        F.append((put(lambda n:rise(n,t),PILE if t<.45 else ORD,fl),ms))
    return F+[(draw(pose(p=(0,2),fire=3)[0]),60),(draw(pose(**M['idle'][0][0])[0]),60)]
if __name__=='__main__':
    a,b=collapse(),revive(); print(len(a),sum(m for _,m in a),len(b),sum(m for _,m in b)); show([f for f,_ in a+b],'p.png',3,(56,56,166,154),8)
