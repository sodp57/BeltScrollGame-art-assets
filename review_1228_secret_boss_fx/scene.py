import json,glob,math,os
from PIL import Image,ImageDraw,ImageFont
B='C:/GameDev/BeltScrollGame/art_preview/'; O='C:/temp/sboss/out/'; R='C:/temp/sboss/rev/'; os.makedirs(R,exist_ok=True)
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
eyes(); a=issen(); b=flur()
S=Image.new('RGB',(768*3,432*3)); P=[Image.open(R+'s0.png'),Image.open(R+'s1.png'),a[49],a[63],a[80],a[62+33+1],a[62+33+5],b[46+13],b[46+27]]
for i,p in enumerate(P): S.paste(p.convert('RGB').resize((768,432),0),((i%3)*768,(i//3)*432))
S.save(R+'scene_sheet.png')
