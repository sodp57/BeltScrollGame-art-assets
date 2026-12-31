from fly import *
import os,shutil,json
O='C:/GameDev/BeltScrollGame-art-assets/review_1231_gargoyle_original/'; os.makedirs(O+'src',exist_ok=True); os.makedirs(O+'frames',exist_ok=True)
F=[fly(i) for i in range(8)]; DV=[pose(**d) for d in DIVE]; I=standing()
for n,L in(('idle',[I]),('fly',F),('dive',DV)):
    for i,f in enumerate(L):
        f.save(f'{O}frames/{n}_{i}.png'); b=f.getbbox(); print(n,i,b,'잘림' if b[0]<=0 or b[1]<=0 or b[2]>=W or b[3]>=H else '', len({c for _,c in f.getcolors(9999)}))
show([SRC,I],O+'compare6x_idle.png',6,(44,66,140,154),2)
show(F,O+'fly_5x.png',5,(4,0,188,156),4); show(DV,O+'dive_5x.png',5,(4,0,188,156),3)
h='C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/'; hero=Image.open(h+sorted(x for x in os.listdir(h) if x.endswith('.png'))[0]).convert('RGBA').transpose(0)
def save(fr,ms,out,k=3):
    P_=[]
    for f in fr: P_.append(f.resize((f.width*k,f.height*k),0).convert('P',palette=Image.ADAPTIVE,colors=64,dither=0))
    P_[0].save(out,save_all=True,append_images=P_[1:],duration=ms,loop=0,disposal=1,optimize=False)
def bg(w,h_=170,g=148):
    b=Image.new('RGB',(w,h_),(92,92,108)); d=ImageDraw.Draw(b); d.rectangle((0,g,w,h_),fill=(74,74,88)); return b
def sh(b,x,r,g=150): ImageDraw.Draw(b).ellipse((x-r,g-3,x+r,g+3),fill=(56,56,70))
HV=[]
for i in range(8): b=bg(192); sh(b,96,16); b.paste(F[i],(0,0),F[i]); HV.append(b)
FT=[70,60,50,60,80,80,70,60]
save(HV,FT,O+'hover.gif',4)
W2=400; A=[]
for n in range(24):    # 다가감: 초당 게임 90px = 30칸
    b=bg(W2); b.paste(hero,(230,0),hero); x=int(n*66*30/1000*2.2); sh(b,96+x,16); b.paste(F[n%8],(x,0),F[n%8]); A.append(b)
save(A,[FT[n%8] for n in range(24)],O+'approach.gif',3)
D_=[];M_=[]
def add(f,x,y,ms):
    b=bg(W2); b.paste(hero,(230,0),hero); sh(b,96+x,16); b.paste(f,(x,y),f); D_.append(b); M_.append(ms)
for i in(0,1,2,3,4,5,6,7): add(F[i],40,0,FT[i])
for y in(0,-3,-5,-6): add(DV[0],40,y,90)
for t in range(1,5): add(DV[1],40+t*20,round(-6+t*t*.6),45)
add(DV[2],126,0,60); add(DV[2],130,0,320); 
for i in(6,7): add(F[i],130,0,90)
add(I,130,0,500); save(D_,M_,O+'dive.gif',3)
for f in('g.py','fly.py','out.py'): shutil.copy(f,O+'src/')
S=Image.new('RGB',(W2*2,170*4))
for k,j in enumerate((3,9,12,14,15,17,18,20)): S.paste(D_[min(j,len(D_)-1)],(k%2*W2,k//2*170))
S.resize((W2*4,170*8),0).save('dv.png')
