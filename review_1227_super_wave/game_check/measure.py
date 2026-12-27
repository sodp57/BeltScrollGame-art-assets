import json,sys,collections,numpy as np,os
from PIL import Image
W='C:/GameDev/BeltScrollGame/art_preview/weapon_fx/';SB=[0,2,2,3,3,4,5,5,6,6,7]
ST=[50,25,25,25,25,25,18.75,18.75,25,25,237.5];WT=[25]*12+[40]*7
BS=[0,25,50,100,150,175,212.5,262.5,325,387.5,425,462.5]
TB=[(.225,75),(.25,132),(.275,189),(.3,264),(.325,339),(.35,414),(.375,489),(.425,558),(.475,591)]
def fr(t): return float('nan') if t<TB[0][0]-1e-4 else float(np.interp(t,*zip(*TB)))
P=json.load(open(W+'weapon_fx_palettes.json',encoding='utf-8'))['swap'];h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)];C={}
def png(n,f):
    if (n,f) not in C: C[n,f]=np.array(Image.open(f'{W}{n}/f{f:02d}.png').convert('RGBA'))
    return C[n,f]
def front(n,f):
    x=np.nonzero(png(n,f)[...,3].any(0))[0];return (x.max()+1-150)*3 if len(x) else None
m=sys.argv[1];T=[json.loads(l[5:]) for l in open(m+'.log',encoding='utf-8',errors='ignore') if l.startswith('TICK')];S=[json.loads(l[5:]) for l in open(m+'.log',encoding='utf-8',errors='ignore') if l.startswith('SHOT')]
runs=collections.OrderedDict()
for r in T: runs.setdefault((r['c'],r['side']),[]).append(r)
bad=collections.Counter();n=0;poly=0;trail=0;ends=[];first=[];df=collections.defaultdict(list);jd=collections.defaultdict(list)
for k,R in runs.items():
    f0=None
    for r in R:
        fx={a:(b,z) for a,b,z in r['fx']};poly+=sum(b[2] for b in r['boxes']);trail+=any(not a.startswith('sf') for a in fx)
        sw=[v[0] for a,v in fx.items() if a.startswith('sfswing')];wa=[(a,v[0]) for a,v in fx.items() if a.startswith('sfwave') and not a.endswith('_back')]
        if r['act']:
            n+=1
            if sw and 1<=sw[0]<=9 and SB[sw[0]]!=r['body']: bad['궤적',r['body'],sw[0]]+=1
            if not sw: bad['궤적없음',r['body'],r['t']]+=1
            if r['shown']>=.175-1e-4 and not wa: bad['파도없음',r['body'],r['t']]+=1
            if wa and r['body']<5: bad['파도이름',r['body'],r['t']]+=1
        if wa:
            if f0 is None: f0=(r['t'],round(r['art'],4))
            F=front(*wa[0]);w=wa[0][1];
            if F and w<13: df[w].append(F)
            if r['boxes'] and F and w<12: jd[w].append((r['boxes'][0][1],F,r['wt'],r['art']))
    first.append(f0);ends.append(R[-1]['t'])
print(m,'기술',len(runs),'기술 중 화면',n,'어긋남',dict(bad),'판정상자 보임',poly,'옛 궤적',trail,'\n처음 보인 (틱,그림 시각)',collections.Counter(first),'파도 끝 틱',collections.Counter(ends))
print('장: 그림 앞면 min~max | 판정 앞면 | 판정-그림 | 그 장의 시각 표')
for w in sorted(jd):
    a=np.array(jd[w]);t0=.175+sum(WT[:w])/1000;print(f' w{w:02d} {t0:.4f}s 그림 {min(df[w])}~{max(df[w])} 판정 {a[:,0].min():.0f}~{a[:,0].max():.0f} 차이 {(a[:,0]-a[:,1]).min():.0f}~{(a[:,0]-a[:,1]).max():.0f} 표 {fr(t0):.0f} 그림시각-판정시각 {(a[:,3]-a[:,2]).min()*1000:.0f}~{(a[:,3]-a[:,2]).max()*1000:.0f}ms')
if m not in('air','flat'):
    for k,R in runs.items():
        o=[];D=[60,200,350,500] if m=='hit' else [int(k[0].split('-')[1])]
        for i,d in enumerate(D):
            hp=[r['hp'][i] for r in R];ch=[(R[j]['t'],round(R[j]['art'],3),hp[j-1]-hp[j]) for j in range(1,len(hp)) if hp[j]!=hp[j-1]]
            cv=[r['cv'][i] for r in R];o.append(f"{d}px 맞음{ch} 50%↑{sum(c>=.5 for c in cv)}장 80%↑{sum(c>=.8 for c in cv)}장 최대{max(cv):.2f}")
        print(k,'기술 화면',sum(r['act'] for r in R));[print('   ',x) for x in o]
if m in('air','flat'):
    L=[];LX=collections.defaultdict(list)
    for k,R in runs.items():
        for X in range(100,560,20):
            a=b=None
            for r in R:
                wa=[(q[0],q[1]) for q in r['fx'] if q[0].startswith('sfwave') and not q[0].endswith('_back')]
                if a is None and wa and (front(*wa[0]) or 0)>=X: a=r['t']
                if b is None and r['boxes'] and max(z[1] for z in r['boxes'])>=X: b=r['t']
            if a is not None and b is not None: L.append(b-a);LX[X].append(b-a)
    print('같은 거리에 판정이 그림보다 늦는 틱',sorted(collections.Counter(L).items()),{x:(min(v),float(np.median(v)),max(v)) for x,v in LX.items()})
tot=miss=0;per=collections.defaultdict(lambda:[0,0])
for s in S:
    im=np.array(Image.open(f'shots_{m}/{s["n"]}.png').convert('RGB')).astype(int);c=s['n'].split('-')[0].split('_');key='normal' if c[0]=='bare' or c[2]=='none' else c[2]
    top=np.zeros(im.shape[:2],bool)
    for a,f,x,y,ox,oy,fl,sc in reversed(s['layers']):
        if not a.startswith('sf'): continue
        g=png(a,f);e=g[...,:3].astype(int).copy()
        for u,v in P[key].items(): e[(g[...,:3]==h(u)).all(-1)]=h(v)
        al=g[...,3]>0
        if fl: e=e[:,::-1];al=al[:,::-1]
        yy,xx=np.nonzero(al);X=np.round(x+(xx+ox)*3+1).astype(int);Y=np.round(y+102+(yy+oy)*3+1).astype(int);ok=(X>=0)&(X<im.shape[1])&(Y>=0)&(Y<im.shape[0]);X,Y,yy,xx=X[ok],Y[ok],yy[ok],xx[ok]
        vis=~top[Y,X];d=(np.abs(im[Y,X]-e[yy,xx]).max(1)>2)&vis;per[s['n'].rsplit('_',2)[0]][0]+=int(vis.sum());per[s['n'].rsplit('_',2)[0]][1]+=int(d.sum());(d.sum()>0) and print('  다른 곳',s['n'],a,int(d.sum()),'x',X[d].min(),X[d].max(),'y',Y[d].min(),Y[d].max())
        for i in(-1,0,1):
            for j in(-1,0,1): top[np.clip(Y+i,0,im.shape[0]-1),np.clip(X+j,0,im.shape[1]-1)]=True
print('화면 색 비교 (픽셀, 다름):',{k:tuple(v) for k,v in per.items()})
