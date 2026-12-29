"""지금(위)/시안(아래) 비교 GIF. 촬영 폴더 C:/temp/mapfx"""
import sys; sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units'); import gifpal
import os
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')+'/'; FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15); S='C:/temp/mapfx/'
def go(j):
    a,b,n=j; F=[]
    for k in range(0,150,2):
        o=Image.new('RGB',(768,806),'white')
        for i,d in enumerate((a,b)):
            c=Image.open(f'{S}{d}/{k:03d}.png').convert('RGB').crop((0,33,384,233)).resize((768,400),0); ImageDraw.Draw(c).text((6,2),('지금','시안')[i],font=FT,fill='white'); o.paste(c,(0,i*406))
        F.append(o)
    gifpal.save(F,[130,130,140]*25,O+n); return n,os.path.getsize(O+n)//1024
if __name__=='__main__':
    with ProcessPoolExecutor(2) as p: print(list(p.map(go,[('sU_now','sU_new','swamp/swamp_upper.gif'),('sD_now','sD_new','swamp/swamp_lower.gif'),('mR_now','mR_new','mine/mine_fire.gif'),('mU_now','mU_new','mine/mine_upper.gif')])))
