"""해골 법사 동작. 다리·몸통 자세는 정예 기사(C:/temp/ek2/kmove.py) 표를 관절 자리만 옮겨 쓰고 팔·지팡이는 새로"""
import sys,json,os; from mrig import *
def knight():     # 기사 자세표만 읽음(그림 도구와 섞이지 않게 따로 실행한 결과를 json으로)
    f='C:/temp/smage/knight.json'
    if not os.path.exists(f):
        import subprocess
        subprocess.run([sys.executable,'-c',"import sys,json;sys.path.insert(0,'C:/temp/ek2');import kmove;json.dump({n:[[q,t] for q,t in v] for n,v in kmove.M.items()},open('%s','w'))"%f],check=True,cwd='C:/temp/ek2')
    return json.load(open(f))
KN=knight(); M={}
KEEP=('p','pa','ta','ha','n','na','fr','fa','k','hp')
def cv(q,**o):
    r={k:(tuple(v) if isinstance(v,list) else v) for k,v in q.items() if k in KEEP}
    if 'n' in r: r['n']=(r['n'][0]-2,r['n'][1])
    if 'fr' in r: r['fr']=(r['fr'][0]-4,r['fr'][1]+1.5)
    r.update(o); return r
def body(q): _,r=pose(**{**q,'H':None}); return r['sk']
def rel(q,a,l,s,**o):    # 먼 손 = 어깨에서 각도 a, 거리 l
    q=dict(q,**o); f=body(q)['fsh']; q['FH']=fp(f,a,l); q['s']=s; return q
# 대기 8장
M['idle']=[(rel(cv(q),46+[0,0,1,2,2,2,1,0][i],18,-57+[0,1,1,2,2,1,0,0][i],u=118+[0,0,1,2,3,2,1,0][i],f=70+[0,1,2,3,3,2,1,0][i],fl=[0,1,3,4,3,1,-1,-1][i],h='m_head',orb=1 if i in(3,4,5) else 0),t) for i,(q,t) in enumerate(KN['idle'])]
M['move']=[(rel(cv(q),46+5*math.cos(2*math.pi*i/10),18,-57-4*math.cos(2*math.pi*i/10),u=118+12*math.cos(2*math.pi*i/10),f=72+8*math.cos(2*math.pi*(i-1)/10),fl=10*math.sin(2*math.pi*(i-1)/10)),3/(95/3)*60) for i,(q,t) in enumerate(KN['move'])]
# 시전 13장: 쏘는 틱 35, 전체 67(지금과 같음)
A=[(dict(p=(0,1),ta=1),4,dict(FH=(126,113),s=-68)),
 (dict(p=(-1,2),ta=-2,pa=-1),4,dict(FH=(121,109),s=-82,two=1)),
 (dict(p=(-3,4),ta=-6,pa=-3,ha=-4,n=(91,143)),4,dict(FH=(117,104),s=-96,two=1,orb=1)),
 (dict(p=(-5,6),ta=-10,pa=-4,ha=-4,n=(90,143),k=2),7,dict(FH=(113,101),s=-104,two=1,orb=1,h='m_head2')),
 (dict(p=(-5,7),ta=-11,pa=-4,ha=-3,n=(90,143),k=4),7,dict(FH=(112,102),s=-106,two=1,orb=2,h='m_head2')),
 (dict(p=(-6,7),ta=-12,pa=-4,ha=-3,n=(90,143),k=3),6,dict(FH=(111,102),s=-108,two=1,orb=3,h='m_head2')),
 (dict(p=(-2,6),ta=-2,pa=0,ha=0,n=(88,143),fr=(116,136),k=8),1,dict(FH=(119,101),s=-72,two=1,orb=3,h='m_head2')),
 (dict(p=(2,7),ta=8,pa=4,ha=2,n=(86,143),fr=(119,138),k=14),2,dict(FH=(128,104),s=-36,two=1,orb=3,h='m_head2')),
 (dict(p=(5,9),ta=15,pa=7,ha=4,n=(84,144),na=6,fr=(121,139),k=20),4,dict(FH=(136,110),s=-6,two=1,orb=3,h='m_head2',fl=-24)),
 (dict(p=(3,9),ta=11,pa=6,ha=0,n=(84,144),na=6,fr=(121,139),k=14),8,dict(FH=(133,108),s=-14,two=1,orb=2,h='m_head2',fl=-12)),
 (dict(p=(3,8),ta=10,pa=5,ha=1,n=(85,144),na=5,fr=(120,139),k=6),6,dict(FH=(132,109),s=-12,two=1,orb=1)),
 (dict(p=(2,5),ta=6,pa=3,n=(89,143),na=3,fr=(116,139),k=2),8,dict(FH=(126,111),s=-32,two=1)),
 (dict(p=(0,2),ta=2,n=(92,143)),6,dict(FH=(127,115),s=-50))]
M['cast']=[({**b,**a},t) for b,t,a in A]
def arms(n,L): M[n]=[(rel(cv(KN[n][i][0]),*x[:3],**x[3]),KN[n][i][1]) for i,x in enumerate(L)]
arms('hurt',[(20,18,-50,dict(u=138,f=96,fl=14,h='m_head2')),(28,18,-46,dict(u=130,f=90,fl=10)),(38,18,-52,dict(u=124,f=78,fl=4)),(44,18,-56,dict(u=120,f=72))])
la=[(8,18,-60,dict(u=80,f=30,fl=24)),(-8,18,-72,dict(u=60,f=5,fl=30,L=14)),(-24,18,-84,dict(u=50,f=-10,fl=50,L=9))]
arms('launched',la)
arms('knockdown',[(-46,18,-70,dict(u=10,f=0,L=5)),(-28,18,-38,dict(u=6,f=2,L=4)),(-4,18.5,-6,dict(u=4,f=2,L=4))])
arms('wake_up',[(10,18,-30,dict(u=40,f=20,L=6)),(40,18,-60,dict(u=100,f=60)),(50,17.5,-72,dict(u=116,f=72)),(46,18,-59,dict())])
arms('dead',la+[(-46,18,-70,dict(u=10,f=0,L=5)),(-28,18,-38,dict(u=6,f=2,L=4)),(-10,18.5,-16,dict(u=4,f=2,L=4,h='m_head0')),(-2,18.5,-4,dict(u=3,f=1,L=4,h='m_head0'))])
arms('leap',[(52,18,-50,dict(u=130,f=80,fl=8)),(20,18,-40,dict(u=150,f=100,fl=30)),(16,18,-44,dict(u=142,f=92,fl=-20)),(50,18,-54,dict(u=126,f=74,fl=-14))])
arms('lying',[(-4,18.5,-6,dict(u=4,f=2,L=4))])
def solve(q):
    """바라는 먼 손·각도 가까이에서 두 팔이 닿고 팔꿈치가 편한 자리"""
    O,s0,best=q['FH'],q['s'],None; w=lambda a:(a+180)%360-180
    for tw in(0,.2,.4,.6,.8):
        for s in range(s0-12,s0+13,3):
            for dx in range(-14,9):
                for dy in range(-9,15):
                    c=math.hypot(dx,dy)+abs(s-s0)*.3+4*tw
                    if best and c>=best[0]: continue
                    r=pose(**{**q,'FH':(O[0]+dx,O[1]+dy),'s':s,'tw':tw})[1]
                    if r['gap']>0: continue
                    f1,f2=w(r['u']-r['f']),w(r['fu']-r['ff'])
                    if f1<-2 or f2<-2: continue
                    c+=max(0,f1-100)*.25+max(0,f2-100)*.25
                    if best is None or c<best[0]: best=(c,dict(FH=(O[0]+dx,O[1]+dy),s=s,tw=tw),round(f1),round(f2))
    return best
FX='C:/temp/smage/cast_fix.json'
if os.path.exists(FX):
    for i,f in json.load(open(FX)).items(): M['cast'][int(i)][0].update({k:tuple(v) if k=='FH' else v for k,v in f.items()})
def build(n):
    R=[]
    for q,t in M[n]: B,r=pose(**q); R.append((draw(B),round(t*1000/60),r,UP[0]))
    return R
if __name__=='__main__':
    if 'solve' in sys.argv:
        out={}
        for i,(q,t) in enumerate(M['cast']):
            if q.get('two'): r=solve(q); print(i,q['FH'],q['s'],r); out[i]=r[1] if r else {}
        json.dump(out,open(FX,'w')); sys.exit()
    B=(44,40,176,154); k=3; w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; ns=[a for a in sys.argv[1:]] or list(M); L=[]
    for n in ns:
        F=build(n); F+= [None]*(-len(F)%7); L+=[(n,i,f) for i,f in enumerate(F)]
    S=Image.new('RGB',(7*w,len(L)//7*h),(92,92,108)); d=ImageDraw.Draw(S)
    for j,(n,i,f) in enumerate(L):
        X,Y=j%7*w,j//7*h
        if f: g=f[0].crop(B).resize((w,h),0); S.paste(g,(X,Y),g); d.text((X+4,Y+4),f"{n} {i}"+(f" gap{f[2]['gap']:.1f}" if f[2]['gap']>.05 else ''),fill='yellow')
    S.save('m.png'); print(S.size)
