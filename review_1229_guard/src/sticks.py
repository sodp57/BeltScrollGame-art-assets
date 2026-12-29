"""막기 자세 A·B·C: 막대 다섯 단계 GIF + 정지 비교 + 적 공격 높이(생성 0)"""
from pose import *
import sys,json
MV='C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/move_v2'; sys.path.insert(0,MV); os.chdir(MV)
import make_kp as K
os.chdir('C:/temp/guard'); sys.path.insert(0,'C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/units'); import gifpal,foes
from PIL import ImageFont
FT=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',16); FS=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',13)
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_guard/v2_pose/'; os.makedirs(O,exist_ok=True)
at=lambda p,a,d:(p[0]+d*math.cos(math.radians(a)),p[1]-d*math.sin(math.radians(a)))
def P(ms,h,wa,far,**k):
    """far = 먼 손이 무기를 따라 놓이는 거리(- = 자루 끝 쪽, + = 날등)"""
    Q,t=K.pose(**k); f=at(h,wa,far); n=[]
    Q['nel'],Q['nha']=K.ik(Q['nsh'],h,15.8,14.8,1,'near arm',n); Q['fel'],Q['fha']=K.ik(Q['fsh'],f,13.5,12,1,'far arm',n); Q['wa']=wa; Q['h']=h; return ms,Q,t+n
I0=lambda ms:P(ms,(95,120),-11,-9)
IDF=dict(na=(83,146),fa=(106,143)); LOW=dict(pel=(1,2),lean=5,na=(82,146),fa=(110,143)); BK=dict(pel=(-5,4),lean=-3,na=(74,146),fa=(110,143)); BK2=dict(pel=(-6,5),lean=1,na=(72,146),fa=(108,143)); RC=dict(pel=(-2,3),lean=5,na=(79,146),fa=(109,143))
B1=dict(LOW,pel=(1,3))
S=dict(
 A=dict(hold=((115,113),66,-10),r=[((104,117),20,-7),((114,115),52,-10),((115,112),74,-10)],l=[((113.5,113),80,-10),((116,113),60,-10),((115,113),68,-10)],h=[((107,113),88,-10,BK),((103,115),84,-10,BK2),((104,116),76,-10,BK2),((112,115),58,-10,RC),((115,114),68,-10,LOW)],d=[((112,116),44,-10),((103,117),14,-6)]),
 B=dict(hold=((96,119),46,25),r=[((95,120),8,14),((96,120),30,22),((96,119),52,25)],l=[((95,119),54,24),((97,119),42,25),((96,119),47,25)],h=[((89,118),64,22,BK),((87,120),66,21,BK2),((88,121),60,22,BK2),((94,121),42,25,RC),((96,120),48,25,LOW)],d=[((96,120),28,20),((95,120),6,8)]),
 C=dict(hold=((112,99),-70,-8),r=[((101,112),-32,-9),((109,103),-58,-9),((112,98),-78,-8)],l=[((110.5,99),-86,-8),((113,99),-63,-8),((112,99),-72,-8)],h=[((104,99),-92,-8,BK),((100,102),-88,-8,BK2),((101,102),-80,-8,BK2),((109,101),-62,-8,RC),((112,100),-72,-8,LOW)],d=[((109,104),-52,-9),((101,113),-28,-9)]))
def seq(n):
    s=S[n]; h=s['hold']; L=dict(raise_=[P(50,*x,**LOW) for x in s['r']],hold=[P(m,(h[0][0],h[0][1]+d),h[1],h[2],**(B1 if d else LOW)) for m,d in((220,0),(180,1),(220,1),(180,0))],light=[P(m,*x,**LOW) for m,x in zip((50,50,60),s['l'])],heavy=[P(m,*x[:3],**x[3]) for m,x in zip((60,100,90,80,70),s['h'])],lower=[P(m,*x,**LOW) for m,x in zip((50,60),s['d'])]); return L
CAP=dict(raise_='올리기',hold='버티기',light='약하게 막음',heavy='세게 막음',lower='내리기',idle='대기')
# ---- 적 공격 높이(원본 px, 발 위): 몸 높이 148 x 배율 x attack_height_ratio
BAND={}
for n,(a_,w,r,off,sz,nm) in foes.F.items(): sc=3.5 if n=='brute' else 3; c=148*sc*r/3; BAND[n]=(c-sz/6,c+sz/6,nm)
BC=dict(brute=(255,140,60),skeleton=(120,230,255),wolf=(255,110,190))
STILL=[('지금',G2,(112,97),76,None),('A 허리 높이, 비스듬히',MC,(116,111),68,None),('B 날등을 받침',ID,(94,120),48,24),('C 날끝을 아래로',G2,(113,99),-70,None)]
WN=[('long_c1','긴 검'),('short_a1','짧은 검'),('axe_a1','도끼')]
def still(s,w):
    m=lay(s[1],s[2],s[3],w,False)
    if s[4]: d=min(s[4],20 if w.startswith('short') else 24); m=fistpaint(m,at(s[2],s[3],d))
    return m
def span(s,w):
    b=np.array(s[1]); a=np.array(lay(s[1],s[2],s[3],w,False)); q=(a!=b).any(-1)&(a[...,3]>0); q[:,:100]=0; ys=np.nonzero(q.any(1))[0]; return 148-ys.max(),148-ys.min(),q
def cov(q,lo,hi):
    R=[y for y in range(160) if lo<=148-y<=hi]; return sum(q[y].any() for y in R)/len(R)
def main():
    z=4; cw,ch=92,118; Q=Image.new('RGB',(len(STILL)*cw*z,3*(ch*z+24)),(18,20,26)); d=ImageDraw.Draw(Q); T={}
    for j,(w,wn) in enumerate(WN):
        for i,s in enumerate(STILL):
            c=Image.new('RGBA',(192,160),(62,72,70,255)); c.alpha_composite(still(s,w)); c=c.crop((66,42,66+cw,42+ch)).resize((cw*z,ch*z),0); o=Image.new('RGBA',c.size); e=ImageDraw.Draw(o)
            for k,(n,(lo,hi,nm)) in enumerate(BAND.items()): e.rectangle(((60+k*9)*z,(148-hi-42)*z,(60+k*9+8)*z,(148-lo-42)*z),fill=BC[n]+(120,),outline=BC[n]+(255,))
            c.alpha_composite(o); x,y=i*cw*z,j*(ch*z+24)+24; Q.paste(c.convert('RGB'),(x,y)); lo,hi,q=span(s,w); r={n:round(100*cov(q,b[0],b[1])) for n,b in BAND.items()}; T[s[0]+'/'+wn]=(lo,hi,r)
            d.text((x+5,y-21),f'{s[0]} · {wn}',font=FS,fill=(255,232,130))
    Q.save(O+'1_pose_compare.png')
    for k,v in T.items(): print(k,v)
    # 적과 마주 선 그림
    Q=Image.new('RGB',(4*200*2,3*(110*2+22)),(62,72,70)); d=ImageDraw.Draw(Q)
    for j,(n,(a_,w,r,off,sz,nm)) in enumerate(foes.F.items()):
        i_,p=foes.impact(n,a_,w); f=Image.open(foes.R+p).convert('RGBA').transpose(0); k=3.5/3 if n=='brute' else 1
        if k!=1: f=f.resize((round(f.width*k),round(f.height*k)),0)
        for i,s in enumerate(STILL):
            c=Image.new('RGBA',(330,190),(62,72,70,255)); ImageDraw.Draw(c).line((0,170,260,170),fill=(80,92,88)); bx=f.getbbox()[0]
            X=70+21-bx; c.alpha_composite(f.crop((max(0,-X),0,f.width,f.height)),(max(0,X),170-round(148*k))); h=still(s,'long_c1'); c.alpha_composite(h.crop((26,0,192,160)),(0,22)); 
            x,y=i*400,j*242+22; Q.paste(c.crop((30,75,230,185)).resize((400,220),0).convert('RGB'),(x,y)); d.text((x+5,y-20),f'{s[0]} ↔ {nm}',font=FS,fill=(255,232,130))
    Q.save(O+'2_facing_enemies.png')
    # 막대 GIF
    z=4; x0,y0,cw,ch=58,46,100,112; order=['A','B','C']; Ls={k:seq(k) for k in order}; F=[];D=[]
    for k in order:
        for ph,L in Ls[k].items():
            for i,(ms,q,nt) in enumerate(L):
                if nt: print('팔다리 길이',k,ph,i,nt)
    SEQ=[('idle',300),('raise_',1),('hold',1),('light',1),('hold',.5),('heavy',1),('hold',.5),('lower',1),('idle',200)]; ev=[]
    for ph,n in SEQ:
        if ph=='idle': ev.append((ph,0,n)); continue
        L=Ls['A'][ph]; L=L[:len(L)//2] if n==.5 else L; ev+=[(ph,i,x[0]) for i,x in enumerate(L)]
    def draw(k,ph,i):
        q=I0(0)[1] if ph=='idle' else Ls[k][ph][i][1]; c=Image.new('RGB',(cw*z,ch*z),(40,44,52)); d=ImageDraw.Draw(c); t=lambda p:((p[0]-x0)*z+2,(p[1]-y0)*z+2)
        for n,(lo,hi,nm) in BAND.items(): d.rectangle((cw*z-14-8*list(BAND).index(n),(148-hi-y0)*z,cw*z-8-8*list(BAND).index(n),(148-lo-y0)*z),fill=BC[n])
        for y in(148,154): d.line([(0,(y-y0)*z),(cw*z,(y-y0)*z)],fill=(80,96,84))
        bl=lambda:(d.line([t(at(q['h'],q['wa'],-13)),t(at(q['h'],q['wa'],3))],fill=(170,110,60),width=7),d.line([t(at(q['h'],q['wa'],4)),t(at(q['h'],q['wa'],44))],fill=(240,240,250),width=6),d.line([t(at(at(q['h'],q['wa'],4),q['wa']+90,5)),t(at(at(q['h'],q['wa'],4),q['wa']-90,5))],fill=(240,190,80),width=5))
        ks=sorted((v for v in K.PAR if K.PAR[v]),key=lambda v:v in K.NEAR)
        for v in ks: d.line([t(q[K.PAR[v]]),t(q[v])],fill=K.COL(v),width=8)
        h=t(q['hea']); hh=t(q['hdt']); m=((h[0]+hh[0])/2,(h[1]+hh[1])/2+6); d.ellipse([m[0]-34,m[1]-38,m[0]+34,m[1]+38],outline=(230,90,90),width=4); bl()
        for v in('fha','nha'): p=t(q[v]); d.ellipse([p[0]-9,p[1]-9,p[0]+9,p[1]+9],fill=K.COL(v))
        return c
    for ph,i,ms in ev:
        I=Image.new('RGB',(3*(cw*z+6),ch*z+28),(18,20,26)); d=ImageDraw.Draw(I)
        for j,k in enumerate(order): I.paste(draw(k,ph,i),(j*(cw*z+6),28)); d.text((j*(cw*z+6)+6,3),f'{k} · {CAP[ph]}',font=FT,fill=(255,232,130))
        F.append(I); D.append(ms)
    gifpal.save(F,[v*2 for v in D],O+'3_sticks_half_speed.gif')
    n=[F[i] for i,e in enumerate(ev) if e[:2] in(('raise_',1),('hold',0),('light',0),('heavy',1),('heavy',3),('lower',0))][:8]; S_=Image.new('RGB',(F[0].width,len(n)*F[0].height)); [S_.paste(f,(0,i*F[0].height)) for i,f in enumerate(n)]; S_.resize((S_.width//2,S_.height//2)).save('st.png')
    json.dump({k:{ph:[dict(ms=ms,hand=q['h'],deg=q['wa'],kp={v:[round(c,1) for c in q[v]] for v in K.PAR}) for ms,q,_ in L] for ph,L in Ls[k].items()} for k in order},open(O+'sticks.json','w'))
main()
