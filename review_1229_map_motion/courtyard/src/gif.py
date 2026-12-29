import sys,os; sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units'); import gifpal
import numpy as np
from PIL import Image,ImageDraw,ImageFont
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_map_motion/courtyard/'; os.makedirs(O,exist_ok=True); FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15); F=[]
for k in range(150):
    o=Image.new('RGB',(768,694),'white')
    for i,d in enumerate(('now','new')):
        c=Image.open(f'g_{d}/{k:03d}.png').convert('RGB').crop((0,29,384,201)).resize((768,344),0); ImageDraw.Draw(c).text((6,2),('지금','시안')[i],font=FT,fill='white'); o.paste(c,(0,i*350))
    F.append(o)
gifpal.save(F,[70,70,60]*50,O+'courtyard_fight.gif')
B=[Image.open(f'fr/{k:03d}.png').convert('RGB') for k in range(0,150)]; gifpal.save([b.resize((768,432),0) for b in B[::2]],[130,130,140]*25,O+'courtyard_bg.gif')
A=np.stack([np.array(b).astype(int) for b in B[:90]])[:,46:216-14]; print('시안 6초 움직인 픽셀 %.1f%%'%(100*((A.max(0)-A.min(0)).max(2)>24).mean()))
C=np.stack([np.array(Image.open(f'C:/temp/mapmo/c/main/MapCourtyard_0_{k:02d}.png').convert('RGB')).astype(int) for k in range(60)])[:,29:201]; m=(C.max(0)-C.min(0)).max(2)>24; m[70:,130:235]=0; print('지금 %.1f%%'%(100*m.mean()))
o=Image.new('RGB',(1152,648)); [o.paste(B[k].crop(b).resize((576,324),0),(i%2*576,i//2*324)) for i,(k,b) in enumerate(((0,(60,40,252,148)),(80,(60,40,252,148)),(0,(100,108,292,216)),(80,(100,108,292,216))))]; o.save('z.png')
for f in os.listdir(O): print(f,os.path.getsize(O+f)//1024)
