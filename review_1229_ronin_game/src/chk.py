import json,numpy as np
from PIL import Image
R=[json.loads(l) for l in open('A/frames.jsonl')]
for c in('issen_r','issen_l','issen_cam'):
    o=[]
    for r in R:
        if r['cs']==c and r['mv']=='issen' and 40<=r['t']<73 and r['k']%3==0:
            a=np.array(Image.open(f"A/{c}_{r['k']:03d}.png").convert('RGB')).astype(int); b=a[480:620]
            red=(b[...,0]>110)&(b[...,0]>b[...,1]+50)|(b.min(2)>190)
            # 선이 있는 줄: 붉은 픽셀이 가장 많은 줄들
            y=int(red.sum(1).argmax()); band=red[max(0,y-7):y+8].any(0); xs=np.nonzero(band)[0]; o.append((r['t'],y+480,int(xs[0]),int(xs[-1]),round(band.mean(),2)))
    print(c,o)
C=[json.loads(l) for l in open('C/frames.jsonl')]
S=Image.new('RGB',(8*240,2*240))
for j,c in enumerate(('revive_r','revive_l')):
    q=[r for r in C if r['cs']==c and r['mv']=='revive' and r['k']%3==0 and r['t']<75]
    for i,t in enumerate((5,10,14,20,27,45,53,62)):
        r=min(q,key=lambda r:abs(r['t']-t)); x=int(r['bx']); S.paste(Image.open(f"C/{c}_{r['k']:03d}.png").convert('RGB').crop((x-120,440,x+120,680)),(i*240,j*240))
S.save('rv.png')
