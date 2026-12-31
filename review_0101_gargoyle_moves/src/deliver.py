import json,os,shutil,glob
from PIL import Image,ImageDraw
O='C:/GameDev/BeltScrollGame-art-assets/review_0101_gargoyle_moves/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O); shutil.copytree('frames',O+'frames'); shutil.copy('sheet.png',O)
tm=json.load(open('frames/timing.json')); BG=(92,92,108)
F={n:[Image.open(f'frames/{n}/f{i:02d}.png') for i in range(len(tm[n]['ms']))] for n in tm}
hero=Image.open(sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/*.png'))[0]).convert('RGBA').transpose(0)
old=[Image.open(f).convert('RGBA') for f in sorted(glob.glob('C:/GameDev/BeltScrollGame/art_preview/enemy_v2/gargoyle/idle/*.png'))]
def save(n,fr,ms):
    p=Image.new('RGB',(fr[0].width,fr[0].height*3)); 
    for k in range(3): p.paste(fr[k*(len(fr)-1)//2],(0,fr[0].height*k))
    p=p.quantize(128); fr=[f.quantize(palette=p,dither=0) for f in fr]; fr[0].save(O+n,save_all=True,append_images=fr[1:],duration=ms,loop=0,disposal=1)
def seq(names,k=4,slow=1,hold=0):
    fr=[];ms=[]
    for n in names:
        for i,t in enumerate(tm[n]['ms']):
            c=Image.new('RGB',(192*k,(160-14)*k),BG); g=F[n][i].resize((192*k,160*k),0); c.paste(g,(0,-14*k),g); fr.append(c); ms.append(int(round(t*slow/10))*10)
    return fr,ms
save('idle_move.gif',*seq(['idle']*2+['move']*3)); save('attack.gif',*seq(['idle','attack'])); save('attack_slow3x.gif',*seq(['attack'],slow=3))
save('awaken.gif',*seq(['statue','awaken','idle'])); save('dead.gif',*seq(['idle','dead'])); save('dead_slow3x.gif',*seq(['dead'],slow=3)); save('dead_down.gif',*seq(['knockdown','dead_down']))
save('hurt_down_up.gif',*seq(['idle','hurt','launched','knockdown','wake_up']))
# 급강하: 엔진이 줄 높이·이동을 흉내낸 것(20ms)
cum=[0]
for t in tm['leap']['ms']: cum.append(cum[-1]+t)
T0,T1,T2=450,1010,1260; PK,D=34,120; k=3
fr=[]
for t in range(0,cum[-1]+400,20):
    i=max(j for j in range(len(cum)-1) if cum[j]<=min(t,cum[-1]-1))
    if t<T0: h=x=0
    elif t<T1: u=(t-T0)/(T1-T0); h=PK*(1-(1-u)**2); x=D*.12*u
    elif t<T2: u=(t-T1)/(T2-T1); h=PK*(1-u**1.6); x=D*(.12+.88*u)
    else: h=0;x=D
    W,H=330,190; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); d.line((0,181,W,181),fill=(74,74,88)); d.ellipse((96+x-28,176,96+x+28,184),fill=(66,66,80))
    c.paste(hero,(D+58,180-150),hero); g=F['leap'][i]; c.paste(g,(int(x),int(180-150-h)),g); fr.append(c.resize((W*k,H*k),0))
save('leap_dive.gif',fr,20)
save('leap_dive_slow3x.gif',fr,60)
def strip(n,name,cols,k=4):
    L=F[name]; b=[min(f.getbbox()[0] for f in L),min(f.getbbox()[1] for f in L),max(f.getbbox()[2] for f in L),152]; w,h=(b[2]-b[0]+6)*k,(b[3]-b[1]+6)*k; S=Image.new('RGB',(cols*w,-(-len(L)//cols)*h),BG); d=ImageDraw.Draw(S)
    for i,f in enumerate(L): g=f.crop((b[0]-3,b[1]-3,b[2]+3,b[3]+3)).resize((w,h),0); S.paste(g,(i%cols*w,i//cols*h),g); d.text((i%cols*w+5,i//cols*h+4),f'{i} {tm[name]["ms"][i]}ms',fill='yellow')
    S.save(O+n)
strip('attack_4x.png','attack',5); strip('leap_3x.png','leap',5,3); strip('awaken_4x.png','awaken',4); strip('dead_4x.png','dead',5); strip('move_4x.png','move',4)
S=Image.new('RGB',(4*130*4,110*4),BG)
for j,g in enumerate((old[0],hero,F['statue'][0],F['idle'][0])): q=g.crop((31,46,161,156)).resize((520,440),0); S.paste(q,(j*520,0),q)
S.save(O+'size_compare.png')
for f in sorted(os.listdir(O)): print(f,os.path.getsize(O+f)//1024 if os.path.isfile(O+f) else '')
print(cum, max(f.getbbox()[2] for f in F['attack'])-96)
im=Image.new('RGB',(990*2,570*3))
for j,t in enumerate((300,700,1000,1120,1240,1300)): im.paste(fr[t//20],(j%2*990,j//2*570))
im.save('v.png')
