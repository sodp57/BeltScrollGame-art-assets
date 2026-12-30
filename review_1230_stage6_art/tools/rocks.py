"""새 발판 3·4·6번 → 낱개, 윗면만 밝게, 앞면 아래 줄이기. out2/*.png, out2/rocks.json(윗면 띠)"""
import prep, json, sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
GAIN=float(sys.argv[1]) if len(sys.argv)>1 else 1.30; KEEP=.62; O='C:/temp/s6art/out2/'
def split(src,w=384):
    rgb=np.asarray(Image.open(prep.I+src+'.png').convert('RGB')).astype(np.float32);H,W=rgb.shape[:2]
    c,m=prep.key(rgb,w,round(H*w/W)); lab,_=nd.label(m,np.ones((3,3))); r=[]
    for i,s in enumerate(nd.find_objects(lab)):
        k=lab[s]==i+1
        if k.sum()>300 and c[s][k].mean()<140: r.append((s,k))
    r.sort(key=lambda t:(t[0][0].start>c.shape[0]*.4 if src[:2]!='06' else 0,t[0][1].start)); return c,r
def lip(c,k):
    L=c@np.array([.3,.59,.11]); L=np.where(k,L,0); h,w=k.shape
    S=nd.uniform_filter(L*k,(3,5))/np.maximum(nd.uniform_filter(k.astype(float),(3,5)),.01); top=np.zeros(w); lp=np.zeros(w)
    for x in range(w):
        y=np.flatnonzero(k[:,x]); top[x]=y[0]; bad=0; last=y[0]
        for v in range(y[0],y[-1]+1):
            if S[v,x]>=52: last=v; bad=0
            else:
                bad+=1
                if bad>4: break
        lp[x]=last
    return top,nd.grey_opening(nd.median_filter(lp,7),15)
def band(top,lp,w,n=8):   # 걷는 띠 제안: 그림보다 안쪽(뒤 +3, 앞 -3), 깊이 16 이상인 곳만. [x, 위, 아래]
    b=lambda x0,x1:(top[x0:x1].max()+3,lp[x0:x1].min()-3); e=6
    ok=[x for x in range(e,w-e) if np.subtract(*b(x-e,x+e+1)[::-1])>=16]; x0,x1=ok[0],ok[-1]; r=[]
    xs=np.linspace(x0,x1,n+1).round().astype(int)
    for i,x in enumerate(xs):
        a=max(e,(xs[i-1]+x)//2 if i else x-e); z=min(w-e,(xs[i+1]+x)//2 if i<n else x+e); t,f=b(a,z+1)
        r.append([int(x),int(t),int(f)])
    return r
def run():
    info={}; pv=[]
    for src,n in (('03_platforms_big','big'),('04_platforms_mid','mid'),('06_rocks_drift','drift')):
        c,rs=split(src)
        for i,(s,k) in enumerate(rs,1):
            p=c[s].copy(); top,lp=lip(p,k); h,w=k.shape; yy=np.arange(h)[:,None]
            T=k&(yy<=lp[None]); bot=np.array([np.flatnonzero(k[:,x])[-1] for x in range(w)])
            cut=np.round(nd.grey_opening(lp+np.maximum(6,(nd.median_filter(bot,5)-lp)*KEEP),7)); K=k&(yy<=cut[None])
            lb,_=nd.label(K); K=lb==np.bincount(lb[K]).argmax()
            sm=np.array([np.flatnonzero(K[:,x])[-1] if K[:,x].any() else 0 for x in range(w)])
            for x in range(w): p[max(0,sm[x]-0):sm[x]+1,x]*=.55
            b0=p[T].mean(); q=p.copy(); q[T]=np.minimum(p[T]*GAIN,205)
            im=prep.quant(q,K,40); ys=np.flatnonzero(K.any(1)); im=im[:ys[-1]+1]; Image.fromarray(im).save(O+f'{n}_{i}.png')
            info[f'{n}_{i}']=dict(size=[w,int(ys[-1]+1)],orig_h=h,back=top.astype(int).tolist(),lip=lp.astype(int).tolist(),bottom=sm.astype(int).tolist(),walk=band(top,lp,w))
            print(f'{n}_{i}',w,h,'->',ys[-1]+1,'top lum %.0f -> %.0f'%(b0,im[...,:3][T[:len(im)]].mean()),'face %.0f'%im[...,:3][(K&~T)[:len(im)]].mean(),'top%% %.0f'%(100*T.sum()/K.sum()))
            o=np.dstack([np.clip(p,0,255).astype(np.uint8),np.where(k,255,0).astype(np.uint8)]); 
            for x in range(w): o[int(lp[x]),x]=(255,0,255,255)
            z=im.copy(); wk=info[f'{n}_{i}']['walk']; X=[t[0] for t in wk]
            for x in range(X[0],X[-1]+1):
                for j in (1,2): z[int(np.interp(x,X,[t[j] for t in wk])),x]=(0,255,255,255)
            print('   walk',X[0],X[-1],'depth',[t[2]-t[1] for t in wk]); pv.append((Image.fromarray(z),Image.fromarray(im)))
    json.dump(info,open(O+'rocks.json','w')); cv=Image.new('RGB',(1720,900),(190,60,20)); x=y=0
    for a,b in pv:
        for z in (a,b):
            z=z.resize((z.width*2,z.height*2),0)
            if x+z.width>1720: x=0; y+=182
            cv.paste(z,(x,y),z); x+=z.width+8
    cv.save('chk2.png')
run()
