from seg import *
FC=[(15,19,30),(19,24,31),(21,30,35),(14,18,28),(26,32,40),(34,40,48),(9,11,19)]
f=np.zeros((H,W),bool)
for c in FC: f|=(a==c).all(2)
f&=(yy<165)
f&=~((xx<18)&(yy>68))                                   # 왼쪽 끝 바위
f&=~((xx>150)&(xx<278)&(yy>48)&(yy>70-.9*(xx-160)*(xx<190)-0)&(xx<275)&(yy>46+np.abs(xx-215)*.55))   # 가운데 큰 바위
f&=~((xx>=384+66)&(yy>70)&(xx>384+118-(yy-70)*.42+0))  # 골짜기 오른쪽 절벽
f&=~((xx>384+118)&(yy>64)); f&=~(xx>384+147-(yy>32)*20)
f&=~((yy>124)&(xx<405))
s=N.binary_opening(N.uniform_filter(f.astype(float),3)>.5,np.ones((2,2)))&f
s&=~((yy>69)&(xx>464-(yy-70)*.18)); f&=~((yy>69)&(xx>464-(yy-70)*.18)); q=(xx>182)&(xx<202)&(yy>45)&(yy<58); s&=~q; f&=~q
l,n=N.label(s|f,None); z=N.sum(s|f,l,range(1,n+1)); FAR=np.isin(l,1+np.nonzero(z>=26)[0])
lim=(yy>69)&(xx>464-(yy-70)*.18)|((xx>182)&(xx<202)&(yy>45)&(yy<58))
hole=~FAR; l,n=N.label(hole,E8); z=N.sum(hole,l,range(1,n+1)); FAR|=np.isin(l,1+np.nonzero(z<9)[0])&(yy<110)&~lim
if __name__=='__main__':
    v=a.copy()*2; v=v.clip(0,255); v[FAR]=v[FAR]//2+np.array((0,110,40)); o=Image.fromarray(v.astype(np.uint8)).crop((0,0,560,170)).resize((1680,510),0); o.save('m.png')
