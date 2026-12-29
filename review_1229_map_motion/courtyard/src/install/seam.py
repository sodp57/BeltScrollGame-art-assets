import sys; sys.path.insert(0,'C:/temp/yard')
from yard import *
L=lambda f:np.array(Image.open(f).convert('RGB')).astype(float)
far=SKY&(md>30); far[:20]=0; far[62:]=0; far&=~N.binary_dilation(STARM:=np.isin(np.arange(H*W).reshape(H,W),[y*W+x for y,x,_ in STAR]),np.ones((3,3))); ys,xs=np.nonzero(far); st=~(SKY|ARCH|N.binary_dilation(IVY,E8))&(yy>20)&(yy<110)
def lev(im):
    c=im[17:17+199]; full=np.zeros((H,W,3)); full[:199]=c; k=np.median(full[st]/np.maximum(a[st],1),0); P_=LAD[:5]*k; return np.abs(full[ys,xs][:,None]-P_[None]).sum(2).argmin(1),k
def best(v):
    A=np.stack([LOW[ys,(xs+s)%PS] for s in range(PS)]); 
    return A
TL=np.stack([LOW[ys,(xs+s)%PS] for s in range(PS)]).astype(np.int8); TH=np.stack([HI[ys,(xs+s)%PS] for s in range(PS)]).astype(np.int8)
def err(v):
    c=np.argsort((TL>v).mean(1)+(TL!=v).mean(1)*.3)[:25]; b=(9,)
    for s in c:
        e=(np.maximum(TL[s],TH)!=v).mean(1); j=int(e.argmin()); b=min(b,(float(e[j]),int(s),j))
    return b
if __name__=='__main__':
    R=[]
    for k in range(int(sys.argv[1]),440,int(sys.argv[2])):
        v,kk=lev(L(f's_wrap/{k:03d}.png')); R.append((*err(v.astype(np.int8)),k))
    w=v.copy(); w[xs==xs[len(xs)//3]]=0; print(len(R),'장, 픽셀',len(xs),'계산과 다른 비율 최대 %.3f%% (%d번 장)'%(100*max(R)[0],max(R)[3]),'| 한 줄 비우면 %.3f%%'%(100*err(w.astype(np.int8))[0]),'밀림 예',[r[1:] for r in R[:3]])
