"""몸 장 되살리기 + 세 경우 합성"""
import numpy as np, glob, json, math, os
from PIL import Image, ImageDraw
from jump_slash_fx import MS, KEY, REACH
A='C:/GameDev/BeltScrollGame/art_preview/';D='C:/GameDev/BeltScrollGame-art-assets/review_1227_arthur_jump2/effect/';os.makedirs(D,exist_ok=True)
S=np.array(Image.open('C:/GameDev/BeltScrollGame-art-assets/review_1227_arthur_jump2/frames_sheet.png').convert('RGB'))[1::3,1::3].astype(int);bg=S[40,3]
N=['j0','j1','j2','j3','j4','c0','c1','c2','c3','c4','c5','c6'];line=S[128,2]
OX=48;TIPS={'c0':(32,103),'c1':(0,110),'c2':(53,93),'c3':(74,50),'c4':(58,2),'c5':(58,2)}
for i,n in enumerate(N):
    c=S[i//6*140:i//6*140+140,i%6*135:i%6*135+135];f=((abs(c-bg).sum(-1)<6)|(abs(c-line).sum(-1)<6));f[:7]=True
    a=np.zeros((160,192,4),np.uint8);q=np.dstack([c,np.where(f,0,255)]).astype(np.uint8);q[f]=0;a[20:160,OX:OX+135]=q;Image.fromarray(a).save(f'body/{n}.png')
    if n in TIPS:
        m=a[...,3]>0;xs=np.where(m.any(0))[0];ys=np.where(m.any(1))[0];print(n,'그림 앞끝',xs.max()-96,'위',148-ys.min(),'표',TIPS[n])
L=lambda p:Image.open(p).convert('RGBA')
bgim=L(A+'maps/stage3/s3_pump_bg.png');CW,CH=230,190;BG=bgim.crop((0,bgim.height-CH,CW,bgim.height));FX,GY=60,172
E5=sorted(glob.glob(A+'enemy_v2/bandit_v5/idle*/*.png'))[0];H5=sorted(glob.glob(A+'enemy_v2/bandit_v5/hurt/*.png'));DL=sorted(glob.glob(A+'vfx/dust_land/f*.png'))
h=lambda t:4*30*(t/600)*(1-t/600) if 0<=t<=600 else 0          # 90 화면px = 30px
CB=[('c0',35),('c1',30),('c2',20),('c3',15),('c4',60)]
def dust(im,p,ox,oy,x): g=L(p);l=Image.new('RGBA',im.size);l.paste(g,(int(x-ox),GY-oy));im.alpha_composite(l)
def cell(kind,press,t,new=None):
    """t = 뜬 뒤 ms"""
    im=BG.copy();X=FX+t*.045 if t<600 else FX+27;z=h(t);d=ImageDraw.Draw(im,'RGBA');k=1-z/60;d.ellipse((X-24*k,GY-5,X+24*k,GY+4),fill=(0,0,0,110))
    ex=FX+62;hit=t-press-100;g=L(E5 if hit<0 else H5[min(len(H5)-1,int(hit/60))]).transpose(0);bb=g.getbbox();d.ellipse((ex-20,GY-5,ex+20,GY+4),fill=(0,0,0,110));im.alpha_composite(g,(int(ex-g.width/2),GY-L(E5).getbbox()[3]))
    s=t-press;n='j1' if t<210 else 'j2' if t<390 else 'j3'
    if s>=0:
        n='c5';q=s
        for m,ms in CB:
            if q<ms: n=m;break
            q-=ms
        if t>=600: n='c6'
    l=Image.new('RGBA',im.size);l.paste(L(f'body/{n}.png'),(int(X-96),int(round(GY-148-z))));im.alpha_composite(l)
    if 0<=s<sum(MS) and t<600:
        q=s;i=0
        while q>=MS[i]: q-=MS[i];i+=1
        l=Image.new('RGBA',im.size);l.paste(L(f'fx/{kind}/f{i:02d}.png'),(int(X-96),int(round(GY-148-z))));im.alpha_composite(l)
    if new and 0<=t<240: dust(im,f'fx/dust_jump/f{int(t//40):02d}.png',40,20,FX)      # 떠오른 자리에 남음
    if t>=600:
        if new: 
            q=int((t-600)//40); p=f'fx/{new}/f{q:02d}.png'
            if os.path.exists(p): dust(im,p,40,20,X)
        else:
            q=int((t-600)//50)
            if q<6: dust(im,DL[q],24,12,X)
    return im
if __name__=='__main__':
    P=(120,300,430);row=lambda t0:None
    S=Image.new('RGB',(CW*6,CH*3))
    for r,p in enumerate(P):
        for c,dt in enumerate((72,92,110,140,175,205)): S.paste(cell('long',p,p+dt).convert('RGB'),(c*CW,r*CH))
    S.save('s1.png');S.resize((S.width*2,S.height*2),0).save(D+'air_slash_3cases_sheet.png')
    S=Image.new('RGB',(CW*4,CH*2))
    for r,kd in enumerate(('short','axe')):
        for c,dt in enumerate((72,92,110,140)): S.paste(cell(kd,300,300+dt).convert('RGB'),(c*CW,r*CH))
    S.save('s2.png');S.resize((S.width*2,S.height*2),0).save(D+'short_axe_length_check.png')
    ts=(20,100,605,645,685,725,765,845);S=Image.new('RGB',(CW*8,100*2))
    for r,nw in enumerate((None,'dust_land_high')):
        for c,t in enumerate(ts): S.paste(cell('long',5000,t,nw).crop((0,90,CW,190)).convert('RGB'),(c*CW,r*100))
    S.save('s3.png');S.resize((S.width*2,S.height*2),0).save(D+'land_dust_now_vs_new.png')
    def gif(cells,ts,name,ms,z=3):
        F=[]
        for t in ts:
            im=[c(t).convert('RGB').resize((CW*z,CH*z),0) for c in cells];g=Image.new('RGB',(sum(i.width for i in im)+4*(len(im)-1),CH*z));x=0
            for i in im: g.paste(i,(x,0));x+=i.width+4
            F.append(g)
        P_=Image.new('RGB',(F[0].width,F[0].height*4));[P_.paste(F[len(F)*q//4],(0,q*F[0].height)) for q in range(4)];P_=P_.quantize(255);Q=[f.quantize(palette=P_,dither=0) for f in F];Q[0].save(D+name,save_all=True,append_images=Q[1:],duration=ms,loop=0)
    cs=[(lambda t,p=p:cell('long',p,t,'dust_land_high')) for p in P]
    gif(cs,range(0,960,30),'air_slash_game_speed.gif',30,2);gif(cs,range(100,900,20),'air_slash_slow4x.gif',80,2)
