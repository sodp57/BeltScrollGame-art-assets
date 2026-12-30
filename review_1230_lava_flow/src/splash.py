"""용암에 빠질 때 튐 3종(생성 0): lava_splash_l = 적, lava_splash = 플레이어, lava_splash_s = 떨어진 물건"""
import numpy as np,json,os
from PIL import Image
R='C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/'
PAL=np.array(Image.open(R+'tex/pal.png'))[0]
def make(name,W,H,cy,rad,hgt,n,N,ms,seed):
    """줄기 n개가 포물선으로 솟고, 뿜기가 멎으면(t>.24) 밑이 끊어져 방울로 떨어진다. 바닥은 납작한 융기 + 퍼지는 물결 조각"""
    rg=np.random.default_rng(seed); cx=W//2; d=f'{R}game/vfx/{name}'; os.makedirs(d,exist_ok=True); op=[]
    yy,xx=np.mgrid[0:H,0:W]; big=rad/27
    J=[]
    for q in range(n):
        a=(q-(n-1)/2)/max(1,(n-1)/2)+rg.uniform(-.12,.12); J.append((a,(1-.45*abs(a))*rg.uniform(.78,1.),rg.uniform(.85,1.2),rg.uniform(0,.05)))
    for k in range(N):
        g=np.zeros((H,W),int); t=(k+.6)/(N-1); D=np.full((H,W),-9.)     # D = 용암 덩어리 안쪽 깊이
        def disc(x,y,r):
            nonlocal D; D=np.maximum(D,r-np.hypot(xx-cx-x,yy-(cy-y)))
        if k<N-1:
            for a,v,w,dl in J:
                for s in np.linspace(0,.22,26):
                    e=t-dl-s                                     # 뿜은 뒤 흐른 시간
                    if e<0 or t-dl-e>.22 or (t-e)>.30: continue
                    y=v*hgt*(5.0*e-6.2*e*e)/1.008; x=a*rad*(.22+1.35*e)
                    if y<-1: continue
                    q=s/.22; r=(1.1+q*2.3)*w*(.55+.45*big)*(1-.75*max(0,t-.4)/.6)
                    if t>.42 and int(s*1000/ (34)) %2: continue         # 끊어진 방울
                    disc(x,y,max(r,.75))
            mh=(1-abs(t-.18)/.34)                                       # 바닥 융기
            if mh>0:
                rx=rad*(.45+.5*min(1,t*3)); ry=max(1.2,4.5*big*mh); D=np.maximum(D,(1-np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2))*ry*1.2)
            b=D>0; b[cy+3+int(2*big):]=False
            e=np.zeros_like(b); e[1:]|=b[:-1]; e[:-1]|=b[1:]; e[:,1:]|=b[:,:-1]; e[:,:-1]|=b[:,1:]; e&=~b; e[cy:]=False
            if t<.8: g[e]=7
            hot=1.6 if t<.35 else 2.4 if t<.6 else 9
            g[b]=14; g[b&(D>.9)]=15 if t<.6 else 14; g[b&(D>1.5)]=16 if t<.62 else 15; g[b&(D>hot+.5)]=17
            g[b&(D<=.9)&(yy>cy-2)]=13
            r=rad*(.55+.75*min(1,t*1.5))                                # 퍼지는 물결: 앞뒤 호 조각만
            if .12<t<.85:
                for x in range(-int(r),int(r)+1):
                    if abs(x)<r*.35 and t>.5: continue
                    y1=int(round(np.sqrt(max(0,1-(x/(r+.5))**2))*r*.2))
                    if (x*5+int(t*9))%11<(9 if t<.5 else 5) and g[cy+y1,cx+x]==0: g[cy+y1,cx+x]=15 if t<.45 else 14
                    if t<.5 and abs(x)>r*.75 and g[cy-y1,cx+x] in(0,7): g[cy-y1,cx+x]=14
        o=np.zeros((H,W,4),np.uint8); m=g>0; o[m,:3]=PAL[g[m]]; o[m,3]=255; Image.fromarray(o).save(f'{d}/f{k:02d}.png'); op.append(int(m.sum()))
        assert not(m[0].any() or m[:,0].any() or m[:,-1].any()),(name,k,'잘림')
    json.dump({"animation":name,"fps":round(1000/ms),"speed_fps":round(1000/ms,3),"loop":False,"durations":[1.0]*N,"duration_ms":ms*N,"frame_size":[W,H],"origin_in_frame":[cx,cy],"opaque_px":op,"scale":3,"recipe":"art-assets review_1230_lava_flow/src/splash.py","note":"falling into lava; origin = lava surface point"},open(d+'/timing.json','w'),indent=1); print(name,op)
make('lava_splash_l',104,72,60,27,42,9,14,50,3)
make('lava_splash',76,56,46,19,30,7,12,50,5)
make('lava_splash_s',40,30,23,9,14,4,9,50,8)
S=[('lava_splash_l',14),('lava_splash',12),('lava_splash_s',9)]; o=Image.new('RGB',(7*208,72*2*4+130),(180,60,16));y=0
for n,N in S:
    for k in range(N):
        i=Image.open(f'{R}game/vfx/{n}/f{k:02d}.png');w=88 if n[-1]=='l' else i.width; i=i.resize((i.width*2,i.height*2),0); o.paste(i,((k%7)*208 if n[-1]!='s' else k*84,y+(k//7)*(144 if n[-1]=='l' else 100)),i)
    y+=288 if n[-1]=='l' else 210
o.save('C:/temp/lavafx/splash.png')
