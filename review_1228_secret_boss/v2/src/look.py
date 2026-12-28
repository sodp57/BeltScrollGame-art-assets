from PIL import Image,ImageDraw
import numpy as np,glob
A='C:/GameDev/BeltScrollGame/art_preview/'
rows=[('attack','skeleton_chop_se'),('chop2','skeleton_chop2_se')]
Z=3;W,H=192,130
o=Image.new('RGB',(W*Z*4,H*Z*6),(52,48,62));r=0
for an,fx in rows:
    n=len(glob.glob(A+f'enemy_v2/skeleton/{an}/f*.png'));fr=[k for k in range(n)] 
    sel=[2,3,4,5] if an=='attack' else [2,3,4,5,6,7,8,9]
    for mode in(0,1):
        for i,k in enumerate(sel):
            b=Image.open(A+f'enemy_v2/skeleton/{an}/f{k:02d}.png').convert('RGBA');f=Image.open(A+f'vfx/{fx}/f{k:02d}.png').convert('RGBA')
            a=np.array(b);fa=np.array(f)
            if mode==0:
                wh=(a[...,3]>0)&(a[...,:3].min(-1)>215);y,x=np.nonzero(wh);y2,x2=np.nonzero(fa[...,3]);ov=((a[...,3]>0)&(fa[...,3]>0)).sum()
                print(an,k,'몸 bbox',b.getbbox(),'밝은 px',len(x),(x.min(),y.min(),x.max(),y.max()) if len(x) else '','궤적',f.getbbox(),'겹침',int(ov))
            im=Image.new('RGBA',(192,160),(52,48,62,255));im.alpha_composite(b); 
            if mode: im.alpha_composite(f)
            cr=im.crop((0,25,192,155)).resize((W*Z,H*Z),0);ImageDraw.Draw(cr).text((4,4),f'{an} f{k:02d} '+('몸+궤적' if mode else 'body only').encode('ascii','ignore').decode(),fill=(255,240,150))
            o.paste(cr.convert('RGB'),((i%4)*W*Z,(r+i//4)*H*Z))
        r+=(len(sel)+3)//4
o.save('look.png');print(o.size)
