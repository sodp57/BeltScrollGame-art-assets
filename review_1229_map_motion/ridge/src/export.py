"""가시 능선 -> 배경 오브젝트(사본에만). 생성 0"""
import os,re,math
from masks import *
R=os.environ.get('BSG','C:/temp/bsg_map').rstrip('/')+'/'; D='art_preview/maps/stage2/ridge_layers/'; os.makedirs(R+D,exist_ok=True); [os.remove(R+D+f) for f in os.listdir(R+D)]
OX=40000; X1=42304; objs=[]; anims={}; HB=206
def save(n,c,m):
    im=np.zeros(m.shape+(4,),np.uint8); im[...,:3]=np.where(m[...,None],c,0); im[...,3]=m*255; Image.fromarray(im).save(R+D+n+'.png')
def prop(n,F,x,y,fps=1.,dur=None):
    h,w=F[0][1].shape; assert w%2==0 and h%2==0,(n,w,h)
    for i,(c,m) in enumerate(F): save(f'{n}_{i}',np.broadcast_to(c,(h,w,3)),m)
    anims[n]=(fps,[(f'{n}_{i}',(dur or [1]*len(F))[i]) for i in range(len(F))]); objs.append(dict(kind=0,animation=n,position=(OX+(x+w/2)*3,(y+h/2)*3)))
def strip(n,c,m,y0,v,add=False):
    ys=np.nonzero(m.any(1))[0]; a0,b0=int(ys[0]),int(ys[-1])+1
    if (b0-a0)%2: m=np.vstack([m,np.zeros((1,m.shape[1]),bool)]); b0+=1; c=np.vstack([c,c[-1:]]) if np.ndim(c)==3 else c
    P_=m.shape[1]; assert P_%2==0; k=math.ceil(W/P_)+1; save(n,np.broadcast_to(c,m.shape+(3,))[a0:b0],m[a0:b0]); anims[n]=(1.,[(n,1)]); lo=OX-P_*1.5; r=(OX%3); r=r-3 if r==2 else r
    for j in range(k): objs.append(dict(kind=1,animation=n,position=(lo+(P_/2+j*P_)*3,(y0+(a0+b0)/2)*3),speed=v*3.,parallax=1.0,wrap_min_x=lo,wrap_max_x=lo+k*P_*3,offset=(r/3,0.0),**(dict(blend_add=True) if add else {})))
# ---- 깃발
red=(a[...,0]>55)&(a[...,1]<a[...,0]*.36)&(a[...,2]<a[...,0]*.42)
BOX=[(96,125,97,157),(240,257,56,97),(413,441,38,104),(603,639,55,137)]
def pick(b):
    m=np.zeros((H,W),bool); q=(slice(b[2],b[3]),slice(b[0],b[1])); r_=red[q]; l,n=N.label(r_,E8); z=N.sum(r_,l,range(1,n+1)); r_=l==1+int(np.argmax(z)); d=N.binary_dilation(r_,E8)&(a[q].sum(2)<=74); m[q]=r_|d|N.binary_closing(r_,E8); return m
FL=[pick(b) for b in BOX]
# ---- 덤불 가지(갈색)·풀
brown=(a[...,0]-a[...,2]>9)&(a[...,1]>a[...,0]*.60)
BU=[(0,46,150,190),(80,158,148,190),(195,262,108,146),(302,350,110,143),(409,452,112,140),(482,562,113,148),(598,668,126,188),(736,768,158,192)]
def twig(b_):
    m=np.zeros((H,W),bool); q=(slice(b_[2],b_[3]),slice(b_[0],b_[1])); r_=brown[q]; l,n=N.label(r_,E8); z=N.sum(r_,l,range(1,n+1)); m[q]=np.isin(l,1+np.nonzero(z>=5)[0]); return m
BS=[twig(b_) for b_ in BU]
GB=[(0,44,203,236),(44,100,214,236),(100,176,205,234),(235,290,143,155),(425,512,145,154),(664,718,206,236),(748,768,222,240)]
lumi=a.sum(2); loc=N.uniform_filter(lumi.astype(float),13)
def tuft(b_):
    m=np.zeros((H,W),bool); q=(slice(b_[2],b_[3]),slice(b_[0],b_[1])); r_=(brown&(lumi>loc+14)&(lumi>150))[q]; l,n=N.label(r_,E8); z=N.sum(r_,l,range(1,n+1)); hs=[s_[0].stop-s_[0].start for s_ in N.find_objects(l)]; m[q]=np.isin(l,1+np.nonzero((z>=4)&(np.array(hs)>=3))[0]); return m
TF=[tuft(b_) for b_ in GB]
bx=lambda b_:(xx>=b_[0]-2)&(xx<b_[1]+2)&(yy>=b_[2])&(yy<b_[3]+2)
FE=[(N.binary_dilation(m,E8,2)|(bx(b_)&(a.sum(2)<=74)))&(yy>np.nonzero(m.any(1))[0].min()+12)&~NT for m,b_ in zip(FL,BOX)]      # 깃발 테두리 찌꺼기까지 지움
MV=np.any(FL+BS+TF+FE,0); i=N.distance_transform_edt(MV,return_distances=False,return_indices=True); base=a[tuple(i)]; FARB=FAR[tuple(i)]
assert not MV[240:].any(); prop('patch',[(base[:240],MV[:240])],0,0)
# ---- 숲 사이 안개(가산), 앞 나무 뒤
def noise(P_,h,sx,sy,seed):
    q=np.random.default_rng(seed).random((h,P_)); q=N.gaussian_filter1d(N.gaussian_filter1d(q,sx,axis=1,mode='wrap'),sy,axis=0,mode='nearest'); q-=q.min(); return q/q.max()
Y=np.arange(HB)[:,None]
def bank(P_,h,sx,sy,seed,y0,sl,th,c):                          # 뭉게구름 꼴 안개: 큰 덩어리 + 잔 덩어리, 농도 두 단계(안쪽이 진함)
    q=noise(P_,h,sx,sy,seed)*.72+noise(P_,h,sx*.38,sy*.5,seed+100)*.28-np.abs(np.arange(h)[:,None]-y0)*sl; e_=np.arange(h)[:,None]; q=q-.6*np.exp(-e_/5.)*(y0>25)-.6*np.exp(-(h-1-e_)/5.)
    q=np.tile(q,(1,3)); m=N.binary_opening(q>th,E8); l,n=N.label(m,E8); z=N.sum(m,l,range(1,n+1)); m&=np.isin(l,1+np.nonzero(z>=40)[0]); d=m&(q>th+.07); m,d=m[:,P_:2*P_],d[:,P_:2*P_]; o=np.zeros((h,P_,3),int); o[m]=c; o[d]=np.array(c)*2-2; return o,m
strip('cloud',*bank(460,HB,20,5,3,18,.010,.42,(9,4,5)),0,-6,True)
strip('mist_a',*bank(420,HB,15,6,13,92,.0055,.40,(11,5,6)),0,7,True); strip('mist_b',*bank(320,HB,11,5,8,138,.0060,.38,(12,6,7)),0,-12,True); strip('mist_c',*bank(520,HB,18,6,5,160,.0050,.40,(10,5,6)),0,17,True)
prop('near',[(base[:HB],~FARB[:HB])],0,0)
# ---- 땅을 기는 안개(가산): 절벽 밑과 길. 맨 앞 층
def rng(m,px=5,py=2):
    ys,xs=np.nonzero(m); x0,x1,y0,y1=max(0,xs.min()-px),min(W,xs.max()+1+px),max(0,ys.min()-py),min(H,ys.max()+1+py); x1-=(x1-x0)%2; y1-=(y1-y0)%2; return int(x0),int(x1),int(y0),int(y1)
def sway(nm,m,A_,k,fps,ph,T_,px=5,flag=False):
    x0,x1,y0,y1=rng(m,px); ys=np.nonzero(m.any(1))[0]; top,hh=ys.min(),max(1,np.ptp(ys)); F=[]
    for i_ in range(T_):
        t=2*math.pi*i_/T_; o=np.zeros((H,W,3),int); mm=np.zeros((H,W),bool)
        for y in ys:
            c=np.nonzero(m[y])[0]
            if flag: f_=(y-top)/hh; d=int(math.floor((A_*f_**1.2*math.sin(2*t-f_*2.2+ph)+f_)*(1+.5*math.sin(t+ph))+.5)); q=np.clip(c+d,0,W-1)
            else: f_=(ys.max()-y)/hh; q=np.clip(c+np.floor(A_*f_*(.35+np.sin(2*t-c*k+ph)*.65)*(1+.45*math.sin(t+ph))+.5).astype(int),0,W-1)
            o[y,q]=a[y,c]; mm[y,q]=1
        F.append((o[y0:y1,x0:x1],mm[y0:y1,x0:x1]))
    prop(nm,F,x0,y0,fps)
for n,m in enumerate(FL): sway(f'flag{n}',m,(3.0,1.7,2.8,3.4)[n],0,6.5,n*1.7,24,7,True)
for n,m in enumerate(BS):
    if m.any(): sway(f'bush{n}',m,2.4,.03,6.,n*.9,20)
for n,m in enumerate(TF):
    if m.any(): sway(f'grass{n}',m,2.0 if n not in(3,4) else 1.3,.07,7.,n*1.1,16,4)
# ---- 덤불 속 눈
for n,(x,y) in enumerate(((22,186),(140,184),(640,180),(330,137))):
    e=np.zeros((4,8,3),int); [e.__setitem__((1,c),v) for c,v in((1,(214,60,40)),(2,(120,22,26)),(5,(120,22,26)),(6,(214,60,40)))]; on=(e,e.sum(2)>0); off=(e,np.zeros((4,8),bool)); prop(f'eye{n}',[off,on,off,on,off],x,y,1.,[3.1+n*1.3,2.2,.12,1.6,2.+n*.7])
strip('low_a',*bank(480,160,17,5,21,78,.0085,.39,(12,8,8)),145,-10,True); strip('low_b',*bank(360,160,13,4.5,34,96,.0085,.39,(12,8,8)),145,14,True); strip('low_c',*bank(560,160,19,5,55,126,.0095,.39,(9,6,6)),145,-20,True)
objs.append(dict(kind=2,vfx=1,animation='bat_fly',y_min=130.0,y_max=420.0,fly_speed=150.0,interval_min=5.0,interval_max=11.0,flock_max=5,max_alive=8))
# ---- 파일
fr=sorted({f for _,l_ in anims.values() for f,_ in l_}); idx={f:i+1 for i,f in enumerate(fr)}
o=['[gd_resource type="SpriteFrames" load_steps=%d format=3]\n'%(len(fr)+1)]+['[ext_resource type="Texture2D" path="res://%s%s.png" id="%d"]'%(D,f,idx[f]) for f in fr]+['\n[resource]\nanimations = ['+', '.join('{\n"frames": [%s],\n"loop": true,\n"name": &"%s",\n"speed": %s\n}'%(', '.join('{\n"duration": %s,\n"texture": ExtResource("%d")\n}'%(float(d),idx[f]) for f,d in l_),n,float(s)) for n,(s,l_) in anims.items())+']\n']
open(R+D+'ridge_frames.tres','w',newline='\n').write('\n'.join(o))
s=open('base.tres',encoding='utf8').read(); s=s.replace('[sub_resource','[ext_resource type="SpriteFrames" path="res://%sridge_frames.tres" id="ridge"]\n\n[sub_resource'%D,1)
val=lambda v:'Vector2(%s, %s)'%v if isinstance(v,tuple) else '&"%s"'%v if isinstance(v,str) else str(v).lower() if isinstance(v,bool) else str(v)
sub=['[sub_resource type="Resource" id="ridge_%d"]\nscript = ExtResource("2")\nframes = ExtResource("%s")\nscale = 3.0\nz_index = %d\nactive_x_min = %d.0\nactive_x_max = %d.0\n'%(i,'3' if d.pop('vfx',0) else 'ridge',-6 if d['kind']==2 else -10,OX,X1)+''.join('%s = %s\n'%(k,val(v)) for k,v in d.items()) for i,d in enumerate(objs)]
s=s.replace('[resource]\n','\n'.join(sub)+'\n[resource]\n',1); m=re.search(r'(objects = Array\[ExtResource\("2"\)\]\(\[)',s); s=s[:m.end()]+', '.join('SubResource("ridge_%d")'%i for i in range(len(objs)))+', '+s[m.end():]
n=len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1; s=re.sub(r'load_steps=\d+','load_steps=%d'%n,s,1); open(R+'art/lighting/stage2_background_objects.tres','w',encoding='utf8',newline='\n').write(s)

print('오브젝트',len(objs),'그림',len(fr),'%.1f MB'%(sum(np.prod(Image.open(R+D+f+'.png').size)*4 for f in fr)/1e6),[[int(m.sum()) for m in q] for q in(FL,BS,TF)])
v=(a*2).clip(0,255); v[np.any(FL,0)]=(255,0,255); v[np.any(BS,0)]=(0,255,255); v[np.any(TF,0)]=(255,255,0); Image.fromarray(v.astype(np.uint8)).resize((1536,658),0).save('m.png')
