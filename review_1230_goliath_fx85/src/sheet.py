"""합성 확인표: 윗줄 = 지금 몸+지금 이펙트, 아랫줄 = 85% 몸+85% 이펙트. python sheet.py <출력>"""
import sys,json,os
from PIL import Image,ImageDraw,ImageFont
A='C:/GameDev/BeltScrollGame/art_preview/enemy_v2/goliath_v5/'; Z='C:/GameDev/BeltScrollGame-art-assets/review_1230_goliath_size/frames_85/'; F=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',13)
W,H,OX,OY=230,215,115,185
# (이펙트, 폴더, 몸 동작, [(몸 장, 이펙트 장)], 뒤?, 접점)
J=[('thrust_se','b','attack',[(4,4),(5,5),(6,6)],0,0),('drill_wind','b','charge_ready',[(0,1),(1,4)],1,0),('drill_spin','b','charge',[(0,0),(2,2),(4,4)],1,0),('drill_spin_end','b','charge',[(5,0),(5,2)],1,0),
('slam','b','slam',[(5,0),(6,2),(7,6)],0,1),('drill_dust','b','quake',[(3,0),(3,2)],0,1),('quake_blast','b','quake_pull',[(0,1),(0,4),(1,7)],0,0),('dive_land','l','dive_land',[(2,0),(2,2),(3,5)],0,0),
('jet_ready','j','dive_ready',[(0,2),(1,7)],1,0),('jet_flame','j','dive',[(0,1),(1,6)],1,0),('jet_blast','j','dive',[(0,1)],1,0),('overheat','b','idle',[(0,4),(0,8)],1,0),('roar_wave','b','roar',[(4,3),(4,7)],0,0)]
def cell(old,n,k,an,bf,ef,beh,con):
    D=f"C:/temp/gol85/{'one' if old else 's85'}/{k}/"; a=json.load(open(D+'vfx_anchors.json')).get('goliath5_'+n,[192,208,96,196]); im=Image.new('RGBA',(W,H),(66,60,62,255)); ImageDraw.Draw(im).rectangle((0,OY-22,W,H),fill=(98,88,82,255))
    b=Image.open(f'{A if old else Z}{an}/f{bf:02d}.png').convert('RGBA'); e=Image.open(f'{D}goliath5_{n}/f{ef:02d}.png').convert('RGBA'); c=((35,2) if old else (30,2)) if con else (0,0)
    L=[(b,(OX-96,OY-196)),(e,(OX-a[2]+c[0],OY-a[3]+c[1]))]
    for i,p in (L[::-1] if beh else L):
        t=Image.new('RGBA',(W,H)); t.paste(i,p); im.alpha_composite(t)
    return im
C=[(j,b,e) for j in J for b,e in j[3]]; per=8; rows=(len(C)+per-1)//per; o=Image.new('RGB',(W*per,(H*2+22)*rows),'white'); d=ImageDraw.Draw(o)
for i,(j,b,e) in enumerate(C):
    x,y=i%per*W,i//per*(H*2+22); d.text((x+4,y+2),f'{j[0]} {e}',font=F,fill='black')
    for r in (0,1): o.paste(cell(1-r,j[0],j[1],j[2],b,e,j[4],j[5]).convert('RGB'),(x,y+20+r*H))
o.save(sys.argv[1]); print(o.size,len(C))
