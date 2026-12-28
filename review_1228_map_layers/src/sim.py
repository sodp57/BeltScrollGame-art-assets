"""층 어긋남 계산. s = 카메라가 끝에서 끝까지 갈 때 그 층이 걷는 길보다 덜 움직인 px"""
import numpy as np
from fill import fill
def shifts(trav,s): return [round(c*s/trav) for c in range(trav+1)]
def needs(F,M0,trav,sm,ss,rows):
    """화면에 실제로 드러나는 중간·하늘 자리. M0 = 중간 층 불투명(메운 뒤)"""
    H,W=F.shape; nm=np.zeros((H,W),bool); ns=nm.copy()
    for c in range(0,trav+1):
        a,b=round(c*sm/trav),round(c*ss/trav); op=~F[:,c:c+384]; nm[:,c-a:c-a+384]|=op; vis=op&~M0[:,c-a:c-a+384]; ns[:,c-b:c-b+384]|=vis
    nm[rows:]=ns[rows:]=False; return nm,ns
