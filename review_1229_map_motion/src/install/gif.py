import sys,os; sys.path.insert(0,'C:/temp/skl'); import gifpal
import numpy as np
from PIL import Image,ImageDraw
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_map_motion/'
def L(d,k): return Image.open(f'{d}/{k:03d}.png').convert('RGB')
for n,x in(('a','left'),('b','right')):
    F=[]
    for k in range(0,150):
        o=Image.new('RGB',(768,2*400+6),'white')
        for i,d in enumerate(('now','new')):
            c=L(f't/{dict(now="ro",new="rn")[d]}_{n}',k).crop((0,33,384,233)).resize((768,400),0); ImageDraw.Draw(c).text((6,4),d,fill='white'); o.paste(c,(0,i*406))
        F.append(o)
    gifpal.save(F,[70,70,60]*50,O+f'entrance_{x}_fight.gif'); print(x,os.path.getsize(O+f'entrance_{x}_fight.gif')//1024,'KB')
# 배경만(전투 없이) 숫자: 화면에 보이는 줄 17~138
bg=[np.array(Image.open(f'fr/{k:03d}.png').convert('RGB')).astype(int) for k in range(0,90)]
A=np.stack(bg)
for c0 in(48,456):
    B=A[::1,17:138,c0:c0+384]; print('시안 배경만 x',c0,'6초 움직인 픽셀 %.1f%%'%(100*((B.max(0)-B.min(0)).max(2)>24).mean()))
for i in(0,1):
    B=np.stack([np.array(Image.open(f'c/stage2/MapEntrance_{i}_{k:02d}.png').convert('RGB')).astype(int) for k in range(60)])[:,29:138]; m=(B.max(0)-B.min(0)).max(2)>24; m[70:,130:235]=0; print('지금 배경만',i,'%.1f%%'%(100*m.mean()))
F=[Image.open(f'fr/{k:03d}.png').convert('RGB').crop((0,0,888,150)) for k in range(0,150,2)]; gifpal.save(F,[130,130,140]*25,O+'entrance_whole_bg.gif'); print(os.path.getsize(O+'entrance_whole_bg.gif')//1024)
