"""아말감 막대(192x160). 가까운 팔 = 화면 왼쪽의 큰 팔"""
import json,math,sys
from PIL import Image,ImageDraw
W,H=192,160
P=dict(pel=(97,109),spi=(97,97),nec=(100,84),hea=(105,79),hdt=(106,69),nos=(113,84),jaw=(110,92),nsh=(85,85),nel=(80,104),nwr=(78,121),nha=(80,136),fsh=(111,93),fel=(117,104),fwr=(121,114),fha=(126,127),
 nhi=(91,112),nkn=(94,127),nan=(89,140),nto=(95,147),fhi=(105,111),fkn=(112,121),fan=(105,133),fto=(116,138))
PAR=dict(pel=None,spi='pel',nec='spi',hea='nec',hdt='hea',nos='hea',jaw='hea',nsh='nec',nel='nsh',nwr='nel',nha='nwr',fsh='nec',fel='fsh',fwr='fel',fha='fwr',nhi='pel',nkn='nhi',nan='nkn',nto='nan',fhi='pel',fkn='fhi',fan='fkn',fto='fan')
EST=dict(nec='NECK',nos='NOSE',nsh='RIGHT SHOULDER',nel='RIGHT ELBOW',nwr='RIGHT ARM',fsh='LEFT SHOULDER',fel='LEFT ELBOW',fwr='LEFT ARM',nhi='RIGHT HIP',nkn='RIGHT KNEE',nan='RIGHT LEG',fhi='LEFT HIP',fkn='LEFT KNEE',fan='LEFT LEG')
SIDE=lambda k:'mid' if k in('nec','nos') else 'far' if k[0]=='f' else 'near' if k[0]=='n' else 'mid'
rig=[dict(name=k,parent=PAR[k],side=SIDE(k),estimate=EST.get(k)) for k in PAR]
R=lambda v,d:(v[0]*math.cos(math.radians(d))-v[1]*math.sin(math.radians(d)),v[0]*math.sin(math.radians(d))+v[1]*math.cos(math.radians(d)))
add=lambda a,b:(a[0]+b[0],a[1]+b[1]); sub=lambda a,b:(a[0]-b[0],a[1]-b[1]); L=lambda a,b:math.dist(P[a],P[b])
def ik(r,t,a,b,s,tag,no,sl=2.5):
    d=math.dist(r,t); m=a+b-.05
    if d>m+sl or d<abs(a-b)-sl: no.append('%s %.0f/%.0f'%(tag,d,m))
    d=max(abs(a-b)+.05,min(m,d)); g=math.atan2(t[1]-r[1],t[0]-r[0])+s*math.acos(max(-1,min(1,(a*a+d*d-b*b)/(2*a*d)))); return r[0]+a*math.cos(g),r[1]+a*math.sin(g)
def E(pel=P['pel'],nec=P['nec'],hr=0,N=P['nwr'],nr=0,F=P['fwr'],fr=0,na=P['nan'],nt=0,fa=P['fan'],ft=0,ne=1,fe=1,nk=-1,fk=-1,ns=(0,0),fs=(0,0),jr=0):
    """hr 머리 돌림(+ = 숙임), N/F 손목, nr/fr 손 각, nt/ft 발 각"""
    no=[]; t=math.degrees(math.atan2(nec[0]-pel[0],pel[1]-nec[1]))-math.degrees(math.atan2(3,25)); Q=dict(pel=pel,nec=nec,spi=((pel[0]+nec[0])/2-1.5,(pel[1]+nec[1])/2))
    Q['hea']=add(nec,R(sub(P['hea'],P['nec']),t*.5+hr*.6))
    for k in('hdt','nos','jaw'): Q[k]=add(Q['hea'],R(sub(P[k],P['hea']),t*.4+hr+(jr if k=='jaw' else 0)))
    Q['nsh']=add(add(nec,R(sub(P['nsh'],P['nec']),t)),ns); Q['fsh']=add(add(nec,R(sub(P['fsh'],P['nec']),t)),fs)
    for k in('nhi','fhi'): Q[k]=add(pel,R(sub(P[k],P['pel']),t*.3))
    for s,w,a,e in(('n',N,nr,ne),('f',F,fr,fe)):
        Q[s+'el']=ik(Q[s+'sh'],w,L(s+'sh',s+'el'),L(s+'el',s+'wr'),e,s+'팔',no); Q[s+'wr']=w; Q[s+'ha']=add(w,R(sub(P[s+'ha'],P[s+'wr']),a))
    for s,a,r,k in(('n',na,nt,nk),('f',fa,ft,fk)):
        Q[s+'an']=a; Q[s+'kn']=ik(Q[s+'hi'],a,L(s+'hi',s+'kn'),L(s+'kn',s+'an'),k,s+'다리',no); Q[s+'to']=add(a,R(sub(P[s+'to'],P[s+'an']),r))
    return Q,no
def D(**k): q=dict(P); q.update(k); q.setdefault('spi',((q['pel'][0]+q['nec'][0])/2,(q['pel'][1]+q['nec'][1])/2)); return q,[]
def walk(i):
    def foot(p,cx,gy):   # p 0..8: 0~4 딛음(뒤로 3.35칸씩), 5~7 앞으로
        if p<=4: return (cx+6.7-3.35*p,gy-(1.5 if p==4 else 0)),(-22 if p==0 else 18 if p==4 else 0)
        return (cx-6.7+[4.5,9,12.5][p-5],gy-[6,8,4][p-5]),[30,8,-18][p-5]
    na,nt=foot(i,92,140); fa,ft=foot((i+4)%8,106,133); up=[1,2.5,1,-.5][i%4]; c=math.cos(i*math.pi/4)   # c=1: 가까운 발이 앞 → 가까운 손은 뒤
    return E(pel=(98,108.5+up),nec=(103+.6*c,84.5+up*.9),N=(80-8*c,120+up*.6-1.5*abs(c)),nr=8*c,F=(121+6*c,113+up*.6-1.5*abs(c)),fr=-10*c,ns=(-1.5*c,0),fs=(1.5*c,0),na=na,nt=nt,fa=fa,ft=ft,hr=3)
A=[('move%d'%i,143,*walk(i)) for i in range(8)]+[(n,m,*E(**k)) for n,m,k in[
 ('h0',83,dict(pel=(94,110),nec=(90,85),hr=-26,jr=10,N=(70,116),nr=25,F=(112,106),fr=-55,ns=(-1,0))),
 ('h1',167,dict(pel=(94,111),nec=(94,87),hr=-6,N=(73,121),nr=15,F=(114,113),fr=-20)),
 ('air0',100,dict(pel=(96,108),nec=(84,87),hr=-30,jr=8,N=(92,112),nr=-60,F=(113,99),fr=-70,na=(107,132),nt=-55,fa=(119,125),ft=-50,ns=(0,0))),
 ('air1',400,dict(pel=(98,112),nec=(77,100),hr=-46,N=(88,119),nr=-70,F=(108,97),fr=-90,na=(118,119),nt=-65,fa=(125,111),ft=-60)),
 ('up',100,dict(pel=(94,121),nec=(104,101),hr=2,N=(92,134),nr=-20,F=(126,128),fr=-10,na=(88,141),fa=(110,136))),
 ('d_reel',150,dict(pel=(94,109),nec=(87,85),hr=-38,jr=14,N=(66,112),nr=40,F=(110,102),fr=-80,ns=(-1,0)))]]
B=[(n,m,*(E(**k) if 'NEC' not in k else D(**{a:b for a,b in k.items() if a!='NEC'}))) for n,m,k in[
 ('ready',100,dict(pel=(96,111),nec=(99,88),hr=4,N=(72,117),nr=20,F=(121,112),fr=-25)),
 ('wind',250,dict(pel=(93,113),nec=(91,91),hr=2,N=(54,85),nr=172,ne=-1,F=(116,107),fr=-60,ns=(-3,0),fs=(-1,0))),
 ('wind2',150,dict(pel=(92,113),nec=(89,91),hr=4,N=(50,83),nr=168,ne=-1,F=(115,106),fr=-65,ns=(-3,1),fs=(-1,0))),
 ('hit',100,dict(pel=(101,114),nec=(113,94),hr=-12,jr=12,N=(141,103),nr=-85,F=(113,117),fr=40,ns=(12,4),fs=(-6,0),ne=1,na=(86,139),nt=14,fa=(114,134))),
 ('follow',133,dict(pel=(101,115),nec=(113,97),hr=-6,N=(134,116),nr=-50,F=(110,120),fr=40,ns=(11,4),fs=(-6,0),na=(87,139),nt=8,fa=(114,134))),
 ('s_fall',80,dict(pel=(97,104),nec=(106,81),hr=6,N=(121,70),nr=-80,F=(135,82),fr=-70,ns=(5,-3),fs=(2,-4),ne=-1,fe=1,na=(83,129),nt=35,fa=(106,127),ft=20)),
 ('s_hit',250,dict(pel=(95,121),nec=(110,103),hr=14,N=(111,134),nr=-10,F=(131,130),fr=10,ns=(5,2),na=(86,140),fa=(112,134))),
 ('s_push',150,dict(pel=(95,119),nec=(107,99),hr=6,N=(102,132),nr=-6,F=(128,127),fr=0,ns=(3,1),na=(87,140),fa=(111,134))),
 ('s_rise',120,dict(pel=(96,114),nec=(103,92),hr=3,N=(86,126),nr=0,F=(124,120),fr=-5,na=(88,140),fa=(108,134))),
 ('land',90,dict(NEC=1,pel=(106,128),nec=(80,130),spi=(93,125),hea=(73,127),hdt=(64,130),nos=(73,117),jaw=(80,119),nsh=(80,138),nel=(68,146),nwr=(55,141),nha=(43,134),fsh=(86,122),fel=(92,112),fwr=(94,103),fha=(98,91),nhi=(108,133),nkn=(121,125),nan=(133,131),nto=(139,123),fhi=(111,125),fkn=(122,115),fan=(133,117),fto=(138,108))),
 ('lie',460,dict(NEC=1,pel=(107,136),nec=(80,137),spi=(94,134),hea=(72,136),hdt=(62,139),nos=(71,127),jaw=(79,128),nsh=(82,143),nel=(68,148),nwr=(52,147),nha=(39,146),fsh=(86,130),fel=(98,128),fwr=(107,131),fha=(118,133),nhi=(110,140),nkn=(124,133),nan=(134,143),nto=(142,137),fhi=(113,134),fkn=(126,126),fan=(136,134),fto=(143,127))),
 ('sit',100,dict(NEC=1,pel=(100,137),nec=(86,115),spi=(91,126),hea=(90,109),hdt=(88,99),nos=(98,112),jaw=(95,120),nsh=(74,119),nel=(69,133),nwr=(64,145),nha=(54,148),fsh=(97,121),fel=(108,125),fwr=(113,133),fha=(122,141),nhi=(99,141),nkn=(114,130),nan=(121,144),nto=(131,144),fhi=(106,137),fkn=(120,124),fan=(128,136),fto=(138,136))),
 ('d_knees',150,dict(NEC=1,pel=(94,128),nec=(97,104),spi=(93,116),hea=(102,101),hdt=(105,92),nos=(108,108),jaw=(104,115),nsh=(82,106),nel=(77,124),nwr=(80,139),nha=(84,148),fsh=(108,113),fel=(114,125),fwr=(117,135),fha=(122,145),nhi=(90,131),nkn=(100,145),nan=(85,146),nto=(76,148),fhi=(101,130),fkn=(112,141),fan=(98,140),fto=(90,142))),
 ('d_top',120,dict(NEC=1,pel=(88,130),nec=(110,118),spi=(99,121),hea=(117,119),hdt=(125,114),nos=(122,128),jaw=(116,132),nsh=(103,125),nel=(108,140),nwr=(121,145),nha=(133,147),fsh=(119,124),fel=(130,133),fwr=(138,138),fha=(148,141),nhi=(86,134),nkn=(90,147),nan=(75,145),nto=(66,147),fhi=(93,132),fkn=(99,143),fan=(84,140),fto=(75,141))),
 ('d_lie',900,dict(NEC=1,pel=(83,138),nec=(110,136),spi=(97,133),hea=(119,137),hdt=(129,136),nos=(122,146),jaw=(115,146),nsh=(105,141),nel=(116,148),nwr=(130,148),nha=(143,148),fsh=(114,133),fel=(127,131),fwr=(137,134),fha=(149,137),nhi=(80,141),nkn=(67,147),nan=(54,144),nto=(45,148),fhi=(83,135),fkn=(70,137),fan=(58,136),fto=(49,139)))]]
kp=lambda Q:[dict(label=k,x=round(Q[k][0]/W,3),y=round(Q[k][1]/H,3)) for k in PAR]
if __name__=='__main__':
    js=lambda o:json.dumps(o,separators=(',',':')); open('call.txt','w').write('RIG '+js(rig)+'\nFIRST '+js(kp(P))+'\nA ['+',\n'.join(js(kp(q)) for _,_,q,_ in A)+']\nB ['+',\n'.join(js(kp(q)) for _,_,q,_ in B)+']\n')
    b=Image.open('base_in.png').convert('RGBA'); g=b.copy(); g.putalpha(g.getchannel('A').point(lambda a:a//4)); z=3; x0,y0,w,h=34,58,124,96
    for nm,F in(('A',A),('B',B)):
        T=Image.new('RGB',(5*w*z,3*h*z))
        for i,(n,m,Q,no) in enumerate(([('base',0,P,[])] if nm=='A' else [])+F):
            c=Image.new('RGBA',(W,H),(40,44,52,255)); c.alpha_composite(b if n=='base' else g); c=c.crop((x0,y0,x0+w,y0+h)).resize((w*z,h*z),0); d=ImageDraw.Draw(c); q=lambda p:((p[0]-x0)*z,(p[1]-y0)*z)
            d.line([(0,(149-y0)*z),(w*z,(149-y0)*z)],fill=(110,130,110))
            for k in PAR:
                if PAR[k]: d.line([q(Q[PAR[k]]),q(Q[k])],fill=(255,150,80) if SIDE(k)=='far' else (120,200,255) if SIDE(k)=='near' else (255,255,255),width=3)
            d.text((5,5),n+' '+';'.join(no),fill='yellow'); T.paste(c.convert('RGB'),(i%5*w*z,i//5*h*z))
            if no or max(v[1] for v in Q.values())>149: print(nm,n,no,round(max(v[1] for v in Q.values())))
        T.save(f'stick{nm}.png')
