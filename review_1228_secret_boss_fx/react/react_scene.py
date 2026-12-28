"""몸 4차 + 안광 합성(지금 아서 그림, 바닥 그림자 포함). usage: python react_scene.py <이펙트 폴더> <출력 폴더> <A|B|C>(동시에 돌려도 됨). 몸·장면 함수는 ../v5_body/scene5.py에서"""
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); IN,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'; os.makedirs(OUT,exist_ok=True)
s=open(H+'/../v5_body/scene5.py',encoding='utf-8').read(); s=s[:s.index("I=scene('issen'")].replace("O='C:/temp/sboss/out3/'","O=H+'/../install/'").replace("R='C:/temp/sboss/rev5/'","R=OUT"); WHO=sys.argv[3]; sys.argv=sys.argv[:1]; exec(s)
_fx=fx
def fx(n):
    global O
    O=IN if n in('sboss_eye_out','sboss_eye_light','sboss_eye_flare') else H+'/../install/'; return _fx(n)
def play(seq,x,hx,p2=False):
    """seq=[(동작, 틱 수 | None=끝까지, 반복, 뜨는 높이 함수)]"""
    fr=[]; log=[]; t0=0; ph=0; froz=None
    for mv,N,loop,dy in seq:
        L=sum(r['ticks'] for r in TP[mv])
        for t in range(N or L):
            im=base(t0,hx); tt=t if loop else min(t,L-1); b,r,S=body(mv,tt,x,{},loop); up=dy(t) if dy else 0
            ImageDraw.Draw(im).ellipse((x-22,FY-4,x+22,FY+4),fill=(12,10,18,255)); im.alpha_composite(b,(x-96,FY-148-up))
            ey=r.get('eyes'); e=S(ey[0]) if ey and ey[0] else None; e=e and (e[0],e[1]-up); n=None
            if mv=='collapse' and t==0: froz=(e,t0)
            if mv=='revive' and 4<=t<29: n=at('sboss_eye_light',t-4)
            elif mv=='revive' and 51<=t<69: n=at('sboss_eye_flare',t-51)
            elif e and mv!='collapse': n=at('sboss_eye'+('_p2' if p2 else ''),t0,True)
            if mv=='revive' and t==68: p2=True
            if e: last=e
            if n: assert e,(mv,t); pst(im,n,*e)
            if froz: pst(im,at('sboss_eye_out',t0-froz[1]),*froz[0])
            log.append((mv,t)); fr.append(im); t0+=1
    return fr,log
arc=lambda t:round(26*max(0,1-((t-9)/9)**2))
idle=lambda n:('idle',n,True,None)
def sheet(items,name,cols=8):
    S_=Image.new('RGB',(300*cols,300*((len(items)+cols-1)//cols)))
    for k,(fr,lg,mv,t) in enumerate(items):
        g=fr[lg.index((mv,t))].crop((90,102,190,202)).convert('RGB').resize((300,300),0); ImageDraw.Draw(g).text((5,4),f'{mv} {t}',fill=(255,235,130)); S_.paste(g,(k%cols*300,k//cols*300))
    S_.save(R+name)
HM=[('hurt',0),('hurt',5),('hurt',12),('launched',2),('launched',9),('knockdown',2),('knockdown',20),('wake_up',10)]
HS=lambda n:[idle(n),('hurt',None,False,None),idle(16),('launched',None,False,arc),('knockdown',None,False,None),('wake_up',None,False,None),idle(24)]
if WHO in 'AC':
    F_,L=play(HS(24),150,250,WHO=='C'); n='hurt_down'+('_p2' if WHO=='C' else ''); sheet([(F_,L,*q) for q in HM],n+'_sheet.png'); out(F_,n+'.gif')
else:
    F_,L=play([idle(24),('collapse',None,False,None),('revive',None,False,None),idle(48)],150,250)
    sheet([(F_,L,'collapse',t) for t in(0,3,4,6,9,13,18,60)]+[(F_,L,'revive',t) for t in(2,5,9,13,18,22,26,32,37,41,44,47,50,52,55,58,62,66,68)],'revive_sheet.png'); out(F_,'collapse_revive.gif'); out(F_[20:],'collapse_revive_slow3x.gif',3)
