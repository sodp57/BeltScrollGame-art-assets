"""GIF 저장: 모든 장의 색을 모아 팔레트 하나(255색). 드문 선명한 색(이펙트)이 빠지지 않게 색마다 빈도의 제곱근만큼만 센다"""
import numpy as np
from PIL import Image
def save(I,ms,path):
    I=[i.convert('RGB') for i in I]; a=np.concatenate([np.array(i).reshape(-1,3) for i in I]); u,n=np.unique(a.astype(np.uint32)@np.array([65536,256,1],np.uint32),return_counts=True); c=np.stack([u>>16,u>>8&255,u&255],1).astype(np.uint8); R,G,B=c.astype(int).T; r=np.repeat(c,np.ceil(np.sqrt(n)*np.where((G>R+25)&(G>B+15),6,1)).astype(int),axis=0)
    w=512; h=-(-len(r)//w); m=np.zeros((h*w,3),np.uint8); m[:len(r)]=r; m[len(r):]=r[-1]; p=Image.fromarray(m.reshape(h,w,3)).quantize(255,method=0,kmeans=1)
    Q=[i.quantize(palette=p,dither=0) for i in I]; Q[0].save(path,save_all=True,append_images=Q[1:],duration=ms,loop=0)
def err(I,path):
    """선명한 색(채도 90 이상) 픽셀의 평균·95% 색 차이"""
    from PIL import ImageSequence
    G=[f.convert('RGB').copy() for f in ImageSequence.Iterator(Image.open(path))]; o=np.concatenate([np.array(i.convert('RGB')).reshape(-1,3) for i in I]).astype(int); g=np.concatenate([np.array(i).reshape(-1,3) for i in G]).astype(int)
    if len(o)!=len(g): return 'frames %d/%d'%(len(G),len(I))
    s=o.max(1)-o.min(1)>90; d=np.sqrt(((o-g)**2).sum(1)); return dict(n=int(s.sum()),vivid=(round(d[s].mean(),1),round(float(np.percentile(d[s],95)),1)) if s.any() else None,all=round(d.mean(),1))
