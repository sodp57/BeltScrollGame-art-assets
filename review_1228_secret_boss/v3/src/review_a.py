import gifpal,shutil,sys
from atk import *
from PIL import ImageDraw,ImageFont
O='C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss/v3/'; os.makedirs(O,exist_ok=True); fo=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',15)
FXD='C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss_fx/'; FY=186
bg=Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA').crop((0,0,384,216))
HI=[Image.open(p).convert('RGBA').transpose(0) for p in sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/f*.png'))]
def load(n):
    d=next(FXD+a+n for a in('v3/','') if os.path.isdir(FXD+a+n)); return [Image.open(p).convert('RGBA') for p in sorted(glob.glob(d+'/f*.png'))],json.load(open(d+'/timing.json',encoding='utf-8'))
FX={}
def fx(im,n,t,x,y,lo=0):
    if n not in FX: FX[n]=load(n)
    F,T=FX[n]; D=T['durations']
    if t<0: return
    if lo and t>=sum(D[:lo]): t=sum(D[:lo])+(t-sum(D[:lo]))%sum(D[lo:])
    for f,d in zip(F,D):
        if t<d: l=Image.new('RGBA',im.size); o=T['origin_in_frame']; l.paste(f,(round(x-o[0]),round(y-o[1]))); im.alpha_composite(l); return
        t-=d
def put(im,f,x): l=Image.new('RGBA',im.size); l.paste(f,(round(x)-96,FY-148)); im.alpha_composite(l)
P={}; TAB={}
for n,X in AT.items():
    P[n]=[]; TAB[n]=[]; s=0; os.makedirs(O+'frames/'+n,exist_ok=True)
    for f in glob.glob(O+'frames/'+n+'/*.png'): os.remove(f)
    for i,(q,t) in enumerate(X):
        f,B,r=rend(q); f.save(O+f'frames/{n}/f{i:02d}.png'); m=r['mouth']; v=R2((-MOUTH[0],SAG-MOUTH[1]),r['sa']); w=lambda p:[round(p[0],1),round(p[1],1)]
        d=dict(f=i,start=s,ticks=t,eyes=[list(e) for e in eyes(B)],hand=w(r['hand'] if 'cut' in q else r['gp']),mouth=w(m),saya_tip=w((m[0]+v[0],m[1]+v[1])),tip=w(r['tip']) if 'cut' in q and 'dep' not in q else None); P[n].append((f,t,d)); TAB[n].append(d); s+=t
def at(n,t):
    for f,d,r in P[n]:
        if t<d: return f,r
        t-=d
    return None
I0=build('idle')[0][0][0]
CUE=dict(issen=[40,73],flurry=[44,70,104,140],iai=[40,74]); NOTE=dict(issen='일섬',flurry='난무',iai='거합')
def scene(n):
    L_=[]; tot=sum(d for _,d,_ in P[n]); c=CUE[n]
    for t in range(-20,tot+24):
        im=bg.copy(); hx={'issen':250,'flurry':210,'iai':150}[n]; put(im,HI[(t+20)//8%len(HI)],hx); bx=(60 if t<40 else 320) if n=='issen' else 90; r=at(n,t) if t>=0 else None
        f,e=(r[0],r[1]['eyes'][-1]) if r else (I0,(110,95)); put(im,f,bx); e=r[1]['eyes'][0] if r else (104,96); ex,ey=bx-96+e[0],FY-148+e[1]
        if n=='issen': fx(im,'sboss_eye_flash_a',t-20,ex,ey); 0<=t-40<33 and fx(im,'sboss_issen_line',t-40,0,FY-38,3); fx(im,'sboss_issen_burst',t-73,0,FY-38)
        if n=='flurry': fx(im,'sboss_eye_flash_a',t-20,ex,ey); [fx(im,f'sboss_slash_{k+1}',t-c[k],bx,FY) for k in range(3)]
        if n=='iai': fx(im,'sboss_eye_flash_a',t-20,ex,ey); fx(im,'sboss_iai',t-40,bx,FY); t>=74 and fx(im,'sboss_iai_sheath',t-74,bx-96+r[1]['mouth'][0] if r else bx,FY-148+(r[1]['mouth'][1] if r else 116))
        L_.append(im.resize((768,432),0))
    gifpal.save(L_[::2],[30 if i%3 else 40 for i in range(len(L_[::2]))],O+n+'.gif'); gifpal.save(L_[::2],[100]*len(L_[::2]),O+n+'_slow3x.gif'); return L_
def body(n):
    L_=[]
    for f,d,_ in P[n]: im=Image.new('RGBA',(192,160),(60,64,80,255)); im.alpha_composite(f); L_.append(im.resize((768,640),0))
    gifpal.save(L_,[round(d*1000/60/10)*10 for _,d,_ in P[n]],O+n+'_body.gif')
def sheet(n):
    X=P[n]; c=5; k=3; S=Image.new('RGB',(c*170*k,-(-len(X)//c)*140*k),(60,64,80)); D=ImageDraw.Draw(S)
    for i,(f,d,r) in enumerate(X): g=f.crop((16,14,186,154)).resize((510,420),0); S.paste(g,(i%c*510,i//c*420),g); D.text((i%c*510+6,i//c*420+4),f"f{i:02d}  {r['start']}틱부터 {d}틱",font=fo,fill=(255,240,170))
    S.save(O+n+'_sheet.png')
def main():
    A={}
    for n in AT: A[n]=scene(n); body(n); sheet(n)
    S=Image.new('RGB',(3*768,3*432))
    for i,(n,t) in enumerate([('issen',34),('issen',48),('issen',76),('flurry',47),('flurry',73),('flurry',107),('iai',34),('iai',43),('iai',64)]): S.paste(A[n][t+20].convert('RGB'),(i%3*768,i//3*432))
    S.save(O+'key_moments.png')
    # 1차와 비교, 대기·이동
    hero=Image.open(sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/f*.png'))[0]).convert('RGBA'); S=Image.new('RGBA',(1290,360),(60,64,80,255)); D=ImageDraw.Draw(S)
    for i,(f,s) in enumerate(((hero,'아서'),(Image.open('v1/idle/f00.png'),'1차'),(I0,'2차: 옻칠 칼집·코등이·키 +4px'))): g=f.crop((30,40,170,154)).resize((420,342),0); S.alpha_composite(g,(i*430,18)); D.text((i*430+8,4),s,font=fo,fill=(255,240,170))
    S.convert('RGB').save(O+'compare_v1_v2.png')
    IM,TI=build('idle'); MM,TM=build('move')
    for n,F,T in(('idle',IM,TI),('move',MM,TM)):
        os.makedirs(O+'frames/'+n,exist_ok=True); [f.save(O+f'frames/{n}/f{i:02d}.png') for i,(f,_) in enumerate(F)]; TAB[n]=T
    L_=[]; n_=sum(m for _,m in MM)
    for t in range(0,4400,40):
        im=bg.copy(); mt=min(max(t-700,0),3000); u=mt%n_; f=IM[0][0]
        if 0<mt<3000:
            for g,m in MM:
                if u<m: f=g; break
                u-=m
        put(im,f,60+mt/1000*SPEED/3); L_.append(im.resize((768,432),0))
    gifpal.save(L_,[40]*len(L_),O+'move.gif')
    json.dump(TAB,open(O+'tips.json','w'),indent=1); fm=lambda p:'—' if p is None else ','.join('%g'%v for v in p)
    M=['# 검객 공격 좌표 (이펙트용)','','192x160 캔버스 px, 발 기준 (96,148), 화면 3배, 오른쪽을 볼 때. 1틱 = 1/60초. 칼 길이는 모든 장에서 같다(손에서 끝까지 51px).','칼끝이 —인 장은 칼이 칼집 속이거나 들어가는 중. 원본 장 = frames/, 같은 값 = tips.json(대기·이동 포함)','','| 공격 | 예고 | 베기 시작(틱) | 납도(틱) | 전체 |','|---|---|---|---|---|']
    for n,c in CUE.items(): M.append(f"| {NOTE[n]} `{n}` | {c[0]} | {', '.join(map(str,c[:-1]))} | {c[-1]} (마지막 베기 뒤 {c[-1]-c[-2]}) | {sum(d for _,d,_ in P[n])} |")
    for n in AT:
        M+=['',f'## {NOTE[n]} `{n}`','','| 장 | 시작 | 틱 | 가까운 눈 | 먼 눈 | 손 | 칼끝 | 칼집 입구 | 칼집 끝 |','|---|---|---|---|---|---|---|---|---|']
        M+=[f"| f{r['f']:02d} | {r['start']} | {r['ticks']} | {fm(r['eyes'][0]) if r['eyes'] else '—'} | {fm(r['eyes'][-1]) if len(r['eyes'])>1 else '—'} | {fm(r['hand'])} | {fm(r['tip'])} | {fm(r['mouth'])} | {fm(r['saya_tip'])} |" for r in TAB[n]]
    open(O+'tips.md','w',encoding='utf-8').write('\n'.join(M)); os.makedirs(O+'src',exist_ok=True); [shutil.copy(f,O+'src/') for f in glob.glob('*.py')]
main()
# 점검: 시작 틱, 칼 길이, 캔버스 밖, 팔이 손에 닿는지
for n in AT:
    st=[r['start'] for r in TAB[n]]; print(n,'시작 틱 맞음',all(c in st for c in CUE[n]),'칼 길이',{round(math.dist(r['hand'],r['tip']),0) for r in TAB[n] if r['tip']},'눈 두 개 아님',[(r['f'],len(r['eyes'])) for r in TAB[n] if len(r['eyes'])!=2],'가장자리',[ (i,f.getbbox()) for i,(f,_,_) in enumerate(P[n]) if f.getbbox()[0]<1 or f.getbbox()[1]<1 or f.getbbox()[2]>191 or f.getbbox()[3]>151])
