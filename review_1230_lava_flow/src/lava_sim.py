"""셰이더와 같은 계산을 파이썬으로(모양 확인·숫자 검사용)."""
import numpy as np
from PIL import Image
T='C:/temp/lavafx/tex/'; Y0=213
o=lambda n:np.array(Image.open(T+n+'.png'))
F=o('flow').astype(int);R=o('rows').astype(int);LL=R[:,0,0]*256+R[:,0,1];PAL=o('pal')[0]
def lava(t,mask,speed=14.,sy=0,x0=0):
    """t초의 용암 번호 그림. speed = 맨 앞줄 껍질 px/초. 껍질 3바퀴 : 결A 2바퀴 : 결B 4바퀴"""
    H,W=mask.shape; out=np.zeros((H,W),int)-1; ph=t*speed/(3*LL.max())
    top=mask.argmax(0); xs=np.arange(W)
    for y in range(Y0,H):
        r=min(y-Y0+sy,len(LL)-1); L=LL[r]; sh=lambda k:(xs-384+x0+int(np.floor(ph*k*L)))%L
        a=F[r,sh(2),0]/255; b=F[r,sh(4),1]/255; c=F[r,sh(3),2]//12
        v=a*.6+b*.4; m=np.digitize(v,[.27,.34,.41,.47,.61,.66,.72])   # 0..7
        m=np.array([8,9,10,12,13,14,15,16])[m]
        d=y-top; m=np.where((d<9)&(m<14),m-np.where(d<4,3,1),m)          # 물가 아래는 어둡게(바탕 그림과 같음)
        out[y]=np.where(mask[y],np.where(c>0,c,m),-1)
    return out
if __name__=='__main__':
    import sys
    m=o('lava_mask')[...,0]>0; bg=np.array(Image.open('C:/GameDev/BeltScrollGame-art-assets/review_1230_stage6_art/native/lava.png').convert('RGB'))
    fr=[]
    for t in(0,2):
        i=lava(t,m); f=bg.copy(); f[i>=0]=PAL[i[i>=0]]; fr.append(f[205:])
    lum=lambda f:(f[m[205:]]@[.299,.587,.114]).mean(); print('밝기 원본 %.1f 시안 %.1f'%(lum(bg[205:]),lum(fr[0])))
    im=np.concatenate([bg[205:],fr[0],fr[1]]); Image.fromarray(im).resize((1536,im.shape[0]*2),0).save('C:/temp/lavafx/sim.png')
