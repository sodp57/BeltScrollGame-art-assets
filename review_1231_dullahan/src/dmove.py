"""듀라한 동작. 다리·몸통은 정예 기사 표를 관절 자리만 옮기고 팔·창·불꽃은 새로"""
import os,json; from drig import *
KN=json.load(open('C:/temp/smage/knight.json')); M={}
KEEP=('p','pa','ta','n','na','fr','fa','k')
def cv(q,**o):
    r={k:(tuple(v) if isinstance(v,list) else v) for k,v in q.items() if k in KEEP}
    if 'fr' in r: r['fr']=(r['fr'][0]-4,r['fr'][1]+2.5)
    r.update(o); return r
c_=lambda i,n,d=0:math.cos(2*math.pi*(i-d)/n)
M['idle']=[(dict(p=(0,[0,0,1,1,1,1,0,0][i]),ta=[0,0,.6,1.2,1.6,1.2,.6,0][i],u=117+[0,0,1,2,2,2,1,0][i],f=62+[0,1,1,2,2,1,1,0][i],s=24.6+[0,0,.6,1,1,.6,0,0][i],fu=80-[0,0,1,1,2,1,1,0][i],ff=70+[0,0,1,2,2,1,1,0][i]),6) for i in range(8)]
M['move']=[(cv(KN['move'][i][0],u=117+13*c_(i,10),f=62+9*c_(i,10,1),s=24+3*c_(i,10,1),fu=78-17*c_(i,10),ff=58-20*c_(i,10,1)),8.6*6/10) for i in range(10)]
two=dict(two=1)
# 두 손 찌르기: O = 앞 어깨에서 앞손까지. 앞손은 허리 옆(팔꿈치 뒤·아래) -> 가슴 앞으로 밀고, 먼 손은 늘 몸통 앞쪽 창대를 받침
E0=(dict(p=(-1,1),ta=-1,u=124,f=66,s=12,fu=62,ff=44),4)
G1=dict(p=(-3,3),ta=-3,pa=-1,n=(93,143),O=(-3,20),s=-4,gp=-4,gd=34)
A=[E0,(G1,4),
 (dict(p=(-5,5),ta=-5,pa=-2,n=(90,143),k=2,O=(-5,19),s=-6,gp=-3,gd=34),5),
 (dict(p=(-7,6),ta=-7,pa=-3,n=(88,143),k=4,O=(-7,18),s=-7,gp=-3,gd=34),8),
 (dict(p=(-8,7),ta=-8,pa=-3,n=(88,143),k=3,O=(-8,18),s=-7,gp=-3,gd=34),7),
 (dict(p=(-5,7),ta=-2,pa=0,n=(86,143),fr=(115,137),fa=-8,k=6,O=(0,19),s=-6,gp=-3,gd=34),1),
 (dict(p=(-4,8),ta=4,pa=3,n=(84,143),fr=(118,138),k=12,O=(9,17),s=-3,gp=-3,gd=29),2),
 (dict(p=(-3,8),ta=8,pa=5,n=(83,144),na=8,fr=(118,140),k=16,O=(18,13),s=-1,gp=-3,gd=22),4),
 (dict(p=(-4,8),ta=7,pa=4,n=(83,144),na=8,fr=(118,140),k=10,O=(17,14),s=-1,gp=-3,gd=22),10),
 (dict(p=(-4,7),ta=4,pa=3,n=(85,144),na=5,fr=(119,140),k=3,O=(8,18),s=-2,gp=-3,gd=29),6),
 (dict(p=(-2,5),ta=1,pa=1,n=(89,143),fr=(116,140),O=(0,20),s=-3,gp=-3,gd=33),6),
 (dict(p=(-1,3),ta=0,n=(93,143),fr=(114,140),u=122,f=66,s=10,fu=58,ff=42),6),
 (dict(p=(0,1),u=115,f=63,s=22,fu=78,ff=62),6)]
two=dict(two=1); tw_=lambda L:[({**two,**q} if 'O' in q else dict(q),t) for q,t in L]
M['attack']=tw_(A)
L=[E0,(dict(G1),5),
 (dict(p=(-6,5),ta=-6,pa=-2,n=(89,143),k=2,O=(-5,19),s=-6,gp=-7,gd=36),6),
 (dict(p=(-9,8),ta=-10,pa=-4,n=(86,143),k=4,O=(-8,18),s=-7,gp=-7,gd=36),9),
 (dict(p=(-10,9),ta=-11,pa=-4,n=(85,143),k=3,O=(-9,17),s=-7,gp=-7,gd=36),9),
 (dict(p=(-2,8),ta=0,pa=2,n=(82,143),fr=(120,136),fa=-10,k=8,O=(0,19),s=-5,gp=-7,gd=33),1),
 (dict(p=(8,10),ta=13,pa=7,n=(79,143),na=10,fr=(129,138),k=15,O=(11,16),s=-2,gp=-7,gd=27),2),
 (dict(p=(15,13),ta=23,pa=12,n=(77,144),na=16,fr=(134,140),k=20,H=(134,115),s=0,gp=-7,gd=20,fix=1),4),
 (dict(p=(14,13),ta=21,pa=11,n=(77,144),na=16,fr=(134,140),k=13,H=(132,115),s=0,gp=-7,gd=20,fix=1),14),
 (dict(p=(8,11),ta=13,pa=7,n=(80,144),na=10,fr=(130,140),k=4,O=(10,17),s=-2,gp=-7,gd=28),7),
 (dict(p=(4,8),ta=7,pa=4,n=(85,144),na=5,fr=(123,140),O=(0,20),s=-3,gp=-6,gd=34),6),
 (dict(p=(0,4),ta=2,n=(91,143),fr=(116,140),u=122,f=66,s=10,fu=58,ff=42),6),
 (dict(p=(0,1),u=115,f=63,s=22,fu=78,ff=62),6)]
M['attack_long']=tw_(L)
for _q,_ in M['attack_long']:
    if _q.get('fix'): _q['two']=1
# attack2: 한 손으로 뒤로 끌었다가 크게 내딛으며 찌름. 먼 팔은 앞을 겨눔 -> 뒤로 당김
M['attack2']=[(dict(p=(-1,1),ta=-1,u=122,f=66,s=20,fu=66,ff=40,fire=2),4),
 (dict(p=(-3,2),ta=-4,pa=-1,n=(93,143),H=(88,115),s=14,gp=0,fu=48,ff=18),4),
 (dict(p=(-6,4),ta=-8,pa=-3,n=(89,143),k=2,H=(80,113),s=6,gp=0,fu=32,ff=6,fire=3),5),
 (dict(p=(-9,7),ta=-13,pa=-5,n=(86,143),k=4,H=(72,112),s=1,gp=0,fu=22,ff=0,fire=3),7),
 (dict(p=(-11,9),ta=-16,pa=-6,n=(85,143),k=4,H=(67,111),s=0,gp=0,fu=18,ff=-3,fire=3),8),
 (dict(p=(-12,10),ta=-17,pa=-6,n=(85,143),k=2,H=(66,111),s=0,gp=0,fu=17,ff=-4,fire=3),8),
 (dict(p=(-4,9),ta=-3,pa=0,n=(82,143),fr=(118,136),fa=-10,k=7,H=(82,109),s=-1,gp=0,fu=40,ff=20,fire=3),1),
 (dict(p=(1,10),ta=8,pa=5,n=(80,143),na=9,fr=(125,138),k=14,H=(102,107),s=-1,gp=0,fu=80,ff=60,fire=3),2),
 (dict(p=(0,12),ta=15,pa=7,n=(78,144),na=14,fr=(129,140),k=20,H=(114,108),s=0,gp=0,fu=112,ff=100,fire=3),4),
 (dict(p=(-1,12),ta=13,pa=6,n=(78,144),na=14,fr=(129,140),k=12,H=(112,109),s=1,gp=0,fu=108,ff=92),8),
 (dict(p=(1,10),ta=9,pa=5,n=(81,144),na=9,fr=(126,140),k=4,H=(106,115),s=5,gp=0,fu=98,ff=80),6),
 (dict(p=(2,7),ta=7,pa=4,n=(86,144),na=4,fr=(121,140),H=(98,115),s=12,gp=0,fu=90,ff=72),6),
 (dict(p=(0,4),ta=3,n=(91,143),fr=(116,140),H=(95,118),s=19,gp=0,fu=84,ff=70),6),
 (dict(p=(0,1),ta=1,u=116,f=63,s=23,fu=81,ff=70),5)]
g=dict(two=1,p=(-4,6),ta=-3,pa=-2,n=(90,143),fr=(117,140))
M['guard']=[(dict(g,p=(-1,2),ta=0,n=(93,143),fr=(114,140),H=(94,117),s=2,gp=-8,gd=20),4),(dict(g,p=(-3,4),H=(97,119),s=-28,gp=-9,gd=21),4),(dict(g,H=(101,120),s=-55,gp=-9,gd=22,fire=3),6),(dict(g,H=(101,119),s=-52,gp=-9,gd=22),16)]
def arms(n,L): M[n]=[(cv(KN[n][i][0],**x),KN[n][i][1]) for i,x in enumerate(L)]
arms('hurt',[dict(u=126,f=70,s=20,fu=40,ff=10,fire=1),dict(u=130,f=76,s=26,fu=52,ff=30,fire=1),dict(u=122,f=68,s=26,fu=70,ff=54),dict(u=118,f=63,s=25,fu=78,ff=66)]); M['hurt']=[(q,t) for (q,_),t in zip(M['hurt'],(5,6,6,5.5))]
la=[dict(u=110,f=50,s=10,fu=20,ff=-10,fire=1),dict(u=96,f=36,s=-6,fu=0,ff=-25,fire=1),dict(u=80,f=26,s=-24,fu=-20,ff=-40,fire=1)]
arms('launched',la)
arms('knockdown',[dict(u=20,f=-5,s=-14,fu=-42,ff=-62,fire=1),dict(u=14,f=0,s=-8,fu=-22,ff=-36,fire=1),dict(u=10,f=2,s=-3,fu=-8,ff=-10,fire=1)])
arms('wake_up',[dict(u=50,f=8,s=-4,fu=22,ff=0,fire=1),dict(u=96,f=40,s=6,fu=40,ff=30),dict(u=112,f=56,s=16,fu=64,ff=54),dict(u=116,f=61,s=23,fu=76,ff=66)])
arms('dead',la+[dict(u=20,f=-5,s=-14,fu=-42,ff=-62,fire=1),dict(u=14,f=0,s=-8,fu=-22,ff=-36,fire=1),dict(u=10,f=2,s=-3,fu=4,ff=-2,fire=0),dict(u=10,f=2,s=-3,fu=6,ff=2,fire=0)])
arms('leap',[dict(u=132,f=74,s=20,fu=96,ff=84),dict(u=140,f=84,s=8,fu=30,ff=-10),dict(u=130,f=76,s=14,fu=20,ff=-16),dict(u=122,f=70,s=22,fu=86,ff=74)])
arms('lying',[dict(u=10,f=2,s=-3,fu=-8,ff=-10,fire=1)])
def solve(q):
    O,s0,g0,best=q['H'],q['s'],q.get('gd',16),None; w=lambda a:(a+180)%360-180
    for tw in((0,.15,.3) if q.get('two') else (0,)):
      for gd in((0,-3,3,-6,-9) if q.get('two') else (0,)):
        for dx in range(-12,13):
            for dy in range(-10,11):
                c=math.hypot(dx,dy)+abs(gd)*.3+14*tw
                if best and c>=best[0]: continue
                r=pose(**{**q,'H':(O[0]+dx,O[1]+dy),'gd':g0+gd,'tw':tw})[1]
                if r['gap']>0: continue
                f1,f2=w(r['u']-r['f']),w(r['fu']-r['ff'])
                if f1<-1 or f2<-1: continue
                c+=max(0,f1-95)*.25+max(0,f2-95)*.25
                if best is None or c<best[0]: best=(c,dict(H=(O[0]+dx,O[1]+dy),gd=g0+gd,tw=tw),round(f1),round(f2))
    return best
def solve2(q):
    """두 손 찌르기: 앞·먼 팔꿈치가 어깨보다 아래, 먼 팔꿈치는 앞쪽. 바라는 손 자리에서 가장 덜 벗어난 답"""
    S=pose(**{**q,'H':(100,115),'two':0})[1]['sk']['sh']; O=(S[0]+q['O'][0],S[1]+q['O'][1]); best=None; w=lambda a:(a+180)%360-180
    for ds in range(-6,7,2):
        for gd in range(-8,5,2):
            if q['gp']+q['gd']+gd>31: continue
            for dx in range(-8,9):
                for dy in range(-8,9):
                    c=math.hypot(dx,dy)+abs(ds)*.35+abs(gd)*.3
                    if best and c>=best[0]: continue
                    o=dict(H=(O[0]+dx,O[1]+dy),gd=q['gd']+gd,s=q['s']+ds); r=pose(**{**q,**o})[1]
                    if r['gap']>0: continue
                    z=r['sk']; f1,f2=w(r['u']-r['f']),w(r['fu']-r['ff'])
                    if f1<-1 or f2<-1: continue
                    c+=max(0,7-(z['e'][1]-z['sh'][1]))*1.5+max(0,8-(z['fe'][1]-z['fsh'][1]))*1.5+max(0,1-(z['fe'][0]-z['fsh'][0]))*1.5+max(0,f1-85)*.2+max(0,f2-75)*.2
                    if best is None or c<best[0]: best=(c,o,round(f1),round(f2),round(z['e'][1]-z['sh'][1]),round(z['fe'][1]-z['fsh'][1]),round(z['fe'][0]-z['fsh'][0]))
    return best
FX='C:/temp/dull/fix.json'
if os.path.exists(FX):
    for n,D_ in json.load(open(FX)).items():
        for i,f in D_.items(): M[n][int(i)][0].update({k:tuple(v) if k=='H' else v for k,v in f.items()})
LOOP=('idle','move'); lag_cache={}
def lag(n):    # 불꽃: 목이 움직인 반대쪽으로 끌리고 한 박자 늦게 돌아옴
    N=[pose(**q)[1]['sk']['neck'] for q,_ in M[n]]; T=[t for _,t in M[n]]; base=N[0] if n in('lying','knockdown','wake_up') else (105,87); out=[]; vx=vy=0
    for r in range(2 if n in LOOP else 1):
        out=[]
        for i,p in enumerate(N):
            o=N[i-1] if i or n in LOOP else base; vx=vx*.45-(p[0]-o[0])*.75; vy=vy*.45-(p[1]-o[1])*.4; out.append((max(-9,min(9,vx)),max(-5,min(4,vy))))
    return out
def build(n):
    R=[]; G=lag(n); t0=0
    for i,(q,t) in enumerate(M[n]):
        B,r=pose(**{**q,'fi':int(t0//7)%4,'sh':G[i][0],'fd':(0,G[i][1])}); t0+=t; R.append((draw(B,n=='attack_long'),round(t*1000/60),r,UP[0]))
    return R
if __name__=='__main__':
    if 'solve' in sys.argv:
        out={}
        for n in M:
            for i,(q,t) in enumerate(M[n]):
                if q.get('fix'): continue
                if q.get('H') or q.get('O'):
                    r=solve2(q) if q.get('O') else solve(q); print(n,i,r); 
                    if r: out.setdefault(n,{})[i]=r[1]
        json.dump(out,open(FX,'w')); sys.exit()
    k=3; w,h=140*k,100*k; ns=[a for a in sys.argv[1:]] or list(M); L=[]
    for n in ns:
        F=build(n); F+= [None]*(-len(F)%7); L+=[(n,i,f) for i,f in enumerate(F)]
    S=Image.new('RGB',(7*w,len(L)//7*h),(92,92,108)); d=ImageDraw.Draw(S)
    for j,(n,i,f) in enumerate(L):
        X,Y=j%7*w,j//7*h
        if f: ox=92 if n=='attack_long' else 44; g=f[0].crop((ox,54,ox+140,154)).resize((w,h),0); S.paste(g,(X,Y),g); d.text((X+4,Y+4),f"{n} {i} tip{f[2]['tip'][0]-96:.0f}"+(f" gap{f[2]['gap']:.1f}" if f[2]['gap']>.05 else ''),fill='yellow')
    S.save('m.png'); print(S.size)
