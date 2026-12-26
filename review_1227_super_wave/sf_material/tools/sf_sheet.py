"""재료 + 색표 -> 전체 표, 신성 비교, 레전드 장식 GIF, 검사"""
import sys; sys.dont_write_bytecode=True
import numpy as np, json, glob, functools
from PIL import Image, ImageDraw, ImageFont
from wave_fx import *
P=json.load(open('cw/weapon_fx_palettes.json',encoding='utf-8'))['swap'];EL=['fire','ice','lightning','holy','poison','blood','none'];G='nrl'
FN=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',12);KO=dict(fire='화염',ice='냉기',lightning='번개',holy='신성',poison='독',blood='피',none='무속성',long='롱',short='숏',axe='도끼');TN=('노말','레어','레전드')
A='C:/GameDev/BeltScrollGame/art_preview/'
@functools.lru_cache(4000)
def sw(p,key):
    a=np.array(Image.open(p).convert('RGBA'));b=a.copy();h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
    for s,d in P[key].items(): b[(a[...,:3]==h(s)).all(-1)&(a[...,3]>0),:3]=h(d)
    return Image.fromarray(b)
def idx(ms,t):
    s=0
    for i,m in enumerate(ms):
        s+=m
        if t<s: return i
    return len(ms)-1
BS=[25,25,50,50,25,37.5,50,62.5,62.5,37.5,37.5,37.5];bg0=Image.open(A+'maps/stage3/s3_pump_bg.png').convert('RGBA')
def bgd(w,h):
    b=bg0.crop((0,bg0.height-h,min(w,bg0.width),bg0.height));o=Image.new('RGBA',(w,h));o.paste(b,(0,0));o.paste(b.transpose(0),(b.width,0));return o
def sup(c,t,e,ms,w=320,h=182,bg=None,lab=True):
    im=(bg or Image.new('RGBA',(w,h),(52,48,62,255))).copy();fx,fy=70,h-14;key=e if e!='none' else ('normal','rare','legend')[t];n=f"{c}_{G[t]}"+('_wind' if e=='none' else '');q=ms-175
    def put(p,ox,oy,k=key): l=Image.new('RGBA',im.size);l.paste(sw(p,k),(fx-ox,fy-oy));im.alpha_composite(l)
    has=t or e=='none';i=idx(T,max(0,q))
    if q>=0: has and put(f'sf/sfspark_{e}_{G[t]}_back/f{i:02d}.png',OX,OY);put(f'sf/sfwave_{n}_back/f{i:02d}.png',OX,OY)
    put(f'body_sf/f{idx(BS,ms):02d}.png',96,148,'normal') if False else im.alpha_composite((lambda l:(l.paste(Image.open(f'body_sf/f{idx(BS,ms):02d}.png'),(fx-96,fy-148)),l)[1])(Image.new('RGBA',im.size)))
    if ms<500: put(f'sf/sfswing_{n}/f{idx(ST,ms):02d}.png',SX,SY)
    if q>=0: put(f'sf/sfwave_{n}/f{i:02d}.png',OX,OY);has and put(f'sf/sfspark_{e}_{G[t]}/f{i:02d}.png',OX,OY)
    if lab: ImageDraw.Draw(im).text((4,2),f'{KO[c]} {TN[t]} {KO[e]}',font=FN,fill=(255,240,150),stroke_width=1,stroke_fill=(20,16,24))
    return im.convert('RGB')
def cmd(c,t,e,k,bg):
    im=bg.copy();fx,fy=50,bg.height-10;key=e if e!='none' else ('normal','rare','legend')[t]
    def put(g,ox): l=Image.new('RGBA',im.size);l.paste(g,(fx-ox,fy-148));im.alpha_composite(l)
    put(Image.open('C:/temp/thrust/body/command_wave_se/f05.png').convert('RGBA'),96);put(sw(f'cw/cw_{c}_{G[t]}/f{k:02d}.png',key),216)
    if t: put(sw(f'cw/cw_spark_{e}_{G[t]}/f{k:02d}.png',key),216)
    ImageDraw.Draw(im).text((4,2),f'{KO[c]} {TN[t]} {KO[e]}',font=FN,fill=(255,240,150),stroke_width=1,stroke_fill=(20,16,24));return im.convert('RGB')
S=Image.new('RGB',(320*7,182*9))
for r,(t,c) in enumerate([(t,c) for t in range(3) for c in ('long','short','axe')]):
    for q,e in enumerate(EL): S.paste(sup(c,t,e,390),(q*320,r*182))
S.save('sf/all_63_preview.png')
B=bgd(320,182);B2=bgd(280,100);cs=[('long',2,'holy'),('long',2,'none'),('long',0,'none')]
S=Image.new('RGB',(320*3,182*2+100*1+182))
for q,(c,t,e) in enumerate(cs):
    S.paste(sup(c,t,e,340,bg=B),(q*320,0));S.paste(sup(c,t,e,430,bg=B),(q*320,182));S.paste(cmd(c,t,e,3,B2),(q*320+20,364))
for q,t in enumerate((0,1,2)): S.paste(sup('long',t,'holy',390),(q*320,464))
S.save('holy_compare.png')
S=Image.new('RGB',(320*5,182*6))
for r,(e,t) in enumerate([(e,t) for e in ('holy','poison','blood') for t in (1,2)]):
    for q,ms in enumerate((270,330,390,460,540)): S.paste(sup(('long','short','axe')[r//2],t,e,ms,bg=B),(q*320,r*182))
S.save('hpb.png')
if len(sys.argv)>1:
    ts=range(0,770,30);F=[]
    for ms in ts:
        g=Image.new('RGB',(320*3,182*2))
        for q,e in enumerate(('holy','poison','blood')):
            for r,t in enumerate((1,2)): g.paste(sup(('long','short','axe')[q],t,e,ms,bg=B),(q*320,r*182))
        F.append(g.resize((1920,728),0))
    q=Image.new('RGB',(1920,728*4));[q.paste(F[i],(0,j*728)) for j,i in enumerate((4,11,15,19))];q=q.quantize(255);Q=[f.quantize(palette=q,dither=0) for f in F]
    for n,d in (('holy_poison_blood_game_speed.gif',30),('holy_poison_blood_slow4x.gif',120)): Q[0].save(n,save_all=True,append_images=Q[1:],duration=d,loop=0)
cols=set();tot=0
for p in glob.glob('sf/*/f*.png'):
    a=np.array(Image.open(p));assert set(np.unique(a[...,3]))<={0,255},p;cols|=set(map(tuple,np.unique(a[a[...,3]>0][:,:3],axis=0).tolist()))
print('색',['#%02x%02x%02x'%c for c in sorted(cols)])
def L(key): 
    im=np.array(sw('sf/sfwave_long_l/f07.png',key)).astype(float);m=im[...,3]>0;c=im[m][:,:3].mean(0);return c.round()
print('파도 몸통 평균색 신성',L('holy'),'/ 금',L('legend'),'/ 회색',L('normal'))
