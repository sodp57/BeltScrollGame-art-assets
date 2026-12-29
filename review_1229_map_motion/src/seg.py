import numpy as np
from PIL import Image
from scipy import ndimage as N
a=np.array(Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/stage2/s2_entrance_corridor_bg.png').convert('RGB')).astype(int); H,W=a.shape[:2]
r,g,b=a[...,0],a[...,1],a[...,2]
sat=r-(g+b)/2
air=(sat<26)&(b>=g-2)&((b>=r-24)&((r+g+b)>=54))&~((r+g+b<75)&(b<=r))      # 하늘·구름·안개(회색~보라)
air&=np.arange(H)[:,None]<139
FAR=[(78,30,33),(88,36,40),(70,30,33),(54,28,31),(58,19,24),(59,26,31),(64,32,37)]
far=np.zeros((H,W),bool)
for c in FAR: far|=(a==c).all(2)
far&=np.arange(H)[:,None]<135
# 앞 나무 = 어두운 외곽선/그늘 색 근처
dark=(r+g+b<62)&~air&(np.arange(H)[:,None]<150)
near=N.binary_dilation(N.binary_opening(dark,np.ones((2,2))),np.ones((3,3)),2)
if __name__=='__main__':
    o=np.zeros((H,W,3),np.uint8); o[:]=(30,160,30); o[far]=(230,120,30); o[air]=(60,90,200); o[dark]=(255,255,255)
    A=np.concatenate([o[:145,:444],a[:145,:444].astype(np.uint8),o[:145,444:],a[:145,444:].astype(np.uint8)]); Image.fromarray(A).resize((444*4,580*4),0).save('seg.png')
