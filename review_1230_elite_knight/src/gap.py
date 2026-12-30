import sys; sys.path.insert(0,'C:/temp/ek2')
from kmove import *; import kpile, numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
def enclosed(im):
    a=np.array(im)[...,3]==0; L,n=nd.label(a); bg=L[0,0]; out=[]
    for i in range(1,n+1):
        if i!=bg: m=L==i; ys,xs=np.where(m); out.append((int(m.sum()),int(xs.mean()),int(ys.mean())))
    return out
if __name__=='__main__':
    N={n:[f for f,m,_ in build(n)] for n in M}; N['collapse']=[f for f,_ in kpile.collapse()]; N['revive']=[f for f,_ in kpile.revive()]
    F=[(n,i,f) for n,v in N.items() for i,f in enumerate(v)]; tot=0
    for n,i,f in F:
        e=enclosed(f)
        if e: tot+=1; print(n,i,e)
    print('frames',len(F),'with enclosed',tot)
    k=2;B=(40,40,186,152);w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGBA',(7*w,-(-len(F)//7)*h),(255,0,255,255)); d=ImageDraw.Draw(S)
    for j,(n,i,f) in enumerate(F):
        S.alpha_composite(f.crop(B).resize((w,h),0),(j%7*w,j//7*h)); d.text((j%7*w+3,j//7*h+3),f'{n}{i}',fill='white')
    S.convert('RGB').save('gap.png'); print(S.size)
