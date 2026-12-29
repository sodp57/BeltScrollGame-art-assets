import guard as G,numpy as np
from concurrent.futures import ProcessPoolExecutor
SP=G.J.comp.SP
def one(w):
    e=[];gap=[]
    for k,R in G.MV.items():
        for i,r in enumerate(R):
            b=np.array(G.body(r));a=np.array(G.frame(r,w));q=(a!=b).any(-1)&(a[...,3]>0);ys,xs=np.nonzero(q)
            if ys.min()==0 or xs.min()==0 or xs.max()==191 or ys.max()==159:e.append((k,i))
            c=G.contact(r);x,y=int(c[0]+96),int(c[1]+148)
            if not q[y-1:y+2,x-1:x+2].any():gap.append((k,i))
    return w,e,gap,int(((np.array(G.body(G.MV['hold'][0]))[...,3]>0)).sum())
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p:R=list(p.map(one,sorted(SP)))
    print(len(R),'잘림',[r[:2] for r in R if r[1]],'무기가 닿는 점에 없음',[(r[0],r[2]) for r in R if r[2]])
    for c in('long','axe','short'):print(c,{SP[w]['cls'] for w in SP if w.startswith(c)})
    pal=lambda m:{tuple(x) for x in np.array(m).reshape(-1,4) if x[3]}
    print('몸 새 색',sum(len(pal(G.body(r))-pal(G.cand.body(*r[0][:2]))) for R in G.MV.values() for r in R))
