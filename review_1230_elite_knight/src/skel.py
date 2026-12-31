"""뼈대 선 시트 + 길이·각도 표. python skel.py 동작 [배율]"""
import sys,math
from PIL import Image,ImageDraw
import kmove
from krig import *
B=(36,18,190,154)
def meas(q):
    k=q['sk']; w=lambda a:(a+180)%360-180; an=lambda p,r:math.degrees(math.atan2(r[1]-p[1],r[0]-p[0])); D=math.dist
    a1,a2,b1,b2=an(k['sh'],k['e']),an(k['e'],k['h']),an(k['fsh'],k['fe']),an(k['fe'],k['fh']); s=snap(q['s'])
    return dict(up=D(k['sh'],k['e']),lo=D(k['e'],k['h']),el=w(a1-a2),wr=w(s-a2),fup=D(k['fsh'],k['fe']),flo=D(k['fe'],k['fh']),fel=w(b1-b2),fwr=w(s-b2),s=s,L=SW['L'],ext=D(k['sh'],k['h'])/(A1+A2),grip=D(k['h'],k['fh']))
def sheet(n,out,k=5,cols=5,bones=1):
    F=kmove.build(n); w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(cols*w,-(-len(F)//cols)*h),(96,96,112)); d=ImageDraw.Draw(S)
    for i,(f,ms,q) in enumerate(F):
        X,Y=i%cols*w,i//cols*h; g=f.crop(B).resize((w,h),0); S.paste(g,(X,Y),g); d.text((X+6,Y+6),f'{n} {i}  {round(ms*60/1000)}t',fill='yellow')
        if bones:
            draw(pose(**kmove.M[n][i][0])[0]); up=UP[0]
            T=lambda p:(X+(p[0]-B[0]+.5)*k,Y+(p[1]-up-B[1]+.5)*k); z=q['sk']; s=math.radians(snap(q['s'])); tip=(z['o'][0]+46*math.cos(s),z['o'][1]+46*math.sin(s)); pm=(z['o'][0]-14*math.cos(s),z['o'][1]-14*math.sin(s))
            for c,ps in(('#30e0ff',[z['fsh'],z['fe'],z['fh']]),('#ffe030',[pm,tip]),('#ff50c0',[z['sh'],z['e'],z['h']])):
                d.line([T(p) for p in ps],fill=c,width=3)
                for p in ps: x,y=T(p); d.ellipse((x-5,y-5,x+5,y+5),fill=c,outline='black')
    S.save(out); return F
if __name__=='__main__':
    n=sys.argv[1]; k=int(sys.argv[2]) if len(sys.argv)>2 else 5
    F=sheet(n,f'sk_{n}.png',k); sheet(n,f'pl_{n}.png',k,bones=0); p=None
    for i,(f,_,q) in enumerate(F):
        m=meas(q); print(i,*(f'{a}={v:.1f}' for a,v in m.items()),'' if p is None else f"ds={(m['s']-p+180)%360-180:.0f}"); p=m['s']
