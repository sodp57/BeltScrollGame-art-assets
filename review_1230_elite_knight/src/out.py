import sys,importlib; from PIL import Image,ImageDraw
W=sys.argv[1]; m=importlib.import_module(W); A=m.allof(); import os,shutil,json
from rev import tres,gif
O='C:/GameDev/BeltScrollGame-art-assets/'+dict(knight='review_1230_elite_knight',mage='review_1231_skel_mage')[W]+'/'; os.makedirs(O+'scatter',exist_ok=True); X=O+'scatter/'
tm=json.load(open(O+'frames/timing.json'))
for n,F in A.items():
    shutil.rmtree(O+'frames/'+n,ignore_errors=True); os.makedirs(O+'frames/'+n)
    for i,(f,_) in enumerate(F):
        f.save(f'{O}frames/{n}/f{i:02d}.png'); b=f.getbbox()
        if b[0]<=0 or b[1]<=0 or b[2]>=f.width: print('잘림',n,i,b)
    tm[n]=dict(ms=[x for _,x in F],bottom=[f.getbbox()[3]-1 for f,_ in F])
json.dump(tm,open(O+'frames/timing.json','w'),indent=1)
sk=tres('art_preview/skeleton_frames.tres'); ro=tres('art_preview/ronin_frames.tres'); t=lambda F:[(f.crop(((f.width-192)//2,f.height-160,(f.width-192)//2+192,f.height)),x) for f,x in F]
gif(X+'dead_vs_skeleton_ronin.gif',[('new',A['dead']),('skeleton',t(sk['collapse'])),('ronin',t(ro['dead']))],hold=500)
gif(X+'dead_down.gif',[('new',A['dead_down'])],hold=500)
cr=lambda D:D['collapse'][:-1]+[(D['collapse'][-1][0],900)]+D['revive']
gif(X+'collapse_revive_vs_skeleton.gif',[('new',cr(A)),('skeleton',t(cr(sk)))],hold=600)
gif(X+'dead_slow3x.gif',[('new',A['dead'])],slow=3,dt=60,hold=200)
def sheet(ns,out,k=4,cols=5,B=(16,34,184,156)):
    L=[(n,i,f,x) for n in ns for i,(f,x) in enumerate(A[n])]; w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(L)//cols)*h),(92,92,108)); d=ImageDraw.Draw(S)
    for j,(n,i,f,x) in enumerate(L): g=f.crop(B).resize((w,h),0); S.paste(g,(j%cols*w,j//cols*h),g); d.text((j%cols*w+6,j//cols*h+6),f'{n} {i} {x}ms',fill='yellow')
    S.save(out); return S
sheet(['dead'],X+'dead_4x.png'); sheet(['dead_down'],X+'dead_down_4x.png'); sheet(['revive'],X+'revive_4x.png')
sheet(['dead','dead_down'],'C:/temp/scat/v_'+W+'.png',3,6)
for f in(W+'.py','scatter.py','out.py'): shutil.copy('C:/temp/scat/'+f,O+'src/')
print({n:(len(v),sum(x for _,x in v)) for n,v in A.items()})
