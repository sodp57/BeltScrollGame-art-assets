"""정예 기사 동작. 해골 병사 자세(moves.M)를 관절 자리만 옮겨 바탕으로 쓰고, 무거운 갑옷답게 박자를 늦춤"""
import math
from krig import *
import moves as SM
HD={'head':'e_head','headj':'e_head','head2':'e_head2','head0':'e_head0','headj0':'e_head0'}
def cv(q,**o):
    r=dict(q); 
    if 'n' in r: r['n']=(r['n'][0]+14,r['n'][1]-1)
    if 'fr' in r: r['fr']=(r['fr'][0]+15,r['fr'][1])
    if 'h' in r: r['h']=HD[r['h']]
    if 'ha' in r: r['ha']*=.8
    r.update(o); return r
def mv(q,d,**o): return cv(SM.shift(q,d),**o) if d else cv(q,**o)
S=SM.M; M={}
C16=2*math.pi/8
# 대기 8장: 갑옷 무게로 느리게 숨. 어깨 → 머리 → 칼 → 앞자락·뒤천 순서로 늦음
tor=[0,0,1,1,2,2,1,0]; hea=[0,0,0,1,1,2,2,1]
M['idle']=[(dict(p=(0,[0,0,0,1,1,1,1,0][i]),ta=[0,0,1,1,2,1,1,0][i],hp=(0,hea[i]-tor[i]+[0,0,1,0,1,1,0,0][i]),u=112+[0,0,1,2,3,3,2,1][i],f=68+[0,1,2,3,3,2,1,0][i],s=26+[0,0,1,2,2,2,1,0][i],fu=54+[0,1,2,3,4,3,2,1][i],ff=44+[0,0,1,2,3,3,2,1][i],
   c=14+[0,2,4,5,4,2,0,-1][i],k=[0,0,1,1,2,1,1,0][i],h='e_head2' if i in(4,5) else 'e_head3' if i in(3,6) else 'e_head'),[10,8,8,8,10,8,8,8][i]) for i in range(8)]
# 걷기 10장: 속도 60px/초 = 원본 20px/초. 디딘 발이 장마다 4px 뒤로 → 12틱
FX,FY,FA=SM.FX,SM.FY,SM.FA; STEP=3
def walk(i):
    a,b=i%10,(i+5)%10; c=math.cos(2*math.pi*i/10); c1=math.cos(2*math.pi*(i-1)/10); s1=math.sin(2*math.pi*(i-1)/10); bob=[2,1,0,-1,0][i%5]; bl=[0,1,1,0,-1][i%5]
    X=[8,5,2,-1,-4,-7,-8,-3,4,8]
    return dict(p=(0,bob),pa=1.5*c,ta=4+2*c,hp=(0,[0,1,0,0,-1][i%5]),ha=bl,u=112+10*c1,f=66+5*c1,s=22+4*bl,fu=54-14*c,ff=46-16*c1,n=(101+X[a],143+FY[a]*.8),na=FA[a]*.8,fr=(113+X[b],137.5+FY[b]*.7),fa=FA[b]*.7,c=18+7*s1,k=-3*c1)
M['move']=[(walk(i),STEP/20*60) for i in range(10)]
# 양손 내려베기: 닿는 틱 42(0.70초), 전체 78 = 지금과 같음. 뒷손이 자루로 감 → 머리 위 → 멈춤 → 내딛으며 내려침 → 박힘 → 뽑음
T=[5,5,5,5,8,11,1,1,1,4,8,8,6,5,5]
G_=dict(g=1,two=1,n=(82,144),na=12,fr=(125,142))
M['attack']=list(zip([
 dict(p=(0,1),ta=2,H=(105,117),s=8,FH=(114,117),tw=.2,c=14),
 dict(p=(0,2),ta=2,H=(118,112),s=-24,two=1,tw=.5,c=14),
 dict(p=(-2,2),pa=-2,ta=-2,ha=-2,H=(114,98),s=-64,two=1,tw=.4,su=2,fsu=2,c=10,n=(94,143)),
 dict(p=(-4,3),pa=-4,ta=-7,ha=-4,H=(105,74),s=-104,two=1,tw=0,su=0,fsu=8,c=4,n=(92,143),h='e_head3'),
 dict(p=(-7,5),pa=-6,ta=-12,ha=-6,H=(99,72),s=-126,two=1,tw=0,su=0,fsu=8,c=0,n=(91,143),fr=(114,138),h='e_head2'),
 dict(p=(-8,7),pa=-7,ta=-15,ha=-7,H=(97,73),s=-134,two=1,tw=0,su=0,fsu=8,c=-2,n=(91,143),fr=(113,138),h='e_head2'),
 dict(p=(-4,5),pa=-2,ta=-4,ha=-2,H=(108,73),s=-98,two=1,tw=0,su=0,fsu=8,c=10,n=(89,143),fr=(119,134),fa=-14,h='e_head2'),
 dict(p=(0,5),pa=2,ta=6,ha=2,H=(124,80),s=-56,two=1,tw=.2,su=0,fsu=6,c=28,n=(87,143),na=4,fr=(122,136),fa=-8,h='e_head2'),
 dict(p=(3,9),pa=7,ta=16,ha=6,H=(141,102),s=-12,two=1,tw=.6,su=2,fsu=2,c=48,k=6,n=(84,144),na=8,fr=(124,140),h='e_head2'),
 dict(G_,p=(4,12),pa=10,ta=22,ha=10,H=(138,125),s=31,tw=.8,c=62,k=10,h='e_head2'),
 dict(G_,p=(4,14),pa=10,ta=25,ha=13,H=(137,127),s=33,tw=.8,c=46,k=8,h='e_head2'),
 dict(G_,p=(4,13),pa=9,ta=22,ha=6,H=(136,126),s=32,tw=.8,c=26,k=3),
 dict(p=(2,8),pa=4,ta=10,ha=2,H=(130,117),s=8,two=1,tw=.7,c=16,n=(88,144),na=6,fr=(125,140)),
 dict(p=(1,4),ta=4,ha=1,H=(117,113),s=-8,two=1,tw=.5,c=12,n=(93,143),fr=(120,138)),
 dict(p=(0,1),ta=1,H=(103,118),s=18,FH=(118,117),tw=.2,c=14)],T))
H_=[q for q,_ in S['hurt']]
M['hurt']=[(cv(H_[0],c=-6,k=-6,h='e_head3'),3),(cv(H_[1],c=-10,k=-8),5),(cv(H_[2],c=20,k=4),5),(cv(H_[3],c=18),4)]
LIE=cv(SM.LIE,c=-70,k=-6,p=(6,24))
L_=[q for q,_ in S['launched']]
M['launched']=[(cv(L_[0],c=-8,k=-6,h='e_head3'),6),(cv(L_[1],c=-24,k=-8,s=-24,h='e_head3'),8),(cv(L_[2],c=-44,k=-8,s=-38,na=-48,n=(113,134)),16)]
Q=[q for q,_ in S['knockdown']]
M['knockdown']=[(cv(Q[0],c=-60),4),(cv(Q[1],c=-76),5),(cv(Q[2],c=-72),27)]
Q=[q for q,_ in S['wake_up']]
M['wake_up']=[(cv(Q[0],c=-40),6),(cv(Q[1],c=-10),6),(cv(Q[2],c=8),5),(cv(Q[3]),4)]
Q=[q for q,_ in S['dead']]
M['dead']=M['launched'][:3]+[(cv(q,c=[-8,-24,-44,-60,-76,-72,-72][i]),t) for i,(q,t) in enumerate(S['dead']) if i>2]
# 누우면 먼 팔을 몸 위에 내려놓음
M['knockdown'][2][0].update(fu=-8,ff=-14); M['dead'][5][0].update(fu=-28,ff=-34); M['dead'][6][0].update(fu=6,ff=2)
# 막기: 칼을 몸 앞에 세움(판정 없음, 0.9초)
g=dict(p=(-5,5),pa=-4,ta=1,ha=6,u=36,f=-14,s=-80,fu=70,ff=-10,n=(91,143),fr=(121,139),h='e_head2',c=18,k=2)
M['guard']=[(dict(g,p=(-1,2),ta=1,u=92,f=36,s=-6,ff=30,fr=(118,137),h='e_head',c=16),4),(dict(g,p=(-3,4),u=64,f=8,s=-46,ff=10),4),(dict(g,p=(-5,6),u=33,f=-18,s=-88,c=26),4),(g,6),(dict(g,p=(-5,6),s=-78,c=16),10),(dict(g),26)]
# 도약(웅크림 → 뜸 둘 → 착지), 누움
M['leap']=[(dict(p=(-3,9),pa=4,ta=16,ha=-6,u=135,f=60,s=10,fu=100,ff=100,n=(92,143),fr=(116,138),c=26,k=4),12),(dict(p=(2,-2),pa=4,ta=8,ha=-4,u=150,f=70,s=20,fu=20,ff=-10,n=(92,138),na=30,fr=(124,128),fa=-10,c=42,k=6),15),(dict(p=(3,0),pa=0,ta=4,u=130,f=60,s=12,fu=10,ff=-20,n=(99,137),na=6,fr=(125,133),fa=-14,c=-10,k=-8),15),(dict(p=(1,10),pa=6,ta=20,ha=6,u=95,f=65,s=24,fu=90,ff=80,n=(92,143),fr=(121,138),c=-14,k=-6),21)]
M['lying']=[(dict(LIE,fu=-8,ff=-14),60)]
import json,os
if os.path.exists('C:/temp/ek2/attack_fix.json'):
    for i,f in json.load(open('C:/temp/ek2/attack_fix.json')).items(): M['attack'][int(i)][0].update({k:tuple(v) if k=='H' else v for k,v in f.items()})
def build(n): return [(draw(pose(**q)[0]),round(t*1000/60),pose(**q)[1]) for q,t in M[n]]
if __name__=='__main__':
    B=(36,18,190,154); k=3; names=sys.argv[1:] or list(M); w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; cols=6; rows=sum(-(-len(M[n])//cols) for n in names)
    S_=Image.new('RGBA',(cols*w,rows*h),(84,84,100,255)); r=0
    from PIL import ImageDraw; d=ImageDraw.Draw(S_)
    for n in names:
        F=build(n)
        for i,(f,_,q) in enumerate(F):
            X,Y=i%cols*w,(r+i//cols)*h; d.line((X,Y+(149-B[1])*k,X+w,Y+(149-B[1])*k),fill=(120,120,140)); S_.alpha_composite(f.crop(B).resize((w,h),0),(X,Y)); d.text((X+4,Y+4),f'{n} {i}',fill='yellow')
        r+=-(-len(F)//cols); print(n,len(F),'틱',round(sum(t for _,t in M[n])),'아래',[f.getbbox()[3]-1 for f,_,_ in F],'끝x',[round(q['tip'][0]) for _,_,q in F])
    S_.convert('RGB').save('m.png'); print(S_.size)
