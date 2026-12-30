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
