"""검수: 조각·색·범위·이웃 장 변화 + 지금/새 비교 GIF"""
import json,os,sys,glob,re
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
sys.path.insert(0,'C:/temp/skl'); import gifpal
B='C:/GameDev/BeltScrollGame/art_preview/'; T=json.load(open('ticks.json')); O='C:/GameDev/BeltScrollGame-art-assets/review_1229_wraith/'; os.makedirs(O,exist_ok=True)
rd=lambda p:np.array(Image.open(p).convert('RGBA'))
pal=set()
for p in glob.glob(B+'enemy_v2/wraith/*/f*.png'): a=rd(p); pal|={tuple(c) for c in a[a[...,3]>0][:,:3].tolist()}
new={a:[rd(f'out/{a}/f{i:02d}.png') for i in range(len(t))] for a,t in T.items()}
for a,F in new.items():
    bad=set(); pc=[]; bx=[]
    for m in F:
        q=m[...,3]>0; bad|={tuple(c) for c in m[q][:,:3].tolist()}-pal; pc.append(N.label(q,np.ones((3,3)))[1]); yy,xx=np.nonzero(q); bx.append((int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())) if len(xx) else None)
    d=[round(float((np.abs(F[i].astype(int)-F[(i+1)%len(F)].astype(int)).sum(2)>0).sum()/max(1,(F[i][...,3]>0).sum())),2) for i in range(len(F))]
    print(a,'새 색',len(bad),'조각',pc,'\n  bbox',bx,'\n  변화',d)
s=open(B+'wraith_frames.tres',encoding='utf-8').read(); ex=dict((i,p) for p,i in re.findall(r'path="([^"]+)" id="([^"]+)"',s)); old={}
for blk in re.split(r'"frames": \[',s)[1:]:
    fr=re.findall(r'"duration": ([\d.]+),\s*"texture": ExtResource\("([^"]+)"\)',blk.split(']')[0]); sp=float(re.search(r'"speed": ([\d.]+)',blk).group(1)); old[re.search(r'"name": &"([^"]+)"',blk).group(1)]=[(rd(ex[t].replace('res://','C:/GameDev/BeltScrollGame/')),float(d)/sp*60) for d,t in fr]
new={a:list(zip(F,T[a])) for a,F in new.items()}
bg=Image.open(B+'maps/throne_room/throne_room_bg.png').convert('RGBA').crop((60,56,220,216)); FY=130
def at(L,t):
    for m,d in L:
        if t<d-1e-6: return m
        t-=d
    return L[-1][0]
def comp(m,al=.75):
    im=bg.copy(); m=m.copy(); m[...,3]=(m[...,3]*al).astype(np.uint8); g=Image.fromarray(m); l=Image.new('RGBA',im.size); l.paste(g,(80-100,FY-148)); im.alpha_composite(l); return im
def seq(S,a,t):
    L=S[a]; tot=sum(d for _,d in L)
    if a in('idle','move'): return at(L,t%tot)
    I=S['idle']; it=sum(d for _,d in I)
    if t<24: return at(I,t%it)
    t-=24
    if t<tot: return at(L,t)
    return at(I,(t-tot)%it) if a!='dead' else L[-1][0]
for a in new:
    n=max(sum(d for _,d in S[a]) for S in(old,new)); n=int(n*2 if a in('idle','move') else n+54); fr=[]
    for t in range(0,n,2):
        o=Image.new('RGB',(326*2-4,320),'white')
        for k,S in enumerate((old,new)):
            c=comp(seq(S,a,t)).convert('RGB').resize((320,320),0); ImageDraw.Draw(c).text((6,5),('now','new')[k],fill='white'); o.paste(c,(k*328,0))
        fr.append(o)
    gifpal.save(fr,[30 if i%3 else 40 for i in range(len(fr))],O+a+'.gif'); print(a+'.gif',len(fr))
