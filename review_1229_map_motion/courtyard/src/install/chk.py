import sys; sys.path.insert(0,'C:/temp/yard')
from yard import *
L=lambda f:np.array(Image.open(f).convert('RGB')).astype(int)
S0=17                                      # 화면 y(원본) = 배경 y + 17 (캡처 250줄)
free=N.binary_erosion(SKY|(ARCH&~CAS),np.ones((3,3)))
def thin(im,fr):
    o=0
    for w in(1,2):
        p,b,c=im[:,:-w-1],im[:,1:-w],im[:,w+1:]; h=(np.abs(p-c).max(2)<=4)&(np.abs(p-b).max(2)>10)&fr[:,1:-w]
        if w==2: h&=np.abs(im[:,2:-1]-c).max(2)>10
        o+=int(N.binary_opening(h,np.ones((7,1))).any(0).sum())
    return o
v=[]
for k in range(440):
    im=L(f's_wrap/{k:03d}.png')[S0+20:S0+122]; v.append(thin(im,free[20:122]))
t=im.copy(); x=next(x for x in range(5,380) if free[20:32,x-1:x+2].all()); t[0:12,x]=(255,0,0)
print('세로 틈 있는 장',sum(q>0 for q in v),[i for i,q in enumerate(v) if q][:8],'최대',max(v),'일부러 낸 틈',thin(t,free[20:122])-v[-1])
dyn=SKY|ARCH|N.binary_dilation(IVY,E8,1)|N.binary_dilation(FLO|POOL,E8,2)|(yy>=150)|((xx>140)&(xx<215)&(yy>115)); a0,b0=L('s_now/000.png'),L('s_new/000.png'); d=np.abs(a0-b0).max(2)>10
m=~dyn[17:200]; print('담·계단 중 지금과 다른 픽셀 %.3f%% / %d'%(100*(d[S0+17:S0+200]&m).sum()/m.sum(),m.sum()))
Image.fromarray(np.where((d[S0:S0+216]&~dyn)[...,None],(255,0,255),b0[S0:S0+216]).astype(np.uint8)).resize((1152,648),0).save('z4.png')
A=np.stack([L(f's_wrap/{k:03d}.png') for k in(0,1)]); 
