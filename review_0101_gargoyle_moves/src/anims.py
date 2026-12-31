from build import *
rng=random.Random(7)
base=load('idle',0)
A={}
def add(n,fr): A[n]=([f for f,_ in fr],[t for _,t in fr])
add('idle',[(load('idle',i),t) for i,t in zip(range(8),(170,130,130,150,170,130,130,150))])
add('move',[(load('walk',i),105) for i in range(8)])
add('attack',[(load('claw2',1),50),(load('claw2',2),40),(load('claw2',4),43),(load('claw3',2),50),(load('claw3',3),50),(load('claw3',5),90),(load('claw3',6),90),(load('claw2',7),20),(load('claw',8),100),(load('claw',9),120),(load('claw',10),100),(load('claw',11),90),(base,90)])
add('hurt',[(load('hurt',2),50),(load('hurt',4),120),(load('hurt',6),150),(base,100)])
add('launched',[(ground(load('fall',2)),100),(ground(load('fall',4)),133),(ground(load('fall',5)),267)])
lie=load('fall',12)
add('knockdown',[(ground(load('fall',8)),67),(load('fall',9),83),(lie,450)]); add('lying',[(lie,1000)])
add('wake_up',[(load('up',1),100),(load('up',2),100),(load('up',3),83),(base,67)])
TAKE=[('fly',1,60),('fly',2,70),('fly',3,70),('fly',4,80),('fly',5,120),('fly',6,50)]; AIR=[('fly',7,60),('fly',8,80),('fly',9,80),('fly',10,80),('fly',11,100),('dive',1,90),('dive',2,70)]
DIVE=[('dive',3,60),('dive',4,60),('dive',5,70),('dive',6,60)]; LAND=[('land',0,40),('land',1,50),('land',2,60),('land',3,80),('land',4,120),('land',6,80),('land',7,70)]
LP=TAKE+AIR+DIVE+LAND
add('leap',[(load(n,i),t) for n,i,t in LP]+[(base,60)])
# ---- 돌 껍질: 금과 조각
def vor(im,n,seed):
    a=np.array(im); m=a[...,3]>0; ys,xs=np.nonzero(m); r=np.random.RandomState(seed); P=[]
    for _ in range(4000):
        k=r.randint(len(ys)); p=(xs[k],ys[k])
        if all((p[0]-q[0])**2+(p[1]-q[1])**2>(m.sum()/n)*.55 for q in P): P.append(p)
        if len(P)>=n: break
    P=np.array(P); Y,X=np.mgrid[:H,:W]; X=X+r.randn(H,W)*.22; Y=Y+r.randn(H,W)*.22
    d=((X[...,None]-P[:,0])**2+(Y[...,None]-P[:,1])**2); L=np.where(m,d.argmin(-1),-1); return L,P
def crack(im,L,on,glow=False):   # on = 금이 보이는 조각
    a=np.array(im); e=np.zeros((H,W),bool)
    for dx,dy in((1,0),(0,1)):
        S=np.roll(L,(-dy,-dx),(0,1)); e|=(L>=0)&(S>=0)&(L!=S)&(np.isin(L,on)&np.isin(S,on))
    a[e,:3]=(8,9,16); return Image.fromarray(a)
def dust(im,pts):
    im=im.copy(); d=im.load()
    for x,y,s,c in pts:
        for i in range(s):
            for j in range(s):
                X,Y=int(x)+i,int(y)+j
                if 0<=X<W and 0<=Y<F: d[X,Y]=(*c,255)
    return im
G3=[(150,151,156),(108,110,116),(70,72,80)]
# 깨어남: 석상 -> 금 -> 눈빛 -> 껍질이 떨어지며 색이 돌아옴 -> 네발
stat=load('sit',4); st=gray(stat); add('statue',[(st,1000)])
L,P=vor(stat,26,3); order=sorted(range(len(P)),key=lambda k:(P[k][0]-122)**2*.6+(P[k][1]-84)**2)
def shell(cols,n,eyes): # n개 조각이 벗겨진 석상
    a=np.array(st); b=np.array(stat); q=np.isin(L,order[:n]); a[q]=b[q]; im=Image.fromarray(a)
    return crack(im,L,[k for k in order[:cols] if k not in order[:n]] )
eye=np.array(stat); red=(eye[...,3]>0)&(eye[...,0].astype(int)-eye[...,2]>25)
def eyes(im): a=np.array(im); a[red]=eye[red]; return Image.fromarray(a)
def flakes(im,t):  # t = 벗겨지기 시작한 뒤 장 수
    pts=[]; r=random.Random(5)
    for k in range(34):
        b=r.random()*4; q=order[int(b/4*len(order))]; dt=t-b
        if dt<0 or dt>5: continue
        x=P[q][0]+r.uniform(-4,4)+dt*r.uniform(-1.6,1.6); y=min(P[q][1]+dt*dt*4.2,F-2); pts.append((x,y,2 if k%3==0 else 1,G3[k%3]))
    return dust(im,pts)
aw=[(st,120),(shell(8,0,0),120),(shell(18,0,0),130),(eyes(shell(26,0,0)),260),(flakes(eyes(shell(26,7,0)),1),70),(flakes(eyes(shell(26,15,0)),2),70),(flakes(eyes(shell(26,22,0)),3),70),(flakes(stat.copy(),4),110)]
aw+=[(flakes(load('sit',3),5),80),(flakes(load('sit',2),6),80),(flakes(load('sit',1),7),80),(base,90)]
add('awaken',aw)
# 사망: 굳으며 금 -> 조각나 무너짐 -> 돌가루 더미
def crumble(src,pre,seed,n):
    out=list(pre); L,P=vor(src,n,seed); g=gray(src); K=list(range(len(P))); r=random.Random(seed)
    ordr=sorted(K,key=lambda k:-P[k][1])
    out+=[(crack(gray(src,.5),L,ordr[::2]),70),(crack(g,L,K),150)]
    ga=np.array(g); cx=np.mean([p[0] for p in P]); bits=[]
    top=min(p[1] for p in P)
    for k in K:
        ys,xs=np.nonzero(L==k)
        if not len(ys): continue
        x0,y0=xs.min(),ys.min(); pc=np.zeros((ys.max()-y0+1,xs.max()-x0+1,4),'uint8'); pc[ys-y0,xs-x0]=ga[ys,xs]
        lum=pc[pc[...,3]>0][:,:3].mean()
        if lum<62: pc[pc[...,3]>0,:3]=np.clip(pc[pc[...,3]>0][:,:3]*.5+[44,45,50],0,255).astype('uint8')
        e=nd.binary_erosion(pc[...,3]>0); q=(pc[...,3]>0)&~e; pc[q,:3]=(pc[q,:3]*.55).astype('uint8')
        bits.append(dict(im=Image.fromarray(pc),x=x0,y=y0,d=(P[k][1]-top)/(F-top+1),vx=-(P[k][0]-cx)*.045+r.uniform(-.7,.7),r=r.choice((0,0,180)),rest=r.uniform(0,1)))
    dustp=[(r.uniform(cx-34,cx+34),r.uniform(top,F),r.uniform(-1.5,1.5),r.uniform(0,4),1 if k%4 else 2,G3[k%3]) for k in range(110)]
    T=[50,50,50,55,60,65,75,90,110,600]
    # 더미 높이: 가운데가 높게 쌓임
    for f in range(len(T)):
        S=Image.new('RGBA',(W,H)); t=f+1
        for b in sorted(bits,key=lambda b:b['d']):
            start=(1-b['d'])*1.6   # 아래부터 부서지고 위가 따라 내려앉음
            dt=max(0,t-start); im=b['im']; w,h=im.size
            x=b['x']+b['vx']*min(dt,4.5); pile=max(0,1-abs(x+w/2-cx)/34)*20*b['rest']
            fl=F-pile-h*(.72 if t>5 else 1); y=min(b['y']+dt*dt*2.6,fl)
            hit=y>=fl-.01
            if hit and b['r']: im=im.rotate(b['r'],expand=True)
            if hit and t>=5:   # 부서져 작아짐(정수 배치, 가장자리부터 깎임)
                a=np.array(im); m=a[...,3]>0
                if t>=8 and b['rest']<.5: m2=nd.binary_erosion(m); 
                else: m2=m
                if m2.sum()>=4: a[~m2]=0; e=m2&~nd.binary_erosion(m2); a[e,:3]=(a[e,:3]*.7).astype('uint8'); im=Image.fromarray(a)
            if t>=6: y=y+(t-5)*2.2*(.5+b['rest'])   # 가루 속으로 가라앉음
            if int(y)>=F: continue
            S.alpha_composite(im.crop((0,0,im.width,min(im.height,F-int(y)))) if y+im.height>F else im,(max(0,min(W-im.width,int(round(x)))),max(0,int(round(y)))))
        pts=[]
        for x,y,vx,s,z,c in dustp:
            dt=t-s
            if dt<0: continue
            yy=y+dt*dt*1.8
            if yy>=F-z: yy=F-z-(0 if abs(x-cx)>30 else r.randint(0,1))
            pts.append((x+vx*min(dt,5),yy,z,c))
        if t>=4:   # 쌓이는 돌가루
            pr=min(1,(t-3)/6); rr=random.Random(99); z=np.array(S)
            for xx in range(int(cx-44),int(cx+45)):
                u=(xx-cx)/44; hh=(1-u*u)*9*pr+rr.uniform(-1.2,1.2)
                for yy in range(int(round(F-hh)),F):
                    v=random.Random((xx//2+(yy//2%2))*977+yy//2).random()*.8+rr.random()*.2; lv=(F-yy)/max(hh,1); c=G3[0] if v<.16+.25*(lv>.75) else G3[1] if v<.62 else G3[2] if v<.93 else (34,35,42)
                    if 0<=xx<W: z[yy,xx]=(*c,255)
            S=Image.fromarray(z)
        out.append((dust(S,pts),T[f]))
    return out
add('dead',crumble(load('hurt',4),[(load('hurt',2),50),(load('hurt',4),80)],11,30))
add('dead_down',crumble(lie,[(lie,60)],12,26))
if __name__=='__main__':
    shutil.rmtree('frames',ignore_errors=True); tm={}
    for n,(fr,ms) in A.items():
        os.makedirs('frames/'+n)
        for i,f in enumerate(fr):
            f.save(f'frames/{n}/f{i:02d}.png'); b=f.getbbox()
            if b[0]<=0 or b[2]>=W or b[1]<=0 or b[3]>=H: print('가장자리',n,i,b)
        tm[n]={'ms':ms}; print(n,len(ms),sum(ms),'바닥',sorted({f.getbbox()[3] for f in fr}))
    json.dump(tm,open('frames/timing.json','w'))
    rows=[(n,s) for n in A for s in range(0,len(A[n][0]),8)]; S=Image.new('RGB',(8*W*2,len(rows)*H*2),(92,92,108)); d=ImageDraw.Draw(S)
    for r_,(n,s) in enumerate(rows):
        for i in range(s,min(s+8,len(A[n][0]))): g=A[n][0][i].resize((W*2,H*2),0); S.paste(g,((i-s)*W*2,r_*H*2),g); d.text(((i-s)*W*2+4,r_*H*2+4),f'{n}{i} {A[n][1][i]}',fill='yellow')
    S.save('sheet.png'); print(S.size,rows)
