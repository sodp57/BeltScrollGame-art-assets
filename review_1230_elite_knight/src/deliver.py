import sys; sys.path.insert(0,'C:/temp/ek2')
from kmove import *; import kpile; from rev import *
O='C:/GameDev/BeltScrollGame-art-assets/review_1230_elite_knight/'; shutil.rmtree(O+'frames',ignore_errors=True); os.makedirs(O,exist_ok=True)
N={n:[(f,m) for f,m,_ in build(n)] for n in M}; N['collapse']=kpile.collapse(); N['revive']=kpile.revive()
old=tres('art_preview/elite_knight_frames.tres'); sk=tres('art_preview/skeleton_frames.tres')
info={}
for n,F in N.items():
    os.makedirs(O+'frames/'+n)
    for i,(f,m) in enumerate(F): f.save(f'{O}frames/{n}/f{i:02d}.png')
    info[n]=dict(ms=[m for _,m in F],bottom=[f.getbbox()[3]-1 for f,_ in F])
json.dump(info,open(O+'frames/timing.json','w'),indent=1); print({n:(len(v['ms']),v['bottom']) for n,v in info.items()})
def c3(a): return [('old',old[a]),('new',N[a])]+([('skeleton',sk[a])] if a in sk else [])
for n in('idle','move'): gif(O+f'{n}_compare.gif',c3(n),loop=True,T=sum(m for _,m in N[n])*2)
for n in('attack','hurt','guard'): gif(O+f'{n}_compare.gif',c3(n),hold=700,dt=40 if n!='guard' else 50)
gif(O+'attack_slow3x.gif',c3('attack'),slow=3,dt=60,hold=200)
chain=lambda A:[x for k in('launched','knockdown','wake_up','idle') for x in A[k]]
gif(O+'down_compare.gif',[('old',chain(old)),('new',chain(N)),('skeleton',chain(sk))],hold=100)
cr=lambda A:A['collapse'][:-1]+[(A['collapse'][-1][0],900)]+A['revive']+A['idle'][:3]
gif(O+'collapse_revive_compare.gif',[('old',cr(old)),('new',cr(N)),('skeleton',cr(sk))],hold=200)
gif(O+'dead_compare.gif',c3('dead'),hold=400); gif(O+'leap.gif',[('old',old['leap']),('new',N['leap'])],hold=300)
B=(30,14,186,154);k=2;w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; rows=[]
for n,F in N.items(): rows+=[(n if i==0 else '',F[i:i+8],i) for i in range(0,len(F),8)]
S=Image.new('RGBA',(8*w,len(rows)*h),(84,84,100,255)); d=ImageDraw.Draw(S)
for r,(n,F,i0) in enumerate(rows):
    for i,(f,_) in enumerate(F): S.alpha_composite(f.crop(B).resize((w,h),0),(i*w,r*h))
    if n: d.text((4,r*h+4),n,fill='yellow')
S.convert('RGB').save(O+'sheet.png')
# 옛/새 6배 비교
k6=6
for name,L in (('stand_walk',[('idle',0),('move',2),('move',6)]),('attack',[('attack',5),('attack',8),('attack',11)]),('down',[('launched',2),('knockdown',2),('dead',6)])):
    bx=(44,24,176,154); w,h=(bx[2]-bx[0])*k6,(bx[3]-bx[1])*k6; S=Image.new('RGBA',(len(L)*w,2*h),(92,92,108,255)); d=ImageDraw.Draw(S)
    for c,(n,i) in enumerate(L):
        for r,A in enumerate((old,N)):
            j=i if r else min(len(A[n])-1,round(i*(len(A[n])-1)/max(1,len(N[n])-1)))
            S.alpha_composite(A[n][j][0].crop(bx).resize((w,h),0),(c*w,r*h)); d.text((c*w+8,r*h+8),f"{'NEW' if r else 'OLD'} {n} {j}",fill='yellow')
    S.convert('RGB').save(f'{O}compare6x_{name}.png'); print(name,S.size)

import glob
for f in glob.glob('C:/temp/ek2/*.py'):
    if os.path.basename(f) in('krig.py','kmove.py','kpile.py','rev.py','gap.py','deliver.py','zoom.py','skel.py','solve2.py'): shutil.copy(f,O+'src/')
from kmove import build as _b
from zoom import zoom
F=_b('attack'); zoom([(f'attack {i}  {t} tick',F[i][0]) for i,(q,t) in enumerate(M['attack'])],O+'attack_frames4x.png',k=4,cols=5)

import skel,glob
shutil.copy('C:/temp/ek2/attack_fix.json',O+'src/')
if os.path.exists(O+'attack_frames4x.png'): os.remove(O+'attack_frames4x.png')
skel.sheet('attack',O+'attack_5x.png',5,5,0); skel.sheet('attack',O+'attack_5x_bones.png',5,5,1)
md=['# 팔·칼 길이와 각도 (칸, 도)','','팔꿈치 = 편 팔이 0, 손목 = 칼과 아래팔 사이. 위팔·아래팔·칼 길이는 모든 장에서 같음.','']; bad=[]
for n in M:
    F=skel.sheet(n,O+'_t.png',4,5,1); 
    md+=[f'## {n}','','| 장 | 틱 | 앞 위팔 | 앞 아래팔 | 앞 팔꿈치 | 앞 손목 | 먼 위팔 | 먼 아래팔 | 먼 팔꿈치 | 먼 손목 | 칼 길이 | 칼 각도 | 앞 장과 차이 |','|'+'---|'*13]; p=None
    for i,(f,ms,q) in enumerate(F):
        m=skel.meas(q); tw=q['two'] or q['FH']; ds='' if p is None else round((m['s']-p+180)%360-180); p=m['s']
        md.append(f"| {i} | {round(ms*.06)} | {m['up']:.1f} | {m['lo']:.1f} | {m['el']:.0f} | {m['wr']:.0f} | {m['fup']:.1f} | {m['flo']:.1f} | {m['fel']:.0f} | {format(m['fwr'],'.0f') if tw else '-'} | {m['L']:.0f} | {(m['s']+180)%360-180:.0f} | {ds} |")
        if m['el']<-1 or m['fel']<-1 or m['el']>110 or m['fel']>110 or abs(m['wr'])>75 or (ds!='' and abs(ds)>45): bad.append((n,i,m['el'],m['wr'],m['fel'],ds))
    md.append('')
os.remove(O+'_t.png'); open(O+'arm_table.md','w',encoding='utf8').write('\n'.join(md)); print('기준 밖',bad)
ims=[]
for n in('idle','move','guard','hurt','leap','launched','knockdown','wake_up','dead'):
    skel.sheet(n,'C:/temp/ek2/_x.png',3,10,1); ims.append(Image.open('C:/temp/ek2/_x.png').convert('RGB'))
S=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)),(96,96,112)); y=0
for i in ims: S.paste(i,(0,y)); y+=i.height
S.save(O+'others_bones.png'); print(S.size)
