import sys,glob,os
sys.path.insert(0,sys.argv[1]); import gifpal
from PIL import Image,ImageDraw,ImageFont
import idle,anim
from parts import G
O='C:/GameDev/BeltScrollGame-art-assets/review_1227_skeleton/'; os.makedirs(O,exist_ok=True)
fo=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',20)
def old(n,d): return [(Image.open(f).convert('RGBA'),ms) for f,ms in zip(sorted(glob.glob(G+n+'/f*.png')),d)]
def at(F,t,loop=False):
    T=sum(m for _,m in F); t=t%T if loop else min(t,T-1)
    for f,m in F:
        if t<m: return f
        t-=m
def side(A,B,T,path,loop=False,k=4,step=10,speed=1,title=('지금 게임','새 시안')):
    b=(44,60,152,154); w,h=(b[2]-b[0])*k,(b[3]-b[1])*k; I=[];ms=[];last=None
    for t in range(0,T,step):
        p=(id(at(A,t,loop)),id(at(B,t,loop)))
        if p==last: ms[-1]+=step*speed; continue
        last=p; S=Image.new('RGBA',(w*2+12,h+34),(60,64,80,255)); d=ImageDraw.Draw(S)
        for i,F in enumerate((A,B)):
            S.alpha_composite(at(F,t,loop).crop(b).resize((w,h),0),(i*(w+12),34)); d.text((i*(w+12)+10,4),title[i],font=fo,fill=(255,240,170))
        I.append(S); ms.append(step*speed)
    gifpal.save(I,ms,path); print(path,len(I),'장',sum(ms),'ms')
def hold(F,T): F=list(F); F[-1]=(F[-1][0],F[-1][1]+T-sum(m for _,m in F)); return F
new=[(idle.frame(i),m) for i,m in enumerate(idle.MS)]; o=old('idle',[167]*4)
c0=hold(old('collapse',[100]*6+[200,1000]),3000); r0=old('revive',[300]+[100]*6+[200])
c1=hold(anim.collapse(),3000); r1=anim.revive()
def rep(F,T):
    out=[];t=0
    while t<T:
        for f,m in F: out.append((f,m)); t+=m
    return out
if __name__=='__main__':
    side(o,new,sum(idle.MS)*3,O+'idle_compare.gif',True)
    chain=lambda i,c,r: hold(rep(i,600)[:4],600)+c+r+rep(i,2000)
    A,B=chain(o,c0,r0),chain(new,c1,r1)
    side(A,B,600+3000+2400,O+'collapse_revive_compare.gif')
    side(c0,c1,1100,O+'collapse_slow3x.gif',speed=3); side(r0,r1,1400,O+'revive_slow3x.gif',speed=3)
    anim.sheet(anim.collapse(),O+'collapse_sheet.png'); anim.sheet(r1,O+'revive_sheet.png'); anim.sheet(new,O+'idle_sheet.png',4,5)
    pile=Image.new('RGBA',(108*6*2,40*6),(60,64,80,255))
    for i,F in enumerate((c0,c1)): pile.alpha_composite(F[-1][0].crop((44,114,152,154)).resize((648,240),0),(i*648,0))
    pile.convert('RGB').save(O+'pile_compare.png')
