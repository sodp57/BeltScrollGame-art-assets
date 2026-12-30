from PIL import Image
import numpy as np
from scipy import ndimage as N
for k in range(4,14):
    a=np.array(Image.open(f'../bone/ghoul_slam_se/f{k:02d}.png'))[...,3]>0;t=(k-4)*50;b=np.array(Image.open(f'../../review_1229_ghoul_moves/frames/slam/f{5 if t<90 else 6 if t<350 else 7:02d}.png').convert('RGBA'))[...,3]>0
    l,n=N.label(a,np.ones((3,3)));q=[((np.nonzero(l==i)[1].max()+1-96)*3,int((l==i).sum())) for i in range(1,n+1)];y,x=np.nonzero(a)
    print(k,'큰 것',int(max(z[0] for z in q if z[1]>30)),'방울',[(int(z[0]),z[1]) for z in q if z[1]<=30 and z[0]>130],'맨 위',148-int(y.min()),'칸, 맨 아래 y',y.max(),'몸과 겹침',int((a&b).sum()))
