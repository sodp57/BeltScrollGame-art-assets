"""나머지 동작(생성 0). (자세, 틱 1/60초)"""
import os,sys
from rig import *
import anim
M={}
# 내려치기: 닿는 틱 32(attack_windup .533), 전체 64틱 = 지금과 같음
M['attack']=[(dict(p=(-1,2),ta=6,ha=4,u=140,f=50,s=0),4),
 (dict(p=(-2,2),ta=-2,u=165,f=-10,s=-50,fu=60,ff=20),4),
 (dict(p=(-3,2),pa=-4,ta=-9,ha=-4,u=215,f=-60,s=-88,fu=50,ff=5,n=(79,144)),4),
 (dict(p=(-4,4),pa=-6,ta=-15,ha=-6,u=248,f=-72,s=-108,fu=40,ff=-10,n=(77,144),fr=(104,139)),9),
 (dict(p=(-5,6),pa=-8,ta=-19,ha=-6,u=250,f=-76,s=-116,fu=40,ff=-14,n=(77,144),fr=(104,139),h='headj'),9),
 (dict(p=(2,5),ta=4,ha=2,u=280,f=-40,s=-80,fu=80,ff=60,n=(77,144),na=0,fr=(111,140),fa=-12),1),
 (dict(p=(9,8),pa=8,ta=20,ha=8,u=330,f=-5,s=-28,fu=120,ff=120,n=(75,144),na=8,fr=(118,142)),1),
 (dict(p=(14,12),pa=12,ta=32,ha=12,u=42,f=58,s=36,fu=150,ff=150,n=(74,144),na=12,fr=(122,143),h='headj'),3),
 (dict(p=(15,13),pa=12,ta=36,ha=16,u=50,f=66,s=42,fu=155,ff=160,n=(74,144),na=12,fr=(122,143),h='headj'),5),
 (dict(p=(15,12),pa=12,ta=34,ha=14,u=52,f=68,s=42,fu=150,ff=150,n=(74,144),na=12,fr=(122,143)),8),
 (dict(p=(8,6),pa=5,ta=18,ha=8,u=70,f=62,s=32,fu=110,ff=90,n=(77,144),na=4,fr=(113,140)),8),
 (dict(p=(2,2),ta=5,ha=3,u=115,f=70,s=26,n=(81,144)),8)]
# 두 번 베기: 닿는 틱 29(.48)와 59(.98). 첫 타 = 어깨에서 비스듬히 아래, 둘째 = 아래에서 위로
M['chop2']=[(dict(p=(-1,2),ta=2,u=150,f=20,s=-30,fu=60,ff=30),6),
 (dict(p=(-3,3),pa=-4,ta=-8,ha=-4,u=195,f=-45,s=-85,fu=50,ff=10,n=(79,144)),6),
 (dict(p=(-4,5),pa=-6,ta=-13,ha=-5,u=205,f=-55,s=-100,fu=45,ff=0,n=(78,144),fr=(104,139)),14),
 (dict(p=(2,5),ta=4,u=260,f=-25,s=-55,fu=80,ff=70,n=(78,144),fr=(108,139)),1),
 (dict(p=(7,7),pa=5,ta=16,ha=6,u=335,f=10,s=-10,fu=110,ff=110,n=(77,144),na=4,fr=(113,141)),2),
 (dict(p=(9,9),pa=8,ta=24,ha=10,u=42,f=60,s=38,fu=130,ff=130,n=(76,144),na=6,fr=(115,141)),3),
 (dict(p=(9,11),pa=8,ta=28,ha=12,u=50,f=60,s=40,fu=140,ff=140,n=(76,144),na=6,fr=(115,141)),6),
 (dict(p=(7,12),pa=8,ta=30,ha=6,u=95,f=75,s=40,fu=110,ff=80,n=(76,144),na=6,fr=(115,141)),6),
 (dict(p=(5,13),pa=8,ta=30,ha=2,u=125,f=78,s=40,fu=90,ff=50,n=(76,144),na=6,fr=(115,141)),13),
 (dict(p=(9,9),pa=4,ta=18,ha=2,u=85,f=60,s=45,fu=100,ff=90,n=(76,144),na=6,fr=(117,141)),2),
 (dict(p=(13,5),pa=0,ta=4,ha=-2,u=62,f=15,s=-8,fu=130,ff=120,n=(77,144),na=10,fr=(118,141),h='headj'),2),
 (dict(p=(14,2),pa=-3,ta=-6,ha=-6,u=-15,f=-35,s=-45,fu=145,ff=130,n=(79,143),na=14,fr=(118,141),h='headj'),4),
 (dict(p=(14,2),pa=-4,ta=-9,ha=-7,u=-35,f=-55,s=-72,fu=145,ff=125,n=(79,143),na=14,fr=(118,141)),8),
 (dict(p=(9,3),ta=-2,ha=-2,u=30,f=-10,s=-30,fu=110,ff=80,n=(80,144),na=4,fr=(111,140)),7),
 (dict(p=(3,2),ta=2,u=95,f=50,s=5,n=(81,144),fr=(104,138)),6)]
# 맞음 .38초
M['hurt']=[(dict(p=(-4,1),pa=-8,ta=-20,ha=-32,u=115,f=40,s=8,fu=20,ff=-20,h='headj',fr=(104,138),fa=-14),4),
 (dict(p=(-6,3),pa=-10,ta=-26,ha=-20,u=120,f=60,s=30,fu=30,ff=0,h='headj',n=(80,144),fr=(103,138),fa=-10),6),
 (dict(p=(-5,4),pa=-6,ta=-12,ha=10,u=125,f=70,s=36,fu=60,ff=50,n=(80,144)),7),
 (dict(p=(-2,2),ta=-3,ha=8,u=127,f=73,s=27),6)]
# 찌르기(안): 닿는 틱 30
M['thrust']=[(dict(p=(-2,3),ta=-4,u=145,f=40,s=8,fu=50,ff=20),6),
 (dict(p=(-5,6),pa=-4,ta=-10,ha=2,u=165,f=25,s=2,fu=20,ff=-5,n=(77,144),fr=(106,139)),6),
 (dict(p=(-7,8),pa=-6,ta=-12,ha=4,u=172,f=18,s=0,fu=10,ff=-8,n=(76,144),fr=(106,139),h='head2'),16),
 (dict(p=(6,8),pa=4,ta=12,ha=4,u=110,f=10,s=0,fu=100,ff=100,n=(75,144),na=6,fr=(118,141)),2),
 (dict(p=(17,11),pa=10,ta=26,ha=6,u=8,f=2,s=0,fu=170,ff=170,n=(73,144),na=16,fr=(127,143),h='headj'),4),
 (dict(p=(18,12),pa=10,ta=28,ha=6,u=6,f=3,s=2,fu=172,ff=175,n=(73,144),na=16,fr=(127,143),h='headj'),12),
 (dict(p=(11,8),pa=5,ta=15,ha=5,u=70,f=30,s=8,fu=120,ff=110,n=(76,144),na=6,fr=(118,141)),8),
 (dict(p=(3,3),ta=4,ha=2,u=118,f=60,s=16,n=(81,144),fr=(105,138)),8)]
# 날아감(launched) → 누움(knockdown) → 일어남(wake_up). 칼은 끝까지 쥐고 있음
LIE=dict(p=(6,24),pa=-78,ta=-84,ha=-88,u=10,f=2,s=-1,fu=-60,ff=10,n=(122,146),na=-20,fr=(133,143),fa=-30,h='headj')
M['launched']=[(dict(p=(-4,0),pa=-10,ta=-24,ha=-34,u=100,f=30,s=0,fu=10,ff=-25,h='headj',n=(84,143),na=-14,fr=(107,136),fa=-20),5),
 (dict(p=(-6,-1),pa=-28,ta=-42,ha=-44,u=85,f=20,s=-10,fu=-10,ff=-40,h='headj',n=(92,141),na=-30,fr=(114,130),fa=-34),8),
 (dict(p=(-4,6),pa=-48,ta=-60,ha=-52,u=75,f=15,s=-14,fu=-30,ff=-50,h='headj',n=(104,139),na=-40,fr=(121,130),fa=-44),17)]
M['knockdown']=[(dict(LIE,p=(4,23),pa=-70,ta=-80,ha=-66,u=20,f=-8,s=-14,fu=-70,ff=-40,n=(118,141),fr=(128,135)),5),
 (dict(LIE,p=(5,22),ha=-92,u=12,f=-2,s=-6,fu=-65,ff=-10,n=(120,143),fr=(131,139)),5),(LIE,20)]
M['wake_up']=[(dict(LIE,p=(4,23),pa=-55,ta=-56,ha=-40,u=50,f=5,s=2,fu=-10,ff=30,n=(112,146),na=0,fr=(124,142),fa=-10,h='head'),5),
 (dict(p=(-1,21),pa=-25,ta=-10,ha=-4,u=95,f=50,s=12,fu=40,ff=60,n=(96,145),fr=(116,141)),5),
 (dict(p=(1,10),pa=6,ta=20,ha=10,u=95,f=65,s=24,fu=90,ff=80,n=(85,144),fr=(108,139)),4),(dict(p=(0,3),ta=6,ha=4),4)]
D0=dict(LIE,h='head0')
M['dead']=[M['launched'][0],(M['launched'][1][0],7),(M['launched'][2][0],6)]+[(M['knockdown'][0][0],5),(M['knockdown'][1][0],6),(dict(LIE,ha=-82),9),(dict(D0,ha=-90,s=0,fu=-40,ff=30),60)]
def shift(q,d):
    q={**DEF,**q}; q['p']=(q['p'][0]+d,q['p'][1]); q['n']=(q['n'][0]+d,q['n'][1]); q['fr']=(q['fr'][0]+d,q['fr'][1]); return q
# 칼끝이 판정 앞끝(내려치기 145px, 두 번 베기 155px)에 맞게 내딛는 장을 뒤로 당김. 게임에서 몸이 앞으로 나가는 거리가 메운다
for n,D in(('attack',{4:-2,5:-9,6:-16,7:-24,8:-24,9:-24,10:-13,11:-4}),('chop2',{3:-4,4:-9,5:-12,6:-12,7:-11,8:-10,9:-11,10:-15,11:-12,12:-10,13:-6,14:-2})):
    for i,d in D.items(): M[n][i]=(shift(M[n][i][0],d),M[n][i][1])
# 걷기: 딛은 발은 한 장에 정확히 4px씩 뒤로(몸이 1초에 130/3=43.33px 가므로 초당 10.833장). 6장 딛고 4장 든다. 먼 발은 5장 늦음
STEP=4; WALK_FPS=130/3/STEP
FX=[10,6,2,-2,-6,-10,-10,-2,6,11]; FY=[0,0,0,0,0,0,-5,-7,-5,-2]; FA=[-12,0,0,0,4,16,30,14,-8,-18]
def walk(i):
    a,b=i%10,(i+5)%10; c=math.cos(2*math.pi*i/10); c1=math.cos(2*math.pi*(i-1)/10); bob=[1,1,0,-1,0][i%5]; bl=[0,1,1,0,-1][i%5]
    fx=FX[b]+(2 if FX[b]==-10 and FY[b]==0 else 0)*0
    return dict(p=(0,bob+1),pa=2*c,ta=4+2*c,ha=1+2*bl,u=DEF['u']+9*c1,f=DEF['f']+4*c1,s=18+4*bl,fu=DEF['fu']-26*c,ff=DEF['ff']-24*c1,n=(91+FX[a],144+FY[a]),na=FA[a],fr=(102+fx,140.5+FY[b]*.8),fa=FA[b]*.8)
M['move']=[(walk(i),60/WALK_FPS) for i in range(10)]
def build(n):
    F=[];Q=[]
    for q,t in M[n]: f,r=frame(**q); F.append((f,round(t*1000/60))); Q.append(r)
    return F,Q
if __name__=='__main__':
    for n in sys.argv[1:] or M:
        F,Q=build(n); os.makedirs(n,exist_ok=True)
        for f in os.listdir(n): os.remove(n+'/'+f)
        for i,(f,_) in enumerate(F): f.save(f'{n}/f{i:02d}.png')
        print(n,len(F),'틱',sum(t for _,t in M[n]),'색',len({c for f,_ in F for c in f.get_flattened_data() if c[3]}),'아래',[f.getbbox()[3]-1 for f,_ in F],'칼끝',[tuple(round(v) for v in q['tip']) for q in Q])
    k=3; names=sys.argv[1:] or list(M); B=(36,16,192,154); w,h=156*k,138*k; cols=6
    rows=sum(-(-len(M[n])//cols) for n in names); S=Image.new('RGBA',(cols*w,rows*h),(60,64,80,255)); r=0
    for n in names:
        F,_=build(n)
        for i,(f,_) in enumerate(F): S.alpha_composite(f.crop(B).resize((w,h),0),(i%cols*w,(r+i//cols)*h))
        r+=-(-len(F)//cols)
    S.convert('RGB').save('moves.png')
