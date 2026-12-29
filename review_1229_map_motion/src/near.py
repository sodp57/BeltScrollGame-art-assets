from seg import *
def cleanair():
    A=air&~((r+g+b<135)&(sat>9.6)); l,k=N.label(A); s=N.sum(A,l,range(1,k+1))                      # 나무 속 작은 회색 점은 나무
    for i,v in enumerate(s,1):
        if v<14: A[l==i]=0
    l,k=N.label(~A,np.ones((3,3))); s=N.sum(~A,l,range(1,k+1))
    for i,v in enumerate(s,1):
        if v<7: A[l==i]=1
    l,k=N.label(A); keep=np.unique(l[:138,540:740]); T=np.isin(l,keep[keep>0]); A[:,770:]&=T[:,770:]&(N.uniform_filter(A.astype(float),5)>.45)[:,770:]; A[:138,770:830]|=(air&(r+g+b>165))[:138,770:830]; return A
AIR=cleanair(); SOL=~AIR
# 달: 하늘 쪽으로
moon=((r>75)&(r-g>45)|(r>55)&(r-g>25))&((XXm:=np.arange(W)[None,:]-632)**2+(np.arange(H)[:,None]-24)**2<24.5**2)
if __name__=='__main__':
    o=np.where(AIR[...,None],(60,90,200),a).astype(np.uint8); o[moon]=(255,255,0)
    for x in range(0,888,20): o[90:145,x]=(0,255,0) if x%100 else (255,255,255)
    Image.fromarray(np.concatenate([o[60:145,:444],o[60:145,444:],o[:60,444:]])).resize((444*5,230*5),0).save('near.png')
    f=(g<=24)&(r>=28)&(r-g>=15)
    for n,(x,y) in enumerate([(55,52),(265,52),(393,32),(560,52),(712,52)]): print(n,f[y:y+60,x:x+40].sum())
