from ronin import *
# 발도 예고 여유 확인용(시안 아님): 대기보다 몇 px 더 낮출 수 있나
S=Image.new('RGBA',(4*96*5,90*5),(60,64,80,255))
for i,(d,ta) in enumerate(((0,20),(3,23),(5,26),(7,28))):
    q=with_(d,ta=ta,mouth=(101-(i>0),120.5+d),n=(76-d,144),fr=(110+d//2,141)); B,r=pose(**q); f=draw(B)
    print(d,'머리 위',f.getbbox()[1],'바닥',f.getbbox()[3]-1,'눈',eyes(B)); S.alpha_composite(f.crop((44,66,140,156)).resize((480,450),0),(i*480,0))
S.save('low.png')
