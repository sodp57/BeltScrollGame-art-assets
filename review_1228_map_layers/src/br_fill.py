from br import *; from sim import *; from fill import fill; import time
TR,SM,SS=384,40,100; t=time.time(); KEY=(0,190,60); R0=230
def cut(a): return a[TOP:R0]
F|=N.binary_dilation(F,st)&(yy>=TOP)&(yy<R0); M&=~F; S&=~F      # 경계의 섞인 색 1px은 앞 물체와 같이 움직임
for _ in range(2): M|=N.binary_dilation(M,st)&S&((d<13)|(_==0))
S=~F&~M
f,m,s_,e2=map(cut,(F,M,S,e)); Y,X=yy[TOP:R0],xx[TOP:R0]
nm,_=needs(f,np.zeros_like(f),TR,SM,SS,200)
img=np.dstack([e2,np.where(m,0,160)]); img[s_]=(80,60,95,160)
bump=fog+1.5*np.sin(g/5.)+1.5*np.sin(g/11.+1); FOG=(Y>=bump[None])&((X<112)|(X>=322))&nm&~m
img[FOG]=(95,76,113,0); emp=nm&~m&~FOG&((X<112)|(X>=322)); img[emp]=(80,60,95,160)
R,k=fill(img,~f|FOG|emp,nm,rows=3,near=230,src=(~f|FOG|emp)&~((X<175)&(Y>160)&(lum[TOP:R0]<175))); Ma=(R[...,3]<80)&(~f|nm); l,q=N.label(Ma,st); sz=N.sum(Ma,l,range(q+1)); lone=Ma&(sz[l]<25)&~m; Ma&=~lone; print('중간',int((nm&f).sum()),round(time.time()-t))
crumb=nm&~m&(X<170)&(X>108)&(Y>155)&(R[...,:3].sum(2)<150); R[N.binary_dilation(crumb,st)&nm&~m,:3]=(57,47,73)
_,ns=needs(f,Ma,TR,SM,SS,200)
PK=ns&~s_&(Y>=166); e2=e2.copy(); e2[PK]=(122,92,128)
rock=N.binary_dilation(s_&((d[TOP:R0]<13)&(yy[TOP:R0]>132)|(lum[TOP:R0]<150)),st,iterations=2)|((X>298)&(X<326))|((X>440)&(Y>143))|((X<200)&(X>150)&(Y>150))
Rs,k2=fill(e2,s_|PK,ns,rows=2,src=s_&~rock,near=400); un=ns&~k2; ii=N.distance_transform_edt(un|~(s_|PK|k2),return_distances=False,return_indices=True); Rs=np.where(un[...,None],Rs[ii[0],ii[1]],Rs); print('하늘',int((ns&~s_).sum()),'못 채움',int(un.sum()),round(time.time()-t))
def back(a,b,z):
    o=np.zeros((H,W)+a.shape[2:],a.dtype)+z; o[TOP:R0]=a; return o
Fa=F.copy(); Si=e.copy(); Si[TOP:R0]=Rs; Mi=e.copy(); Mi[TOP:R0]=R[...,:3]
np.savez('br.npz',F=Fa,M=back(Ma,0,False).astype(bool),Mi=Mi,Si=Si,nm=back(nm,0,False),ns=back(ns,0,False),e=e)
