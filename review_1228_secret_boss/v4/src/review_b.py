"""피격·넘어짐·무너짐·되살아남·일섬 2연속 GIF와 표. 순서: review_a.py → review_b.py (둘 다 v4/에 씀)"""
import review_a as A
from review_a import *
import react as Q
F=Q.allf(); EY={}
for n,X in F.items():
    os.makedirs(O+'frames/'+n,exist_ok=True); [os.remove(f) for f in glob.glob(O+'frames/'+n+'/*.png')]; EY[n]=[]
    for i,(f,t) in enumerate(X):
        f.save(O+f'frames/{n}/f{i:02d}.png'); p=f.load(); E={Z.A['E'],Z.A['F']}; EY[n].append(sorted((x,y) for y in range(160) for x in range(192) if p[x,y] in E))
def play(seq,path,hx=230,bx=100,slow=0):
    """seq = [(장, 틱, x, 좌우뒤집기)]"""
    L_=[];t=0;T=[]
    for s in seq: T+=[s]*s[1]
    for t,(f,_,x,fl) in enumerate(T):
        if t%2: continue
        im=bg.copy(); put(im,HI[t//8%len(HI)],hx) if hx else None; g=f
        if fl: g=Image.new('RGBA',(192,160)); g.paste(f.transpose(0),(1,0))
        put(im,g,bx+x); L_.append(im.resize((768,432),0))
    gifpal.save(L_,[100]*len(L_) if slow else [30 if i%3 else 40 for i in range(len(L_))],path); return L_
idle=[(f,round(m*.06)) for f,m in build('idle')[0]]; st=lambda k:[(idle[0][0],k,0,0)]; S_=lambda n,x=0:[(f,t,x,0) for f,t in F[n]]
play(st(20)+S_('hurt')+st(30),O+'hurt.gif')
lx=lambda k:-k*2.2
dn=st(20)+[(F['launched'][0][0],1,lx(i),0) for i in range(6)]+[(F['launched'][1][0],1,lx(6+i),0) for i in range(12)]+[(F['knockdown'][0][0],1,lx(18)-i*1.2,0) for i in range(5)]+[(f,t,lx(18)-6,0) for f,t in F['knockdown'][1:]+F['wake_up']]+[(idle[0][0],30,lx(18)-6,0)]
play(dn,O+'knockdown.gif'); cr=st(20)+S_('collapse')+S_('revive')+st(40); play(cr,O+'collapse_revive.gif'); play(cr,O+'collapse_revive_slow3x.gif',slow=1)
# 일섬 2연속: 납도 장(f16·f17) 뒤 돌아서서 f02(낮춘 자세)부터 다시
I=[(f,t) for f,t,_ in P['issen']]; X1,X2=0,230; one=[(f,t,X1 if i<5 else X2,0) for i,(f,t) in enumerate(I[:18])]; two=[(I[2][0],10,X2,1),(I[3][0],11,X2,1),(I[4][0],3,X2,1)]+[(f,t,X1,1) for f,t in I[5:]]
q=play(st(16)+one+two+[(idle[0][0],24,X1,1)],O+'issen_twice.gif',hx=200,bx=70)
for n in F: 
    X=F[n]; c=6; k=3; S=Image.new('RGB',(c*110*k,-(-len(X)//c)*96*k),(60,64,80)); D=ImageDraw.Draw(S); s=0
    for i,(f,t) in enumerate(X): g=f.crop((40,58,150,154)).resize((110*k,96*k),0); S.paste(g,(i%c*110*k,i//c*96*k),g); D.text((i%c*110*k+5,i//c*96*k+3),f'f{i:02d}  {s}틱부터 {t}틱',font=fo,fill=(255,240,170)); s+=t
    S.save(O+n+'_sheet.png')
M=open(O+'tips.md',encoding='utf-8').read(); J=json.load(open(O+'tips.json')); M+='\n\n# 피격·넘어짐·무너짐·되살아남\n\n—는 눈빛이 꺼진 장.\n'
for n,X in F.items():
    s=0; J[n]=[]; M+=f'\n## `{n}`\n\n| 장 | 시작 | 틱 | 눈 |\n|---|---|---|---|\n'
    for i,(f,t) in enumerate(X): M+=f"| f{i:02d} | {s} | {t} | {' / '.join('%d,%d'%e for e in EY[n][i]) or '—'} |\n"; J[n].append(dict(f=i,start=s,ticks=t,eyes=EY[n][i])); s+=t
open(O+'tips.md','w',encoding='utf-8').write(M); json.dump(J,open(O+'tips.json','w'),indent=1); [shutil.copy(f,O+'src/') for f in glob.glob('*.py')]
print({n:(len(X),sum(t for _,t in X),max(f.getbbox()[3]-1 for f,_ in X),[len(e) for e in EY[n]]) for n,X in F.items()})
S=Image.new('RGB',(5*440,440),(60,64,80)); 
for i,f in enumerate((F['hurt'][0][0],F['knockdown'][2][0],F['wake_up'][0][0],F['collapse'][-1][0],F['revive'][14][0])): g=f.crop((40,46,150,156)).resize((440,440),0); S.paste(g,(i*440,0),g)
S.save(O+'react_key.png'); S.save('rk.png'); N=[8,34,40,52,60,66]; T=Image.new('RGB',(6*768//2,216)); [T.paste(q[k].convert('RGB').resize((384,216)),(i*384,0)) for i,k in enumerate(N)]; T.save('tw.png')
