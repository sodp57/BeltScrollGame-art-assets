from ronin import *
def low(d,**k): return with_(d,**{**dict(ta=20+d*1.1,mouth=(100,116.5+d),n=(76-d*.7,144),fr=(108+d*.3,141)),**k})
def cut(d=6,**k): return {**dict(cut=1,p=(-3,4+d),pa=6,ta=20,ha=6,mouth=(92,115+d),sa=-24,n=(72,144),na=0,fr=(112,141),fa=0),**k}
SH=[ # 납도 네 장: 칼을 돌려 등을 칼집에 대고 → 칼집을 뒤로 뺀 채 끝을 넣고 → 밀어 넣음 (뒤에 닫힌 자세)
 (cut(7,hr=(35,25),cs=-118,e=1,ta=22,mouth=(84,121),sa=-20),4),
 (cut(7,hr=(23,27),cs=179,e=1,dep=5,**{'in':1},ta=20),4),
 (cut(7,hr=(27,27),cs=175,e=1,dep=19,**{'in':1},ta=21),3),
 (cut(7,hr=(32,27),cs=171,e=1,dep=34,**{'in':1},ta=22),3)]
ISSEN=[(low(2),4),(low(6),5),(low(9),11),(low(9,h='head2'),20),
 (cut(8,ta=42,ha=-14,hr=(8,27),cs=4,e=1,mouth=(92,122),sa=-10,n=(62,144),fr=(122,141),p=(0,12)),3),
 (cut(9,ta=36,ha=-10,hr=(-2,27),cs=0,e=1,mouth=(90,122),sa=-14,n=(62,144),fr=(120,141),p=(-2,12)),10),
 (cut(9,ta=35,ha=-9,hr=(0,27),cs=2,e=1,mouth=(90,122),sa=-14,n=(62,144),fr=(120,141),p=(-2,12)),6)]+SH[:1]+SH[1:]+[(low(8,sa=-24),4),(low(8),8),(low(4),10),(low(1),8)]
FLURRY=[(low(3),5),(low(7),15),(low(7,h='head2'),20),
 (cut(1,ta=2,ha=8,hr=(-105,26),cs=-140,e=-1,mouth=(90,113),sa=-20),4),(cut(5,ta=26,ha=0,hr=(-20,27),cs=-25,e=1),2),(cut(8,ta=40,ha=-12,hr=(38,27),cs=36,e=1,mouth=(90,121),sa=-8,n=(66,144),fr=(116,141)),14),
 (cut(9,ta=34,ha=-6,hr=(105,18),cs=163,e=1,mouth=(88,121),sa=-10,bk=0),10),(cut(5,ta=16,ha=2,hr=(15,27),cs=10,e=-1),2),(cut(0,ta=0,ha=4,hr=(-48,27),cs=-42,e=-1,mouth=(90,113),sa=-28),14),
 (cut(6,ta=4,ha=14,hr=(160,25),cs=186,e=1,mouth=(92,119),sa=-6,bk=0,n=(68,144)),18),(cut(8,ta=30,ha=-8,hr=(10,27),cs=30,e=1,n=(64,144),fr=(118,141)),2),(cut(9,ta=38,ha=-12,hr=(-4,27),cs=0,e=1,mouth=(88,122),sa=-14,n=(62,144),fr=(120,141),p=(0,12)),20)]+SH+[(low(8,sa=-24),4),(low(8),8),(low(4),10),(low(1),8)]
IAI=[(low(2,ta=10,mouth=(98,116),sa=2),5),(low(5,p=(-7,9),ta=-8,ha=18,mouth=(90,121),sa=16,n=(70,144),fr=(110,141)),35),
 (cut(5,ta=20,ha=2,hr=(30,27),cs=28,e=-1),2),(cut(1,ta=4,ha=2,hr=(-30,27),cs=-30,e=-1,mouth=(90,114),sa=-26),2),(cut(-1,ta=-6,ha=6,hr=(-68,27),cs=-78,e=-1,mouth=(90,112),sa=-30,n=(74,144)),16)]+SH+[(low(6),12),(low(2),10)]
AT=dict(issen=ISSEN,flurry=FLURRY,iai=IAI)
def rend(q):
    B,r=pose(**q); return draw(B),B,r
if __name__=='__main__':
    B_=(20,30,180,156); k=3
    for n,X in AT.items():
        S=Image.new('RGB',(5*160*k,-(-len(X)//5)*126*k),(60,64,80))
        for i,(q,t) in enumerate(X):
            f,_,r=rend(q); g=f.crop(B_).resize((160*k,126*k),0); S.paste(g,(i%5*160*k,i//5*126*k),g); b=f.getbbox()
            if b[3]>151 or b[0]<1 or b[2]>191 or b[1]<1: print(n,i,b)
        S.save(n+'.png')
