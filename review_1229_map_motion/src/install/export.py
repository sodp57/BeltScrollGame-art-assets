"""입구 시안 -> 배경 오브젝트용 그림과 목록(사본 C:/temp/bsg_map 에만). 배경 원본 그림은 그대로 두고 그 앞에 층을 쌓음"""
import os,re,math,shutil
from scene import *
R='C:/temp/bsg_map/'; D='art_preview/maps/stage2/entrance_layers/'; os.makedirs(R+D,exist_ok=True); [os.remove(R+D+f) for f in os.listdir(R+D)]
HB=140; objs=[]; anims={}; Zb=-9
def save(n,rgb,m):
    im=np.zeros(m.shape+(4,),np.uint8); im[...,:3]=np.where(m[...,None],rgb,0); im[...,3]=m*255; Image.fromarray(im).save(R+D+n+'.png')
def prop(n,frames,x,y,fps=1,dur=None):
    """frames=[(rgb,mask)], (x,y)=왼쪽 위 원본 px"""
    h,w=frames[0][1].shape
    for i,(c,m) in enumerate(frames): save(f'{n}_{i}',np.broadcast_to(c,(h,w,3)),m)
    anims[n]=(fps,[(f'{n}_{i}',(dur or [1]*len(frames))[i]) for i in range(len(frames))])
    objs.append(dict(kind=0,animation=n,position=((x+w/2)*3,(y+h/2)*3)))
def strip(n,full,colL,colR,v,phase=0):
    """full = (줄, 주기 P) 색 번호. 띠를 이어 붙여 흐르게. v = 원본 px/초(+오른쪽). phase = 0초에 띠의 0번 열이 놓이는 x"""
    P=full.shape[1]; ys=np.nonzero(full.any(1))[0]; y0=int(ys[0]); y1=int(ys[-1])+1; y0-=(y1-y0)%2; f=full[y0:y1]; assert P%2==0 and f.shape[0]==y1-y0
    for s,col,c0,c1 in(('L',colL,0,XB),('R',colR,XB,W)):
        save(f'{n}_{s}',np.array(col)[f],f>0); anims[f'{n}_{s}']=(1,[(f'{n}_{s}',1)]); k=math.ceil((c1-c0)/P)+1; lo=c0-P/2; pos=lo+((phase+P/2-lo)%P)
        for j in range(k): objs.append(dict(kind=1,animation=f'{n}_{s}',position=((pos+j*P)*3,(y0+y1)/2*3),speed=v*3.,parallax=1.0,wrap_min_x=lo*3,wrap_max_x=(lo+k*P)*3,clip_min_x=c0*3.,clip_max_x=c1*3.))
def bk(top): return ((yy>=top[None,:])&(yy<HB))[:HB].astype(int)
two=lambda a_:[(0,0,0),tuple(int(v) for v in a_)]
def cols(c): c=np.broadcast_to(c,(H,W,3)); return two(c[0,0]),two(c[0,-1])
full=np.ones((HB,W),bool); prop('sky',[(np.broadcast_to(SKY,(H,W,3))[:HB],full)],0,0)
b=(slice(0,48),slice(608,656)); F=[]
for p,h1,h2 in((0,(64,24,32),(78,27,35)),(.5,(64,24,32),(88,30,38)),(1,(72,26,34),(88,30,38)),(.5,(64,24,32),(88,30,38))):
    o=np.zeros((H,W,3),int); o[HAL]=h1; o[HAL2]=h2; o[md<14.8]=(147,37,43); F.append((o[b],(HAL|HAL2|(md<14.8))[b]))
prop('moon',F,608,0,fps=.67)
strip('cld',bk(T_CLD),*cols(CLD),-3); strip('puff',P_SKY[:HB],CC_L,CC,-6,420)
strip('fogd',bk(T_FD),*cols(FD),3.5); strip('fogm',bk(T_FM),*cols(FM),-5)
prop('far',[(solid[:HB],FAR2[:HB])],0,0)
strip('wsp',P_WSP[:HB].astype(int),*cols(FL),7); strip('wsp2',P_WS2[:HB].astype(int),*cols(FL),-10)
strip('fogl',bk(T_FL),*cols(FB_),8); strip('fogf',bk(T_F2),*cols(FL),-13)
prop('near',[(solid[:HB],NEAR2[:HB])],0,0)
F=[]
for i in range(12):
    sw=np.rint(.9*np.sin(2*math.pi*i/12-xx/13.)).astype(int); o=np.zeros((H,W,3),int); m=np.zeros((H,W),bool)
    for y in range(130,136): sr=(xx-sw)%W; k=GR[y][sr]; o[y][k]=solid[y][sr][k]; m[y]=k
    F.append((o[130:136],m[130:136]))
prop('grass',F,0,130,fps=5)
for n,(m,y0,im) in enumerate(FLAG):
    c=np.nonzero(m.any(0))[0]; x0=int(c[0])-8; x1=int(c[-1])+9; x1+=(x1-x0)%2; F=[]
    for i in range(24):
        a1=2*math.pi*i/24; o=np.zeros((H,W,3),np.uint8); mm=np.zeros((H,W),bool)
        for y in range(y0,min(H,y0+50)):
            c=np.nonzero(m[y])[0]
            if len(c): f=(y-y0)/40; g_=1+.6*math.sin(a1+n); d=int(math.floor((2.8*f**1.2*math.sin(2*a1-f*2.2+n*1.7)+f)*g_+.5)); q=np.clip(c+d,0,W-1); o[y,q]=im[y,c]; mm[y,q]=1
        F.append((o[y0:y0+50,x0:x1],mm[y0:y0+50,x0:x1]))
    prop(f'flag{n}',F,x0,y0,fps=6)
for n,(x,y,ph) in enumerate(EYES):
    e=np.zeros((2,6,3),int); e[0,[0,4]]=(200,54,50); e[0,[1,3]]=(102,21,31); on=(e,e.sum(2)>0); off=(e,np.zeros((2,6),bool)); prop(f'eye{n}',[off,on,off,on],x,y,1,[4.2+n*.7,1,.1,1.4])
# ---- 파일
fr=sorted({f for _,l in anims.values() for f,_ in l}); idx={f:i+1 for i,f in enumerate(fr)}
o=['[gd_resource type="SpriteFrames" load_steps=%d format=3]\n'%(len(fr)+1)]+['[ext_resource type="Texture2D" path="res://%s%s.png" id="%d"]'%(D,f,idx[f]) for f in fr]+['\n[resource]\nanimations = ['+', '.join('{\n"frames": [%s],\n"loop": true,\n"name": &"%s",\n"speed": %s\n}'%(', '.join('{\n"duration": %s,\n"texture": ExtResource("%d")\n}'%(float(d),idx[f]) for f,d in l),n,float(s)) for n,(s,l) in anims.items())+']\n']
open(R+D+'entrance_frames.tres','w',newline='\n').write('\n'.join(o))
T=R+'art/lighting/stage2_background_objects.tres'; B0='C:/GameDev/BeltScrollGame/art/lighting/stage2_background_objects.tres'; s=open(B0,encoding='utf8').read()
s=s.replace('[sub_resource','[ext_resource type="SpriteFrames" path="res://%sentrance_frames.tres" id="ent"]\n\n[sub_resource'%D,1); sub=[]
val=lambda v:'Vector2(%s, %s)'%v if isinstance(v,tuple) else '&"%s"'%v if isinstance(v,str) else str(v)
for i,d in enumerate(objs): sub.append('[sub_resource type="Resource" id="ent_%d"]\nscript = ExtResource("2")\nframes = ExtResource("ent")\nscale = 3.0\nz_index = %d\nactive_x_max = 2664.0\n'%(i,Zb)+''.join('%s = %s\n'%(k,val(v)) for k,v in d.items()))
s=s.replace('[resource]\n','\n'.join(sub)+'\n[resource]\n',1)
for k in('obj_25','obj_41','obj_42','obj_43'): assert 'SubResource("%s")'%k in s; s=re.sub(r'SubResource\("%s"\),? ?'%k,'',s,1)
m=re.search(r'(objects = Array\[ExtResource\("2"\)\]\(\[)',s); s=s[:m.end()]+', '.join('SubResource("ent_%d")'%i for i in range(len(objs)))+', '+s[m.end():]
n=len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1; s=re.sub(r'load_steps=\d+','load_steps=%d'%n,s,1); open(T,'w',encoding='utf8',newline='\n').write(s)
sz=sum(np.prod(Image.open(R+D+f+'.png').size)*4 for f in fr)
print('오브젝트',len(objs),'그림',len(fr),'그림 메모리 %.1f MB'%(sz/1e6))
