import sys,re,collections
W={0:(0,1),1:(2,),2:(3,),3:(4,),4:(4,)}
bad=collections.Counter();dp=collections.Counter();n=0;runs=set();hit=[];late=collections.Counter();ph={}
for l in open(sys.argv[1] if len(sys.argv)>1 else 'run.log',encoding='utf-8',errors='ignore'):
    m=re.match(r'TICK (\S+) (\d+) body=(\d+) trail=(-?\d+) dpos=\(([-\d.]+), ([-\d.]+)\) h=([-\d.]+) hit=(\d)',l)
    if not m: continue
    t,b,f,h=m[1],int(m[3]),int(m[4]),int(m[8]);n+=1;runs.add(t)
    if f>=0: dp[(float(m[5]),round(float(m[6]),1))]+=1
    if f in W and b not in W[f]: bad[(b,f,t[-2:])]+=1
    if f>4 and b==6 and f<7: late[(b,f,t[-2:])]+=1
    if h and not ph.get(t): hit.append((b,f))
    ph[t]=h
print('화면',n,'번',len(runs),'위치 차',dict(dp));print('장 어긋남(몸,궤적,누른때)',dict(bad),'착지 뒤 남은 궤적',dict(late));print('판정이 처음 나온 화면',collections.Counter(hit))
