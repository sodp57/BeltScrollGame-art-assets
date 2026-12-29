"""지금/후보 비교 GIF. usage: python scene.py <출력 폴더> <장면 이름>(동시에 돌려도 됨). 1px=화면 3px인 원본 크기로 합성 후 2배"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from PIL import ImageFont
OUT,WHO=sys.argv[1].rstrip('/')+'/',sys.argv[2]; os.makedirs(OUT,exist_ok=True); FT=ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf',18)
M=B+'art_preview/maps/'; BG=lambda p:Image.open(M+p).convert('RGBA')
def bgcrop(p,x=0): g=BG(p); return g.crop((x,g.height-216,x+384,g.height))
FY=186; CX=192; IDLE=hero('combat_idle_se'); GUARD=hero('guard_se')
def shadow(im,x,y=FY,w=20): ImageDraw.Draw(im).ellipse((x-w,y-4,x+w,y+4),fill=(12,10,18,255))
def hr(im,t,x=CX,fr=None,a=1.0,sh=True):
    if sh: shadow(im,x)
    f=fr or IDLE[(t//8)%4]; 
    if a<1: g=f[0].copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*a))); f=(g,f[1],f[2])
    put(im,f,x,FY)
def sp(path,x,y,im,o=None):
    g=Image.open(B+path).convert('RGBA'); put(im,(g,*(o or (g.width//2,g.height))),x,y)
T0=18
def respawn(k,im,t):
    t-=T0
    if t<0: return None
    bl=.35 if int((2-t/60)*12)%2 and t<120 else 1.0
    if k==0: hr(im,t,a=bl)
    if k==1:
        if t>=78: hr(im,t,a=bl)
        else: shadow(im,CX)
        put(im,fat('respawn_beam',t),CX,FY)
    if k==2:
        if t>=102: hr(im,t,a=bl)
        else: shadow(im,CX)
        put(im,fat('resurrection',t,1.6),CX,FY)
def potion(k,im,t):
    t-=T0; n=(None,'heal_aoe','mana_burst')[k]
    if n=='heal_aoe': shadow(im,CX); put(im,fat(n,t,1.6),CX,FY)
    hr(im,t+T0,sh=n!='heal_aoe')
    if n=='mana_burst': put(im,fat(n,t,1.4),CX,FY)
def buff(k,im,t):
    t-=T0; 
    if k and t>=0: shadow(im,CX); k==1 and put(im,fat('holy_pillar',t,2.0),CX,FY)
    hr(im,t+T0,sh=not(k and t>=0))
    if k==2: put(im,fat('charge_up',t+30 if t>=0 else -1,1.6),CX-16,FY-8)
    if k==1 and t>=50: put(im,fat('blessing',t,1,True),CX,FY)
CH=B+'art_preview/props_anim/chest/'; OP=[0,0,1,1,2,3,3,4,4]     # opening 장 순서(12fps, 길이 2·2·1·1.5·2)
def chest(k,im,t):
    hr(im,t,150); shadow(im,215,FY+1,17); t-=T0; i=t//5
    n='closed_f00' if t<0 else (f'opening_f0{OP[i]}' if i<len(OP) else f'open_f0{(0,0,0,0,0,1,2,2,2,2,2,3)[(i-9)%12]}'); g=Image.open(CH+n+'.png').convert('RGBA'); bb=Image.open(CH+'closed_f00.png').getbbox()
    put(im,(g,20,bb[3]),215,FY+3)
    if k and t>=14: put(im,fat('collect_burst',t-14),215,FY-2)
def legend(k,im,t):
    hr(im,t,140); x=225; t-=T0
    if t<0: return
    if k==0: put(im,vat('grade_glow_ground_legend_long',t),x,FY)
    else:
        L=len(flashy('legend_drop'))*3
        put(im,vat('grade_glow_ground_legend_long',t),x,FY); put(im,fat('legend_drop',t) if t<L-24 else fat('loot_beam_legend',t,1,True),x,FY)
    g=Image.open(B+'art/items/ground_weapons/long_s1.png').convert('RGBA'); put(im,(g,g.width//2,g.height//2),x,FY)
    put(im,vat('weapon_ground_glint_long',t),x,FY)
def level(k,im,t):
    shadow(im,CX); u=t-T0
    if k==0: put(im,vat('level_up',u),CX,FY)
    else: put(im,fat('level_up_grand',u+26 if u>=0 else -1,1.4),CX,FY)
    hr(im,t,sh=False); put(im,vat('level_up_text',u),CX,FY)
def clear(k,im,t):
    if k: put(im,fat('stage_clear_fireworks',t-T0),CX,FY)
    hr(im,t)
def guard(k,im,t):
    u=(t-T0)%48 if t>=T0 else -1; hr(im,t,CX-2 if 0<=u<8 else CX,GUARD[-1])
    if k==0: put(im,vat('guard_spark',u),CX+10,FY-39)
    else: put(im,fat('parry',u,1.5),CX+10,FY-6)
S={ # 이름:(함수, 배경, 왼쪽, 칸 제목, 틱 수, 칸 폭)
'1_respawn':(respawn,'throne_room/throne_room_bg.png',0,['지금: 깜빡임만','후보: 목숨이 남아 부활','후보: 컨티뉴'],210,200),
'2_potion':(potion,'stage2/s2_camp_bg.png',0,['지금: 아무것도 없음','후보: HP 물약','후보: MP 물약'],120,230),
'3_buff':(buff,'stage5/s5_altar_bg.png',0,['지금: 아무것도 없음','후보: 축복 물약(공격)','후보: 신속 물약'],180,200),
'4_chest':(chest,'throne_room/throne_room_bg.png',0,['지금: 작은 반짝임','후보: 열리는 순간 빛'],120,200),
'5_legend_weapon':(legend,'stage4/s4_tomb_bg.png',0,['지금: 은은한 빛','후보: 떨어질 때 한 번 + 빛기둥'],258,230),
'6_level_up':(level,'stage2/s2_camp_bg.png',0,['지금','후보: 빛기둥과 깃털'],150,230),
'7_stage_clear':(clear,'courtyard/courtyard_bg.png',0,['지금: 글자만','후보: 폭죽'],240,384),
'8_guard':(guard,'throne_room/throne_room_bg.png',0,['지금','후보: 크게 튕김'],114,200)}
f,bg,x0,L,N,W=S[WHO]; base=bgcrop(bg,x0); fr=[]; X=CX-W//2 if WHO not in('4_chest','5_legend_weapon') else 80; X=0 if W==384 else X
for t in range(0,N,3):
    sh=Image.new('RGB',(len(L)*W*2+(len(L)-1)*6,216*2+30),(18,18,24)); d=ImageDraw.Draw(sh)
    for k,s in enumerate(L):
        im=base.copy(); f(k,im,t); sh.paste(im.crop((X,0,X+W,216)).convert('RGB').resize((W*2,432),0),(k*(W*2+6),30)); d.text((k*(W*2+6)+6,2),s,font=FT,fill=(255,232,130) if k else (200,204,214))
    fr.append(sh)
pal=Image.new('RGB',(fr[0].width,fr[0].height*4)); [pal.paste(fr[int(len(fr)*q)],(0,i*fr[0].height)) for i,q in enumerate((.12,.25,.4,.6))]; pal=pal.quantize(255,dither=0)
q=[g.quantize(palette=pal,dither=0) for g in fr]; q[0].save(OUT+WHO+'.gif',save_all=True,append_images=q[1:],duration=50,loop=0)
ks=[int(len(fr)*q) for q in(.13,.22,.34,.5,.72)]; C=Image.new('RGB',(fr[0].width,fr[0].height*5)); [C.paste(fr[i],(0,j*fr[0].height)) for j,i in enumerate(ks)]; C.resize((C.width*3//4,C.height*3//4)).save(OUT+'_chk_'+WHO+'.png'); print(WHO,os.path.getsize(OUT+WHO+'.gif')//1024,'KB',fr[0].size)
