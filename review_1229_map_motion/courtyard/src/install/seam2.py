from seam import *
from concurrent.futures import ProcessPoolExecutor
def f(k):
    v,_=lev(L(f's_wrap/{k:03d}.png')); e,s,j=err(v.astype(np.int8)); m=np.maximum(TL[s],TH[j])!=v; return k,e,(int(xs[m].min()),int(xs[m].max()),int(ys[m].min()),int(ys[m].max())) if m.any() else None
if __name__=='__main__':
    with ProcessPoolExecutor(6) as p: R=list(p.map(f,range(440),chunksize=20))
    print('똑같은 장',sum(e==0 for _,e,_ in R),'다른 장',[(k,round(100*e,2),b) for k,e,b in R if e>0][:6],'...',[(k,b) for k,e,b in R if e>0][-3:],len([1 for r in R if r[1]>0]))
