import re,os,shutil,json
from PIL import Image,ImageDraw
G='C:/GameDev/BeltScrollGame/'
def tres(p):
    s=open(G+p,encoding='utf-8').read(); ex={}; sub={}
    for l in re.findall(r'\[ext_resource [^\]]*\]',s): ex[re.search(r' id="([^"]+)"',l)[1]]=re.search(r'path="res://([^"]+)"',l)[1]
    for m in re.finditer(r'\[sub_resource type="AtlasTexture" id="([^"]+)"\]\s*atlas = ExtResource\("([^"]+)"\)\s*region = Rect2\(([^)]+)\)',s): sub[m[1]]=(m[2],[int(float(v)) for v in m[3].split(',')])
    A={}
    for m in re.finditer(r'"frames": \[(.*?)\],\s*"loop": (\w+),\s*"name": &"(\w+)",\s*"speed": ([\d.]+)',s,re.S):
        F=[]
        for d,k,i in re.findall(r'"duration": ([\d.]+),\s*"texture": (\w+)\("([^"]+)"\)',m[1]):
            if k=='ExtResource': im=Image.open(G+ex[i]).convert('RGBA')
            else: a,(x,y,w,h)=sub[i]; im=Image.open(G+ex[a]).convert('RGBA').crop((x,y,x+w,y+h))
            F.append((im,round(float(d)/float(m[4])*1000)))
        A[m[3]]=F
    return A
def at(F,t,loop):
    T=sum(m for _,m in F); t=t%T if loop else min(t,T-1)
    for f,m in F:
        if t<m: return f
        t-=m
    return F[-1][0]
def gif(path,cols,k=3,B=(36,16,186,156),slow=1,loop=False,vx=None,dt=50,hold=500,T=None):
    w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; T=T or max(sum(m for _,m in F) for _,F in cols)+(0 if loop else hold); out=[]
    for t in range(0,T,dt//slow if slow>1 else dt):
        S=Image.new('RGBA',(w*len(cols),h+16),(84,84,100,255)); d=ImageDraw.Draw(S)
        for i,(n,F) in enumerate(cols):
            f=at(F,t,loop); f=f if f.size==(192,160) else (lambda c:(c.paste(f,(96-f.width//2,148-f.height+12)),c)[1])(Image.new('RGBA',(192,160)))
            S.alpha_composite(f.crop(B).resize((w,h),0),(i*w,16)); d.text((i*w+6,3),n,fill='white')
        out.append(S.convert('RGB').quantize(64))
    out[0].save(path,save_all=True,append_images=out[1:],duration=dt,loop=0,disposal=1); return len(out)
