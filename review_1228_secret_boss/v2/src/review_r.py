import gifpal,shutil
from ronin import *
from PIL import ImageDraw,ImageFont
O='C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss/'; os.makedirs(O,exist_ok=True); fo=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',18)
SK='C:/GameDev/BeltScrollGame-art-assets/review_1227_skeleton/frames/idle/'; sk=[Image.open(f).convert('RGBA') for f in sorted(glob.glob(SK+'*.png'))]; SM=[150,110,110,110,150,70,70,110]
hero=Image.open(sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/*.png'))[0]).convert('RGBA')
I_,TI=build('idle'); M_,TM=build('move')
def at(F,t):
    n=sum(m for _,m in F); t%=n
    for f,m in F:
        if t<m: return f
        t-=m
    return F[-1][0]
def ground(S,y,h):
    d=ImageDraw.Draw(S); d.rectangle([0,y,S.width,y+h],fill=(84,80,84,255))
    for g in range(0,S.width+40,48): d.line([g,y,g-14,y+h],fill=(120,114,112,255),width=2)
    return d
def put(S,f,x,foot,k=3,flip=False):
    f=f.transpose(0) if flip else f; S.alpha_composite(f.resize((192*k,160*k),0),(round(x)-96*k,foot-148*k)) if round(x)-96*k>=0 and foot-148*k>=0 else S.paste(f.resize((192*k,160*k),0),(round(x)-96*k,foot-148*k),f.resize((192*k,160*k),0))
# 1. 대기: 아서 - 검객 - 해골 병사
L_=[]
for t in range(0,3200,40):
    S=Image.new('RGBA',(900,330),(60,64,80,255)); d=ground(S,276,54); put(S,hero,150,300); put(S,at(I_,t),440,300); put(S,at(list(zip(sk,SM)),t),730,300)
    for x,s in((110,'아서'),(390,'검객(새 시안)'),(690,'해골 병사')): d.text((x,6),s,font=fo,fill=(255,240,170))
    L_.append(S)
gifpal.save(L_,[40]*len(L_),O+'idle.gif'); L_[0].convert('RGB').save(O+'lineup.png')
# 2. 대기 크게
B=(44,66,140,156); gifpal.save([f.crop(B).resize((576,540),0).convert('RGBA') if 0 else Image.alpha_composite(Image.new('RGBA',(576,540),(60,64,80,255)),f.crop(B).resize((576,540),0)) for f,_ in I_],[m for _,m in I_],O+'idle_big.gif')
# 3. 대기 -> 이동 -> 대기, 뒤로 물러남
def go(path,rev):
    L_=[]
    for t in range(0,5200,40):
        S=Image.new('RGBA',(900,330),(60,64,80,255)); d=ground(S,276,54); mt=min(max(t-800,0),3600); x=(720 if rev else 200)+(-1 if rev else 1)*mt/1000*SPEED
        n=sum(m for _,m in M_); f=at(I_,0) if mt in(0,3600) else at(M_,(-mt if rev else mt)%n); put(S,f,x,300)
        d.text((10,6),'뒤로 물러남(거꾸로 재생)' if rev else '이동 130px/초',font=fo,fill=(255,240,170)); L_.append(S)
    gifpal.save(L_,[40]*len(L_),path)
go(O+'move.gif',False); go(O+'move_back.gif',True)
def sheet(F,p,cols,k=5):
    B=(44,66,144,156); w,h=100*k,90*k; S=Image.new('RGBA',(cols*w,-(-len(F)//cols)*h),(60,64,80,255))
    for i,(f,_) in enumerate(F): S.alpha_composite(f.crop(B).resize((w,h),0),(i%cols*w,i//cols*h))
    S.convert('RGB').save(p)
sheet(I_,O+'idle_sheet.png',3); sheet(M_,O+'move_sheet.png',4)
S=Image.new('RGBA',(150,56),(60,64,80,255)); p=S.load()
for i,n in enumerate(('saya1','saya0','katana')):
    for (x,y),c in rot(n,0).items(): p[(40,38,112)[i]+x,(14,40,26)[i]+y]=c
S.resize((1200,448),0).convert('RGB').save(O+'katana.png')
T=['# 검객 대기·이동 좌표 (이펙트용)','','192x160 캔버스 px, 발 기준 (96,148), 화면 3배, 오른쪽을 볼 때. 같은 값 = tips.json. 원본 장 = frames/','칼이 칼집 속이라 칼끝 대신 칼집 끝을 적었다.','']
for n,X in(('idle',TI),('move',TM)):
    T+=['## '+n,'','| 장 | ms | 가까운 눈 | 먼 눈 | 칼자루 끝 | 쥔 손 | 칼집 입구 | 칼집 끝 |','|---|---|---|---|---|---|---|---|']
    T+=['| f%02d | %g | %s | %s | %s | %s | %s | %s |'%(i,r['ms'],*[','.join('%g'%v for v in q) for q in(r['eyes'][0],r['eyes'][-1],r['hilt_end'],r['grip'],r['mouth'],r['saya_tip'])]) for i,r in enumerate(X)]+['']
open(O+'tips.md','w',encoding='utf-8').write('\n'.join(T)); json.dump(dict(idle=TI,move=TM),open(O+'tips.json','w'),indent=1)
for n in A2: shutil.copytree(n,O+'frames/'+n,dirs_exist_ok=True)
os.makedirs(O+'src',exist_ok=True); [shutil.copy(f,O+'src/') for f in glob.glob('*.py')]
print(TM[0],[len(r['eyes']) for r in TI+TM])
g=Image.open(O+'move.gif'); S=Image.new('RGB',(900,1320)); S.paste(L_[0].convert('RGB'),(0,0))
for i,n in enumerate((10,40,70)): g.seek(n); S.paste(g.convert('RGB'),(0,330*(i+1)))
S.save('chk.png'); print('대기↔이동 바뀌는 픽셀',sum(a!=b for a,b in zip(I_[0][0].get_flattened_data(),M_[0][0].get_flattened_data())))
