"""입구 맵 하늘 층: 왼쪽은 능선 두 겹을 이어 그림, 가운데는 구름 더미 두 겹으로 오른쪽 하늘에 이음, 오른쪽은 조각 채우기"""
from ent import *; from fill import fill
z=dict(np.load('mid.npz')); F,Ma,Mi,Sk,ns,drop=[z[k] for k in('F','Ma','Mi','Sk','ns','drop')]
C=[(19,18,26),(37,27,36),(58,52,59)]; lum=e.sum(2); cls=np.digitize(lum,[82,135])
def ridge(k,x1):
    xs=[];hs=[]
    for x in range(0,x1):
        kn=Sk[:,x]
        for y in range(18,75):
            if kn[y] and cls[y,x]>=k and kn[max(y-3,0):y].any() and (cls[y-3:y,x][kn[y-3:y]]<k).any() and (kn[y:y+4]&(cls[y:y+4,x]>=k)).sum()>=3: xs.append(x);hs.append(y);break
    xs=np.array(xs);hs=N.median_filter(np.array(hs),5); g=np.arange(W); h=np.interp(g,xs,hs)
    for a,b,ha,hb in zip(xs,xs[1:],hs,hs[1:]):
        n=b-a
        if n>8:
            m=max(1,round(n/19)); t=(g[a:b]-a)/n; h[a:b]-=np.abs(np.sin(np.pi*m*t))*min(5,n/5)-1
    print('능선',k,len(xs),xs.max(),hs.min(),hs.max()); return h
h1,h2=ridge(1,470),ridge(2,470); g=np.arange(W); xb=470
o=np.zeros((H,W,3),int); o[:]=C[0]
sc=lambda x0,amp,p,ph:x0+amp*np.abs(np.sin(np.arange(H)/p+ph))
rise=lambda h,x0,sl:np.where(g>x0,h+(g-x0)*sl,h)
r1,r2=rise(h1,470,.25),rise(h2,455,.55)
# 오른쪽 하늘: 붉은 기·달을 뺀 자리에서만 베낌
clean=Sk&(xx>=540)&~((e[...,0]-e[...,1]>12)); blk=N.binary_dilation(Sk&(e[...,0]-e[...,1]>12)&~((xx>600)&(xx<664)&(yy<52)),np.ones((3,3)))
kn=Sk&(xx>=540)&~(blk&(yy>58)); need=(xx>=490)&(yy<100)&~kn&(ns|(xx<560))
R,K_=fill(e,kn,need,rows=3,src=clean&kn,near=260); 
c=(31,24,31); R=R.astype(int); R[~(K_&(kn|need))]=c
o[yy>=r1]=C[1]
e1=525-yy*.55-10*np.abs(np.sin(yy/9.+.6))-5*np.abs(np.sin(yy/4.3)); e2=e1+17+5*np.sin(yy/6.)
o[(xx>=e1)&(yy<r1+30)]=(25,18,26); o[(xx>=e2)]=(32,25,31)
blend=(xx>=560-10*np.abs(np.sin(yy/7.)))
o[blend]=R[blend]; o[(yy>=r2)&(xx<560)]=C[2]
keep=Sk&((xx<384)|(xx>=560)&kn|(xx<470)); 
o[keep]=e[keep]; o=np.where((o.sum(2)==0)[...,None],np.array((31,24,31)),o)
np.savez('ent.npz',F=F,M=Ma,Mi=Mi,Si=o,nm=z['nm'],ns=ns,e=e)
Image.fromarray(o[:110].astype(np.uint8)).resize((1776,220),0).save('sky.png')
