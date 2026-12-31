import sys,os,shutil,json; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/smage')
from mmove import *; import mpile, numpy as np
import importlib.util
from rev import tres,gif
O='C:/GameDev/BeltScrollGame-art-assets/review_1231_skel_mage/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'src')
BL={n:build(n) for n in M}; N={('attack' if n=='cast' else n):[(f[0],f[1]) for f in v] for n,v in BL.items()}; N['collapse']=mpile.collapse(); N['revive']=mpile.revive()
old=tres('art_preview/skel_mage_frames.tres'); info={}
for n,F in N.items():
    os.makedirs(O+'frames/'+n)
    for i,(f,m) in enumerate(F):
        f.save(f'{O}frames/{n}/f{i:02d}.png'); b=f.getbbox()
        if b[0]<=0 or b[1]<=0 or b[2]>=W or b[3]>=H: print('잘림',n,i,b)
    info[n]=dict(ms=[m for _,m in F],bottom=[f.getbbox()[3]-1 for f,_ in F])
json.dump(info,open(O+'frames/timing.json','w'),indent=1); print({n:(len(v['ms']),sum(v['ms']),min(v['bottom']),max(v['bottom'])) for n,v in info.items()})
two=lambda a:[('old',old[a]),('new',N[a])]
for n in('idle','move'): gif(O+n+'_compare.gif',two(n),loop=True,T=sum(m for _,m in N[n])*2)
for n in('attack','hurt'): gif(O+n+'_compare.gif',two(n),hold=600,dt=40)
gif(O+'attack_slow3x.gif',two('attack'),slow=3,dt=60,hold=200)
ch_=lambda A:[x for k in('launched','knockdown','wake_up','idle') for x in A[k]]
gif(O+'down_compare.gif',[('old',ch_(old)),('new',ch_(N))],hold=100); gif(O+'dead_compare.gif',two('dead'),hold=400)
cr=lambda A:A['collapse'][:-1]+[(A['collapse'][-1][0],900)]+A['revive']+A['idle'][:3]
gif(O+'collapse_revive_compare.gif',[('old',cr(old)),('new',cr(N))],hold=200)
B=(40,44,176,154)
def sheet(n,k,cols,bones):
    F=BL[n]; w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(F)//cols)*h),(92,92,108)); d=ImageDraw.Draw(S)
    for i,(f,ms,q,up) in enumerate(F):
        X,Y=i%cols*w,i//cols*h; g=f.crop(B).resize((w,h),0); S.paste(g,(X,Y),g); d.text((X+6,Y+6),f'{n} {i}  {round(M[n][i][1],1)}t',fill='yellow')
        if bones:
            T=lambda p:(X+(p[0]-B[0]+.5)*k,Y+(p[1]-up-B[1]+.5)*k); z=q['sk']
            for c,ps in(('#ffe030',[fp(z['o'],q['s'],-22),fp(z['o'],q['s'],25)]),('#30e0ff',[z['fsh'],z['fe'],z['fh']]),('#ff50c0',[z['sh'],z['e'],z['h']])):
                d.line([T(p) for p in ps],fill=c,width=3)
                for p in ps: x,y=T(p); d.ellipse((x-4,y-4,x+4,y+4),fill=c,outline='black')
    return S
sheet('cast',5,5,0).save(O+'attack_5x.png'); sheet('cast',5,5,1).save(O+'attack_5x_bones.png')
im=[sheet(n,3,10,1) for n in M if n!='cast']; S=Image.new('RGB',(max(i.width for i in im),sum(i.height for i in im)),(92,92,108)); y=0
for i in im: S.paste(i,(0,y)); y+=i.height
S.save(O+'others_bones.png')
w_=lambda a:(a+180)%360-180; an=lambda p,r:math.degrees(math.atan2(r[1]-p[1],r[0]-p[0])); D=math.dist; bad=[]
md=['# 팔·지팡이 길이와 각도 (칸, 도)','','팔꿈치 = 편 팔이 0. 지팡이 = 손에서 구슬까지 25, 손에서 자루 끝까지 22로 고정. 두 손 간격은 두 손으로 쥔 장만.','']
for n in M:
    md+=[f"## {'attack' if n=='cast' else n}",'','| 장 | 틱 | 앞 위팔 | 앞 아래팔 | 앞 팔꿈치 | 먼 위팔 | 먼 아래팔 | 먼 팔꿈치 | 지팡이 각도 | 앞 장과 차이 | 두 손 간격 |','|'+'---|'*11]; p=None
    for i,(f,ms,q,up) in enumerate(BL[n]):
        z=q['sk']; e1=w_(an(z['sh'],z['e'])-an(z['e'],z['h'])); e2=w_(an(z['fsh'],z['fe'])-an(z['fe'],z['fh'])); ds='' if p is None else round(w_(q['s']-p)); p=q['s']; g=D(z['h'],z['o'])
        md.append(f"| {i} | {round(M[n][i][1],1)} | {D(z['sh'],z['e']):.1f} | {D(z['e'],z['h']):.1f} | {e1:.0f} | {D(z['fsh'],z['fe']):.1f} | {D(z['fe'],z['fh']):.1f} | {e2:.0f} | {q['s']:.0f} | {ds} | {f'{g:.1f}' if q['two'] else '-'} |")
        if e1<-2 or e2<-2 or e1>110 or e2>110 or (ds!='' and abs(ds)>45) or q['gap']>.05 or (q['two'] and abs(g-GRIP)>.3): bad.append((n,i,round(e1),round(e2),ds,round(q['gap'],1),round(g,1)))
    md.append('')
open(O+'arm_table.md','w',encoding='utf8').write('\n'.join(md)); print('기준 밖',bad)
# 몸 너비(지팡이·팔 포함 전): 옛/새 대기 첫 장 줄마다
o0=np.array(old['idle'][0][0])[...,3]>0; n0=np.array(N['idle'][0][0])[...,3]>0
print('너비 y:옛/새',{y:(int(o0[y,80:121].sum()),int(n0[y,80:121].sum())) for y in range(92,132,4)})
print('쏘는 장 구슬(발 96,148 기준)',[round(a-b) for a,b in zip(BL['cast'][8][2]['tip'],(96,148))])
k=6; bx=(74,64,176,154); L=[('idle',0,0),('move',2,2),('attack',3,5),('attack',5,8),('launched',1,2),('collapse',7,11)]; w,h=(bx[2]-bx[0])*k,(bx[3]-bx[1])*k; S=Image.new('RGB',(3*w,4*h),(92,92,108)); d=ImageDraw.Draw(S)
bx2=(56,64,158,154)
for j,(n,a,b) in enumerate(L):
    for r,(A,i) in enumerate(((old,a),(N,b))):
        g=A[n][i][0].crop(bx2 if n in('launched','collapse') else bx).resize((w,h),0); X,Y=j%3*w,(j//3*2+r)*h; S.paste(g,(X,Y),g); d.text((X+8,Y+8),f"{'NEW' if r else 'OLD'} {n} {i}",fill='yellow')
S.save(O+'compare6x.png'); show([f for F in N.values() for f,_ in F],O+'sheet.png',2,(40,44,186,154),10)
for f in('mrig.py','mmove.py','mpile.py','mdeliver.py','cast_fix.json','knight.json'): shutil.copy('C:/temp/smage/'+f,O+'src/')
