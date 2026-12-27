import json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from wave_fx import ST,SBODY,SX,SY
import sys
S=sys.argv[1]; A='C:/GameDev/BeltScrollGame/art_preview/'
P=json.load(open(S+'/weapon_fx_palettes.json',encoding='utf-8'))['swap']
BS=[25,25,50,50,25,37.5,50,62.5,62.5,37.5,37.5,37.5]
idx=lambda ms,t:next((i for i in range(len(ms)) if t<sum(ms[:i+1])),len(ms)-1)
def sw(p,key):
    a=np.array(Image.open(p).convert('RGBA'));b=a.copy();h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
    for s,d in P[key].items(): b[(a[...,:3]==h(s)).all(-1)&(a[...,3]>0),:3]=h(d)
    return Image.fromarray(b)
bp=json.load(open(A+'hero_v2/super_finisher_se/blade_path.json'))
rows=[('long','long_c1',0,'none'),('long','long_c1',2,'holy'),('short','short_a1',0,'none'),('short','short_a1',2,'ice'),('axe','axe_a1',0,'none'),('axe','axe_a1',2,'fire')]
times=[60,110,145,155,180,200,220,245]; Z=3; w,h=176,104
sh=Image.new('RGB',(w*Z*4,h*Z*len(rows)*2)); bad=0
for t in np.arange(0,275,.5):
    k=idx(ST,t); 
    if 1<=k<=9 and SBODY[k]!=idx(BS,t) : bad+=1
print('몸 장과 어긋난 시각(0.5ms 단위, 50~275ms):',bad)
for r,(c,wp,g,e) in enumerate(rows):
    J=json.load(open(A+f'weapons/{wp}/layer.json'))['frames']['super_finisher']; n=f"sfswing_{c}_{'nrl'[g]}"+('_wind' if e=='none' else ''); out=[]
    for q,t in enumerate(times):
        f=idx(BS,t);k=idx(ST,t); im=Image.new('RGBA',(288,200),(40,36,48,255))
        im.alpha_composite(Image.open(A+f'hero_v2_nosword/super_finisher_se/f{f:02d}.png').convert('RGBA'),(SX-96,SY-148))
        G=Image.new('RGBA',im.size);G.paste(Image.open(A+f"weapons/{wp}/{J[f]['png']}").convert('RGBA'),(J[f]['x']+SX-96,J[f]['y']+SY-148));im.alpha_composite(G)
        F=sw(f'{S}/{n}/f{k:02d}.png','normal' if e=='none' else e);im.alpha_composite(F)
        fa=np.array(F)[...,3]>0;ga=np.array(G)[...,3]>0;d=math.radians(bp[f]['deg']);L=dict(long=45,short=31,axe=34)[c]
        tx=bp[f]['hand'][0]+math.cos(d)*L+SX-96;ty=bp[f]['hand'][1]-math.sin(d)*L+SY-148
        y,x=np.nonzero(fa);out.append((t,int((fa&ga).sum()),round(float(np.hypot(x-tx,y-ty).min()),1) if len(x) else None))
        cr=im.crop((56,76,232,180)).resize((w*Z,h*Z),0);ImageDraw.Draw(cr).text((3,2),f'{c} {g} {e} {t}ms f{f} k{k}',fill=(255,240,150));sh.paste(cr.convert('RGB'),((q%4)*w*Z,(r*2+q//4)*h*Z))
    print(n,'(ms, 무기 덮음px, 끝까지 거리px)',out)
for i in range(3): sh.crop((0,i*4*h*Z,w*Z*4,(i+1)*4*h*Z)).save(f'sf_check_{i}.png')
