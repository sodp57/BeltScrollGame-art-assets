import re
from PIL import Image
R='C:/GameDev/BeltScrollGame/'
def frames(tres,anim):
    s=open(R+tres,encoding='utf8').read(); ext=dict((b,a) for a,b in re.findall(r'type="Texture2D"[^\n]*?path="res://([^"]+)" id="([^"]+)"',s)); k=re.search(r'"name": &"%s",\s*"speed": ([\d.]+)'%anim,s); i=s.rfind('"frames"',0,k.start()); b=s[i:k.start()]
    fr=re.findall(r'"duration": ([\d.]+),\s*"texture": ExtResource\("([^"]+)"\)',b); return [(ext[t],float(d)/float(k[1])) for d,t in fr]
def impact(n,anim,w):
    t=0
    for i,(p,d) in enumerate(frames(f'art_preview/{n}_frames.tres',anim)):
        t+=d
        if t>w+1e-3: return i,p
    return i,p
F=dict(brute=('attack',.85,.129,185,58,'브루트 철퇴'),skeleton=('attack',.533,.24,80,44,'해골 베기'),wolf=('attack',.517,.2,117,44,'늑대 물기'))
if __name__=='__main__':
    Q=Image.new('RGB',(1500,900),(90,110,90)); y=0
    import subprocess
    for j,(n,(a,w,r,off,sz,_)) in enumerate(F.items()):
        ip=frames(f'art_preview/{n}_frames.tres','idle')[0][0]; m=Image.open(R+ip).convert('RGBA'); bb=m.getbbox(); i,p=impact(n,a,w); f=Image.open(R+p).convert('RGBA'); h=bb[3]-bb[1]
        print(n,'idle',m.size,bb,'impact',i,p,f.size,f.getbbox(),'판정 가운데 %.1f 위아래 %.1f~%.1f (원본 px 위로)'%(h*r,h*r-sz/6,h*r+sz/6),'앞',off/3)
        g=f.resize((f.width*2,f.height*2),0); Q.paste(g,(j*500,0),g)
    Q.save('foes.png')
