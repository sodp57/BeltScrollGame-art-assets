import sys,json,os
from PIL import Image,ImageDraw
import skeleton_v5_fx as K
o=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
def comp(n,mv,k,fx=True):
    im=Image.new('RGBA',(192,160),(52,50,64,255)); d=ImageDraw.Draw(im); d.rectangle((0,130,192,160),fill=(74,68,70,255)); d.ellipse((70,143,122,153),fill=(48,44,50,255))
    im.alpha_composite(Image.open(f'{K.R}frames/{mv}/f{k:02d}.png').convert('RGBA'))
    if fx: im.alpha_composite(Image.open(f'{o}/{n}/f{k:02d}.png'))
    return im
rows=[]
for n,(mv,fr) in K.S.items():
    ks=sorted(fr); ks=[ks[0]-1]+ks+[ks[-1]+1]; rows.append((n,mv,ks))
    T=K.T[mv]
    for tag,mul in(('',1),('_slow3x',3)):
        F=[comp(n,mv,k).convert('RGB').resize((576,480),0) for k in range(len(T))]; q=F[0].quantize(64)
        F[0].save(f'{out}/{n}{tag}.gif',save_all=True,append_images=F[1:]+[F[0]],duration=[max(20,round(r['ticks']*mul*1000/60/10)*10) for r in T]+[500],loop=0,disposal=1)
m=max(len(r[2]) for r in rows); s=Image.new('RGB',(m*384,3*320),(30,30,40))
for j,(n,mv,ks) in enumerate(rows):
    for i,k in enumerate(ks):
        c=comp(n,mv,k).convert('RGB').resize((384,320),0); ImageDraw.Draw(c).text((6,4),f'{n} f{k:02d}',fill=(255,235,130)); s.paste(c,(i*384,j*320))
s.save(out+'/sheet.png')
