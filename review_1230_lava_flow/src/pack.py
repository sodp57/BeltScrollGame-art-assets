"""tex/ 재료 → game/lava_flow 묶음(물가·거품은 한 장으로)"""
import numpy as np,shutil
from PIL import Image
R='C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/';T=R+'tex/';G=R+'game/lava_flow/'
for n in('flow','rows','flow_wide','rows_wide','pal','lava_mask','bridge_mask'): shutil.copy(T+n+'.png',G)
for n,y0,y1 in(('lava',214,240),('bridge',300,329)):
    F=[np.array(Image.open(f'{T}shore_{n}_{k:02d}.png')) for k in range(16)]
    ys=np.where(np.any([f[...,3].any(1) for f in F],0))[0]; print(n,'쓰는 줄',ys.min(),ys.max()); assert y0<=ys.min() and ys.max()<y1
    Image.fromarray(np.concatenate([f[y0:y1] for f in F])).save(f'{G}{n}_shore.png')
for n in('bubble_l','bubble_s'): Image.fromarray(np.concatenate([np.array(Image.open(f'{T}{n}_{k:02d}.png')) for k in range(12)],1)).save(f'{G}{n}.png')
