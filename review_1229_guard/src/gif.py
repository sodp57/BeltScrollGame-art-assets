import guard as G,cand,json,glob,sys
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units');import gifpal
FX='C:/GameDev/BeltScrollGame-art-assets/review_1229_fx_picks/guard/fx/'
FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15)
BG=Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA').crop((100,100,230,230))
FXAT=(19,-62); S=3
fx=lambda n:[Image.open(f).convert('RGBA') for f in sorted(glob.glob(FX+n+'/f*.png'))]
GS=sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/vfx/guard_spark/*.png'))
KINDS={'light':('guard_slash_s',77),'heavy':('guard_blunt_l',210)}
CAP=dict(idle='대기',raise_='올리기',hold='버티기',light='약하게 막음',heavy='세게 막음',lower='내리기')
SEQ=[('idle',400),('raise_',0),('hold',800),('light',0),('hold',400),('light',0),('hold',500),('heavy',0),('hold',700),('lower',0),('idle',300)]
def idle(w,i): m=cand.body('combat_idle',i).copy();m.alpha_composite(cand.wl('idle',i,w));return m
def oldg(w,i): m=cand.body('guard',i).copy();m.alpha_composite(cand.wl('guard',i,w));return m
def line(new,w):
    """(그림, 이름, 때림에서 지난 ms, 종류)를 20ms마다"""
    out=[];hit=None;push=0.;v=0.
    C={(k,i):G.frame(r,w) for k,R in G.MV.items() for i,r in enumerate(R)};ID=[idle(w,i) for i in range(4)];OG=[oldg(w,i) for i in range(3)]
    og=0
    for k,ms in SEQ:
        R=G.MV.get(k);tot=ms or sum(r[4] for r in R)
        if k in KINDS: hit=[len(out)*20,k,push/3];FI=-1;D0=G.MV[k][0][2];v=KINDS[k][1]
        for t in range(0,tot,20):
            push+=v*.02;v=max(0,v-900*.02)
            if k=='idle': m=ID[t//200%4];og=0
            elif new:
                u=t%sum(r[4] for r in R);i=0
                while u>=R[i][4]:u-=R[i][4];i+=1
                m=C[k,i]
            else:
                if k=='lower': m=ID[t//200%4]
                else: m=OG[min(2,int(og*12/1000))];og+=20
            now=len(out)*20
            if hit and new:                                   # 이펙트 처음 3장(33ms씩)은 몸을 따라가고 그 뒤 제자리
                q=(now-hit[0])//33
                if q<3 and q!=FI: FI=q;hit[2]=push/3-((R[i][2]-D0) if k==hit[1] else 0)
            out.append((m,CAP[k] if new or k!='lower' else '바로 대기',(now-hit[0],hit[1],hit[2]) if hit else None,push/3))
    return out
def draw(e,new):
    m,cap,hit,push=e;c=BG.copy();x=66-round(push);d=ImageDraw.Draw(c);d.ellipse((x-22,113,x+22,122),fill=(12,10,18,255))
    c.alpha_composite(m.crop((96-x if x<96 else 0,31,192,160)),(0,0)) if x<=96 else None
    if hit:
        u,k,p0=hit;x=66-round(p0);A=fx(KINDS[k][0]) if new else [Image.open(f).convert('RGBA') for f in OS]
        i=u//33
        if i<len(A): a=A[i];p=(x+FXAT[0],118+FXAT[1]-1) if new else (x+10,118-39);c.alpha_composite(a,(max(0,p[0]-a.width//2),max(0,p[1]-a.height//2)))
    return c.convert('RGB').resize((130*S,130*S),0)
OS=[f for f in GS if f.endswith('.png')]
def make(cols,name,slow=1):
    Ls=[line(n,w) for _,n,w in cols];F=[];D=[];last=None
    for t in range(len(Ls[0])):
        I=Image.new('RGB',(len(cols)*(130*S+6),130*S+28),(18,18,24));d=ImageDraw.Draw(I)
        for j,((ti,n,w),L) in enumerate(zip(cols,Ls)): I.paste(draw(L[t],n),(j*(130*S+6),28));d.text((j*(130*S+6)+6,4),f'{ti} · {L[t][1]}',font=FT,fill=(255,232,130))
        b=I.tobytes()
        if b==last: D[-1]+=20*slow
        else: F.append(I);D.append(20*slow);last=b
    gifpal.save(F,D,name);print(name,len(F),sum(D),gifpal.err(F,name));return F
if __name__=='__main__':
    print(len(OS),Image.open(OS[0]).size)
    a=make([('지금',False,'long_c1'),('시안',True,'long_c1')],'1_before_after.gif')
    P=Image.new('RGB',(4*a[0].width//2,3*a[0].height//2))
    print(len(a))
    for n,i in enumerate([12,13,14,15,16,17,27,28,29,30,32,34]):P.paste(a[i].resize((a[0].width//2,a[0].height//2)),(n%4*a[0].width//2,n//4*a[0].height//2))
    P.save('chk.png')
    make([('지금',False,'long_c1'),('시안',True,'long_c1')],'2_slow_x3.gif',3)
    make([('한손/양손검',True,'long_c1'),('도끼',True,'axe_a1'),('짧은 검',True,'short_a1')],'3_weapons.gif')
    n=[k for k in G.MV]
    Q=Image.new('RGB',(17*172,3*(118*2)+22),(90,110,90));d=ImageDraw.Draw(Q)
    for y,w in enumerate(G.W):
        x=0
        for k,R in G.MV.items():
            for i,r in enumerate(R):
                m=G.frame(r,w);c=Image.new('RGBA',m.size,(90,110,90,255));c.alpha_composite(m)
                p=(96+FXAT[0],148+FXAT[1]);ct=G.contact(r)
                if y==0: c.putpixel((int(ct[0]+96),int(ct[1]+148)),(255,40,40,255));c.putpixel(p,(255,255,0,255))
                Q.paste(c.crop((64,42,150,160)).resize((172,236),0).convert('RGB'),(x*172,22+y*236))
                if y==0:d.text((x*172+3,2),f'{CAP[k]}{i} {r[4]}',font=FT,fill='white')
                x+=1
    Q.save('4_frames.png')
