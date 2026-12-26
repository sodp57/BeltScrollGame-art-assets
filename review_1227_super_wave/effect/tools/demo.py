import sys; sys.dont_write_bytecode=True
import os,json,glob
from PIL import Image,ImageDraw,ImageFont
from wave_fx import *
A='C:/GameDev/BeltScrollGame/art_preview/';D='C:/GameDev/BeltScrollGame-art-assets/review_1227_super_wave/effect/';os.makedirs(D,exist_ok=True)
bg=Image.open(A+'maps/stage3/s3_pump_bg.png').convert('RGBA');CW,CH=360,200;b=bg.crop((0,bg.height-CH,min(bg.width,CW),bg.height));BG=Image.new('RGBA',(CW,CH));BG.paste(b,(0,0));BG.paste(b.transpose(0),(b.width,0))
FX,FY=80,178;WPN={'long_n_none':'long_c1','long_r_ice':'long_b3','axe_l_fire':'axe_s1','short_l_lightning':'short_s2'}
KO={'long_n_none':'롱소드 · 노말','long_r_ice':'롱소드 · 레어 · 냉기','axe_l_fire':'도끼 · 레전드 · 화염','short_l_lightning':'숏소드 · 레전드 · 번개'}
FN=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',18);C={}
def load(p):
    if p not in C: C[p]=Image.open(p).convert('RGBA')
    return C[p]
def put(im,g,x,y): l=Image.new('RGBA',im.size);l.paste(g,(int(round(x)),int(round(y))));im.alpha_composite(l)
def shadow(im,x,w=24): l=Image.new('RGBA',im.size);ImageDraw.Draw(l).ellipse((x-w,FY-6,x+w,FY+4),fill=(0,0,0,110));im.alpha_composite(l)
def idx(ms,t):
    s=0
    for i,m in enumerate(ms):
        s+=m
        if t<s: return i
    return len(ms)-1
def hero(im,m,k,w):
    put(im,load(f'{A}hero_v2_nosword/{m}/f{k:02d}.png'),FX-96,FY-148);j=json.load(open(f'{A}weapons/{w}/layer.json'))['frames'][m.replace('_se','')][k]
    if j and j.get('png'): put(im,load(f"{A}weapons/{w}/{j['png']}"),FX-96+j['x'],FY-148+j['y'])
E5=sorted(glob.glob(A+'enemy_v2/bandit_v5/idle*/f00.png'))+sorted(glob.glob(A+'enemy_v2/bandit_v5/idle/*.png'));H5=sorted(glob.glob(A+'enemy_v2/bandit_v5/hurt/*.png'))
def enemy(im,dx,hit):
    g=load(E5[0] if hit is None else H5[min(len(H5)-1,int(hit/60))]);bb=g.getbbox();shadow(im,FX+dx,18);put(im,g.transpose(0) if FLIP else g,FX+dx-g.width/2+(0 if hit is None else min(8,hit/12)),FY-bb[3])
FLIP=True
BM={'command_wave_se':[25,37.5,25,25,37.5,75,62.5,62.5,50],'super_finisher_se':[37.5,62.5,50,25,37.5,37.5,50,50,50,50,25,25]}
def sup(n,t):
    im=BG.copy();shadow(im,FX);w=t-250;m='super_finisher_se';N='fx/sfwave_'+n
    k=4 if t<212 else 5 if t<250 else idx(BM[m],t)          # 새 베기 동작이 오기 전 대신 쓰는 옛 그림(찌르기 장 뺌)
    if w>=0: put(im,load(f'{N}_back/f{idx(T,w):02d}.png'),FX-OX,FY-OY)
    for dx,h in ((80,117),(140,177)): enemy(im,dx,None if w<h else w-h)
    hero(im,m,k,WPN[n])
    if w>=0: put(im,load(f'{N}/f{idx(T,w):02d}.png'),FX-OX,FY-OY)
    return im
def cmd(n,t):
    im=BG.copy();shadow(im,FX);m='command_wave_se';w=t-120;x=6.7+w*.1733;hx_=170-27
    enemy(im,170,None if x<hx_ else (x-hx_)/.1733)
    if w>=0:
        if x<hx_: put(im,load(f'fx/ki_{n}_loop/f{int(w/50)%4:02d}.png'),FX+x-KX,FY-KY)
        elif (x-hx_)/.1733<150: put(im,load(f'fx/ki_{n}_end/f{int((x-hx_)/.1733/50):02d}.png'),FX+hx_-KX,FY-KY)
    hero(im,m,idx(BM[m],t),WPN[n])                          # 기공파는 몸 뒤 층
    if t<450: put(im,load(f'fx_demo/cw_{n}/f{idx(BM[m]+[50],t):02d}.png'),FX-216,FY-148)      # 옛 몸에 맞는 지금 게임 줄기에 색만
    return im
NS=[nm(*c) for c in COMBO]
for c in COMBO: thrust(c[1],c[2],'cw_'+nm(*c),'fx_demo',A+'vfx/hero_command_wave_se')
def grid(f,t,z=2):
    g=Image.new('RGB',(CW*z*2+6,CH*z*2+6))
    for i,n in enumerate(NS):
        c=f(n,t).convert('RGB').resize((CW*z,CH*z),0);d=ImageDraw.Draw(c);d.text((8,4),KO[n],font=FN,fill=(255,240,140),stroke_width=2,stroke_fill=(20,16,24));g.paste(c,((i%2)*(CW*z+6),(i//2)*(CH*z+6)))
    return g
def gif(f,ts,name,ms):
    F=[grid(f,t) for t in ts];q=F[::4];p=Image.new('RGB',(F[0].width,F[0].height*len(q)));[p.paste(x,(0,i*x.height)) for i,x in enumerate(q)];p=p.quantize(255);Q=[x.quantize(palette=p,dither=0) for x in F]
    Q[0].save(D+name,save_all=True,append_images=Q[1:],duration=[ms]*(len(Q)-1)+[500],loop=0)
gif(sup,range(100,850,30),'super_game_speed.gif',30);gif(sup,range(212,800,25),'super_slow4x.gif',100)
gif(cmd,range(0,1080,30),'command_game_speed.gif',30);gif(cmd,range(100,900,25),'command_slow4x.gif',100)
for f,ts,nme in ((sup,(262,310,352,402,452,520,620),'super_sheet.png'),(cmd,(130,200,300,450,700,850),'command_sheet.png')):
    S=Image.new('RGB',(CW*len(ts),CH*4))
    for r,n in enumerate(NS):
        for i,t in enumerate(ts): S.paste(f(n,t).convert('RGB'),(i*CW,r*CH))
    S.save('sh_'+nme);S.resize((S.width*2,S.height*2),0).save(D+nme)
# 숫자 검사
B=set()
for n in NS:
    cols=set();cov=0
    for p in glob.glob(f'fx/*_{n}*/f*.png'):
        a=np.array(load(p));
        if '/cw_' not in p.replace('\\','/'): assert set(np.unique(a[...,3]))<={0,255},p
        cols|=set(map(tuple,a[a[...,3]>0][:,:3]))
    print(n,'colors',len(cols))
st=np.cumsum([0]+T[:-1])
print('front',[(int(t),round(front(t))) for t in st])
for n in NS:
    r=[]
    for t in (100,150,200):
        a=np.array(load(f'fx/sfwave_{n}/f{idx(T,t):02d}.png'))[...,3]>0;xs=np.where(a[OY-20:OY-2].any(0))[0];r.append(int(xs.max()-OX))
    m=np.array(load(A+'hero_v2/super_finisher_se/f06.png'))[...,3]>0;c=[]
    for k in range(len(T)):
        a=np.array(load(f'fx/sfwave_{n}/f{k:02d}.png'))[...,3]>0;w=np.zeros((160,192),bool);y0=OY-148;sub=a[y0:y0+160,max(0,OX-96):OX+96];w[:sub.shape[0],192-sub.shape[1]:]=sub;c.append((w&m).sum()/m.sum())
    top=max(OY-np.where((np.array(load(f'fx/sfwave_{n}/f{k:02d}.png'))[...,3]>0).sum(1)>3)[0].min() for k in range(3,9))
    print(n,'front@hits',r,'max cover of body+sword %.0f%%'%(100*max(c)),'height',top)

for n in NS:                                                # 적이 가려지는 정도(80px, 140px에 선 산적)
    for dx in (80,140):
        g=load(E5[0]).transpose(0);bb=load(E5[0]).getbbox();e=Image.new('RGBA',(CW,CH));put(e,g,FX+dx-g.width/2,FY-bb[3]);e=np.array(e)[...,3]>0;c=[]
        for k in range(len(T)):
            l=Image.new('RGBA',(CW,CH));put(l,load(f'fx/sfwave_{n}/f{k:02d}.png'),FX-OX,FY-OY);c.append(((np.array(l)[...,3]>0)&e).sum()/e.sum())
        print(n,dx,'enemy cover max %.0f%%'%(100*max(c)),'ms over 50%%: %d'%sum(q for q,v in zip(T,c) if v>.5))
