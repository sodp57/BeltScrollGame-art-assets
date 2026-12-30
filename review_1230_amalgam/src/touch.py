"""날아감·쓰러짐·일어남 첫 장 손질(생성 0): 해골 버클, 머리 가닥, 얼굴"""
import numpy as np
from PIL import Image
K=(13,11,17); PALT=dict(K=K,X=(191,185,145),x=(152,146,115),s=(115,106,85),g=(52,54,59),h=(35,30,32),r=(104,42,52),G=(80,80,84))
SK=['.KKKK.','KXXXxK','KXXXxK','KKxKxK','KXXxsK','.KxsK.','.KKKK.']
def rot(rows,q):
    a=np.array([list(r) for r in rows]); return np.rot90(a,q)
def put(a,rows,cx,cy,q=0):
    b=rot(rows,q); h,w=b.shape
    for y in range(h):
        for x in range(w):
            if b[y,x]!='.': a[cy-h//2+y,cx-w//2+x]=(*PALT[b[y,x]],255)
def line(a,pts):   # 가는 머리 가닥: 검정 한 줄 + 결 한 줄, 끝은 한 칸
    H=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(abs(x1-x0),abs(y1-y0),1); H+=[(round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n)) for i in range(n+1)]
    for k,(x,y) in enumerate(H):
        if a[y,x,3]: a[y,x]=(*K,255)
        if k<len(H)*.75 and a[y,x-1,3]: a[y,x-1]=(*PALT['g' if k%7 in(2,3) else 'h'],255)
        if k<len(H)*.45 and a[y,x-2,3]: a[y,x-2]=(*K,255)
B1,B2,B3=(58,46,42),(69,57,49),(89,80,65)
def flap(a,P):   # 허벅지 위로 드리운 앞자락(끝이 해진 삼각형)
    from PIL import ImageDraw
    m=Image.new('L',(a.shape[1],a.shape[0])); ImageDraw.Draw(m).polygon(P,fill=1); m=np.array(m)>0; q=np.pad(m,1); e=m&~(q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:])
    for y,x in zip(*np.nonzero(m)): a[y,x]=(*(K if e[y,x] else B3 if (x+2*y)%9==0 else B2 if (x+y//2)%4<2 else B1),255)
def hairline(a,x0,x1,y0,y1):   # 이마 쪽으로 머리칼을 조금 더 덮음(결은 회색·짙은 색)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if a[y,x,3] and tuple(a[y,x,:3])!=K: a[y,x]=(*PALT['G' if (x+y)%5==0 and y<y0+3 else 'g' if (x*2+y)%3 else 'h'],255)
def fix(i,im):
    a=np.array(im)
    if i==0:
        hairline(a,83,84,65,69); line(a,[(84,70),(83,76),(85,84),(86,92),(85,97)]); put(a,SK,100,105,0)
        for x,y in((89,70),(90,70),(93,71),(94,71)): a[y,x]=(*K,255)
        for y in range(75,80):
            for x in range(92,97):
                if a[y,x,3]: a[y,x]=(*K,255)
        a[77,93]=a[77,94]=a[78,94]=(*PALT['r'],255); a[79,94]=a[79,95]=(*PALT['X'],255)
    elif i<5:
        d=(0,0,20,29,31)[i]; hairline(a,72,73,77+d,81+d); line(a,[(74,79+d),(75,85+d),(76,92+d),(80,98+d),(82,104+d),(81,108+d)])
        F=((103,109),(113,108),(116,113),(110,114),(105,119),(102,115)) if i==1 else [(x+(0,2,3)[i-2],y+(0,6,8)[i-2]) for x,y in((103,124),(112,119),(114,124),(110,127),(107,135),(103,131))]
        flap(a,F); put(a,SK,*((102,107),(103,121),(105,127),(105,129))[i-1],1)
    else:
        hairline(a,86,86,96,101); line(a,[(86,101),(85,107),(87,114),(88,121),(87,126)]); flap(a,[(100,131),(109,126),(112,131),(108,133),(106,141),(101,138)]); put(a,SK,99,129,1)
    return Image.fromarray(a)
if __name__=='__main__':
    import sys;sys.path.insert(0,'C:/temp/fix0'); from grid import grid
    for i in range(6): fix(i,Image.open(f'e{i}.png').convert('RGBA')).save(f't{i}.png')
    grid(['C:/temp/ama/base_in.png']+[f'C:/temp/ama/t{i}.png' for i in range(6)],'C:/temp/ama/gT.png',6,3,(30,58,152,152))
