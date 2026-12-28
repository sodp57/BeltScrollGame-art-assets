"""빈 곳 채우기: 같은 줄 근처의 9x9 조각을 그대로 옮겨 심음(원래 색만 씀, 번짐 없음)"""
import numpy as np
from scipy import ndimage as N
def fill(img,known,need,rows=4,p=4,xr=None,src=None,seed=1,near=260):
    """img HxWxC int, known = 아는 자리, need = 채울 자리. src = 베껴도 되는 자리(기본 known)"""
    I=np.pad(img.astype(np.float32),((p,p),(p,p),(0,0))); H,W=img.shape[:2]; K=np.pad(known.copy(),p); T=np.pad(need&~known,p); S=np.pad((known if src is None else src&known),p)
    full=N.minimum_filter(S.astype(np.uint8),2*p+1)>0; full[:p]=full[-p:]=False; full[:,:p]=full[:,-p:]=False
    C=K.astype(np.float32); n=0; rng=np.random.default_rng(seed); O0=I.copy()
    sw=np.lib.stride_tricks.sliding_window_view(O0,(2*p+1,2*p+1),axis=(0,1))                       # [y-p,x-p,c,9,9]
    lum=lambda a:a.sum(2)
    while T.any():
        fr=T&N.binary_dilation(K); 
        if not fr.any(): break
        ys,xs=np.where(fr); cf=N.uniform_filter(np.where(K,C,0),2*p+1); g=N.gaussian_gradient_magnitude(lum(I),1.0)*K
        gm=N.maximum_filter(g,5); pr=cf*(gm+8); order=np.argsort(-pr[ys,xs]); done=np.zeros_like(T); cnt=0
        for j in order[:40]:
            y,x=ys[j],xs[j]
            if done[y,x]: continue
            k=K[y-p:y+p+1,x-p:x+p+1]; t=I[y-p:y+p+1,x-p:x+p+1]
            y0,y1=max(p,y-rows),min(H+p,y+rows+1); x0,x1=(p,W+p); x0,x1=max(p,x-near),min(W+p,x+near)
            cy,cx=np.where(full[y0:y1,x0:x1]); 
            if len(cy)==0: cy,cx=np.where(full[y0:y1]); x0=0
            if len(cy)==0: 
                T[y,x]=False; continue
            cy=cy+y0; cx=cx+x0; w=sw[cy-p,cx-p]; ky,kx=np.where(k)
            d=((w[:,:,ky,kx]-t[ky,kx].T[None])**2).sum((1,2))/len(ky)+(abs(cx-x)*.05)+(cy-y)**2*2
            b=int(np.argmin(d+rng.random(len(d))*2)); q=w[b].transpose(1,2,0); m=~k
            I[y-p:y+p+1,x-p:x+p+1][m]=q[m]; K[y-p:y+p+1,x-p:x+p+1]=True; T[y-p:y+p+1,x-p:x+p+1]=False; done[max(0,y-2*p):y+2*p+1,max(0,x-2*p):x+2*p+1]=True
            C[y-p:y+p+1,x-p:x+p+1][m]=cf[y,x]*.95; cnt+=1; n+=1
    return I[p:-p,p:-p].round().astype(np.uint8),K[p:-p,p:-p]
