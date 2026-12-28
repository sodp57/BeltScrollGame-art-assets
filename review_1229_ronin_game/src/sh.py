import json
from PIL import Image,ImageDraw
def sheet(name,d,items,cols=4):
    L={}
    for l in open(d+'/frames.jsonl',encoding='utf-8'):
        r=json.loads(l); L[(r['cs'],r['mv'],r['t'])]=r
    W,H=576,300; S=Image.new('RGB',(W*cols,H*-(-len(items)//cols)))
    for j,(c,mv,t) in enumerate(items):
        r=min((q for (a,b,u),q in L.items() if a==c and b==mv and q['k']%3==0),key=lambda q:abs(q['t']-t)); im=Image.open(f"{d}/{c}_{r['k']:03d}.png").convert('RGB').crop((0,60,1152,660)).resize((W,H),0)
        ImageDraw.Draw(im).text((5,5),f"{c} {mv} {r['t']} {r['fx']}",fill=(255,235,130)); S.paste(im,(j%cols*W,j//cols*H))
    S.save(name)
sheet('s1.png','A',[(c,'issen',t) for c in('issen_r','issen_l','issen_cam') for t in(28,41,60,76)]+[('move_r','move',30),('move_r','move',60),('move_l','move',30),('move_l','move',60)])
sheet('s2.png','B',[(c,'flurry',t) for c in('flurry_r','flurry_l') for t in(47,73,107,111)]+[(c,'iai',t) for c in('iai_r','iai_l') for t in(28,42,45,76)])
sheet('s3.png','C',[(c,m,t) for c in('hit_r','hit_l') for m,t in(('hurt',6),('launched',9),('knockdown',20),('wake_up',10))]+[(c,m,t) for c in('revive_r','revive_l') for m,t in(('collapse',3),('collapse',60),('revive',15),('revive',56))]+[('dead_r','dead',t) for t in(3,12,30,70)])
