from fit import *
from PIL import ImageDraw
import math
def lay(b,h,wa,w,two): return J.layer(b,h,wa,two,w)
MC=cand.body('mega_crush',7); G2=cand.body('guard',2); ID=cand.body('combat_idle',0); A9=cand.body('attack_3',10); L2=cand.body('launcher',2); S5=cand.body('super_finisher',9)
def fistpaint(m,f):
    a=np.array(m); g={}
    J.fist(g,f)
    for (x,y),c in g.items(): a[y,x]=(*c,255)
    return Image.fromarray(a)
if __name__=='__main__':
    L=[]
    for w in('long_c1','short_a1','axe_a1'):
        L+=[lay(G2,(112,97),76,w,False)]
        for wa in(62,74): L.append(lay(MC,(116,111),wa,w,False))
        L.append(lay(A9,(112,112),66,w,False))
        L+=[fistpaint(lay(ID,(94,120),wa,w,False),(94+24*math.cos(math.radians(wa)),120-24*math.sin(math.radians(wa)))) for wa in(35,50)]
        L+=[lay(G2,(113,99),-70,w,False),lay(L2,(114,102),-64,w,False)]
    S=3;W=8;Q=Image.new('RGB',(W*78*S,3*118*S))
    for n,m in enumerate(L):
        c=Image.new('RGBA',m.size,(90,110,90,255));c.alpha_composite(m);Q.paste(c.crop((72,42,150,160)).resize((78*S,118*S),0).convert('RGB'),(n%W*78*S,n//W*118*S))
    Q.save('pose.png')
