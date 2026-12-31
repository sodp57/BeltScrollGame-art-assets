"""조각으로 흩어지는 사망(생성 0). 조각마다 풀림 -> 튀어 오름 -> 떨어짐 -> 튐 -> 구름 -> 멈춤. 부활 = 떨림 몇 장 + 역재생"""
import math,random
G=900.
class Scatter:
    def __init__(s,home,rest,fly,order,pile): s.home,s.rest,s.fly,s.order,s.pile=home,rest,fly,order,pile
    def at(s,n,t):     # fly = (풀리는 때, 위로 튀는 빠르기, 튐 높이, 바퀴)
        x0,y0,a0=s.home[n]; x1,y1,a1=s.rest[n]; tr,v,h,sp=s.fly[n]; a0=(a0+180)%360-180
        if t<=tr: return x0,y0,a0
        u=t-tr; D=max(y1-y0,1); T=(v+math.sqrt(v*v+2*G*D))/G; T=max(T,.12); g=2*(D+v*T)/T/T; e=a1+360*sp; b=.16
        tl=-38 if n in('e_sword','staff') else 0     # 긴 무기는 날 때 기욺
        if u<T: k=u/T; return x0+(x1-x0)*k*.78,y0-v*u+.5*g*u*u,a0+(e-a0)*k*.8+tl*math.sin(math.pi*k)
        u-=T
        if u<b: k=u/b; return x0+(x1-x0)*(.78+.18*k),y1-4*h*k*(1-k),a0+(e-a0)*(.8+.16*k)
        u-=b
        if u<b*.6: k=u/(b*.6); return x0+(x1-x0)*(.96+.04*k),y1-1.6*h*k*(1-k),a0+(e-a0)*(.96+.04*k)
        return x1,y1,e
    def items(s,t): return [(n,s.at(n,t)) for n in (s.order if t<.16 else s.pile)]
    def shake(s,k):
        r=random.Random(k); return [(n,(s.rest[n][0]+r.choice((-1,0,1)),s.rest[n][1]-r.choice((0,0,1)),s.rest[n][2]+r.choice((-4,0,4))*(n not in('e_sword','staff')))) for n in s.pile]
TS=((.07,50),(.12,50),(.17,50),(.22,50),(.27,50),(.32,50),(.38,60),(.44,60),(.51,70),(.59,80),(.68,90),(1.5,600))
def revive(put_shake,rest,col,last):
    """더미(정지) -> 떨림 3장(해골 병사와 같음) -> 무너짐의 같은 그림을 거꾸로"""
    F=[(rest,60)]+[(put_shake(i),ms) for i,ms in((1,45),(2,40),(3,35))]
    return F+[(f,min(m,60)) for f,m in col[-2::-1]]+[(last,60)]
