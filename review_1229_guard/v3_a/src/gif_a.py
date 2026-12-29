import guard_a as G,cand,glob,sys,os,foes,re
from PIL import Image,ImageDraw,ImageFont,ImageOps
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units');import gifpal
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_guard/v3_a/'
FX='C:/GameDev/BeltScrollGame-art-assets/review_1229_fx_picks/guard/fx/'
FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15); PW,PH,S=200,118,2
BG=Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA').crop((90,112,90+PW,112+PH)); GY=105
fx=lambda n:[Image.open(f).convert('RGBA') for f in sorted(glob.glob(FX+n+'/f*.png'))]
KINDS={'light':('guard_slash_s',77),'heavy':('guard_blunt_l',210)}; FXI={k:fx(v[0]) for k,v in KINDS.items()}
GS=[Image.open(f).convert('RGBA') for f in sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/vfx/guard_spark/*.png'))]
CAP=dict(idle='대기',raise_='올리기',hold='버티기',light='약하게 막음',heavy='강하게 막음',lower='내리기')
FULL=[('idle',400),('raise_',0),('hold',800),('light',0),('hold',400),('light',0),('hold',500),('heavy',0),('hold',700),('lower',0),('idle',300)]
def hit1(k,wind): return [('idle',300),('raise_',0),('hold',max(400,int(wind*1000)-150)//20*20),(k,0),('hold',800),('lower',0),('idle',400)]
def idle(w,i): m=cand.body('combat_idle',i).copy();m.alpha_composite(cand.wl('idle',i,w));return m
def oldg(w,i): m=cand.body('guard',i).copy();m.alpha_composite(cand.wl('guard',i,w));return m
def line(new,w,seq):
    out=[];hit=None;push=0.;v=0.;og=0;hits=[]
    C={(k,i):G.frame(r,w) for k,R in G.MV.items() for i,r in enumerate(R)};ID=[idle(w,i) for i in range(4)];OG=[oldg(w,i) for i in range(3)]
    for k,ms in seq:
        R=G.MV.get(k);tot=ms or sum(r[4] for r in R)
        if k in KINDS: hit=[len(out)*20,k,push/3];hits.append(hit[0]);FI=-1;D0=R[0][2];v=KINDS[k][1]
        for t in range(0,tot,20):
            push+=v*.02;v=max(0,v-900*.02);now=len(out)*20
            if k=='idle': m=ID[t//200%4];og=0
            elif new:
                u=t%sum(r[4] for r in R);i=0
                while u>=R[i][4]:u-=R[i][4];i+=1
                m=C[k,i]
                if hit:
                    q=(now-hit[0])//33
                    if q<3 and q!=FI: FI=q;hit[2]=push/3-((R[i][2]-D0) if k==hit[1] else 0)
            elif k=='lower': m=ID[t//200%4]
            else: m=OG[min(2,int(og*12/1000))];og+=20
            out.append((m,CAP[k] if new or k!='lower' else '바로 대기',(now-hit[0],hit[1],hit[2]) if hit else None,push/3))
    return out,hits
class Foe:
    def __init__(s,n):
        a,w,*_,nm=foes.F[n]; s.k=3.5/3 if n=='brute' else 1; s.w=w; s.nm=nm; L=lambda q:[(s.ld(p),d) for p,d in foes.frames(f'art_preview/{n}_frames.tres',q)]; s.at=L(a); s.id=L('idle'); s.im=s.ld(foes.impact(n,a,w)[1])
    def ld(s,p):
        f=ImageOps.mirror(Image.open(foes.R+p).convert('RGBA')); return f.resize((round(f.width*s.k),round(f.height*s.k)),0) if s.k!=1 else f
    def get(s,t,h):
        u=(t-h)/1000+s.w; T=sum(d for _,d in s.at); A=s.at if 0<=u<T else s.id
        if A is s.id: u=(t/1000)%sum(d for _,d in A)
        for f,d in A:
            if u<d: return f
            u-=d
        return A[-1][0]
def put(c,a,x,y):
    sx,sy=max(0,-x),max(0,-y)
    if sx<a.width and sy<a.height and x<c.width and y<c.height: c.alpha_composite(a.crop((sx,sy,a.width,a.height)),(max(0,x),max(0,y)))
def panel(L,H,new,foe,fxoff,t,flip,X0):
    m,cap,hit,push=L[t]; c=(ImageOps.mirror(BG) if flip else BG).copy(); d=ImageDraw.Draw(c); x=X0-round(push)
    if foe:
        d.ellipse((foe.X-24,GY-6,foe.X+24,GY+5),fill=(12,10,18,255)); f=foe.get(t*20,H[0]); put(c,f,foe.X-f.width//2,GY-round(148*foe.k))
    d.ellipse((x-22,GY-5,x+22,GY+4),fill=(12,10,18,255)); put(c,m,x-96,GY-148)
    if hit:
        u,k,p0=hit; x=X0-round(p0); A=FXI[k] if new else GS; i=u//33
        if i<len(A): p=fxoff[k] if new else (10,-39); put(c,A[i],round(x+p[0]-A[i].width/2),round(GY+p[1]-A[i].height/2))
    return (ImageOps.mirror(c) if flip else c).convert('RGB').resize((PW*S,PH*S),0)
def make(job):
    name,cells,cols,slows=job; P=[]
    for ti,new,w,fo,k,flip in cells:
        foe=Foe(fo) if fo else None; L,H=line(new,w,hit1(k,foe.w) if foe else FULL); off={q:G.contact(G.MV[q][0]) for q in KINDS}; off={q:(v[0],v[1]) for q,v in off.items()}
        X0=60 if foe else 76
        if foe:   # 게임이 공격을 시작하는 거리
            foe.X=X0+dict(skeleton=63,wolf=60,brute=80)[fo]   # 스탯 attack_range/3 = 공격을 시작하는 가장 먼 거리
        P.append((ti,L,H,new,foe,off,flip,X0))
    N=max(len(p[1]) for p in P); rows=-(-len(P)//cols); cw,ch=PW*S+6,PH*S+26; F=[];D=[];last=None
    for t in range(N):
        I=Image.new('RGB',(cols*cw-6,rows*ch),(18,18,24)); d=ImageDraw.Draw(I)
        for j,(ti,L,H,new,foe,off,flip,X0) in enumerate(P):
            q=min(t,len(L)-1); x,y=j%cols*cw,j//cols*ch; I.paste(panel(L,H,new,foe,off,q,flip,X0),(x,y+26)); d.text((x+5,y+3),f'{ti} · {L[q][1]}',font=FT,fill=(255,232,130))
        b=I.tobytes()
        if b==last: D[-1]+=20
        else: F.append(I);D.append(20);last=b
    for s in slows:
        n=O+name+('' if s==1 else '_half')+'.gif'; gifpal.save(F,[v*s for v in D],n); print(os.path.basename(n),len(F),sum(D)*s,'ms',os.path.getsize(n)//1024,'KB',P[0][4].X if P[0][4] else '')
    F[min(len(F)-1,next((i for i,_ in enumerate(F) if sum(D[:i+1])>(P[0][2][0]+20)),0))].save(f'k_{name}.png')
l='long_c1'
JOBS=[('1_now_vs_new',[('지금',0,l,None,None,0),('A 시안',1,l,None,None,0)],2,(1,2)),
 ('2_weapons',[('긴 검',1,l,None,None,0),('짧은 검',1,'short_a1',None,None,0),('도끼',1,'axe_a1',None,None,0)],3,(1,2)),
 ('3_enemies',[(f'{t} ↔ {foes.F[n][-1]}',b,l,n,k,0) for t,b in(('지금',0),('A 시안',1)) for n,k in(('skeleton','light'),('wolf','light'),('brute','heavy'))],3,(1,2)),
 ('4_enemies_left',[(f'왼쪽 · {foes.F[n][-1]} · {t}',1,w,n,k,1) for n,k,w,t in(('skeleton','light',l,'긴 검'),('wolf','light','short_a1','짧은 검'),('brute','heavy','axe_a1','도끼'))],3,(1,2))]
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    with ProcessPoolExecutor(4) as p: list(p.map(make,JOBS))
    # 맞는 순간 앞뒤 장 확인용 + 17장 표
    from PIL import Image as I_
    g=I_.open(O+'3_enemies.gif'); w,h=g.size; T=0; R=[]; 
    for i in range(g.n_frames):
        g.seek(i); R.append((T,g.convert('RGB').copy())); T+=g.info['duration']
    at=lambda t:[r for r in R if r[0]<=t][-1][1]
    cw=PW*S+6; ch=PH*S+26; o=I_.new('RGB',(6*cw//2,6*ch//2))
    for c,(n,k) in enumerate((('skeleton','light'),('wolf','light'),('brute','heavy'))):
        f=Foe(n); H=line(1,l,hit1(k,f.w))[1][0]
        for j,dt in enumerate((-60,20,80,140,240,400)):
            for r in(0,1): o.paste(at(H+dt).crop((c*cw,r*ch,c*cw+cw,r*ch+ch)).resize((cw//2,ch//2)),(j*cw//2,(c*2+r)*ch//2))
    o.save('z4.png')
    rs=[(CAP[k]+str(i+1),r) for k,R_ in G.MV.items() for i,r in enumerate(R_)]; CW=94; Q=Image.new('RGB',(9*CW*2,6*224+44),(90,110,90)); d=ImageDraw.Draw(Q)
    for n,(t,r) in enumerate(rs):
        x,p=n%9*CW*2,n//9
        for y,w in enumerate(G.W): m=G.frame(r,w); c=Image.new('RGBA',m.size,(90,110,90,255)); c.alpha_composite(m); Q.paste(c.crop((62,42,62+CW,154)).resize((CW*2,224),0).convert('RGB'),(x,p*(3*224+22)+22+y*224))
        d.text((x+3,p*(3*224+22)+2),f'{t} {r[4]}ms',font=FT,fill='yellow')
    Q.save(O+'5_frames.png')
