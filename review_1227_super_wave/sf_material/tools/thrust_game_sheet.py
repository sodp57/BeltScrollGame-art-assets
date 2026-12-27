import glob,re
from PIL import Image,ImageDraw
D='C:/temp/cwgame/shots/'
def cell(n,t,L=False):
    g=glob.glob(D+f'{n}_{"L" if L else "R"}_f5_t*.png');g.sort(key=lambda p:abs(int(p[-6:-4])-t));im=Image.open(g[0]).convert('RGB');fx=882 if L else 530
    c=im.crop((fx-660,250,fx+90,530) if L else (fx-90,250,fx+660,530));ImageDraw.Draw(c).text((4,4),g[0][len(D):],fill=(255,255,0));return c
def sheet(rows,out):
    S=Image.new('RGB',(750*len(rows[0]),280*len(rows)))
    for r,R in enumerate(rows):
        for q,a in enumerate(R): S.paste(cell(*a),(q*750,r*280))
    S.save(out)
sheet([[(n,10),(n,10,True)] for n in ('none_n','none_r','none_l','holy_l','holy_short_l','holy_axe_n','bare')],'C:/temp/cwgame/color.png')
sheet([[(n,7),(n,10)] for n in ('none_l','own_long_s2','own_long_a1','own_axe_s1','own_axe_d1','own_short_a2','own_short_s1')],'C:/temp/cwgame/tips.png')
