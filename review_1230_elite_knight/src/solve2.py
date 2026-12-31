"""먼 손=날밑 쪽, 앞손=자루 끝 쪽. 바라는 칼 원점 O·각도 s에서 두 팔이 편안한 자리를 찾음"""
import math,json
from krig import *
w=lambda a:(a+180)%360-180
def cost(q,O,s0,tw0,ext):
    _,r=pose(**q); k=r['sk']; o=k['o']
    if r['gap']>0 or math.dist(k['h'],q['H'])>.6: return None
    d1,d2=math.dist(k['sh'],k['h']),math.dist(k['fsh'],k['fh'])
    if d1>A1+A2-.4 or d2>B1+B2-.3: return None
    a,b=w(r['s']-r['f']),w(r['s']-r['ff']); f1,f2=w(r['u']-r['f']),w(r['fu']-r['ff'])
    if f1<-1 or f2<-1: return None
    c=math.dist(o,O)+abs(r['s']-s0)*.3+9*abs(q["tw"]-tw0)
    c+=max(0,f1-95)*.25+max(0,f2-95)*.25+max(0,abs(a+30)-62)*.3+max(0,abs(b+30)-62)*.3
    if ext==2: c+=max(0,.9-d1/(A1+A2))*60
    if ext==1: c+=max(0,.92-d1/(A1+A2))*60+max(0,.85-d2/(B1+B2))*40
    return c,dict(H=[round(v,1) for v in q['H']],s=r['s'],tw=q['tw']),[round(v) for v in(f1,f2,a,b)],round(d1/(A1+A2),2),round(d2/(B1+B2),2),[round(v) for v in o]
def solve(q,ext):
    O,s0,tw0=q['H'],q['s'],q['tw'] if 'tw' in q else 0; best=None
    for tw in(-.2,0,.2,.4,.6,.8,1):
        for s in range(s0-9,s0+10,3):
            c_,s_=math.cos(math.radians(s)),math.sin(math.radians(s))
            for dx in range(-14,15,1):
                for dy in range(-12,13,1):
                    if best and math.hypot(dx,dy)+abs(s-s0)*.3>=best[0]: continue
                    r=cost({**q,'two':2,'s':s,'tw':tw,'H':(O[0]+dx-8.5*c_,O[1]+dy-8.5*s_)},O,s0,tw0,ext)
                    if r and(best is None or r[0]<best[0]): best=r
    return best
if __name__=='__main__':
    import os
    if os.path.exists('attack_fix.json'): os.remove('attack_fix.json')
    import kmove
    out={}
    for i,(q,t) in enumerate(kmove.M['attack']):
        if q.get('two'):
            r=solve(q,1 if 8<=i<=11 else 2 if 3<=i<=7 else 0); print(i,q['H'],q['s'],r)
            if r: out[i]={**r[1],'two':2}
    json.dump(out,open('attack_fix.json','w'))
