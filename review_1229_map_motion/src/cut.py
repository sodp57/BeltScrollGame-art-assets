"""원래 구름·안개 가닥을 오려 내기 -> cl/*.npy (0 비움, 1.. = 색 번호). 나무에 가린 자리는 가장 가까운 값으로"""
from near import *
import os
CP=np.array([(42,32,43),(51,37,49),(37,27,36),(83,64,67),(65,48,46)]); SK=np.array([(32,25,31),(32,25,33),(32,24,30),(31,24,31),(34,26,33)])
AI=AIR
def cls(x0,x1,y0,y1,dy=0):
    s=a[y0:y1,x0:x1]; known=(AI&~moon)[y0:y1,x0:x1]
    allp=np.concatenate([CP,SK]); d=((s[:,:,None]-allp)**2).sum(-1); k=d.argmin(-1); v=np.where(k<len(CP),k+1,0); known&=d.min(-1)<200
    yy,xx=np.mgrid[y0:y1,x0:x1]; ring=(np.hypot(xx-632,yy-24)>22)&(np.hypot(xx-632,yy-24)<25); known&=~ring
    i=N.distance_transform_edt(~known,return_distances=False,return_indices=True); v=v[tuple(i)]; q=np.hypot(xx-632,yy-24); v[(q<22.5)&~known]=0; return v,known
def fog(x0,x1,y0,y1,L):
    s=a[y0:y1,x0:x1]; k=AIR[y0:y1,x0:x1]; m=(np.abs(s-np.array(L)).sum(-1)<30); i=N.distance_transform_edt(~k,return_distances=False,return_indices=True); return m[tuple(i)].astype(int),k
if __name__=='__main__':
    os.makedirs('cl',exist_ok=True); P=[]
    pal=np.concatenate([[[31,24,31]],CP])
    for n,b in dict(A=(552,634,8,46),B=(630,736,0,46),C=(590,650,46,66)).items():
        v,k=cls(*b); np.save(f'cl/{n}.npy',v); im=pal[v].astype(np.uint8); P+=[im,np.where(k[...,None],im,(0,90,0)).astype(np.uint8)]
    for n,b in dict(F=(604,680,96,130),G=(550,606,96,130),H=(108,190,92,130),I=(225,310,92,130)).items():
        v,k=fog(*b,(139,123,123) if b[0]>474 else (120,98,101)); np.save(f'cl/{n}.npy',v); im=np.where(v[...,None]>0,(139,123,123),(99,87,91)).astype(np.uint8); P+=[im,np.where(k[...,None],im,(0,90,0)).astype(np.uint8)]
    h=sum(max(p.shape[0],0)+2 for p in P[::2]); Q=np.zeros((h,230,3),np.uint8); y=0
    for i in range(0,len(P),2):
        p,q=P[i],P[i+1]; Q[y:y+p.shape[0],:p.shape[1]]=p; Q[y:y+p.shape[0],114:114+q.shape[1]]=q; y+=p.shape[0]+2
    Image.fromarray(Q).resize((230*6,h*6),0).save('cut.png')
