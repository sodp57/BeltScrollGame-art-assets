import sys,os; sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units'); import gifpal
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_map_motion/camp/'; FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15)
def go(n):
    F=[]
    if n=='pan':
        for k in range(80): F.append(Image.open(f'pn/{k:03d}.png').convert('RGB').crop((0,100,1152,700)).resize((768,400),0))
        gifpal.save(F,[100]*79+[900],O+'camp_walk.gif'); return
    for k in range(0,150,2):
        o=Image.new('RGB',(768,806),'white')
        for i,d in enumerate(('o','n')): c=Image.open(f'{d}{n[0]}/{k:03d}.png').convert('RGB').crop((0,33,384,233)).resize((768,400),0); ImageDraw.Draw(c).text((6,2),('지금','실제로 넣음')[i],font=FT,fill='white'); o.paste(c,(0,i*406))
        F.append(o)
    gifpal.save(F,[130,130,140]*25,O+n[1])
if __name__=='__main__':
    os.makedirs(O+'src',exist_ok=True)
    with ProcessPoolExecutor(4) as p: list(p.map(go,[('a','camp_slope.gif'),('b','camp_cave.gif'),('e','camp_first_spot.gif'),'pan']))
    for f in os.listdir(O): print(f,os.path.getsize(O+f)//1024)
