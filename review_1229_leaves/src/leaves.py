"""날리는 잎 시안(12/29, 생성 0). usage: python leaves.py <출력 폴더> <yard|entrance>
잎 하나 = 떨어지는 길까지 구운 반복 애니메이션. 배경 오브젝트 PROP로 그대로 놓을 수 있음(새 코드 없음). 색은 맵 그림에 있는 색만(안뜰은 초록이 없어 두 색을 새로 씀)"""
import sys,os,math,random,json
import numpy as np
from PIL import Image,ImageDraw
B='C:/GameDev/BeltScrollGame/art_preview/maps/'; A='C:/GameDev/BeltScrollGame-art-assets/review_1229_map_motion/'; FPS=12
POSE=[('..MML.','DMMMLL','.DDM..'),('...ML','.MMML','MMMM.','DD...'),('..L','.ML','MML','MM.','D..'),('.L','ML','MM','MD','D.'),('L..','LM.','LMM','.MM','..D'),('LM...','LMMM.','.MMMM','...DD'),('.LMM..','LLMMMD','..MDD.'),('LLMMMD',)]
MAP=dict(
 yard=dict(bg=B+'courtyard/courtyard_bg.png',fix=1,col=('9ab488','5e7a5c','2e393e'),wind=1,seed=4,
  # (나오는 x, y, 땅 y, 떨어지는 속도, 흘러가는 속도) 원본 px. 담쟁이 있는 자리에서 나옴
  L=[(72,44,158,17,7),(138,52,166,19,8),(8,60,172,16,9),(262,60,160,18,-3),(205,50,176,21,6),(296,36,170,18,5)]),
 entrance=dict(bg=B+'stage2/s2_entrance_corridor_bg.png',col=('d0483c','98262a','4a161c'),wind=1,seed=9,
  L=[(30,30,152,18,9),(96,20,164,20,8),(205,52,158,17,10),(300,24,170,19,9),(352,40,150,17,7),(420,26,166,21,8),(470,34,156,18,9),(560,28,168,19,8),(610,50,152,17,10),(705,30,160,20,7),(742,22,172,18,-4)]))
def pal(bg,cols):
    P=np.unique(np.array(bg).reshape(-1,3),axis=0).astype(int); o=[]
    for c in cols: v=np.array([int(c[i:i+2],16) for i in(0,2,4)]); Q=np.array([p for p in P if tuple(p) not in o]); o.append(tuple(int(q) for q in Q[(np.abs(Q-v)**2*np.array([3,4,2])).sum(1).argmin()]))
    return dict(zip('LMD',o))
def leaf(p,C):
    r=POSE[p]; im=Image.new('RGBA',(len(r[0]),len(r)))
    for y,s in enumerate(r):
        for x,c in enumerate(s):
            if c!='.': im.putpixel((x,y),(*C[c],255))
    return im
def path(q,R,wind):
    """장마다 (자세 | None, x, y, 남은 점 비율). 앞뒤 빈 시간으로 잎마다 주기가 달라 반복이 눈에 안 띔"""
    x,y,gy,v,dr=q; a=R.uniform(5,9); w=R.uniform(2.0,2.7); ph=R.random()*math.tau; g0=R.uniform(1.0,2.6); F=[None]*int(R.uniform(1,5)*FPS); t=0; d=1/FPS; rev=R.random()<.5
    x0=x
    while y<gy:
        s=math.sin(w*t+ph); c=math.cos(w*t+ph); gust=math.exp(-((t-g0)/.55)**2)
        x0+=dr*d*(1+3.2*gust); y+=v*d*(.45+1.1*c*c)*(1-.75*gust)
        k=(6 if c>0 else 0) if abs(s)<.35 else ((5 if s>0 else 1) if abs(s)<.8 else (4 if s>0 else 2))
        if gust>.45: k=(int(t*FPS)//2)%8                                          # 돌풍에는 구름
        F.append((k,round(x0+a*s-a*math.sin(ph)),round(min(y,gy)),1)); t+=d
    k,X,_,_=F[-1]; n=int(R.uniform(1.6,2.6)*FPS); sl=int(n*.6)
    for i in range(n): F.append((0 if rev else 6,X+(1 if i>sl else 0)*wind+(1 if i>sl+2 else 0)*wind,gy,1))
    X=F[-1][1]; F+=[(7,X,gy+1,1)]*2+[(7,X,gy+1,.5)]*2
    return F+[None]*int(R.uniform(3,7)*FPS)
def bake(which):
    m=MAP[which]; bg=Image.open(m['bg']).convert('RGB'); C=dict(zip('LMD',[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in m['col']])) if m.get('fix') else pal(bg,m['col']); R=random.Random(m['seed']); return bg,C,[path(q,R,m['wind']) for q in m['L']]
def draw(im,C,f,ox=0,oy=0):
    if f is None: return
    k,x,y,r=f; l=leaf(k,C)
    if r<1: [l.putpixel((i,j),(0,0,0,0)) for i in range(l.width) for j in range(l.height) if (i+j)%2]
    im.alpha_composite(l,(x-l.width//2-ox,y-l.height-oy)) if 0<=x-l.width//2-ox<=im.width-l.width and 0<=y-l.height-oy<=im.height-l.height else None
if __name__=='__main__':
    O,W=sys.argv[1].rstrip('/')+'/',sys.argv[2]; os.makedirs(O,exist_ok=True); bg,C,P=bake(W); HV='C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/'; hero=[Image.open(HV+f).convert('RGBA') for f in sorted(os.listdir(HV)) if f.endswith('.png')]
    G=Image.open(A+('courtyard/courtyard_bg.gif' if W=='yard' else 'entrance_whole_bg.gif')); BGS=[]
    for i in range(G.n_frames):
        G.seek(i); g=G.convert('RGB'); f=bg.copy(); g=g.resize((384,216),0) if W=='yard' else g; f.paste(g,(0,0)); BGS.append(f)
    vis=[sum(p[t%len(p)] is not None for p in P) for t in range(FPS*120)]; print(W,'잎',len(P),'색',C,'주기(초)',[round(len(p)/FPS,1) for p in P],'동시에 평균',round(np.mean(vis),1),'최대',max(vis))
    ink=[]; T0=FPS*20; N=FPS*12; fr=[]; hx=[190] if W=='yard' else [150,560]
    for t in range(N):
        im=BGS[int(t/FPS/.13)%len(BGS)].convert('RGBA')
        for p in P: draw(im,C,p[(T0+t)%len(p)])
        for x in hx: ImageDraw.Draw(im).ellipse((x-20,188,x+20,196),fill=(12,10,18,255)); im.alpha_composite(hero[t//2%len(hero)],(x-96,192-148))
        fr.append(im.convert('RGB'))
    if W=='yard': V=[('yard',[f.resize((768,432),0) for f in fr])]
    else: V=[('entrance_left',[f.crop((0,0,384,216)).resize((768,432),0) for f in fr]),('entrance_right',[f.crop((400,0,784,216)).resize((768,432),0) for f in fr])]
    for n,fs in V:
        Q=Image.new('RGB',(768,432*3)); [Q.paste(fs[i],(0,j*432)) for j,i in enumerate((0,N//3,2*N//3))]; Q=Q.quantize(250,dither=0); q=[f.quantize(palette=Q,dither=0) for f in fs]
        q[0].save(O+n+'.gif',save_all=True,append_images=q[1:],duration=80,loop=0); print(n,os.path.getsize(O+n+'.gif')//1024,'KB')
        S=Image.new('RGB',(768*2,432*2)); [S.paste(fs[i],(j%2*768,j//2*432)) for j,i in enumerate((10,40,75,110))]; S.save(O+f'_chk_{n}.png')
    # 길 그림: 0.33초마다
    im=bg.convert('RGBA')
    for p in P: [draw(im,C,f) for f in p[::4]]
    im.convert('RGB').resize((bg.width*2,432),0).save(O+f'_path_{W}.png')
