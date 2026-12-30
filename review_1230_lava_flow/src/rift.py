"""s6_torn_sky(하늘까지 칠한 불투명 24장) → s6_sky_rift(보라 틈·번개만, 투명). 원본은 안 고침"""
import numpy as np,glob,json,os
from PIL import Image
from scipy.ndimage import label,find_objects
S='C:/GameDev/BeltScrollGame/art_preview/vfx/s6_torn_sky/';R='C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/';D=R+'game/vfx/s6_sky_rift/'; os.makedirs(D,exist_ok=True)
C=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in('562480','9646d2','1a0829','3c1230','ce8cfa','34124e','f6e8ff')]
F=[np.array(Image.open(f).convert('RGBA')) for f in sorted(glob.glob(S+'f*.png'))]; M=[]
for a in F:
    m=np.zeros(a.shape[:2],bool)
    for c in C: m|=(a[...,:3]==c).all(-1)
    lb,n=label(m,np.ones((3,3))); z=np.bincount(lb.ravel()); m&=z[lb]>=8; M.append(m)
u=np.any(M,0); ys=np.where(u.any(1))[0]; xs=np.where(u.any(0))[0]; y0,y1,x0,x1=ys[0]-2,ys[-1]+3,xs[0]-2,xs[-1]+3; op=[]
for k,(a,m) in enumerate(zip(F,M)):
    o=a.copy(); o[~m]=0; o=o[y0:y1,x0:x1]; Image.fromarray(o).save(f'{D}f{k:02d}.png'); op.append(int(m.sum()))
t=json.load(open(S+'timing.json')); t.update(animation='s6_sky_rift',frame_size=[int(x1-x0),int(y1-y0)],origin_in_frame=[int(192-x0),int(80-y0)],opaque_px=op,recipe='art-assets review_1230_lava_flow/src/rift.py',note='rift only, transparent; place behind clouds'); json.dump(t,open(D+'timing.json','w'),indent=1)
d=[int((F[k]*M[k][...,None]!=F[(k+1)%24]*M[(k+1)%24][...,None]).any(-1).sum()) for k in range(24)]; print('크기',x1-x0,y1-y0,'기준점',192-x0,80-y0,'칸',min(op),max(op),'장 사이 변화',min(d),max(d),'끝→처음',d[-1])
N='C:/GameDev/BeltScrollGame-art-assets/review_1230_stage6_art/'; sky=Image.open(N+'native2/sky.png').convert('RGBA'); cl=Image.open(N+'native2/clouds.png').convert('RGBA'); lv=Image.open(N+'native/lava.png').convert('RGBA')
out=[]
for cy in(75,95):
    o=sky.copy(); r=Image.open(D+'f08.png'); o.alpha_composite(r,(384-r.width//2,cy-r.height//2))
    for x in(0,384): o.alpha_composite(cl,(x,20))
    o.alpha_composite(lv); out.append(o.crop((0,0,768,240)))
w=Image.new('RGB',(1536,980)); [w.paste(o.convert('RGB').resize((1536,480),0),(0,i*490)) for i,o in enumerate(out)]; w.save('C:/temp/lavafx/rift.png')
