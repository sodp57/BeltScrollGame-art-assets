import glob,os,gifpal
from PIL import Image,ImageDraw
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_skeleton_game/'; os.makedirs(O,exist_ok=True)
D={'attack':'A2','chop2':'A2','thrust':'B2','hurt':'B2','down':'B2','revive':'C2','dead':'D2','free':'D2','summon':'E2'}
S=[('attack',['attack_r','attack_l'],90),('chop2',['chop2_r','chop2_l'],99),('thrust',['thrust_r','thrust_l'],84),('hurt',['hurt_r','hurt_l'],45),('knockdown',['down_r','down_l'],96),('collapse_revive',['revive_r','revive_l'],264),('dead',['dead_r'],105),('free_fight',['free_r'],417),('commander_summon',['summon'],327)]
def load(c,t): return Image.open(f"C:/temp/skl/{D[c.split('_')[0]]}/{c}_{t:03d}.png").convert('RGB').crop((0,110,1152,690))
for n,cs,T in S:
    F=[]
    for t in range(0,T+1,3):
        fr=[]
        for c in cs:
            p=f"C:/temp/skl/{D[c.split('_')[0]]}/{c}_{t:03d}.png"
            if not os.path.exists(p): continue
            im=load(c,t)
            if len(cs)==2: im=im.crop((140,80,140+880,580)) 
            fr.append(im)
        if len(fr)<len(cs): break
        w=sum(f.width for f in fr)+6*(len(fr)-1); o=Image.new('RGB',(w,fr[0].height),'white'); x=0
        for f in fr: o.paste(f,(x,0)); x+=f.width+6
        F.append(o.resize((o.width*2//3,o.height*2//3),0))
    gifpal.save(F,[50]*len(F),O+n+'.gif'); print(n,len(F),F[0].size,os.path.getsize(O+n+'.gif')//1024,'KB')
    if n in('attack','chop2','thrust','commander_summon','knockdown','hurt'):
        k=[F[i] for i in {'attack':(6,10,11,13),'chop2':(6,10,21,23),'thrust':(6,10,11,14),'commander_summon':(8,13,24,50),'knockdown':(3,10,18,25),'hurt':(0,2,4,7)}[n]]
        s=Image.new('RGB',(F[0].width,F[0].height*4)); [s.paste(f,(0,i*F[0].height)) for i,f in enumerate(k)]; s.save('s_'+n+'.png')
