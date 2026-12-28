"""④ 맨 앞 층: 맵 자기 그림의 조각만 어둡게(원래 팔레트 안에서) 써서 배치. 층 좌표 X, 화면 x = X - c*(1+f/TR)"""
import numpy as np; from PIL import Image; from scipy import ndimage as N; from scipy.spatial import cKDTree
def dark(rgb,pal,k):
    t=rgb*k; p=pal[pal.sum(1)<150]; return p[cKDTree(p).query(t)[1]]
def layer(name):
    z=np.load(name+'.npz'); e=z['e'].astype(int); pal=np.unique(e.reshape(-1,3),axis=0); H=216
    if name=='ent':
        TR,f=504,120; W=384+TR+f; o=np.zeros((H,W,3),int); a=np.zeros((H,W),bool)
        def put(src,m,x,y,k=.55,flip=False):
            if flip: src,m=src[:,::-1],m[:,::-1]
            h,w=m.shape; s=slice(max(0,-y),min(h,H-y)); src,m=src[s],m[s]; y=max(y,0); w=min(w,W-x); src,m=src[:,:w],m[:,:w]
            o[y:y+len(m),x:x+w][m]=dark(src[m],pal,k); a[y:y+len(m),x:x+w]|=m
        def grass(x0,x1):
            c=e[186:216,x0:x1]; m=c.sum(2)<78; l,n=N.label(m,np.ones((3,3))); keep=np.unique(l[-3:]); m&=np.isin(l,keep); return c,m
        g2=grass(116,172)
        for x,y,fl in((430,190,0),(462,187,1),(640,189,1),(806,190,0),(838,186,1),(862,190,0)): put(*g2,x,y,flip=fl)
        # 위에서 늘어진 가지: 첫 나무의 오른쪽 윗가지를 위아래로 뒤집어 검게
        F=z['F']; c=e[0:62,276:321][::-1]; m=F[0:62,276:321][::-1]; l,n=N.label(m); m=l==np.argmax(np.bincount(l.ravel())[1:])+1
        put(c,m,560,-14,.4); put(c,m,905,-14,.4,flip=True)
    else:
        TR,f=384,120; W=384+TR+f; o=np.zeros((H,W,3),int); a=np.zeros((H,W),bool); e=e[110:]; F=z['F'][110:]
        def put(src,m,x,y,k=.5,flip=False):
            if flip: src,m=src[:,::-1],m[:,::-1]
            h,w=m.shape; s=slice(max(0,-y),min(h,H-y)); src,m=src[s],m[s]; y=max(y,0); w=min(w,W-x); src,m=src[:,:w],m[:,:w]
            o[y:y+len(m),x:x+w][m]=dark(src[m],pal,k); a[y:y+len(m),x:x+w]|=m
        from br import wall
        wl=lambda x0,x1:(e[86:112,x0:x1],wall[196:222,x0:x1])
        put(*wl(250,340),440,190); put(*wl(328,380),720,190,flip=True)
        c=e[42:92,72:92]; q=np.arange(20)[None]-np.arange(50)[:,None]*.34; m=(q>-3)&(q<6)&F[42:92,72:92]&(c.sum(2)<230)
        put(c,m,590,-8); put(c,m,850,-14,flip=True)
    return o.astype(np.uint8),a,TR,f
if __name__=='__main__':
    im=Image.new('RGB',(1100*2,216*4),(90,120,90))
    for i,n in enumerate(('ent','br')):
        o,a,_,_=layer(n); q=np.full(o.shape,120,np.uint8); q[a]=o[a]; im.paste(Image.fromarray(q).resize((o.shape[1]*2,432),0),(0,432*i))
    im.save('FG.png')
    s=[Image.open(f'C:/GameDev/BeltScrollGame/art_preview/hero_v2/run_se/f0{i}.png').convert('RGBA') for i in range(8)]
    print(s[0].size,s[0].getbbox()); t=Image.new('RGBA',(192*4,160),(90,90,90)); [t.alpha_composite(x,(192*i,0)) for i,x in enumerate(s[:4])]; t.resize((1536,320),0).save('run.png')
