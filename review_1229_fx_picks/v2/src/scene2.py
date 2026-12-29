"""v2 비교 GIF. usage: python scene2.py <이펙트 폴더> <출력 폴더> <potion|buff|both|rare>(동시에 돌려도 됨)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from PIL import ImageFont; import v2_fx as X
IN,OUT,WHO=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/',sys.argv[3]; os.makedirs(OUT,exist_ok=True); FT=ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf',18); FY=186
@functools.lru_cache(None)
def nf(n):
    t=json.load(open(IN+n+'/timing.json',encoding='utf-8')); o=t['origin_in_frame']; return [(Image.open(p).convert('RGBA'),*o) for p in sorted(glob.glob(IN+n+'/f*.png'))],t['durations'],t['loop']
def nat(n,t):
    F,D,lp=nf(n)
    if t<0: return None
    if lp: t%=sum(D)
    for f,d in zip(F,D):
        if t<d: return f
        t-=d
HP=functools.lru_cache(None)(lambda i:(X.recolor(flashy('holy_pillar')[i][0],X.P['haste']),*flashy('holy_pillar')[i][1:]))
def pillar(t,teal):
    F=flashy('holy_pillar'); i=int(t*2/3); return None if t<0 or i>=len(F) else HP(i) if teal else F[i]
def tint(f,cols,k,on): return (X.buff_look(f[0],cols,k,on),*f[1:])
def shadow(im,x,w=20): ImageDraw.Draw(im).ellipse((x-w,FY-4,x+w,FY+4),fill=(12,10,18,255))
COL={'power':(X.P['power'][1],X.P['power'][1]),'haste':(X.P['haste'][1],X.P['haste'][1])}
SEQ=[('combat_idle_se',48,8,0,0),('walk_se',56,7,0,1.0),('run_se',48,4,0,2.6),('jump_se',36,0,1,2.0),('attack_1_se',36,3,0,0),('attack_2_se',36,3,0,0),('combat_idle_se',90,8,0,0)]
def pose(t):
    sx=0
    for a,n,d,j,v in SEQ:
        if t<n:
            F=hero(a); i=(t*len(F)//n) if not d else (t//d)%len(F) if 'attack' not in a else min(len(F)-1,t//d); return F[i],round(34*4*(t/n)*(1-t/n)) if j else 0,round(sx+v*t),a
        t-=n; sx+=v*n
    return hero('combat_idle_se')[0],0,round(sx),'combat_idle_se'
END=310; BLINK=120; TOT=sum(s[1] for s in SEQ)
def buffed(im,t,x,kinds,T0=8):
    f,up,_,_=pose(t); u=t-T0; on=26<=u<END-T0; shadow(im,x); left=END-t
    for i,k in enumerate(kinds): put(im,pillar(u-i*8,k=='haste'),x,FY)
    if on:
        p=14 if left<BLINK else 48; c=kinds[(t//p)%len(kinds)]; s=(t%p)/p
        lv=(.42 if s<.5 else 0) if left<BLINK else (0,.1,.2,.3,.2,.1)[int(s*6)]
        if left<BLINK: shine=s<.5
        else: shine=True
        f=tint(f,COL[c],lv,shine)
        for k in kinds: put(im,nat(f'buff_{k}_back',t),x,FY-up)
    put(im,f,x,FY-up)
    if on:
        for k in kinds: put(im,nat(f'buff_{k}_front',t),x,FY-up)
def corridor(sx): g=BG_; return g.crop((sx,0,sx+240,216))
def out(name,L,N,W,draw,step=3):
    fr=[]
    for t in range(0,N,step):
        sh=Image.new('RGB',(len(L)*W*2+(len(L)-1)*6,462),(18,18,24)); d=ImageDraw.Draw(sh)
        for k,s in enumerate(L): im=draw(k,t); sh.paste(im.convert('RGB').resize((W*2,432),0),(k*(W*2+6),30)); d.text((k*(W*2+6)+6,2),s,font=FT,fill=(255,232,130) if k else (200,204,214))
        fr.append(sh)
    if 'sheet' in sys.argv: return fr                 # 고칠 때는 표만(빠름)
    pal=Image.new('RGB',(fr[0].width,462*4)); [pal.paste(fr[int(len(fr)*q)],(0,i*462)) for i,q in enumerate((.1,.25,.45,.7))]; pal=pal.quantize(160,dither=0)
    q=[g.quantize(palette=pal,dither=0) for g in fr]; q[0].save(OUT+name+'.gif',save_all=True,append_images=q[1:],duration=step*1000//60,loop=0); print(name,os.path.getsize(OUT+name+'.gif')//1024,'KB'); return fr
def chk(name,fr,ks): C=Image.new('RGB',(fr[0].width,462*len(ks))); [C.paste(fr[min(len(fr)-1,i)],(0,j*462)) for j,i in enumerate(ks)]; C.resize((C.width*2//3,C.height*2//3)).save(OUT+'_chk_'+name+'.png')
M=B+'art_preview/maps/'; BG_=Image.open(M+'stage2/s2_entrance_corridor_bg.png').convert('RGBA')
if WHO=='potion':
    base=Image.open(M+'stage2/s2_camp_bg.png').convert('RGBA').crop((90,0,290,216)); I=hero('combat_idle_se')
    def dr(k,t):
        im=base.copy(); u=t-15; shadow(im,100); n=(None,None,'hp','mp')[k]; f=I[(t//8)%4]
        if k==1: put(im,fat('heal_aoe',u,1.6),100,FY)
        if n:
            put(im,nat(f'potion_{n}_back',u),100,FY); lv=(0,.45,.6,.45,.3,.15)[min(5,u//4)] if 0<=u<24 else 0
            if lv: f=tint(f,(X.P[n][1],X.P[n][1]),lv,lv>.2)
        put(im,f,100,FY); n and put(im,nat(f'potion_{n}_front',u),100,FY); return im
    fr=out('1_potion',['지금: 없음','지난 시안(고리가 넓음)','새 HP 물약','새 MP 물약'],96,200,dr); chk('1_potion',fr,(6,9,13,17,21))
if WHO in('buff','both'):
    def dr(k,t):
        sx=pose(t)[2]; im=corridor(70+sx).crop((0,0,180,216))
        if WHO=='buff' and k==0: shadow(im,90); f,up,_,_=pose(t); put(im,f,90,FY-up)
        else: buffed(im,t,90,(['power'],['haste'])[k-1] if WHO=='buff' else (['power','haste'] if k else ['power']) )
        return im
    L=['지금: 없음','축복(공격)','신속'] if WHO=='buff' else ['축복만','축복과 신속을 같이']
    n='2_buff' if WHO=='buff' else '3_buff_both'; fr=out(n,L,TOT,180,dr); chk(n,fr,(6,14,27,42,56,66,78,102))
if WHO=='rare':
    base=Image.open(M+'throne_room/throne_room_bg.png').convert('RGBA').crop((90,0,250,216)); I=hero('combat_idle_se')
    def dr(k,t):
        im=base.copy(); shadow(im,35,18); put(im,I[(t//8)%4],35,FY); x=112; r=('rare','rare','legend')[k]; put(im,vat(f'grade_glow_ground_{r}_long',t),x,FY)
        if k==1: put(im,nat('loot_beam_rare',t),x,FY)
        if k==2: put(im,fat('loot_beam_legend',t,1,True),x,FY)
        g=Image.open(B+f'art/items/ground_weapons/long_{("a1","a1","s1")[k]}.png').convert('RGBA'); put(im,(g,g.width//2,g.height//2),x,FY); put(im,vat('weapon_ground_glint_long',t),x,FY); return im
    fr=out('4_rare_weapon',['지금: 레어','새 레어','전설(통과한 것)'],144,160,dr); chk('4_rare_weapon',fr,(3,10,18,30))
