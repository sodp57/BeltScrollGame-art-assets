"""6스테이지 받은 그림(1~7) 손질. 원본은 읽기만 한다. usage: prep.py  → out/*.png (1칸 = 1px, 게임에서 3배)"""
from PIL import Image
import numpy as np
from scipy import ndimage as nd
from concurrent.futures import ThreadPoolExecutor
I='C:/GameDev/inbox/gemini/art/stage6/'; O='C:/temp/s6art/out/'
STAR={'w':(2815,1110,2930,1225),'s':(2518,1342,2634,1458)}   # Gemini 별 표시 둘레(원본 px)
def reduce(a,w,h):
    im=[Image.fromarray(a[...,c]).resize((w,h),Image.BOX) for c in range(a.shape[2])]
    return np.stack([np.asarray(x) for x in im],-1)
def key(rgb,w,h):
    g=rgb[...,1]-np.maximum(rgb[...,0],rgb[...,2])
    green=nd.binary_dilation(g>40,iterations=2)            # 옅은 초록 그림자까지, 경계 2px 더 깎음
    al=(~green).astype(np.float32); p=np.dstack([rgb*al[...,None],al]).astype(np.float32)
    r=reduce(p,w,h); a=r[...,3]; c=r[...,:3]/np.maximum(a,1e-3)[...,None]
    c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])); return c,a>=.5
def star(c,box,W,H):
    h,w=c.shape[:2]; x0,y0,x1,y1=[int(round(v)) for v in (box[0]*w/W,box[1]*h/H,box[2]*w/W,box[3]*h/H)]
    # 별 모양: 네 꼭지 별 |x|^.5+|y|^.5<=1 을 조금 넉넉히
    yy,xx=np.mgrid[y0:y1,x0:x1]; cx,cy=(x0+x1-1)/2,(y0+y1-1)/2; R=(x1-x0)/2
    m=(np.abs(xx-cx)/R)**.62+(np.abs(yy-cy)/R)**.62<=1.08
    ring=nd.binary_dilation(m,iterations=3)&~m; tgt=c[y0:y1,x0:x1]; best=(1e9,)
    for dy in range(-40,41):
        for dx in range(-260,61):
            a,b=x0+dx,y0+dy
            if a<0 or b<0 or a+x1-x0>w or b+y1-y0>h or (abs(dx)<x1-x0 and abs(dy)<y1-y0): continue
            s=c[b:b+y1-y0,a:a+x1-x0]; e=((s-tgt)[ring]**2).mean()+4*abs(dy)
            if e<best[0]: best=(e,dx,dy)
    _,dx,dy=best; s=c[y0+dy:y1+dy,x0+dx:x1+dx].copy(); tgt[m]=s[m]; return best
def quant(c,mask,n):
    px=np.clip(c,0,255).astype(np.uint8); v=px[mask][None]
    q=Image.fromarray(v).quantize(n,Image.Quantize.MEDIANCUT,kmeans=3,dither=Image.Dither.NONE).convert('RGB')
    o=px.copy(); o[mask]=np.asarray(q)[0]; return np.dstack([o,np.where(mask,255,0).astype(np.uint8)])*(mask[...,None])
def run(j):
    src,out,w,n=j; rgb=np.asarray(Image.open(I+src+'.png').convert('RGB')).astype(np.float32); H,W=rgb.shape[:2]; h=round(H*w/W)
    if src=='07_den': c=reduce(rgb,w,h); mask=np.ones((h,w),bool)
    else: c,mask=key(rgb,w,h)
    msg=''
    if src[:2] in('01','02','07'): msg=star(c,STAR['w' if W>2800 else 's'],W,H)
    q=quant(c,mask,n)
    if src[:2] in('01','02','07'): Image.fromarray(q).save(O+out+'.png')
    if src[:2] in('01','02','07'): return out,(w,h),msg
    lab,k=nd.label(mask,np.ones((3,3))); r=[]
    for s in sorted([s for i,s in enumerate(nd.find_objects(lab)) if (lab[s]==i+1).sum()>300],key=lambda s:(s[0].start//40,s[1].start)):
        # 별 표시(초록 위 밝은 점)는 넓이로 걸러지고, 남으면 색으로 거름
        p=q[s]; 
        if p[...,:3][p[...,3]>0].mean()>140: continue
        r.append((s[1].stop-s[1].start,s[0].stop-s[0].start)); Image.fromarray(p).save(O+f'{out}_{len(r)}.png')
    return out,(w,h),r
J=[('01_bridge','bridge',768,56),('02_lava_back','lava',768,56),('07_den','den384',384,48),('07_den','den461',461,48)]
for t in (384,480): J+=[('03_platforms_big',f'big{t}',t,32),('04_platforms_mid',f'mid{t}',t,32),('05_stones_sink',f'sink{t}',t,32),('06_rocks_drift',f'drift{t}',t,32)]
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(run,J): print(*r)
