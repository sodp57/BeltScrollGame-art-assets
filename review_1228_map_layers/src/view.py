import sys; from PIL import Image; import numpy as np
def comp(z,c,tr,sm,ss,H=None):
    F,M,Mi,Si,e=[z[k] for k in('F','M','Mi','Si','e')]; a,b=round(c*sm/tr),round(c*ss/tr)
    o=Si[:,c-b:c-b+384].copy(); m=M[:,c-a:c-a+384]; o[m]=Mi[:,c-a:c-a+384][m]; f=F[:,c:c+384]; o[f]=e[:,c:c+384][f]; return o.astype(np.uint8)
if __name__=='__main__':
    n,tr,sm,ss=sys.argv[1],*map(int,sys.argv[2:5]); z=dict(np.load(n+'.npz')); h=z['F'].shape[0]; cs=[0,tr//3,tr*2//3,tr]
    print('c0 다른 픽셀',int((comp(z,0,tr,sm,ss)!=z['e'][:,:384]).any(-1).sum()))
    im=Image.new('RGB',(384*4+8,h*4+8))
    for i,c in enumerate(cs): im.paste(Image.fromarray(comp(z,c,tr,sm,ss)).resize((768,h*2),0),((i%2)*776,(i//2)*(h*2+8)))
    im.save(n+'_view.png')
