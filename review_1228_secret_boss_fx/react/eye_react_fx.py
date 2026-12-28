"""12/29 검객 안광 셋: 꺼짐(무너짐), 켜짐·커짐(되살아남). 통과한 안광의 flame()·색을 그대로 씀. usage: python eye_react_fx.py <출력 폴더(BSG 밖)>"""
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__)); G={'__name__':'lib','__file__':H}
src=open(H+'/../secret_boss_fx.py',encoding='utf-8').read(); exec(src[:src.index('def eye(out)')],G)
new,put,flame,save,WH,PK,CR,DK=(G[k] for k in('new','put','flame','save','WH','PK','CR','DK')); T=math.tau
def head(a,o,n=3):
    for i,c in enumerate((WH,WH,PK)[:n]): put(a,o[0]+i,o[1],c)
def p1(a,o,p,s=1.0): flame(a,*o,(9+1.5*math.sin(p))*s,(6+math.sin(p+1))*s,1.7*s**.6,p); head(a,o)
def p2(a,o,p,s=1.0):                                   # s=1 이면 sboss_eye_p2와 같은 불꽃
    k=1.75*s; flame(a,*o,(9+1.5*math.sin(p))*k,(6+math.sin(p+1))*k,1.7*k**.8,p); flame(a,o[0]-1,o[1]-1,(8+2*math.sin(p+2))*k*.7,(9+2*math.sin(p*2))*k*.8,1.6,p+2); head(a,o)
def out_(O):                                           # 심지가 먼저 꺼지고 불꽃만 떠올라 흩어짐. 화면에 고정(머리를 안 따라감)
    W,Hh,o=52,52,(42,42); F=[]
    a=new(W,Hh); p1(a,o,0,1.25); F.append(a)
    for i,(lift,L,th) in enumerate(((3,12,2.0),(7,11,1.6),(12,8,1.1),(17,5,.7))):
        a=new(W,Hh); x,y=o[0]-3-lift*.55,o[1]-1-lift; n=int(L*2)
        for c,f,k in((DK,1,1),(CR,.7,.8),(PK,.3,.45))[:3 if i<2 else 2]:
            for j in range(int(n*k)):
                s=j/n; t=th*math.sin(math.pi*min(1,s+.18))*f
                for q in(-t,0,t): put(a,x-L*.6*s+1.2*math.sin(i+s*5),y-L*s+q*.5,c)
        for u,v in((-2,-1),(3,-4),(-7,-6)): put(a,x+u-i,y+v+3-2*i,CR if i<2 else DK)
        F.append(a)
    F.append(new(W,Hh)); save(O,'sboss_eye_out',F,[4,3,4,5,5,1],o,False,'무너짐 0틱에 한 번, 첫 장의 눈 자리에 고정. 4틱에 눈빛이 꺼지고 불씨만 떠오름')
def light(O):                                          # 점 → 꺼질 듯 → 붙음 → 평소 안광
    W,Hh,o=36,26,(29,18); F=[]
    for m in('dot','dot2','low','.45','1.35','1.1'):
        a=new(W,Hh)
        if m=='dot': put(a,*o,CR)
        elif m=='dot2': [put(a,o[0]+x*q,o[1]+y*q,PK if q<3 else CR) for x,y in((1,0),(-1,0),(0,1),(0,-1)) for q in(1,2,3)]; put(a,*o,WH)
        elif m=='low': put(a,*o,PK); put(a,o[0]-1,o[1]-1,DK)
        else: p1(a,o,{'.45':3.9,'1.35':4.7,'1.1':5.5}[m],float(m))
        F.append(a)
    save(O,'sboss_eye_light',F,[5,3,5,4,4,4],o,False,'되살아남 4틱에 한 번, 끝나면 sboss_eye 반복. 장마다 눈을 따라감')
def flare(O):                                          # 평소 → 움츠림 → 크게 터짐 → 2페이즈 크기
    W,Hh,o=80,62,(70,52); F=[]
    a=new(W,Hh); p1(a,o,0,.55); F.append(a)
    for s,p in((1.75,.6),(1.55,1.6),(1.3,3.0),(1.12,4.6)):
        a=new(W,Hh); p2(a,o,p,s); i=len(F)
        for j,(ux,uy) in enumerate(((-1,-.35),(-.75,-.85),(-.3,-1))):
            r=11+6*i+3*j; put(a,o[0]+ux*r,o[1]+uy*r,(PK,CR,CR,DK)[i-1]); i<3 and put(a,o[0]+ux*(r-1),o[1]+uy*(r-1),(CR,CR,DK)[i-1])
        F.append(a)
    save(O,'sboss_eye_flare',F,[3,3,4,4,4],o,False,'되살아남 51틱에 한 번, 끝나면 sboss_eye_p2 반복. 장마다 눈을 따라감')
if __name__=='__main__': [f(sys.argv[1]) for f in(out_,light,flare)]
