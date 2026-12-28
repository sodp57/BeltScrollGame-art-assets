"""휜 장마다 이웃한 줄·열의 밀림 차이(px)를 그림이 있는 자리에서 셈 + 옛 결과의 열 갈림 수"""
import numpy as np, glob, mk
def lab():
    for a,fr in mk.R.items():
        for i,(m,_) in enumerate(fr): yield a,i,m
tot=0; mx=0
for k,(m,dx) in enumerate(mk.LOG):
    q=np.zeros((160,192),bool); ok=(mk.XX.astype(int)-dx>=0)&(mk.XX.astype(int)-dx<192); q[ok]=m[mk.YY.astype(int)[ok],(mk.XX.astype(int)-dx)[ok],3]>0
    v=np.abs(np.diff(dx,axis=0))*(q[1:]&q[:-1]); h=np.abs(np.diff(dx,axis=1))*(q[:,1:]&q[:,:-1])
    n=int((v>=2).any(1).sum()); tot+=n; mx=max(mx,v.max(),h.max())
    print(k,'줄 최대',v.max(),'2px이상 줄',n,sorted(set(np.nonzero((v>=2).any(1))[0].tolist()))[:12],'열 최대',h.max(),'열 갈림 줄',int((h>0).any(1).sum()))
print('warp',len(mk.LOG),'2px 이상 줄 합',tot,'최대',mx)
