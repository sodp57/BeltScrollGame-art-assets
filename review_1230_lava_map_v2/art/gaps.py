# 원본 칸 단위. 가장 가까운 가로 간격, 걷는 점프(120px=40칸)·달리기(192px=64칸) + 봐주기 24px(8칸) 로 건너지는 줄
import json,sys,math
d=json.load(open(sys.argv[1],encoding='utf-8')); O=d['order']; W=d['walk']; DR=d['drift']
def yr(r,x):
    P=W[r]; x=min(max(x,P[0][0]),P[-1][0])
    for a,b in zip(P,P[1:]):
        if x<=b[0]:
            t=(x-a[0])/(b[0]-a[0]); return a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t
def rows(r,ox,oy,side):  # y -> 끝 x
    P=W[r]; o={}
    x=P[0][0]
    while x<=P[-1][0]:
        t,b=yr(r,x)
        for y in range(math.ceil(t+oy),int(b+oy)+1):
            o[y]=max(o.get(y,-1e9),x+ox) if side=='R' else min(o.get(y,1e9),x+ox)
        x+=.5
    return o
def dist(A,B,vx):  # 가장자리 어디서든 가로로 vx칸 뛰어 B에 8칸 안이면 성공한 줄 수
    n=0
    for y,x in A.items():
        lx=x+vx
        if any(math.hypot(max(bx-lx,0),by-y)<=8 for by,bx in B.items()): n+=1
    return n
for i in range(len(O)-1):
    for da in ((0,DR) if O[i][3]==2 else (0,)):
        for db in ((0,DR) if O[i+1][3]==2 else (0,)):
            A=rows(O[i][0],O[i][1]+da,O[i][2],'R'); B=rows(O[i+1][0],O[i+1][1]+db,O[i+1][2],'L')
            E=min((math.hypot(max(bx-x,0),by-y),bx-x,y,by) for y,x in A.items() for by,bx in B.items()); H=[B[y]-A[y] for y in A if y in B]
            def back(vx):
                n=0
                for y,x in B.items():
                    if any(math.hypot(max((x-vx)-ax,0),ay-y)<=8 for ay,ax in A.items()): n+=1
                return n
            print(f"{O[i][0]:>10}->{O[i+1][0]:<10} 가까움 {E[0]*3:5.0f}px 가로최소 {min(H,default=0)*3:5.0f}px | 줄 {len(A)}: 걷기 {dist(A,B,40)} 달리기 {dist(A,B,64)} | 되돌아 {len(B)}: 걷기 {back(40)} 달리기 {back(64)}  offs {da},{db}")
