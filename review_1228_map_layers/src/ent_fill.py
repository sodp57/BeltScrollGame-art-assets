from ent import *; from sim import *; import time
import ent as E_
TR,SM,SS=504,40,100; t=time.time(); KEY=(0,190,60); X=501
st=np.ones((3,3)); pal=np.unique(e.reshape(-1,3),axis=0)
def snap(a):
    from scipy.spatial import cKDTree
    return pal[cKDTree(pal).query(a)[1]]
def loose(m,ylow=88):
    l,k=N.label(m,st); low=np.unique(l[ylow:]); return m&~np.isin(l,low)
# 오른쪽 절반 안개의 색을 이음새에서부터 왼쪽 색에 맞춰 서서히 바꿈 (c=0에 안 보이는 자리만)
src=e.copy(); fogp=M&fog
L_=e[90:140,300:500][fogp[90:140,300:500]].mean(0); R_=e[90:140,520:720][fogp[90:140,520:720]].mean(0); print('안개 평균 왼/오',L_.round(),R_.round())
xw=xx+16*np.sin(yy/4.+xx/31.)+9*np.sin(yy/9.-xx/17.); w=np.clip(1-(xw-X)/150,0,1)*(xx>=X); q=M&(xx>=X)&(w>0); src[q]=snap(e[q]+w[q][:,None]*(L_-R_)*(e[q].sum(1)/R_.sum())[:,None])
# 끊겨 떠 있는 가지: 왼쪽 화면에 보이는 것은 걷는 길 나무에 붙이고, 나머지는 지움
lo=loose(M); keepF=lo&(xx<=384); l,k=N.label(lo,st)
F=F|keepF; M=M&~lo; S=~(F|M); drop=lo&~keepF
bad=M&(((xx>=498)&(xx<536)&(yy>50))|((xx>=536)&(xx<592)&(yy>118)&tr))          # 이음새 옆 얼룩·나무 밑 자투리는 다시 메움
nm,_=needs(F,np.zeros_like(F),TR,SM,SS,150)
img=np.dstack([src,np.where(M,0,140)]); img[S|drop]=(40,30,45,140)
R,k=fill(img,~F&~bad,nm|bad,rows=4,near=200); Ma=(R[...,3]<70)&(~F|nm|bad); Mi=R[...,:3]; Ma&=~loose(Ma); print('중간',int((nm&F).sum()),round(time.time()-t))
# 하늘: 왼쪽 = 줄마다 한 색 + 두 겹 언덕 능선, 오른쪽 = 조각 채우기
_,ns=needs(F,Ma,TR,SM,SS,150); Sk=S&(yy<98)&~drop
lum=e.sum(2); 
np.savez('mid.npz',F=F,Ma=Ma,Mi=Mi,Sk=Sk,ns=ns,nm=nm,drop=drop)
