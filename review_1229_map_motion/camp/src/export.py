"""야영지 -> 배경 오브젝트(사본에만). 생성 0"""
import os,re,math
from masks import *
R='C:/temp/bsg_map/'; D='art_preview/maps/stage2/camp_layers/'; os.makedirs(R+D,exist_ok=True); [os.remove(R+D+f) for f in os.listdir(R+D)]
OX=10000; X1=12304; objs=[]; anims={}; HB=166
def save(n,c,m):
    im=np.zeros(m.shape+(4,),np.uint8); im[...,:3]=np.where(m[...,None],c,0); im[...,3]=m*255; Image.fromarray(im).save(R+D+n+'.png')
def prop(n,F,x,y,fps=1.,dur=None):
    h,w=F[0][1].shape; assert w%2==0 and h%2==0,(n,w,h)
    for i,(c,m) in enumerate(F): save(f'{n}_{i}',np.broadcast_to(c,(h,w,3)),m)
    anims[n]=(fps,[(f'{n}_{i}',(dur or [1]*len(F))[i]) for i in range(len(F))]); objs.append(dict(kind=0,animation=n,position=(OX+(x+w/2)*3,(y+h/2)*3)))
def strip(n,c,m,y0,v,add=False):
    ys=np.nonzero(m.any(1))[0]; a0,b0=int(ys[0]),int(ys[-1])+1
    if (b0-a0)%2: m=np.vstack([m,np.zeros((1,m.shape[1]),bool)]); b0+=1
    P_=m.shape[1]; assert P_%2==0; k=math.ceil(W/P_)+1; save(n,np.broadcast_to(c,m.shape+(3,))[a0:b0],m[a0:b0]); anims[n]=(1.,[(n,1)]); lo=OX-P_*1.5; r=(OX%3); r=r-3 if r==2 else r
    for j in range(k): objs.append(dict(kind=1,animation=n,position=(lo+(P_/2+j*P_)*3,(y0+(a0+b0)/2)*3),speed=v*3.,parallax=1.0,wrap_min_x=lo,wrap_max_x=lo+k*P_*3,offset=(r/3,0.0),**(dict(blend_add=True) if add else {})))
# ---- 깃발·천
red=(a[...,0]>55)&(a[...,1]<a[...,0]*.45)&(a[...,2]<a[...,0]*.55)
BOX=[(40,60,16,54),(137,157,16,55),(386,402,62,97),(545,565,69,107),(707,728,65,104),(643,667,164,209),(440,466,228,279)]; SAG=[(164,201,82,99),(650,700,272,293)]
def pick(b):
    m=np.zeros((H,W),bool); q=(slice(b[2],b[3]),slice(b[0],b[1])); r_=red[q]; l,n=N.label(r_,E8); z=N.sum(r_,l,range(1,n+1)); r_=l==1+int(np.argmax(z)); d=N.binary_dilation(r_,E8)&(a[q].sum(2)<=52); m[q]=r_|d|N.binary_closing(r_,E8); return m
FL=[pick(b) for b in BOX]; SG=[pick(b) for b in SAG]
# ---- 매달린 뼈: 줄(갈색)과 뼈(밝음)
BB=[(612,622,70,96),(621,632,70,91),(647,653,70,83),(656,666,70,99),(647,656,24,39)]
bone=((a[...,0]>a[...,2]+12)&(a[...,0]>44))|(a.sum(2)>172)
def hang(b):
    m=np.zeros((H,W),bool); q=(slice(b[2],b[3]),slice(b[0],b[1])); r_=bone[q]; l,n=N.label(r_,E8); z=N.sum(r_,l,range(1,n+1)); r_=np.isin(l,1+np.nonzero(z>=6)[0]); m[q]=r_|(N.binary_dilation(r_,E8)&(a[q].sum(2)<=40)); return m
HG=[hang(b) for b in BB]
GR=[(172,194,217,231),(207,224,290,311),(283,293,197,205),(480,494,207,218),(664,688,142,153)]
gold=(a[...,0]>a[...,2]+38)&(a[...,0]>95)
def tuft(b): m=np.zeros((H,W),bool); q=(slice(b[2],b[3]),slice(b[0],b[1])); m[q]=gold[q]; return m
TF=[m for m in map(tuft,GR) if m.sum()>9]
MV=np.any(FL+SG+HG+TF,0); i=N.distance_transform_edt(MV,return_distances=False,return_indices=True); base=a[tuple(i)]; FARB=FAR[tuple(i)]                      # 움직이는 것을 뺀 바탕
prop('patch',[(base,MV)],0,0)
# ---- 안개: 뒤 숲을 한 단계 밝히는 가산 띠
def noise(P_,h,sx,sy,seed):
    q=np.random.default_rng(seed).random((h,P_)); q=N.gaussian_filter1d(N.gaussian_filter1d(q,sx,axis=1,mode='wrap'),sy,axis=0,mode='nearest'); q-=q.min(); return q/q.max()
Y=np.arange(HB)[:,None]
m1=noise(420,HB,15,3.0,3)+(Y-100)*.0045>.52; m2=noise(300,HB,11,2.2,8)+(Y-105)*.005>.55; m3=noise(520,HB,20,2.0,5)-(Y-20)*.006>.60
strip('mist_hi',(7,9,14),m3,0,-4,True); strip('mist_a',(10,14,17),m1,0,5,True); strip('mist_b',(12,16,19),m2,0,-8,True)
prop('near',[(base[:HB],~FARB[:HB])],0,0)
def rng(m,px=5,py=2):
    ys,xs=np.nonzero(m); x0,x1,y0,y1=max(0,xs.min()-px),min(W,xs.max()+1+px),max(0,ys.min()-py),min(H,ys.max()+1+py); x1-=(x1-x0)%2; y1-=(y1-y0)%2; return int(x0),int(x1),int(y0),int(y1)
for n,m in enumerate(FL):
    x0,x1,y0,y1=rng(m); top=np.nonzero(m.any(1))[0].min(); hh=np.ptp(np.nonzero(m.any(1))[0]); A_=1.7 if n==2 else 2.6; F=[]
    for i_ in range(24):
        t=2*math.pi*i_/24; o=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for y in range(top,top+hh+1):
            c=np.nonzero(m[y])[0]
            if len(c): f_=(y-top)/hh; d=int(math.floor((A_*f_**1.2*math.sin(2*t-f_*2.2+n*1.7)+f_)*(1+.5*math.sin(t+n))+.5)); q=np.clip(c+d,0,W-1); o[y,q]=a[y,c]; mm[y,q]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'flag{n}',F,x0,y0,6.)
for n,m in enumerate(SG):
    x0,x1,y0,y1=rng(m,1,3); xs=np.nonzero(m.any(0))[0]; F=[]
    for i_ in range(12):
        t=2*math.pi*i_/12; o=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for x in xs:
            u_=(x-xs.min())/np.ptp(xs); d=int(round(1.5*math.sin(math.pi*u_)*math.sin(t-u_*3+n))); c=np.nonzero(m[:,x])[0]; o[c+d,x]=a[c,x]; mm[c+d,x]=1
            if d>0: o[c.min():c.min()+d,x]=a[c.min(),x]; mm[c.min():c.min()+d,x]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'cloth{n}',F,x0,y0,5.)
for n,m in enumerate(HG):
    x0,x1,y0,y1=rng(m,3,1); ys=np.nonzero(m.any(1))[0]; F=[]
    for i_ in range(16):
        t=2*math.pi*i_/16; o=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for y in ys: c=np.nonzero(m[y])[0]; d=int(round(1.7*math.sin(t+n*1.3)*(y-ys.min())/np.ptp(ys))); o[y,c+d]=a[y,c]; mm[y,c+d]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'bone{n}',F,x0,y0,5.+.4*n)
for n,m in enumerate(TF):
    x0,x1,y0,y1=rng(m,2,1); ys=np.nonzero(m.any(1))[0]; F=[]
    for i_ in range(8):
        t=2*math.pi*i_/8; o=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for y in ys:
            for x in np.nonzero(m[y])[0]: d=int(round(1.1*math.sin(t-x/6)*(ys.max()-y)/max(1,np.ptp(ys)))); o[y,x+d]=a[y,x]; mm[y,x+d]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'grass{n}',F,x0,y0,5.)
# ---- 천막 문 자락: 아래로 갈수록 크게(최대 4px) 드나듦. 검은 틈 옆 천을 당기고 늘임
blk=(a.sum(2)<=9); l,n_=N.label(blk); T=0
for i_,s in enumerate(N.find_objects(l),1):
    z=int((l==i_).sum()); w_=s[1].stop-s[1].start; h_=s[0].stop-s[0].start
    if z<90 or h_<24 or w_>30 or (610<s[1].start<670 and s[0].start<100): continue
    m=l==i_; WD=15; AM=4.0 if h_>35 else 2.6; x0=max(0,s[1].start-WD-2); x1=min(W,s[1].stop+WD+2); x1-=(x1-x0)%2; y0,y1=s[0].start,s[0].stop; y1-=(y1-y0)%2; F=[]
    for k in range(16):
        t=2*math.pi*k/16; o=a.copy(); mm=np.zeros((H,W),bool)
        for y in range(y0,y1):
            c=np.nonzero(m[y])[0]
            if len(c)<3: continue
            f_=((y-y0)/h_)**1.3
            for sg,e,ph in((1,int(c.max()),0.),(-1,int(c.min()),1.9)):
                d=AM*f_*(.35+.65*math.sin(t+ph-f_*1.6))*(1 if sg>0 else -1)*-1              # 틈 쪽으로 더 많이 들어옴
                for u_ in range(-5,WD):
                    x=e+sg*(u_+1)
                    if not 0<=x<W or (u_<0 and not c.min()<=x<=c.max()): continue
                    q=u_-sg*d*(1-max(0,u_)/WD); src=int(round(q))
                    col=a[y,min(W-1,max(0,e+sg*(src+1)))] if src>=0 else np.array((1,1,4))
                    if (col!=a[y,x]).any(): o[y,x]=col; mm[y,x]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'flap{T}',F,x0,y0,8.); T+=1
# ---- 불빛(가산): 모닥불 = 천막·바위·비탈, 횃불 둘 = 바위벽
TOR=[(205,173),(232,177)]
rs=np.kron(np.random.default_rng(4).random((H//2+1,W//2+1)),np.ones((2,2)))[:H,:W]*.45; lum=a.sum(2); solid_=~FAR&(lum>70)
def light(nm,cx,cy,sx,sy,R_,cols_,box,m,fps):
    x0,x1,y0,y1=box; dd=np.hypot((xx-cx)*sx,(yy-cy)*sy)+rs*9; F=[]
    for r_ in R_:
        c=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for k_,col in zip((1.,.68,.4),cols_): q=(dd<r_*k_)&m; c[q]=col; mm|=q
        F.append((c[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(nm,F,x0,y0,fps); objs[-1]['blend_add']=True
light('glow',250,132,.8,1.1,(92,108,84,116,98,74,104,88),((12,7,2),(22,13,4),(36,21,6)),(110,390,60,226),solid_&~MV&((yy<212)|(xx>250)),7.)
wall=solid_&(yy>150)&(yy<236)&(xx<290)
for n,(tx,ty) in enumerate(TOR): light(f'wall{n}',tx,ty+4,1,.9,((46,38,50,42,34,48) if n else (38,48,36,44,50,40)),((14,8,3),(26,15,5),(44,26,8)),(tx-55,tx+55,142,242),solid_&(yy>146)&(yy<240),8.+n)
for n,(tx,ty) in enumerate(TOR): objs.append(dict(kind=0,vfx=1,animation='torch_flame_s',position=(OX+tx*3.+1,ty*3.),offset=(0.0,-7.0)))
# ---- 불티: 모닥불에서 솟아 바람을 타고 비탈로 날아 내림. 두 묶음(주기 4초·5초)
def sparks(nm,n_,seed,src,box,T_,fps,vx):
    x0,x1,y0,y1=box; q=np.random.default_rng(seed); P_=[(q.random(),q.uniform(-7,7),q.uniform(*vx),q.uniform(26,52),q.uniform(1.5,3.4),q.uniform(0,6.28)) for _ in range(n_)]; F=[]
    for i_ in range(T_):
        c=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for p0,ox_,v_,up,life,ph in P_:
            s_=((i_/T_-p0)%1)*T_/fps
            if s_>life: continue
            f_=s_/life; X=src[0]+ox_+v_*s_+3*math.sin(s_*3+ph); Y_=src[1]-up*math.sin(math.pi*min(1,f_*1.25)*.5)*1.0+(max(0,f_-.35)**1.6)*95; x,y=int(X),int(Y_)
            if not(x0<=x<x1-1 and y0<=y<y1): continue
            col=(255,214,120) if f_<.3 else (238,128,44) if f_<.65 else (150,52,30); c[y,x]=col; mm[y,x]=1
            if f_<.45 and math.sin(s_*17+ph)>-.3: c[y,x+1]=(238,128,44); mm[y,x+1]=1
        F.append((c[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(nm,F,x0,y0,fps)
sparks('spark0',16,1,(250,126),(190,370,78,206),32,10.,(8,34)); sparks('spark1',12,5,(250,126),(200,330,78,190),38,10.,(-14,26))
for n,(tx,ty) in enumerate(TOR): sparks(f'tsp{n}',5,20+n,(tx,ty-6),(tx-10,tx+38,126,220),30,10.,(2,14))
# ---- 창에 묶은 천(손 도트): 아래 거치대 둘, 위 거치대 하나
RD=[(120,22,28),(88,16,24),(60,12,20),(12,10,14)]
for n,(px_,py_,L_) in enumerate(((41,186,17),(52,183,14),(58,103,15))):
    F=[]; x0,x1,y0,y1=px_-2,px_+22,py_-7,py_+13
    for i_ in range(16):
        t=2*math.pi*i_/16; c=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for u_ in range(L_):
            f_=u_/L_; yc=py_+f_*2.5+2.4*f_**.8*math.sin(t*1-u_*.55+n*2)+f_*1.5*math.sin(2*t+n); h_=5-int(f_*3.2); k_=math.cos(t-u_*.55+n*2)
            for v in range(-1,h_+1): x,y=px_+u_,int(round(yc))+v; c[y,x]=RD[3] if v in(-1,h_) or u_==L_-1 else RD[0 if k_>.3 else 1 if k_>-.5 else 2]; mm[y,x]=1
        F.append((c[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(f'rag{n}',F,x0,y0,9.)
# ---- 동굴 속 거미 눈
for n,(x,y) in enumerate(((630,108),(648,116))):
    e=np.zeros((4,8,3),int); [e.__setitem__((r,c),v) for r,c,v in((0,1,(110,20,28)),(0,5,(110,20,28)),(2,2,(190,46,44)),(2,4,(190,46,44)))]; on=(e,e.sum(2)>0); off=(e,np.zeros((4,8),bool)); prop(f'eye{n}',[off,on,off,on],x,y,1.,[4.6+n*1.7,1.2,.1,1.5])
# ---- 파일
fr=sorted({f for _,l_ in anims.values() for f,_ in l_}); idx={f:i+1 for i,f in enumerate(fr)}
o=['[gd_resource type="SpriteFrames" load_steps=%d format=3]\n'%(len(fr)+1)]+['[ext_resource type="Texture2D" path="res://%s%s.png" id="%d"]'%(D,f,idx[f]) for f in fr]+['\n[resource]\nanimations = ['+', '.join('{\n"frames": [%s],\n"loop": true,\n"name": &"%s",\n"speed": %s\n}'%(', '.join('{\n"duration": %s,\n"texture": ExtResource("%d")\n}'%(float(d),idx[f]) for f,d in l_),n,float(s)) for n,(s,l_) in anims.items())+']\n']
open(R+D+'camp_frames.tres','w',newline='\n').write('\n'.join(o))
s=open('base.tres',encoding='utf8').read(); s=s.replace('[sub_resource','[ext_resource type="SpriteFrames" path="res://%scamp_frames.tres" id="camp"]\n\n[sub_resource'%D,1)
val=lambda v:'Vector2(%s, %s)'%v if isinstance(v,tuple) else '&"%s"'%v if isinstance(v,str) else str(v).lower() if isinstance(v,bool) else str(v)
sub=['[sub_resource type="Resource" id="camp_%d"]\nscript = ExtResource("2")\nframes = ExtResource("%s")\nscale = 3.0\nz_index = -10\nactive_x_min = %d.0\nactive_x_max = %d.0\n'%(i,'3' if d.pop('vfx',0) else 'camp',OX,X1)+''.join('%s = %s\n'%(k,val(v)) for k,v in d.items()) for i,d in enumerate(objs)]
s=s.replace('[resource]\n','\n'.join(sub)+'\n[resource]\n',1); m=re.search(r'(objects = Array\[ExtResource\("2"\)\]\(\[)',s); s=s[:m.end()]+', '.join('SubResource("camp_%d")'%i for i in range(len(objs)))+', '+s[m.end():]
n=len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1; s=re.sub(r'load_steps=\d+','load_steps=%d'%n,s,1); open(R+'art/lighting/stage2_background_objects.tres','w',encoding='utf8',newline='\n').write(s)
print('오브젝트',len(objs),'그림',len(fr),'%.1f MB'%(sum(np.prod(Image.open(R+D+f+'.png').size)*4 for f in fr)/1e6),'깃발',[int(m.sum()) for m in FL],'천',[int(m.sum()) for m in SG],'뼈',[int(m.sum()) for m in HG],'풀',[int(m.sum()) for m in TF])
v=(a*2).clip(0,255); v[np.any(FL+SG,0)]=(255,0,255); v[np.any(HG,0)]=(0,255,255); v[np.any(TF,0)]=(255,255,0); Image.fromarray(v.astype(np.uint8)).resize((1536,652),0).save('m.png')
