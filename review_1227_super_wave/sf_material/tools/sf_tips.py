import json,glob,os,numpy as np,math,collections
from PIL import Image
B='C:/GameDev/BeltScrollGame/art_preview/'
bp=json.load(open(B+'hero_v2/super_finisher_se/blade_path.json'))
r=collections.defaultdict(list)
for d in sorted(glob.glob(B+'weapons/*_[a-d s]*')):
    w=os.path.basename(d); c=w.split('_')[0]
    if c not in('long','short','axe') or not os.path.exists(d+'/super_finisher_se_f00.png'): continue
    row=[]; J=json.load(open(d+'/layer.json'))['frames'];K=[k for k in J if k.startswith('super_finisher')][0]
    if w=='long_c1': print(K,len(J[K]),J[K][0])
    for f in bp:
        L=J[K][f['frame']];im=np.array(Image.open(f"{d}/{L['png']}").convert('RGBA'))
        y,x=np.nonzero(im[...,3]);x=x+L['x'];y=y+L['y']
        if len(x)==0: row.append((0,0,0,0));continue
        t=math.radians(f['deg']); hx,hy=f['hand']; dx,dy=math.cos(t),-math.sin(t)
        a=(x-hx)*dx+(y-hy)*dy; p=-(x-hx)*dy+(y-hy)*dx
        # deg 부호 확인용으로 반대도
        row.append((a.max(),p.min(),p.max(),len(x)))
    r[c].append((w,row))
for f in bp: print(f['frame'],f['deg'],f['hand'],f['tip'],round(math.dist(f['hand'],f['tip']),1))
for c,L in r.items():
    print(c,len(L),im.shape)
    for k in range(len(bp)):
        A=np.array([l[1][k] for l in L]); print('',k,'len min/med/max',A[:,0].min().round(1),np.median(A[:,0]).round(1),A[:,0].max().round(1),'perp',A[:,1].min().round(1),A[:,2].max().round(1),'px',A[:,3].min(),A[:,3].max(), 'rep',[ (l[0],l[1][k][0].round(1)) for l in L if l[0] in('long_c1','short_a1','axe_a1')])
