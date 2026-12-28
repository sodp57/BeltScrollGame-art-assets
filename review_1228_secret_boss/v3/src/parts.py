"""해골 병사를 대기 f00 픽셀에서 부위로 나눔(생성 0). 좌표 = 192x160 캔버스"""
from PIL import Image
G='C:/GameDev/BeltScrollGame/art_preview/enemy_v2/skeleton/'
W,H=192,160
SRC=Image.open(G+'idle/f00.png').convert('RGBA'); P=SRC.load()
for _y in range(H):                                        # 거의 같은 검정 7개를 하나로(22색 -> 17색)
    for _x in range(W):
        if P[_x,_y][3] and max(P[_x,_y][:3])<12: P[_x,_y]=(7,6,6,255)
        if P[_x,_y][:3]==(83,204,204): P[_x,_y]=(232,40,36,255)          # 안광: 청록 → 붉은색
def inpoly(x,y,pg):
    c=False; j=len(pg)-1
    for i in range(len(pg)):
        (xi,yi),(xj,yj)=pg[i],pg[j]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: c=not c
        j=i
    return c
def part(x,y):
    # 머리
    if y<=85: return 'helmet'
    if y<=92 and x>=107: return 'helmet'
    if y<=93 and 88<=x<=94 and not(y>=90 and x<=90) and not(y>=92 and x<=93): return 'helmet'
    if x==106 and 86<=y<=91: return 'skull'
    if y<=97 and 95<=x<=105 and not(y==97 and x>104) and not(y>=93 and x<=95): return 'jaw' if y>=95 and x>=98 else 'skull'
    # 칼 든 팔
    ua={94:(80,81),95:(80,85),96:(80,86),97:(80,86),98:(80,85),99:(79,84),100:(79,83),101:(78,82),102:(77,81),103:(76,81),104:(74,80),105:(73,79),106:(73,79),107:(73,79)}
    if y in ua and ua[y][0]<=x<=ua[y][1]: return 'uarm'
    if 108<=y<=118 and x<=(80 if y<117 else 81) and not(y>=117 and x<=74): return 'farm'
    if y>=117 and y<=126 and x<=83: return 'hand'
    # 칼
    if 126<=y<=130 and 103<=x<=109 and (P[x,y][0]>P[x,y][2]+8 or y<=129 and x>=104 and P[x,y][0]<20 and y<129): return 'far_thigh'
    if inpoly(x+.5,y+.5,[(81,126),(84,120),(87,119),(90,123),(100,127),(112,131),(126,139),(126,142),(116,142),(86,129),(84,132),(80,132)]): return 'sword'
    # 먼 팔
    if y>=101 and inpoly(x+.5,y+.5,[(104,101),(108,101),(109,108),(120,117),(120,124),(110,124),(110,118),(102,110),(102,107)]): return 'far_arm'
    # 다리
    if y>=133 and x>=98: return 'far_foot'
    if y>=117 and x>=99 and not(y<119 and x<101): return 'far_thigh'
    if y>=127 and 84<=x<=93: return 'near_leg'
    if y>=127 and x<=92: return 'near_leg'
    if y>=111: return 'hip'
    return 'torso'
NAMES=['far_foot','far_thigh','far_arm','near_leg','hip','torso','skull','jaw','helmet','uarm','farm','sword','hand']
PT={n:{} for n in NAMES}
for y in range(H):
    for x in range(W):
        if P[x,y][3]: PT[part(x,y)][x,y]=P[x,y]
K=(7,6,6,255)
# 칼에 가려진 먼 정강이(칼이 내려가면 보임)
B1,B2,B3=(143,127,108,255),(96,77,66,255),(124,103,85,255)
PT['far_shin']={}
for y,x0,x1 in((129,104,109),(130,103,108),(131,102,107),(132,101,106),(133,101,105),(134,100,105),(135,100,104),(136,100,104)):
    for x in range(x0,x1+1): PT['far_shin'][x,y]=K if x in(x0,x1) else (B1 if x==x0+1 else B2 if x==x1-1 else B3)
def compose(moves,order=['far_shin']+NAMES,extra=None):
    """moves: 부위 -> (dx,dy) 또는 함수(x,y)->(dx,dy)"""
    o={}
    for n in order:
        f=moves.get(n,(0,0))
        for (x,y),c in PT[n].items():
            d=f(x,y) if callable(f) else f; o[x+d[0],y+d[1]]=c
            if callable(f) and (x,y+1) in PT[n]:           # 늘어난 자리는 위 픽셀을 이어 그림
                e=f(x,y+1)
                for k in range(y+d[1]+1,y+1+e[1]): o[x+d[0],k]=c
    # 틈 메움: 원래 몸이던 자리인데 비었고 이웃 셋 이상이 차 있으면 외곽선 색
    for _ in range(2):
        add={}
        for (x,y) in list(o):
            for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if q not in o and P[q[0],q[1]][3] and (sum(r in o for r in((q[0]+1,q[1]),(q[0]-1,q[1]),(q[0],q[1]+1),(q[0],q[1]-1)))>=3 or (q[0],q[1]+1) in o and (q[0],q[1]-1) in o): add[q]=K
        o.update(add)
    if extra: extra(o)
    im=Image.new('RGBA',(W,H)); px=im.load()
    for (x,y),c in o.items():
        if 0<=x<W and 0<=y<H: px[x,y]=c
    return im
if __name__=='__main__':
    import colorsys
    S=Image.new('RGBA',(W,H)); q=S.load()
    for i,n in enumerate(NAMES):
        r=tuple(int(v*255) for v in colorsys.hsv_to_rgb(i*5%13/13,.8,1))+(255,)
        for (x,y),c in PT[n].items(): q[x,y]=r if sum(c[:3])>60 else tuple(v//2 for v in r[:3])+(255,)
    S.crop((66,70,130,152)).resize((64*11,82*11),0).save('parts.png'); print({n:len(PT[n]) for n in NAMES}, list(compose({}).split()[3].tobytes())==list(SRC.split()[3].tobytes()) and all(compose({}).getpixel(k)==P[k] for n in NAMES for k in PT[n]))
