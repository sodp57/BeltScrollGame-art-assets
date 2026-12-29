import numpy as np
from PIL import Image
import scene as S
from scipy import ndimage as N
st=S.NEAR2|S.GR|S.FAR2|np.any([m for m,_,_ in S.FLAG],0); st=N.binary_dilation(st,np.ones((3,3)))
fl=N.binary_dilation(np.any([m for m,_,_ in S.FLAG],0),np.ones((9,21))); st|=fl
def run(im,free):   # 양옆과 색이 다른 세로 줄(폭 1~2)이 5줄 이상
    out=0
    for w in(1,2):
        a=im[:,:-w-1]; b=im[:,1:-w]; c=im[:,w+1:]; ok=free[:,1:-w]
        h=(np.abs(a-c).max(2)<=6)&(np.abs(a-b).max(2)>10)&ok
        if w==2: h&=np.abs(im[:,2:-1]-c).max(2)>10
        out=max(out,int((N.binary_opening(h,np.ones((5,1)))).any(0).sum()))
    return out
for n,c0 in(('wa',48),('wb',456)):
    free=~st[17:131,c0:c0+384]; v=[];prev=None;df=[]
    for k in range(440):
        im=np.array(Image.open(f't/{n}/{k:03d}.png').convert('RGB')).astype(int)[34:148]; v.append(run(im,free))
    t=im.copy(); t[60:80,free[60:80].all(0).argmax()+0]=(255,0,0) if free[60:80].all(0).any() else 0
    print(n,'검사 픽셀',int(free.sum()),'세로 틈 있는 장',sum(x>0 for x in v),'최대',max(v),'어느 장',[i for i,x in enumerate(v) if x][:10],'| 일부러 낸 틈 검출',run(t,free))
