import guard_a as G,numpy as np
B=dict(brute=(13,32),skeleton=(28,43),wolf=(22,37))
for w in G.W:
    for k,i in(('hold',0),('light',0),('heavy',0),('heavy',1)):
        r=G.MV[k][i]; b=np.array(G.body(r)); a=np.array(G.frame(r,w)); q=(a!=b).any(-1)&(a[...,3]>0); ys,xs=np.nonzero(q); q[:,:100]=0
        # 무기만 / 무기+쥔 손·팔뚝(손에서 9px 안)
        h=G.hand(r); yy,xx=np.mgrid[:160,:192]; q2=q|((np.hypot(xx-h[0],yy-h[1])<9)&(b[...,3]>0))
        c=lambda q,lo,hi:round(100*np.mean([q[148-v].any() for v in range(lo,hi+1)]))
        print(w,k,i,'무기 높이',148-ys.max(),148-ys.min(),{n:(c(q,*v),c(q2,*v)) for n,v in B.items()},'잘림',ys.min()==0)
