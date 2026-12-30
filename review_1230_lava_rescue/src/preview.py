"""떨어짐 → 잠김 → 보호막에 싸여 떠오름 → 발판으로 → 풀림. 20장/초, 게임 화면 크기(1152x648). 사용: preview.py <sky|gold>"""
import sys,os,json,glob,subprocess,numpy as np
from PIL import Image
sys.path.insert(0,'C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/src'); import lava_sim as ls
A='C:/GameDev/BeltScrollGame-art-assets/';R=A+'review_1230_lava_rescue/';S6=A+'review_1230_stage6_art/';H2='C:/GameDev/BeltScrollGame/art_preview/hero_v2/'
v=sys.argv[1]; FPS=20; op=lambda f:Image.open(f).convert('RGBA'); PAL=ls.PAL
class Fx:
    def __init__(s,d): s.f=[op(q) for q in sorted(glob.glob(d+'/f*.png'))]; j=json.load(open(d+'/timing.json')); s.o=j['origin_in_frame']; s.ms=j['duration_ms']/len(s.f); s.loop=j['loop']
    def draw(s,im,t,x,y,flip=False,clip=None):
        k=int(t*1000/s.ms+1e-6)
        if t<0 or (k>=len(s.f) and not s.loop): return
        paste(im,s.f[k%len(s.f)],x,y,s.o,flip,clip)
def paste(im,f,x,y,o,flip=False,clip=None):
    ox=o[0]
    if flip: f=f.transpose(0); ox=f.width-1-ox
    x0,y0=int(round(x))-ox,int(round(y))-o[1]
    if clip is not None:
        h=clip-y0
        if h<=0: return
        if h<f.height: f=f.crop((0,0,f.width,h))
    a,b=max(0,-x0),max(0,-y0); im.alpha_composite(f.crop((a,b,f.width,f.height)),(max(x0,0),max(y0,0))) if a<f.width and b<f.height else None
V=lambda n:Fx(f'{R}{v}/save_{n}'); fo,lo,po=[(V(n+'_back'),V(n+'_front')) for n in('form','loop','pop')]; mo=V('motes'); ri=Fx(R+'lava_rise'); sp=Fx(A+'review_1230_lava_flow/game/vfx/lava_splash_l')
idle=[op(q) for q in sorted(glob.glob(H2+'combat_idle_se/f*.png'))]; jp=[op(q) for q in sorted(glob.glob(H2+'jump_se/f*.png'))]
sky=op(S6+'native2/sky.png');cl=op(S6+'native2/clouds.png'); lv=np.array(op(S6+'native/lava.png')); mask=ls.o('lava_mask')[...,0]>0; rift=Fx(A+'review_1230_lava_flow/game/vfx/s6_sky_rift')
rocks=[(op(S6+'rocks_v2/mid_3.png'),318,243),(op(S6+'rocks_v2/mid_2.png'),566,245)]
def wave(x,k): a=2*np.pi*k/16; return np.sin(2*np.pi*x/17+a)*.6+np.sin(2*np.pi*x/29+2*a)*.5
def rim(im,f,x0,y0,k):
    a=np.array(f)[...,3]>0; p=im.load()
    for x in range(a.shape[1]):
        q=np.where(a[:,x])[0]
        if not len(q) or q[-1]<a.shape[0]*.25: continue
        w=wave(x,k); up=min(max(int(round(.9+w*1.1)),0),2); b=y0+q[-1]
        for d in range(-up,3):
            c=(16 if w>.15 else 15) if d==-up else 14 if d<2 else 12
            if 0<=x0+x<768 and b+d<329: p[x0+x,b+d]=(*map(int,PAL[c]),255)
GX,GY=404,281; LX=520; SURF=GY
T_J,T_HIT,T_GONE,T_UP,T_OUT,T_LAND,T_END=.35,.90,1.08,1.38,2.10,3.55,4.75
ez=lambda u:u*u*(3-2*u)
def state(t):                                    # 발 x,y / 그림 / 잘라 낼 높이
    if t<T_J: return GX,GY,idle[int(t*6)%4],None
    if t<T_HIT:
        u=(t-T_J)/(T_HIT-T_J); return GX+(LX-GX)*u,GY-190*u*(1-u)*(1.0 if u<.5 else 1.0),jp[1 if u<.35 else 2 if u<.6 else 3],None
    if t<T_GONE: return LX,GY+88*((t-T_HIT)/(T_GONE-T_HIT)),jp[3],SURF+2
    if t<T_UP: return LX,None,None,None
    if t<T_OUT: u=(t-T_UP)/(T_OUT-T_UP); return LX,GY+100-(100+20)*(1-(1-u)**2),jp[2] if u<.6 else jp[3],SURF+2
    if t<T_LAND: u=(t-T_OUT)/(T_LAND-T_OUT); return LX+(GX-LX)*ez(u),GY-20*(1-ez(max(0,u-.7)/.3))-9*np.sin(np.pi*u)+1.6*np.sin(t*7)*(u<.85),jp[3],None
    return GX,GY,(jp[4] if t<T_LAND+.12 else idle[int(t*6)%4]),None
def frame(t):
    im=sky.copy(); rift.draw(im,t,384,95)
    for x in(0,384): im.alpha_composite(cl,(x,20))
    i=ls.lava(t+3,mask,20.); g=lv.copy(); g[i>=0,:3]=PAL[i[i>=0]]; g[i>=0,3]=255; im.alpha_composite(Image.fromarray(g))
    for f,x,y in rocks: im.alpha_composite(f,(x,y)); rim(im,f,x,y,int(t*8)%16)
    x,y,b,c=state(t)
    if y is not None:
        if c is None and (t<T_HIT or t>=T_LAND):                      # 바닥 그림자(발판 위에서만)
            if x<470:
                p=im.load()
                for dx in range(-17,18):
                    for dy in range(-4,5):
                        if (dx/17.5)**2+(dy/4.5)**2<1: q=p[int(x)+dx+6,GY+dy+2]; p[int(x)+dx+6,GY+dy+2]=tuple(int(z*.6) for z in q[:3])+(255,)
        tf=t-T_UP-.12; on=tf>=0 and t<T_LAND; F=(fo if tf<.7 else lo)
        if on: F[0].draw(im,tf if tf<.7 else tf-.7,x,y,clip=c)
        if t>=T_LAND: po[0].draw(im,t-T_LAND,x,y)
        if T_OUT+.1<t<T_LAND-.1: mo.draw(im,t,x+12,y-35,flip=True)     # 왼쪽으로 떠가니 알갱이는 오른쪽으로
        paste(im,b,x,y,(96,148),clip=c)
        if on: F[1].draw(im,tf if tf<.7 else tf-.7,x,y,clip=c)
        if t>=T_LAND: po[1].draw(im,t-T_LAND,x,y)
    sp.draw(im,t-T_HIT+.05,LX+4,SURF); ri.draw(im,t-T_UP-.12,LX+8,SURF)
    return im.crop((262,113,646,329)).convert('RGB').resize((1152,648),0)
if __name__=='__main__':
    D=f'C:/temp/lavafx/save_{v}'; os.makedirs(D,exist_ok=True); n=int(T_END*FPS)
    for k in range(n): frame(k/FPS).save(f'{D}/{k:03d}.png')
    for a in(['-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-movflags','+faststart',f'{R}{v}.mp4'],['-filter_complex','split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none',f'{R}{v}.gif']): subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',D+'/%03d.png',*a],check=True)
    print(v,n)
