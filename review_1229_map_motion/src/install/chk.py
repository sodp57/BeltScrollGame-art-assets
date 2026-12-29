import numpy as np,re
from PIL import Image
import scene as S
from scipy import ndimage as N
cam=lambda f:{int(a):float(b) for a,b in re.findall(r'CAM (\d+) ([-\d.]+)',open(f).read())}
A=cam('t_pn.log'); a=np.array(Image.open('t/pb/000.png').convert('RGB')).astype(int)
bg=np.repeat(np.repeat(S.a,3,0),3,1); g=lambda v:v.sum(2).astype(float)
best=[]
for off in range(-110,111):
    y=np.arange(420,700); r=y+off; k=(r>=0)&(r<648); u=g(a)[y[k]].ravel(); v=g(bg)[r[k]][:,:1152].ravel(); best.append((np.corrcoef(u,v)[0,1],off))
print('세로 맞춤',max(best)); OY=max(best)[1]
N2=S.NEAR2.copy(); N2[140:]=1; st=S.GR|np.any([m for m,_,_ in S.FLAG],0); N2&=~N.binary_dilation(st,np.ones((5,17)))
for x,y,_ in S.EYES: N2[y-1:y+3,x-1:x+7]=0
m3=np.repeat(np.repeat(N.binary_erosion(N2,np.ones((3,3))),3,0),3,1); bad=[]
for k in range(80):
    a=np.array(Image.open(f't/pn/{k:03d}.png').convert('RGB')).astype(int); b=np.array(Image.open(f't/pb/{k:03d}.png').convert('RGB')).astype(int); x0=-A[k]; h,w=a.shape[:2]; Y=np.arange(h)+OY; ok=(np.arange(h)>110)&(Y>=0)&(Y<400); M=np.zeros((h,w),bool); xs=np.clip(np.round(np.arange(w)+x0).astype(int),0,2663); M[ok]=m3[Y[ok]][:,xs]; M=N.binary_erosion(M,np.ones((1,3))); d=np.abs(a-b).max(2)>12; bad.append(100*(d&M).sum()/M.sum())
print('이동 중 앞 나무·땅이 지금과 다른 픽셀: 최대 %.3f%% 중앙 %.3f%% (%d번째)'%(max(bad),np.median(bad),int(np.argmax(bad))))
d=(np.abs(a-b).max(2)>12)

for n,c0 in(('wa',48),('wb',456)):
    e=[]; no=~(S.NEAR2|S.GR)[130,c0:c0+384]; no=N.binary_erosion(no,np.ones(3)); 
    for s0,s1 in((0,474),(474,888)):
        q=no&(np.arange(384)+c0>=s0+1)&(np.arange(384)+c0<s1-1)
        if q.sum()<5: continue
        v=[]
        for k in range(440):
            r=np.array(Image.open(f't/{n}/{k:03d}.png').convert('RGB')).astype(int)[127][q]; v.append(int((np.abs(r-np.median(r,0)).max(1)>16).sum()))
        print(n,s0,'맨 앞 안개 줄 색 다른 픽셀 최대',max(v),'/',int(q.sum()),'0 아닌 장',sum(x>0 for x in v))
