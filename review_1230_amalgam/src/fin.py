import sys; sys.path.insert(0,'C:/temp/ama')
import sys,os,json,shutil; sys.path.insert(0,'C:/temp/ek2')
from rev import *
import numpy as np
from scipy import ndimage as nd
A=tres('art_preview/amalgam_frames.tres')
pal=np.array(sorted({c[:3] for n in('idle','move','attack','slam','hurt') for f,_ in A[n] for c in f.get_flattened_data() if c[3]}))
def lab(a):
    a=np.asarray(a,float)/255; a=np.where(a>.04045,((a+.055)/1.055)**2.4,a/12.92)@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/[.9505,1,1.089]
    f=np.where(a>.008856,np.cbrt(a),7.787*a+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
BOT=149; PL=lab(pal); OUT=(14,2,12)
idle0=np.array(A['idle'][0][0]); m0=idle0[...,3]>0; e0=m0&~nd.binary_erosion(m0); cs,ct=np.unique(idle0[e0][:,:3],axis=0,return_counts=True); OUT=tuple(int(v) for v in cs[ct.argmax()]); print('색',len(pal),'외곽선',OUT)
def dark(a): m=a[...,3]>0; e=m&~nd.binary_erosion(m); return round(float((a[e][:,:3].max(1)<60).mean()),2)
def r(i,src='raw1'):
    a=np.array(Image.open(f'{src}/f{i:02d}.png').convert('RGBA')); m=a[...,3]>=128; L,n=nd.label(m,np.ones((3,3))); s=nd.sum(m,L,range(1,n+1)); m=np.isin(L,[k+1 for k,v in enumerate(s) if v>=60])
    d=((lab(a[...,:3])[...,None,:]-PL)**2).sum(-1); o=np.zeros_like(a); o[m,:3]=pal[d.argmin(-1)][m]; o[m,3]=255
    b=np.nonzero(m.any(1))[0].max(); o=np.roll(o,min(0,BOT-b),0); m=o[...,3]>0; v=o[...,:3].max(-1); bd=m&~nd.binary_erosion(m,border_value=1)
    b0=dark(o); o[bd&(v>=60)&(v<105)]=(*OUT,255); lt=m&(v>=105); L,n=nd.label(lt,np.ones((3,3))); s=nd.sum(lt,L,range(1,n+1)); lone=np.isin(L,[k+1 for k,q in enumerate(s) if q<=3])&bd; o[lone]=(*OUT,255); lt&=~lone; ad=nd.binary_dilation(lt)&~m; ad[BOT+1:]=False; L,n=nd.label(ad,np.ones((3,3))); s=nd.sum(ad,L,range(1,n+1)); o[np.isin(L,[k+1 for k,q in enumerate(s) if q>=4])]=(*OUT,255)
    print(i,'짙은 가장자리',b0,'→',dark(o),end=' | '); return Image.fromarray(o)
def lean(im,q):   # 대기 장을 발 기준으로 뒤로 젖힘(날개·도끼까지 대기 픽셀 그대로)
    a=np.array(im); m=a[...,3]>0; L,n=nd.label(m,np.ones((3,3))); z=nd.sum(m,L,range(1,n+1)); a[L!=z.argmax()+1]=0; o=np.zeros_like(a)
    for y in range(a.shape[0]): o[y]=np.roll(a[y],-round(q*(min(1,max(0,(148-y)/80)))**.9),0)
    return Image.fromarray(o)
a_=[r(i,'rawA') for i in range(14)]; b_=[r(i,'rawB') for i in range(15)]; c_=[r(i,'rawC') for i in range(6)]
from touch import fix
d_=[fix(i,r(i,'rawD')) for i in range(5)]; c4=fix(5,c_[4])
i0=A['idle'][0][0]; back=lean(i0,3); sl=A['slam']
N=dict(move=[(a_[i],143) for i in range(8)],attack=[(b_[0],100),(b_[1],250),(b_[2],150),(b_[3],100),(b_[4],133),(b_[8],167),(i0,100)],
 slam=sl[:6]+[(b_[7],250),(b_[8],150),(a_[9],120),(i0,100)],hurt=[(a_[8],83),(a_[9],167),(back,125)],launched=[(d_[0],100),(d_[1],400)],
 knockdown=[(d_[2],70),(d_[3],80),(d_[4],400)],wake_up=[(c4,100),(a_[12],100),(back,100)],dead=[(a_[13],200),(b_[12],300),(b_[13],130),(b_[14],1230)])
O='C:/GameDev/BeltScrollGame-art-assets/review_1230_amalgam/'; shutil.rmtree(O+'frames',ignore_errors=True)
for n,F in N.items():
    os.makedirs(O+'frames/'+n); [g.save(f'{O}frames/{n}/f{i:02d}.png') for i,(g,_) in enumerate(F)]; print(n,[g.getbbox() for g,_ in F],sum(m for _,m in F),'/',sum(m for _,m in A[n]))
json.dump({n:[m for _,m in F] for n,F in N.items()},open(O+'frames/timing.json','w'))
print('가장자리',[dark(np.array(g)) for F in N.values() for g,_ in F]); B=(24,20,176,154)
def gif2(path,seqs,k=3,dt=50):
    w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; T=max(sum(m for _,m in F) for _,F in seqs)+300; out=[]
    for t in range(0,T,dt):
        S=Image.new('RGBA',(w*len(seqs),h+16),(100,100,118,255)); d=ImageDraw.Draw(S)
        for i,(n,F) in enumerate(seqs): S.alpha_composite(at(F,t,False).crop(B).resize((w,h),0),(i*w,16)); d.text((i*w+6,3),n,fill='white')
        out.append(S.convert('RGB').quantize(96))
    out[0].save(path,save_all=True,append_images=out[1:],duration=dt,loop=0,disposal=1)

idle=A['idle']; two=lambda g:[(t,g(D)) for t,D in(('old',A),('new',N))]
gif2(O+'move_compare.gif',two(lambda D:D['move']*2)); gif2(O+'attack_compare.gif',two(lambda D:idle[:1]+D['attack']+idle[:2])); gif2(O+'slam_compare.gif',two(lambda D:idle[:1]+D['slam']+idle[:2]))
gif2(O+'hurt_compare.gif',two(lambda D:idle[:2]+D['hurt']+idle[:3])); gif2(O+'down_compare.gif',two(lambda D:D['launched']+D['knockdown']+D['wake_up']+idle)); gif2(O+'dead_compare.gif',two(lambda D:idle[:1]+D['dead']))
k=2;w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; R_=[('idle(now)',idle)]+[(n,F) for n,F in N.items()]; S=Image.new('RGBA',(10*w,len(R_)*h),(100,100,118,255)); d=ImageDraw.Draw(S)
for q,(n,F) in enumerate(R_):
    for i,(g,_) in enumerate(F): S.alpha_composite(g.crop(B).resize((w,h),0),(i*w,q*h))
    d.text((4,q*h+4),n,fill='yellow')
S.convert('RGB').save(O+'sheet.png'); S.crop((0,0,6*w,len(R_)*h)).convert('RGB').save('chk.png')
