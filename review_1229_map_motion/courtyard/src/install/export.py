"""안뜰 시안 -> 배경 오브젝트(사본에만). 새 층은 z -10: 배경 그림 바로 위, 문(z -9)보다 뒤"""
import os,re,math,sys
sys.path.insert(0,'C:/temp/yard')
from yard import *
R='C:/temp/bsg_map/'; D='art_preview/maps/courtyard/layers/'; os.makedirs(R+D,exist_ok=True); [os.remove(R+D+f) for f in os.listdir(R+D)]
OX=5000; objs=[]; anims={}; HB=128
def save(n,c,m):
    im=np.zeros(m.shape+(4,),np.uint8); im[...,:3]=np.where(m[...,None],c,0); im[...,3]=m*255; Image.fromarray(im).save(R+D+n+'.png')
def prop(n,F,x,y,fps=1.,dur=None):
    h,w=F[0][1].shape; assert w%2==0 and h%2==0,(n,w,h)
    for i,(c,m) in enumerate(F): save(f'{n}_{i}',np.broadcast_to(c,(h,w,3)),m)
    anims[n]=(fps,[(f'{n}_{i}',(dur or [1]*len(F))[i]) for i in range(len(F))]); objs.append(dict(kind=0,animation=n,position=(OX+(x+w/2)*3,(y+h/2)*3)))
def strip(n,c,m,y0,v):
    """m=(줄,주기) 이음매 없는 띠, v=원본 px/초(+오른쪽)"""
    if not m.any(): return
    ys=np.nonzero(m.any(1))[0]; a0,b0=int(ys[0]),int(ys[-1])+1; a0-=(b0-a0)%2
    if a0<0: a0+=1; b0+=1; m=np.vstack([m,np.zeros((1,m.shape[1]),bool)]); c=c if np.ndim(c)==1 else np.vstack([c,c[-1:]])
    P_=m.shape[1]; assert P_%2==0; k=math.ceil(W/P_)+1; save(n,np.broadcast_to(c,m.shape+(3,))[a0:b0],m[a0:b0]); anims[n]=(1.,[(n,1)]); lo=OX-P_*1.5
    for j in range(k): objs.append(dict(kind=1,animation=n,position=(lo+(P_/2+j*P_)*3+P_*1.5,(y0+(a0+b0)/2)*3),speed=v*3.,parallax=1.0,wrap_min_x=lo,wrap_max_x=lo+k*P_*3,offset=(-1/3,0.0)))
def lad(l): return tuple(int(v) for v in LAD[l])
ADD=LAD[4]-LAD[2]                                   # 달 원판에 더하는 빛: 구름(2단계)이 정확히 4단계 색이 됨
top=np.ones((62,W),bool); prop('sky',[(lad(0),top)],0,0)
bx=(slice(0,46),slice(114,172))
for l in range(1,5):
    prop(f'halo{l}',[(lad(l),((HAL>=l)&(md>=MR-1))[bx])],114,0) if l<=3 else 0
    strip(f'hi{l}',lad(l),HI>=l,0,-4); strip(f'low{l}',lad(l),LOW>=l,0,-6)
    if l==1:
        for i,(y,x,v) in enumerate(STAR):
            m=np.zeros((2,2),bool); m[0,0]=1; prop(f'star{i}',[(lad(v),m),(lad(max(2,v-1)),m)],x,y,1.,[1.7+.13*(i%7),1.0]) if SKY[y,x] else 0
        prop('moon',[((MOON-ADD)[bx].clip(0),disc[bx])],114,0)
prop('moonlit',[(ADD,disc[bx])],114,0); objs[-1]['blend_add']=True
# 아치: 얼룩 -> 성 -> 안개 둘
Y=np.arange(68,128)[:,None]; A=(Y-68).clip(0,59)[:,0]; n=NA[A]; u=np.where(n+(Y-80)*.006>.55,3,np.where(n+(Y-80)*.012<.3,1,2)); strip('arch',LAD[u],np.ones_like(u,bool),68,-6)
prop('cas',[(lad(0),CAS[68:128])],0,68)
strip('mist1',lad(1),NM[A]+(Y-112)*.022>.42,68,5); strip('mist2',lad(2),NM2[A]+(Y-117)*.03>.5,68,-8)
prop('wall',[(a[:HB],(~SKY&~ARCH)[:HB])],0,0)
# 담쟁이(3.3초에 한 바퀴)
F=[]
for i in range(16):
    p=2*math.pi*i/16; w=np.sin(p-xx/38.+CL*.35)+.35*np.sin(2*p+CL); d=np.where(w>.55,1,np.where(w<-.75,-1,0)); sx=np.clip(xx-d,0,W-1); c=a[yy,sx]; k=IVY&IVY[yy,sx]&(c!=a).any(2); F.append((c[:158],k[:158]))
prop('ivy',F,0,0,16/3.3)
# 바닥 달빛, 분수
F=[]; b=(slice(158,216),slice(112,384))
for i in range(32):
    p=2*math.pi*i/32; d=np.rint(1.1*np.sin(2*p-yy*.8)).astype(int); sx=np.clip(xx-d,0,W-1); L2=np.where(FLO[yy,sx],lv[yy,sx],-1); near=FLO|(L2>=2); L2=np.where((L2<2)&FLO,2,L2); tw=np.sin(3*p+RP); L2=L2+(tw>.8)-(tw<-.72); k=near&(yy>158)&(L2>=1); F.append((LAD[np.clip(L2,1,6)][b],k[b]))
prop('floor',F,112,158,32/5.2)
F=[]; ys,xs=np.nonzero(POOL); b=(slice(int(ys.min()),int(ys.min())+(np.ptp(ys)+2)//2*2),slice(int(xs.min()),int(xs.min())+(np.ptp(xs)+2)//2*2))
for i in range(40):
    p=2*math.pi*i/40; d=np.rint(1.3*np.sin(2*p+yy*1.3)).astype(int); sx=np.clip(xx-d,0,W-1); L3=np.where(POOL[yy,sx],lv[yy,sx],lv); tw=np.sin(3*p+RP+xx*.25); L3=L3+(tw>.86)*2-(tw<-.8); F.append((LAD[np.clip(L3,0,6)][b],POOL[b]))
prop('pool',F,b[1].start,b[0].start,40/7.)
for n_,(x,y,p_,T_) in enumerate(DR):
    F=[]; bb=(slice(y-18,y+6),slice(x-10,x+10))
    for v in range(0,44,4):
        c=np.zeros((H,W,3),int); m=np.zeros((H,W),bool)
        if v<16: q_=(y-18+int(18*(v/16)**2),x); c[q_]=LAD[5]; m[q_]=1
        else: r=(v-16)/28*8+1; e=(np.abs(np.hypot((xx-x),(yy-y)*3)-r)<.7)&POOL; c[e]=LAD[4 if v<30 else 3]; m|=e
        F.append((c[bb],m[bb]))
    F.append((np.zeros((24,20,3),int),np.zeros((24,20),bool))); prop(f'drop{n_}',F,x-10,y-18,15.,[1]*11+[(T_-44)/4])
objs.append('bat')
# ---- 파일
fr=sorted({f for _,l in anims.values() for f,_ in l}); idx={f:i+1 for i,f in enumerate(fr)}
o=['[gd_resource type="SpriteFrames" load_steps=%d format=3]\n'%(len(fr)+1)]+['[ext_resource type="Texture2D" path="res://%s%s.png" id="%d"]'%(D,f,idx[f]) for f in fr]+['\n[resource]\nanimations = ['+', '.join('{\n"frames": [%s],\n"loop": true,\n"name": &"%s",\n"speed": %s\n}'%(', '.join('{\n"duration": %s,\n"texture": ExtResource("%d")\n}'%(float(d),idx[f]) for f,d in l),n,float(s)) for n,(s,l) in anims.items())+']\n']
open(R+D+'courtyard_frames.tres','w',newline='\n').write('\n'.join(o))
B0='C:/GameDev/BeltScrollGame/art/lighting/background_objects.tres'; T=R+'art/lighting/background_objects.tres'; s=open(B0,encoding='utf8').read()
s=s.replace('[sub_resource','[ext_resource type="SpriteFrames" path="res://%scourtyard_frames.tres" id="yard"]\n\n[sub_resource'%D,1); sub=[]
val=lambda v:'Vector2(%s, %s)'%v if isinstance(v,tuple) else '&"%s"'%v if isinstance(v,str) else str(v).lower() if isinstance(v,bool) else str(v)
BAT=open('C:/temp/yard/bat.txt',encoding='utf8').read()
for i,d in enumerate(objs):
    h='[sub_resource type="Resource" id="yard_%d"]\nscript = ExtResource("2")\n'%i
    sub.append(h+BAT if d=='bat' else h+'frames = ExtResource("yard")\nscale = 3.0\nz_index = -10\nactive_x_min = 5000.0\nactive_x_max = 6152.0\n'+''.join('%s = %s\n'%(k,val(v)) for k,v in d.items()))
s=s.replace('[resource]\n','\n'.join(sub)+'\n[resource]\n',1); assert 'SubResource("obj_8")' in s; s=re.sub(r'SubResource\("obj_8"\),? ?','',s,1)
m=re.search(r'(objects = Array\[ExtResource\("2"\)\]\(\[)',s); s=s[:m.end()]+', '.join('SubResource("yard_%d")'%i for i in range(len(objs)))+', '+s[m.end():]
n=len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1; s=re.sub(r'load_steps=\d+','load_steps=%d'%n,s,1); open(T,'w',encoding='utf8',newline='\n').write(s)
print('오브젝트',len(objs),'그림',len(fr),'그림 메모리 %.1f MB'%(sum(np.prod(Image.open(R+D+f+'.png').size)*4 for f in fr)/1e6))
