"""지금/1px/2px 비교 GIF(싸움 없음, 16초 한 바퀴). 촬영 폴더 C:/temp/mapfx/{cN,c1,c2}"""
import sys; sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units'); import gifpal
import os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
S='C:/temp/mapfx/'; O=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')+'/'; FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',20); B=(150,38,382,156); V=(('cN','지금'),('c1','1px'),('c2','2px'))
R={d:[Image.open(f'{S}{d}/{k:03d}.png').convert('RGB').crop(B) for k in range(128)] for d,_ in V}; w,h=(B[2]-B[0])*3,(B[3]-B[1])*3
for d,n in V:
    a=np.array([np.array(i) for i in R[d]]).astype(int); print(n,'12 넘게 변한 픽셀 %.1f%%'%(100*((a.max(0)-a.min(0)).max(-1)>12).mean()))
F=[]
for k in range(128):
    o=Image.new('RGB',(w,h*3+12),'white')
    for i,(d,n) in enumerate(V):
        c=R[d][k].resize((w,h),0); q=ImageDraw.Draw(c); q.rectangle((0,0,52,28),fill=(0,0,0)); q.text((6,0),n,font=FT,fill='white'); o.paste(c,(0,i*(h+6)))
    F.append(o)
gifpal.save(F,[120,130]*64,O+'nest_compare.gif'); g=Image.open(O+'nest_compare.gif'); print(g.size,g.n_frames,os.path.getsize(O+'nest_compare.gif')//1024,'KB'); g.seek(8); g.convert('RGB').save(S+'cmp.png')
