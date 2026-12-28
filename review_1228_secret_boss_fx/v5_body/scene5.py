import json,glob,math,os
from PIL import Image,ImageDraw,ImageFont
B='C:/GameDev/BeltScrollGame/art_preview/'; O='C:/temp/sboss/out3/'; R='C:/temp/sboss/rev5/'; os.makedirs(R,exist_ok=True)
bg=Image.open('C:/GameDev/BeltScrollGame/art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA'); FY=186
HI=[Image.open(p).convert('RGBA').transpose(0) for p in sorted(glob.glob(B+'hero_v2/combat_idle_se/f*.png'))]
FX={}
def fx(n):
    if n not in FX: FX[n]=([Image.open(p).convert('RGBA') for p in sorted(glob.glob(O+n+'/f*.png'))],json.load(open(O+n+'/timing.json',encoding='utf-8')))
    return FX[n]
def at(n,t,loop=False,lo=0):
    F,T=fx(n); D=T['durations']
    if t<0: return None
    if loop: t%=sum(D)
    elif lo and t>=sum(D[:lo]): t=sum(D[:lo])+(t-sum(D[:lo]))%sum(D[lo:])
    for f,d in zip(F,D):
        if t<d: return f,T['origin_in_frame']
        t-=d
def boss(im,x,lean=0,draw=0,low=0.0):                 # 자리만 보는 그림자 인형, low = 몸을 낮춘 px
    if low:
        l=Image.new('RGBA',im.size); e=boss(l,x,lean,draw); q=l.crop((0,FY-70,384,FY+6)); k=(76-low)/76; h=round(76*k); im.alpha_composite(q.resize((384,h),0),(0,FY+6-h)); return e[0],round(FY+6-(FY+6-e[1])*k)
    d=ImageDraw.Draw(im); c=(18,16,24,255); e=(52,46,62,255); y=FY
    d.ellipse((x-22,y-4,x+22,y+4),fill=(12,10,18,255))
    d.polygon([(x-14,y),(x-6+lean,y-44),(x+8+lean,y-46),(x+13,y)],fill=c,outline=e); d.polygon([(x-9+lean,y-50),(x+10+lean,y-50),(x+8+lean,y-42),(x-6+lean,y-42)],fill=c)
    d.polygon([(x-15+lean,y-53),(x+1+lean,y-62),(x+17+lean,y-53)],fill=c,outline=e)
    if draw: d.line((x+8+lean,y-28,x+46+lean,y-27),fill=(190,196,206,255))
    else: d.line((x+6+lean,y-30,x-26+lean,y-20),fill=e,width=2)
    return x+6+lean,y-49
def base(t,hx):
    im=bg.copy(); h=HI[(t//8)%len(HI)]; ImageDraw.Draw(im).ellipse((hx-20,FY-4,hx+20,FY+4),fill=(12,10,18,255)); im.alpha_composite(h,(hx-(191-96),FY-148)) if hx-95>=0 and hx+97<=384 else im.alpha_composite(h.crop((0,0,384-(hx-95),160)),(hx-95,FY-148)); return im
def pst(im,r,x,y):
    if r:
        f,o=r; l=Image.new('RGBA',im.size); l.paste(f,(int(x-o[0]),int(y-o[1]))); im.alpha_composite(l)
def out(fr,name,mul=1,step=2):
    q=[f.convert('RGB').resize((768,432),0).quantize(128,dither=0) for f in fr[::step]]
    q[0].save(R+name,save_all=True,append_images=q[1:],duration=round(step*mul*1000/60/10)*10,loop=0)
def eyes():
    fr=[]
    for t in range(240):
        p2='_p2' if t>=120 else ''; u=t%120; im=base(t,330); mv=u>=48; x=60+(min(1,(u-48)/60)*170 if mv else 0); e=boss(im,x,5 if mv and u<108 else 0)
        pst(im,at('sboss_eye'+('_trail' if mv and u<108 else '')+p2,t,True),*e); fr.append(im)
    out(fr,'eye.gif'); fr[24].convert('RGB').resize((1152,648),0).save(R+'s0.png'); fr[200].convert('RGB').resize((1152,648),0).save(R+'s1.png')
def issen():
    fr=[]
    for t in range(150):                                   # 낮추기 20 → 번쩍 20(합계 0.67초) → 발도(순간이동) → 33틱 뒤 납도
        T0=62; im=base(t,250); d=t-T0; bx=44 if d<0 else 340; e=boss(im,bx,4 if d<0 else 0,1 if 0<=d<30 else 0,14*min(1,max(0,(d+40)/14)) if d<0 else 0)
        pst(im,at('sboss_eye',t,True),*e); pst(im,at('sboss_eye_flash',t-T0+20),*e)
        if 0<=d<33: pst(im,at('sboss_issen_line',d,lo=3),0,FY-28)
        pst(im,at('sboss_issen_burst',d-33),0,FY-28); fr.append(im)
    out(fr,'issen.gif'); out(fr[18:130],'issen_slow3x.gif',3); return fr
def flur():
    fr=[]
    for t in range(120):
        im=base(t,210); d=t-46; e=boss(im,96,3 if d>-20 else 0,1 if d>=0 else 0,14*min(1,max(0,(d+40)/14)) if d<0 else 0); pst(im,at('sboss_eye_p2',t,True),*e); pst(im,at('sboss_eye_flash',d+20),*e); pst(im,at('sboss_flurry',d),96,FY); fr.append(im)
    out(fr,'flurry.gif'); out(fr[4:104],'flurry_slow3x.gif',3); return fr


T2='C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss/v4/'; TP=json.load(open(T2+'tips.json',encoding='utf-8')); BF={}
for m in('idle','move'):
    for r in TP[m]: r.setdefault('ticks',8)
import sys
import numpy as np
GH=True
EYE=int(sys.argv[1]) if len(sys.argv)>1 else 0                 # 0 가까운 눈, 1 먼 눈
def body(mv,t,x,add={},loop=False):                             # add = 장별로 늘릴 틱. → 그림, 표의 줄, 화면 좌표 변환
    R=TP[mv]; D=[r['ticks']+add.get(r.get('f',-1),0) for r in R]
    if loop: t%=sum(D)
    if t<0 or t>=sum(D): return None
    i=0
    while t>=D[i]: t-=D[i]; i+=1
    k=(mv,i)
    if k not in BF: BF[k]=Image.open(f'{T2}frames/{mv}/f{i:02d}.png').convert('RGBA')
    r=R[i]; S=lambda p:(x+p[0]-96,FY+p[1]-148); return BF[k],r,S
def scene(mv,N,x,hx,flash_at,hits,add={},p2='',x2=None,line=None,sheath=None,pre=30):
    """hits=[(틱,이펙트,뒤층?)]"""
    fr=[]; tot=sum(r['ticks']+add.get(r['f'],0) for r in TP[mv])
    for t0 in range(N):
        t=t0-pre; X=x if x2 is None or t<hits[0][0] else x2; im=base(t0,hx); act=0<=t<tot
        im2,r,S=body(mv,t,X,add) if act else body('idle',t0,X,{},True); e=S(r['eyes'][EYE])
        ImageDraw.Draw(im).ellipse((X-22,FY-4,X+22,FY+4),fill=(12,10,18,255))
        if line and GH and hits[0][0]<=t<hits[0][0]+14:            # 아트 review_a.py의 몸 잔상(세 곳, 뒤쪽부터 사라짐)
            u=t-hits[0][0]
            for gx,al,life in((112,.38,8),(172,.52,11),(232,.68,14)):
                if u<life:
                    b=np.array(body(mv,hits[0][0],gx,add)[0]).astype(float); b[...,:3]=b[...,:3]*.45+np.array((70,78,98)); b[...,3]*=al*(1-u/life); g=Image.new('RGBA',(384,216)); g.paste(Image.fromarray(b.astype('uint8'),'RGBA'),(gx-96,FY-148)); im.alpha_composite(g)
            hh=HI[(t0//8)%len(HI)]; im.alpha_composite(hh.crop((0,0,min(192,384-(hx-95)),160)),(hx-95,FY-148))   # 아서는 몸 잔상 앞
        if line and hits[0][0]<=t<line[1]: pst(im,at('sboss_issen_line',t-hits[0][0],lo=3),0,FY+line[0])
        for h,n,b in hits:
            if b and n: pst(im,at(n,t-h),0 if 'issen' in n else X,FY+(line[0] if 'issen' in n else 0))
        im.alpha_composite(im2,(X-96,FY-148)) if X-96>=0 and X+96<=384 else im.alpha_composite(im2.crop((max(0,96-X),0,min(192,480-X),160)),(max(0,X-96),FY-148))
        if not flash_at<=t<flash_at+14: pst(im,at('sboss_eye'+p2,t0,True),*e)
        pst(im,at('sboss_eye_flash_a',t-flash_at),*e)
        for h,n,b in hits:
            if not b and n: pst(im,at(n,t-h),X,FY)
        if sheath and t>=sheath: pst(im,at('sboss_iai_sheath',t-sheath),*S(r['mouth']))
        fr.append(im)
    return fr
I=scene('issen',160,70,240,20,[(40,'',1),(73,'sboss_issen_burst',1)],x2=322,line=(-38,73))
F2=scene('flurry',235,96,210,24,[(44,'sboss_slash_1',0),(70,'sboss_slash_2',0),(104,'sboss_slash_3',1)],p2='_p2')
AA=scene('iai',160,110,176,20,[(40,'sboss_iai',0)],sheath=74)
for f,n,a,b in((I,'issen',44,150),(F2,'flurry',44,190),(AA,'iai',34,130)): out(f,n+'.gif'); out(f[a:b],n+'_slow3x.gif',3)
p=30; K=[(I,'issen',(28,40,42,44,60,74)),(F2,'flurry',(44,46,48,70,72,74)),(F2,'flurry',(104,106,108,111,130,141)),(AA,'iai',(28,40,42,44,60,75))]
S=Image.new('RGB',(480*6,300*4))
for j,(f,n,ts) in enumerate(K):
    for i,t in enumerate(ts):
        x0=144 if n=='issen' and t>=40 else 0; g=f[p+t].crop((x0,60,x0+240,210)).convert('RGB').resize((480,300),0); ImageDraw.Draw(g).text((6,4),f'{n} {t}',fill=(255,235,130)); S.paste(g,(i*480,j*300))
S.save(R+'body_sheet.png')

# 칼날 잔상(반투명 픽셀)과 붉은 참격·아서의 겹침
H=np.array(HI[0])[...,3]>0
def layer(n,d,X,y=0):
    l=Image.new('RGBA',(384,216)); pst(l,at(n,d),X,FY+y); return np.array(l)[...,3]>0
for mv,h,n,X,hx in(('flurry',44,'sboss_slash_1',96,210),('flurry',70,'sboss_slash_2',96,210),('flurry',104,'sboss_slash_3',96,210),('iai',40,'sboss_iai',110,176)):
    for u in(0,2):
        b,rr,_=body(mv,h+u,X); a=np.array(b)[...,3]; m=np.zeros((216,384),bool); g=(a>8)&(a<247); y0=FY-148; yy,xx=np.nonzero(g); xx=xx+X-96; yy=yy+y0; ok=(xx>=0)&(xx<384)&(yy>=0)&(yy<216); m[yy[ok],xx[ok]]=1
        hero=np.zeros((216,384),bool); hh=H[:,:min(192,384-(hx-95))]; y1=min(216,y0+160); hero[y0:y1,hx-95:hx-95+hh.shape[1]]=hh[:y1-y0]
        fxl=layer(n,u,X); print(mv,h+u,'잔상',m.sum(),'참격과 겹침 %d%%'%(100*(m&fxl).sum()/max(1,m.sum())),'아서를 덮음 %d%%'%(100*(m&hero).sum()/hero.sum()))
