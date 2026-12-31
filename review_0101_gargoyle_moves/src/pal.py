from PIL import Image
import numpy as np
PAL=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in '262a48 1b1f36 474e69 343a58 667185 525973 8b97a2 3b425a 7e8997 07091a 9eabb2 b1bbbf 0e1126 02020b 874f45 872224'.split()]; RED=PAL[-2:]; P=np.array(PAL[:-2])
def fix(im):
    a=np.array(im.convert('RGBA')); m=a[...,3]>127; c=a[...,:3].astype(int); red=m&(c[...,0]-c[...,2]>25)
    d=((c[:,:,None]-P[None,None])**2*np.array([.3,.59,.11])).sum(-1).argmin(-1); q=P[d]
    lo=c[...,1]>50; q[red&lo]=RED[0]; q[red&~lo]=RED[1]
    o=np.zeros_like(a); o[...,:3]=np.where(m[...,None],q,0); o[...,3]=m*255; return Image.fromarray(o)
