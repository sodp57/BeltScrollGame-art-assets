"""해골 병사 사망 = 조각(생성 0). 부품·더미는 무너짐(anim.py)과 같고 시작 자세만 다름"""
import sys,os,json,shutil; sys.path.insert(0,'C:/temp/ek2')
from moves import *; import anim
from rev import tres,gif
from PIL import ImageDraw
CAR=dict(far_low='fshin',far_thigh='fthigh',far_arm='fup',near_leg='nshin',hip='hip',torso='torso',helmet='head',skull='head',uarm='uarm',farm='farm')
def home(q):
    B,_=pose(**q); P={n:v for n,v in B}; P['head']=next(v for n,v in B if n.startswith('head')); H_={}
    for n,c in CAR.items():
        x,y,d=P[c]; v=R2((C[n][0]-C[c][0],C[n][1]-C[c][1]),d); H_[n]=(x+v[0],y+v[1],(d+180)%360-180)
    H_['sword']=P['sword']; return H_
BASE=dict(anim.HOME); FALL0=dict(anim.FALL)
TS=((.20,50),(.25,50),(.30,50),(.35,50),(.40,50),(.45,50),(.50,60),(.56,60),(.63,70),(.71,80),(.80,90),(1.2,600))
def scat(q,pop,pre):
    anim.HOME.update(home(q)); anim.FALL.update({n:(a,v+pop.get(n,0),h,db,sp) for n,(a,v,h,db,sp) in FALL0.items()}); F=list(pre)
    for t,ms in TS:
        it=[]
        for n in (anim.BODY if t<.33 else anim.PILE): m='helmet' if n=='helmo' else n; it.append((m,anim.fall(m,t) or anim.HOME[m],n))
        F.append((anim.draw(it),ms))
    anim.HOME.update(BASE); anim.FALL.update(FALL0); return F
h0=dict(M['launched'][0][0]); h1=dict(M['launched'][1][0],h='head0')
dead=scat(h1,dict(skull=-30,helmet=-20,uarm=-40,farm=-50,far_arm=-40),[(frame(**h0)[0],60),(frame(**h1)[0],70)])
L0=dict(LIE,h='head0'); dn=scat(L0,dict(skull=-130,helmet=-60,uarm=-150,farm=-150,far_arm=-150,torso=-90,hip=-70,near_leg=-120,far_low=-120,far_thigh=-110,sword=-130),[(frame(**L0)[0],70)])
sk=tres('art_preview/skeleton_frames.tres'); print('끝 더미가 무너짐과 같음:',dead[-1][0].tobytes()==sk['collapse'][-1][0].tobytes(),dn[-1][0].tobytes()==dead[-1][0].tobytes())
O='C:/GameDev/BeltScrollGame-art-assets/review_0101_skeleton_dead/'; shutil.rmtree(O,ignore_errors=True); tm={}
for n,F in(('dead',dead),('dead_down',dn)):
    os.makedirs(O+'frames/'+n)
    for i,(f,_) in enumerate(F):
        f.save(f'{O}frames/{n}/f{i:02d}.png'); b=f.getbbox()
        if b[0]<=0 or b[2]>=192 or b[1]<=0: print('잘림',n,i,b)
    tm[n]={'ms':[m for _,m in F]}; print(n,len(F),sum(m for _,m in F),[f.getbbox()[3]-1 for f,_ in F])
json.dump(tm,open(O+'frames/timing.json','w'))
gif(O+'dead_compare.gif',[('now',sk['dead']),('new',dead),('collapse',sk['collapse'])],hold=500)
gif(O+'dead_down.gif',[('new',sk['knockdown']+dn)],hold=500); gif(O+'dead_slow3x.gif',[('new',dead)],slow=3,dt=60,hold=200)
for n,F in(('dead',dead),('dead_down',dn)):
    S=Image.new('RGB',(5*600,3*400),(92,92,108)); d=ImageDraw.Draw(S)
    for i,(f,m) in enumerate(F): g=f.crop((30,56,180,156)).resize((600,400),0); S.paste(g,(i%5*600,i//5*400),g); d.text((i%5*600+5,i//5*400+4),f'{i} {m}ms',fill='yellow')
    S.save(O+n+'_4x.png')
a=Image.open(O+'dead_4x.png');b=Image.open(O+'dead_down_4x.png'); S=Image.new('RGB',(2000,1600)); S.paste(a.resize((2000,800),0),(0,0)); S.paste(b.resize((2000,800),0),(0,800)); S.save('v.png')
