"""시크릿 보스 '이름 없는 검객'(가칭) 대기·이동. 해골 병사 v2 부위 + 카타나·칼집 + 붉은 안광. 생성 0"""
import os,sys,json,glob
from rig import *
import anim
ST=dict(grip=1,p=(-3,4),pa=6,ta=20,ha=6,mouth=(101,116.5),sa=-16,n=(76,144),na=0,fr=(108,141),fa=0)
def with_(d=0,**k): q={**ST,**k}; q['p']=(q['p'][0],q['p'][1]+d); return q
# 대기: 숨 한 번 3.2초, 몸통만 1px. 손·칼·발은 고정. 안광만 살짝 밝아짐
IDLE=[(with_(0),900),(with_(0,h='head2'),120),(with_(0),380),(with_(1,ha=7),1000),(with_(1,ha=7,h='head2'),120),(with_(1),680)]
# 이동: 한 장에 3px, 8장(5장 딛고 3장 끌어 옮김). 상체·칼은 고정, 발은 엇갈리지 않음
SPEED=130; STEP=3; FPS=SPEED/3/STEP
FX=[6,3,0,-3,-6,-4,1,5]; FY=[0,0,0,0,0,-2,-3,-1]
def walk(i):
    a,b=i%8,(i+4)%8
    return with_(0,n=(76+FX[a],144+FY[a]),na=(0,0,0,0,4,8,2,-4)[a],fr=(105+FX[b],141+FY[b]),fa=(0,0,0,0,4,8,2,-4)[b],pa=6+(0,1,2,1,0,-1,-2,-1)[i])
MOVE=[(walk(i),1000/FPS) for i in (2,3,4,5,6,7,0,1)]
A2=dict(idle=IDLE,move=MOVE)
def eyes(B):
    n,(x,y,a,*_)=next(b for b in B if b[0].startswith('head')); r=[]
    for (px_,py),c in L['head'].items():
        if c==Z.A['E']: v=R2((px_+.5-C['head'][0],py+.5-C['head'][1]),round(a/3)*3); r.append((round(x+v[0]),round(y+v[1])))
    return sorted(r)
def build(n):
    F=[];T=[]
    for q,ms in A2[n]:
        B,r=pose(**q); F.append((draw(B),ms)); m=r['mouth']; f=lambda p:tuple(round(m[i]+R2((p[0]-MOUTH[0],p[1]-MOUTH[1]),r['sa'])[i],1) for i in(0,1))
        T.append(dict(ms=round(ms,1),hilt_end=f((67,curve(67,0,60,SAG))),grip=tuple(round(v,1) for v in r['gp']),mouth=tuple(m),saya_tip=f((0,SAG)),eyes=eyes(B)))
    return F,T
if __name__=='__main__':
    for n in A2:
        F,T=build(n); os.makedirs(n,exist_ok=True)
        for f in glob.glob(n+'/*.png'): os.remove(f)
        for i,(f,_) in enumerate(F): f.save(f'{n}/f{i:02d}.png')
        print(n,len(F),'색',len({c for f,_ in F for c in f.get_flattened_data() if c[3]}),'아래',[f.getbbox()[3]-1 for f,_ in F],T[0])
        if n=='move':
            for part,k in(('nfoot',0),('ffoot',4)):
                r=[]
                for i in range(5):
                    B,_=pose(**MOVE[(i+k-2)%8][0]); b=draw([b for b in B if b[0]==part]).getbbox(); r.append(((b[0]+b[2])/2+STEP*i,b[3]-1))
                print('딛은 발',part,r)
    F=build('idle')[0][:1]+build('move')[0]; k=6; S=Image.new('RGBA',(3*96*k,3*92*k),(60,64,80,255))
    for i,(f,_) in enumerate(F): S.alpha_composite(f.crop((44,62,140,154)).resize((96*k,92*k),0),(i%3*96*k,i//3*92*k))
    S.save('try.png')
