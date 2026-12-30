import prep,numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
r=np.asarray(Image.open(prep.I+'14_lava_end.png').convert('RGB')).astype(np.float32);H,W=r.shape[:2];w,h=461,259
# 별 표시: 원본에서 바위와 겹친 끝만 옆 바위로 메움(초록 위는 키가 뺌)
g=r[...,1]-np.maximum(r[...,0],r[...,2]); print('green frac',(g>40).mean(),'pale', ((g>40)&(r[...,0]>60)).sum())
c,m=prep.key(r,w,h); lb,n=nd.label(m,np.ones((3,3))); s=np.bincount(lb[m]); print('pieces',n,sorted(s)[-4:]); m=lb==s.argmax(); m=nd.binary_fill_holes(m)
q=prep.quant(c,m,40); 
z=(slice(229,239),slice(437,447)); src=q[229:239,429:439].copy(); t=q[z]; lum=t[...,:3].astype(int).sum(-1); f=(lum>230)&(t[...,3]>0)&(np.mgrid[0:10,0:10][0]>=1); src[...,3]=np.where(src[...,3]>0,255,0)
f=nd.binary_dilation(f,iterations=1)&(t[...,3]>0); dark=np.array([33,27,23,255],np.uint8); src[src[...,3]==0]=dark; t[f]=src[f]; print('star px',int(f.sum()))
ys=np.flatnonzero(m.any(1)); xs=np.flatnonzero(m.any(0)); X0,Y0=1075+xs[0],70+ys[0]; end=q[ys[0]:ys[-1]+1,xs[0]:]; Image.fromarray(end).save('out14/end.png'); print('end.png',end.shape[1],end.shape[0],'at',X0,Y0,'colors',len(np.unique(end[end[...,3]>0],axis=0)))
M='C:/GameDev/BeltScrollGame/art_preview/maps/stage6/'; o=lambda p:Image.open(M+p).convert('RGBA')
B=Image.new('RGBA',(1536,329)); sky=o('s6_sky.png'); B.paste(sky,(0,0)); B.paste(sky,(768,0)); cl=o('s6_clouds.png'); [B.alpha_composite(cl,(x,60)) for x in range(0,1536,384)]
b=np.asarray(o('s6_lava_bg.png')).copy(); b[40:206,640:768]=np.asarray(o('s6_lava_seam.png')); B.alpha_composite(Image.fromarray(b[:,::-1].copy()),(768,0))
L=json.load(open(M+'tools/lava_layout.json'))
for nm,x,y,k in L['order']:
    if x>900 and nm!='big_1': a=o(f'lava_rocks/{nm}.png'); B.alpha_composite(a,(x,y))
B.alpha_composite(Image.fromarray(q),(1075,70)); V=B.crop((980,0,1536,329)).resize((1668,987),0); d=ImageDraw.Draw(V)
V.save('out14/view.png')
P=[(1240,264,274),(1259,262,280),(1295,256,292),(1330,256,289),(1365,252,280),(1401,256,288),(1437,258,293),(1472,258,289),(1507,259,288),(1543,259,286)]
for i in(1,2): d.line([((p[0]-980)*3,p[i]*3) for p in P],fill=(0,255,255),width=2)
V.save('out14/walk.png'); json.dump(dict(sprite=['end',int(X0),int(Y0)],walk=[[int(p[0]-X0),int(p[1]-Y0),int(p[2]-Y0)] for p in P]),open('out14/end.json','w'))
print('walk on rock', [bool(q[p[k]-70,min(460,p[0]-1075),3]) for p in P for k in(1,2)])
yy=q[...,:3].astype(int)
Image.fromarray(q).crop((400,200,461,259)).resize((976,944),0).save('out14/star.png'); print('top alpha row',np.flatnonzero(m.any(1))[[0,-1]],np.flatnonzero(m.any(0))[[0,-1]],'greenish',int(((yy[...,1]>np.maximum(yy[...,0],yy[...,2]))&m).sum()))
