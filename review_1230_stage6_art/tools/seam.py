"""뒤집은 쪽(x 640..768, y 40..206) 풍경 조각: 뾰족산·푸른 봉우리·앞 바위판을 빼고 낮은 언덕으로. 물가(207~)는 그대로."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
O='C:/temp/s6art/out3/'; a=np.asarray(Image.open('C:/temp/s6art/out/lava.png')).copy(); X0,X1,Y0,Y1=640,768,40,206; H,W=Y1-Y0,X1-X0
f=a[Y0:Y1,X0:X1].copy()
SX=318; back=a[Y0:Y1,SX:SX+W].copy()                              # 낮은 골짜기 풍경, 물가 높이 그대로
up=a[Y0+14:Y1+14,SX+6:SX+6+W]; back[:138]=np.where(up[:138,:,3:]>0,up[:138],back[:138])   # 먼 산은 14칸 올림
cut=np.interp(np.arange(X0,X1),[640,646,651,656,661,668,674,683,690,697,704,712,728,740,747,755,761,767],[0,0,142,137,148,146,158,156,168,166,178,182,176,164,150,141,130,122]).round().astype(int)
g=np.zeros((H,W),bool); yy=np.arange(Y0,Y1)[:,None]; g[:]=(yy>=cut[None])   # True = 원래 그림을 남김
# 앞 바위판이 있던 자리(x 676..748)는 골짜기 평지로. 양옆 경계는 색 차이가 가장 작은 길
D=np.abs(f[...,:3].astype(int)-back[...,:3].astype(int)).sum(2)+300*(f[...,3]!=back[...,3])
def path(x0,x1):
    c=D[:,x0-X0:x1-X0].astype(float); n=c.shape[1]; t=c.copy()
    for y in range(1,H): t[y]+=np.minimum(np.minimum(np.r_[9e9,t[y-1][:-1]],t[y-1]),np.r_[t[y-1][1:],9e9])
    p=[int(t[-1].argmin())]
    for y in range(H-1,0,-1): i=p[-1]; lo=max(0,i-1); p.append(lo+int(t[y-1][lo:i+2].argmin()))
    return np.array(p[::-1])+x0-X0
l,r=path(672,692),path(738,760)
rg=np.random.default_rng(2); ys=np.arange(Y0,Y1); jag=np.repeat(rg.integers(-2,3,H//4+1),4)[:H]
r=(np.interp(ys,[140,152,166,178,190,206],[756,749,741,731,722,706])+jag).round().astype(int)-X0   # 비스듬히 내려가는 비탈
xs=np.arange(W)[None]; low=yy>=160
g&=~(low&(xs>=l[:,None])&(xs<r[:,None]))
o=np.where((g&(f[...,3]>0))[...,None],f,back)
# 비탈 앞에 같은 그림의 바위 둘을 얹는다: (원본 네모, 놓을 자리 왼쪽 위, 뒤집기)
for (x0,y0,x1,y1),(px,py),fl in ():   # 바위 얹기는 튀어서 뺌
    q=a[y0:y1,x0:x1]; b=q[...,:3].astype(int); k=(b[...,0]-b[...,2]>5)&(b.sum(2)>105); lb,_=nd.label(nd.binary_closing(k,iterations=2)); k=nd.binary_fill_holes(lb==np.bincount(lb[lb>0]).argmax()); k=nd.binary_opening(k,iterations=1)
    if fl: q,k=q[:,::-1],k[:,::-1]
    h=min(k.shape[0],Y1-py); z=o[py-Y0:py-Y0+h,px-X0:px-X0+k.shape[1]]; ed=nd.binary_dilation(k)&~k; z[ed[:h]]=(24,20,24,255); z[k[:h]]=(q[:h][k[:h]]*np.array([.8,.8,.82,1])).astype(np.uint8); print('rock',k.sum(),k.shape)
Image.fromarray(o).save(O+'seam_patch.png'); e=a.copy(); e[Y0:Y1,X0:X1]=o
j=np.concatenate([a,e[:,::-1]],1); Image.fromarray(j).save(O+'_lava_joined.png')
S=Image.open(O+'sky.png').convert('RGBA'); C=Image.open(O+'clouds.png'); t=Image.new('RGBA',(1536,329))
for x in (0,768): t.paste(S,(x,0))
for x in range(0,1536,384): t.alpha_composite(C,(x,60))
t.alpha_composite(Image.open(O+'_lava_joined.png')); t.crop((520,20,1040,300)).resize((1560,840),0).save('s1.png'); t.crop((740,120,880,230)).resize((1400,1100),0).save('s3.png')
