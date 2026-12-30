"""걷는 띠 좌우 끝 넓히기 + 용암 맵 배치 계획(원본 px). out2/rocks.json 갱신, out2/plan.json, plan.png"""
import json,numpy as np
from PIL import Image,ImageDraw
O='C:/temp/s6art/out2/'; R=json.load(open(O+'rocks.json'))
for k,v in R.items():
    if k.startswith('sink'): continue
    w=v['size'][0]; W=[p for p in v['walk'] if 6<p[0]<w-7]; b,l=v['back'],v['lip']
    for x in (5,w-6):
        t,f=max(b[x-1:x+2])+1,min(l[x-1:x+2])-1; W.append([x,int(t),int(f)])
    v['walk']=sorted(W)
for i in range(1,7):
    a=np.asarray(Image.open(O+f'sink384_{i}.png'))[...,3]>0; h,w=a.shape
    top=np.array([np.flatnonzero(a[:,x])[0] for x in range(w)]); bot=np.array([np.flatnonzero(a[:,x])[-1] for x in range(w)])
    pts=[[x,int(top[max(0,x-3):x+4].max())+1,int(bot[max(0,x-3):x+4].min())-8] for x in (5,15,30,45,w-6)]
    for p in pts: p[2]=max(p[2],p[1]+5)
    R[f'sink384_{i}']=dict(size=[w,h],bottom=bot.tolist(),walk=pts)
json.dump(R,open(O+'rocks.json','w'))
P=[('big_2',-12,241,0),('mid_1',335,248,0),('mid_3',530,242,0),('sink384_1',712,257,1),('sink384_4',783,262,1),('mid_2',854,249,0),('drift_2',994,244,2),('big_1',1235,241,0)]; DRIFT=60
band=lambda n,x0,y0:[(x0+a,y0+t,y0+f) for a,t,f in R[n]['walk']]
def rng(b,x): X=[p[0] for p in b]; return np.interp(x,X,[p[1] for p in b]),np.interp(x,X,[p[2] for p in b])
for (n,x,y,k),(m,u,v,q) in zip(P,P[1:]):
    a=band(n,x+(DRIFT if k==2 else 0),y); b=band(m,u,v); g=b[0][0]-a[-1][0]
    # 가장 느린 걷기 점프(35칸): 가장자리에서 바로 옆으로 뛰어 닿는 자리의 겹치는 깊이
    lo,hi=rng(a,a[-1][0]-2); l2,h2=rng(b,a[-1][0]-2+35); print(f'{n}->{m} gap {g} ({g*3}px) edge y {lo:.0f}-{hi:.0f} land y {l2:.0f}-{h2:.0f} overlap {min(hi,h2)-max(lo,l2):.0f}/{hi-lo:.0f}  bottom {y+R[n]["size"][1]}')
json.dump(dict(order=P,drift=DRIFT,width=1536),open(O+'plan.json','w'))
L=Image.open('C:/temp/s6art/out/lava.png'); c=Image.new('RGBA',(1536,329),(40,12,16,255)); c.alpha_composite(L,(0,0)); c.alpha_composite(L.transpose(0),(768,0)); d=ImageDraw.Draw(c)
for n,x,y,k in P:
    s=Image.open(O+n+'.png').convert('RGBA'); c.paste(s,(x,y),s)
    b=band(n,x,y); 
    for j in (1,2): d.line([(p[0],p[j]) for p in b],fill=(0,255,255,255))
c=c.convert('RGB'); o=Image.new('RGB',(1536,668)); o.paste(c.crop((0,0,768,329)).resize((1536,658)).crop((0,140,1536,658)).resize((1536,330)),(0,0)); 
f=c.crop((0,100,1536,329)); o=Image.new('RGB',(1536,920)); o.paste(f.crop((0,0,768,229)).resize((1536,458),0),(0,0)); o.paste(f.crop((768,0,1536,229)).resize((1536,458),0),(0,462)); o.save('plan.png')
