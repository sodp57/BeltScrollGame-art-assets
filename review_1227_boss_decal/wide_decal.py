"""3배 기준으로 넓게 새로 그린 용암 금(시안). usage: python wide_decal.py <프로젝트의 art_preview/vfx> (BSG에는 총괄 신호 전 금지)"""
import sys,os,json
V=sys.argv[1]; assert 'temp' in V.replace('\\','/').split('/'),'사본에만'
sys.dont_write_bytecode=True; sys.path.insert(0,V+'/tools')
import layers_1206 as L
L.DW,L.DH,L.DO=224,76,(112,38); cp=L.crack_paths; L.crack_paths=lambda s,**k:cp(s,n=9,reach=104)
rn=L.rnorm; L.rnorm=lambda w,h,o,rx,ry:rn(w,h,o,rx*1.8,ry*1.8)
dc=L.draw_cracks
def draw(c,paths,frac,core,edge,wide_center=True):
    dc(c,paths,frac,core,edge,wide_center)
    if wide_center:                                   # 넓어진 만큼 가운데 쪽 금을 더 길게 2px로
        for p in paths:
            m=max(1,int(len(p)*frac))
            for j in range(3,min(m-1,9)): c.line(L.DO[0]+p[j][0]+1,L.DO[1]+p[j][1]*L.ASPECT,L.DO[0]+p[j+1][0]+1,L.DO[1]+p[j+1][1]*L.ASPECT,core)
L.draw_cracks=draw
import numpy as np
best=None
for s in range(1,60):                                 # 좌우 고르게 뻗는 씨앗
    x=np.array([q for p in cp(s,n=9,reach=104) for q in p]);l,r=-x[:,0].min(),x[:,0].max();e=abs(l-r)+abs(min(l,r)-88)+abs(np.abs(x[:,1]).max()-85)*.5
    if best is None or e<best[0]: best=(e,s,l,r)
print(best); N='decal_crack_hell_wide'; F,D=L.decal_crack(L.HELL,best[1],N,1.0)
d=f'{V}/{N}'; os.makedirs(d,exist_ok=True); [f.save(f'{d}/f{i:02d}.png') for i,f in enumerate(F)]
t=json.load(open(V+'/decal_crack_hell/timing.json',encoding='utf-8')); t.update(animation=N,durations=D,frame_size=[224,76],origin_in_frame=[112,38],opaque_px=[int((np.array(f)[...,3]>0).sum()) for f in F]); json.dump(t,open(d+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
a=json.load(open(V+'/vfx_anchors.json',encoding='utf-8')); a[N]=[224,76,112,38]; json.dump(a,open(V+'/vfx_anchors.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
print(F[2].getbbox())
