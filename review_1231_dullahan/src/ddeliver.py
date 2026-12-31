import sys,os,shutil,json; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/dull')
from dmove import *; import dpile as mpile, numpy as np
import importlib.util
from rev import tres,gif
O='C:/GameDev/BeltScrollGame-art-assets/review_1231_dullahan/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'src')
BL={n:build(n) for n in M}; N={n:[(f[0],f[1]) for f in v] for n,v in BL.items()}; N['collapse']=mpile.collapse(); N['revive']=mpile.revive()
old=tres('art_preview/dullahan_frames.tres'); info={}
for n,F in N.items():
    os.makedirs(O+'frames/'+n)
    for i,(f,m) in enumerate(F):
        f.save(f'{O}frames/{n}/f{i:02d}.png'); b=f.getbbox()
        if b[0]<=0 or b[1]<=0 or b[2]>=f.width or b[3]>=H: print('잘림',n,i,b)
    info[n]=dict(ms=[m for _,m in F],bottom=[f.getbbox()[3]-1 for f,_ in F])
json.dump(info,open(O+'frames/timing.json','w'),indent=1); print({n:(len(v['ms']),sum(v['ms']),min(v['bottom']),max(v['bottom'])) for n,v in info.items()})
two=lambda a:[('old',old[a]),('new',N[a])]
for n in('idle','move'): gif(O+n+'_compare.gif',two(n),loop=True,T=sum(m for _,m in N[n])*2)
for n in('attack','attack2','guard','hurt'): gif(O+n+'_compare.gif',two(n),hold=600,dt=40)
WB=(36,40,250,156)
gif(O+'attack_long_compare.gif',two('attack_long'),hold=600,dt=40,B=WB)
for n in('attack','attack2'): gif(O+n+'_slow3x.gif',two(n),slow=3,dt=60,hold=200)
gif(O+'attack_long_slow3x.gif',two('attack_long'),slow=3,dt=60,hold=200,B=WB)
gif(O+'leap_compare.gif',two('leap'),hold=300)
ch_=lambda A:[x for k in('launched','knockdown','wake_up','idle') for x in A[k]]
gif(O+'down_compare.gif',[('old',ch_(old)),('new',ch_(N))],hold=100); gif(O+'dead_compare.gif',two('dead'),hold=400)
cr=lambda A:A['collapse'][:-1]+[(A['collapse'][-1][0],900)]+A['revive']+A['idle'][:3]
gif(O+'collapse_revive_compare.gif',[('old',cr(old)),('new',cr(N))],hold=200)
B=(40,44,176,154)
def sheet(n,k,cols,bones):
    B=(72,44,238,154) if n=='attack_long' else (40,44,186,154)
    F=BL[n]; w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(F)//cols)*h),(92,92,108)); d=ImageDraw.Draw(S)
    for i,(f,ms,q,up) in enumerate(F):
        X,Y=i%cols*w,i//cols*h; g=f.crop(B).resize((w,h),0); S.paste(g,(X,Y),g); d.text((X+6,Y+6),f'{n} {i}  {round(M[n][i][1],1)}t',fill='yellow')
        if bones:
            T=lambda p:(X+(p[0]+(32 if n=='attack_long' else 0)-B[0]+.5)*k,Y+(p[1]-up-B[1]+.5)*k); z=q['sk']
            for c,ps in(('#ffe030',[q['butt'],q['tip']]),('#30e0ff',[z['fsh'],z['fe'],z['fh']]),('#ff50c0',[z['sh'],z['e'],z['h']])):
                d.line([T(p) for p in ps],fill=c,width=3)
                for p in ps: x,y=T(p); d.ellipse((x-4,y-4,x+4,y+4),fill=c,outline='black')
    return S
[(sheet(n,4,5,0).save(O+n+'_4x.png'),sheet(n,4,5,1).save(O+n+'_4x_bones.png')) for n in('attack','attack_long','attack2')]
im=[sheet(n,3,10,1) for n in M if not n.startswith('attack')]; S=Image.new('RGB',(max(i.width for i in im),sum(i.height for i in im)),(92,92,108)); y=0
for i in im: S.paste(i,(0,y)); y+=i.height
S.save(O+'others_bones.png')
w_=lambda a:(a+180)%360-180; an=lambda p,r:math.degrees(math.atan2(r[1]-p[1],r[0]-p[0])); D=math.dist; bad=[]
md=['# 팔·창 길이와 각도 (칸, 도)','','팔꿈치 = 편 팔이 0. 창 길이는 80으로 고정, 앞손은 자루를 따라 미끄러질 수 있음. 팔꿈치 높이 = 어깨 대비(음수가 아래), 앞뒤 = 어깨 대비(양수가 앞). 두 손 간격은 두 손으로 쥔 장만.','']
for n in M:
    md+=[f"## {n}",'','| 장 | 틱 | 앞 위팔 | 앞 아래팔 | 앞 팔꿈치 | 먼 위팔 | 먼 아래팔 | 먼 팔꿈치 | 창 각도 | 앞 장과 차이 | 두 손 간격 | 창 길이 | 창끝(발에서) | 앞 팔꿈치 높이 | 먼 팔꿈치 높이 | 먼 팔꿈치 앞뒤 | 엉덩이 앞뒤 |','|'+'---|'*17]; p=None
    for i,(f,ms,q,up) in enumerate(BL[n]):
        z=q['sk']; e1=w_(an(z['sh'],z['e'])-an(z['e'],z['h'])); e2=w_(an(z['fsh'],z['fe'])-an(z['fe'],z['fh'])); ds='' if p is None else round(w_(q['s']-p)); p=q['s']; g=D(z['h'],z['fh'])
        md.append(f"| {i} | {round(M[n][i][1],1)} | {D(z['sh'],z['e']):.1f} | {D(z['e'],z['h']):.1f} | {e1:.0f} | {D(z['fsh'],z['fe']):.1f} | {D(z['fe'],z['fh']):.1f} | {e2:.0f} | {q['s']:.0f} | {ds} | {f'{g:.1f}' if q['two'] else '-'} | {D(q['butt'],q['tip']):.1f} | {q['tip'][0]-96:.0f} | {z['sh'][1]-z['e'][1]:.0f} | {z['fsh'][1]-z['fe'][1]:.0f} | {z['fe'][0]-z['fsh'][0]:.0f} | {q['p'][0]} |")
        if n in('attack','attack_long') and q['two'] and (z['e'][1]-z['sh'][1]<5 or z['fe'][1]-z['fsh'][1]<5 or z['fe'][0]-z['fsh'][0]<0): bad.append((n,i,'팔꿈치'))
        if e1<-2 or e2<-2 or e1>110 or e2>110 or (ds!='' and abs(ds)>45) or q['gap']>.05 or (q['two'] and abs(g-q['gd'])>.3): bad.append((n,i,round(e1),round(e2),ds,round(q['gap'],1),round(g,1)))
    md.append('')
open(O+'arm_table.md','w',encoding='utf8').write('\n'.join(md)); print('기준 밖',bad)
# 몸 너비(창·팔 포함 전): 옛/새 대기 첫 장 줄마다
o0=np.array(old['idle'][0][0])[...,3]>0; n0=np.array(N['idle'][0][0])[...,3]>0
print('너비 y:옛/새',{y:(int(o0[y,80:121].sum()),int(n0[y,80:121].sum())) for y in range(92,132,4)})
mv=['','## 준비(4번) → 맞는 장(7번) 앞으로 움직인 칸','','| 동작 | 창끝 | 앞손 | 앞 어깨 | 엉덩이 |','|---|---|---|---|---|']
for n in('attack','attack_long'):
    a_,b_=BL[n][4][2],BL[n][7][2]; mv.append(f"| {n} | {b_['tip'][0]-a_['tip'][0]:.0f} | {b_['sk']['h'][0]-a_['sk']['h'][0]:.0f} | {b_['sk']['sh'][0]-a_['sk']['sh'][0]:.0f} | {b_['p'][0]-a_['p'][0]} |")
open(O+'arm_table.md','a',encoding='utf8').write('\n'.join(mv)+'\n'); print(mv[-2:])
print('창끝',{n:round(BL[n][i][2]['tip'][0]-96) for n,i in(('attack',7),('attack_long',7),('attack2',8))})
k=6; bx=(74,64,176,154); L=[('idle',0,0),('move',2,2),('attack',1,4),('attack',3,7),('attack2',6,8),('collapse',7,11)]; w,h=(bx[2]-bx[0])*k,(bx[3]-bx[1])*k; S=Image.new('RGB',(3*w,4*h),(92,92,108)); d=ImageDraw.Draw(S)
bx2=(56,64,158,154)
for j,(n,a,b) in enumerate(L):
    for r,(A,i) in enumerate(((old,a),(N,b))):
        g=A[n][i][0].crop(bx2 if n=='collapse' else bx).resize((w,h),0); X,Y=j%3*w,(j//3*2+r)*h; S.paste(g,(X,Y),g); d.text((X+8,Y+8),f"{'NEW' if r else 'OLD'} {n} {i}",fill='yellow')
S.save(O+'compare6x.png'); show([f if f.width==192 else f.crop((38,0,230,160)) for F in N.values() for f,_ in F],O+'sheet.png',2,(40,44,186,154),10)
for f in('drig.py','dmove.py','dpile.py','ddeliver.py','fix.json'): shutil.copy('C:/temp/dull/'+f,O+'src/')
