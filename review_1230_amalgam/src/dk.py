"""아말감 날아감·쓰러짐·일어남 첫 장: 허리띠 장식(buk)·옷자락(ncl 옆, fcl 앞)·머리 가닥(hai) 관절을 더함"""
import ak; from ak import *
P.update(buk=(97,108),ncl=(83,122),fcl=(104,126),hai=(100,97)); PAR.update(buk='pel',ncl='pel',fcl='buk',hai='hea')
side=lambda k:'near' if k in('ncl',) else 'mid' if k in('buk','fcl','hai') else SIDE(k)
rig=[dict(name=k,parent=PAR[k],side=side(k),estimate=EST.get(k)) for k in PAR]
def lay(pel,t,ht,N,F,nl,fl,ncl,fcl):
    f=lambda k,o,O,d:add(O,R(sub(P[k],P[o]),d)); Q=dict(pel=pel)
    for k in('spi','nec','nsh','fsh','buk'): Q[k]=f(k,'pel',pel,t)
    Q['hea']=f('hea','nec',Q['nec'],t+ht*.6)
    for k in('hdt','nos','jaw','hai'): Q[k]=f(k,'hea',Q['hea'],t+ht)
    Q['hai']=(Q['hai'][0]*.6+Q['jaw'][0]*.4,Q['hai'][1]*.6+Q['jaw'][1]*.4) if 0 else Q['hai']
    for k in('nhi','fhi'): Q[k]=f(k,'pel',pel,t*.6)
    for s,(e,w,h),(k,a,o) in(('n',N,nl),('f',F,fl)): Q.update({s+'el':e,s+'wr':w,s+'ha':h,s+'kn':k,s+'an':a,s+'to':o})
    Q.update(ncl=ncl,fcl=fcl); return {k:(v[0],min(v[1],148)) for k,v in Q.items()}
C=[('air0',lay((98,106),-30,-4,((62,104),(52,91),(43,79)),((112,80),(125,76),(136,68)),((108,121),(112,136),(123,135)),((122,111),(133,122),(143,116)),(86,121),(112,120))),
 ('air1',lay((102,110),-60,2,((62,124),(48,115),(36,107)),((103,80),(116,75),(128,69)),((118,121),(130,131),(140,125)),((122,103),(135,110),(143,102)),(96,126),(119,112))),
 ('land',lay((104,127),-68,10,((62,136),(56,122),(50,110)),((98,100),(110,93),(120,85)),((120,122),(133,131),(142,124)),((122,111),(135,114),(142,106)),(100,144),(120,117))),
 ('bounce',lay((106,132),-76,8,((60,140),(48,132),(38,124)),((97,106),(110,102),(121,95)),((122,127),(135,136),(144,129)),((124,117),(137,121),(145,113)),(103,147),(122,123))),
 ('lie',lay((107,138),-82,6,((66,146),(52,147),(39,147)),((98,120),(110,121),(121,117)),((124,133),(133,145),(143,141)),((126,126),(138,137),(147,132)),(105,148),(123,130))),
 ('rise',lay((103,138),-50,18,((66,132),(60,144),(50,148)),((110,116),(124,118),(136,121)),((119,130),(125,144),(136,145)),((122,122),(131,135),(141,137)),(98,148),(117,126)))]
kq=lambda Q:[dict(label=k,x=round(Q[k][0]/W,3),y=round(Q[k][1]/H,3)) for k in PAR]
if __name__=='__main__':
    js=lambda o:json.dumps(o,separators=(',',':')); print(js(rig[-4:])); print(js(kq(P)[-4:])); [print(js(kq(q))) for _,q in C]
    b=Image.open('base_in.png').convert('RGBA'); z=4; x0,y0,w,h=28,60,124,92; T=Image.new('RGB',(3*w*z,2*h*z))
    for i,(n,Q) in enumerate(C):
        c=Image.new('RGB',(w*z,h*z),(40,44,52)); d=ImageDraw.Draw(c); q=lambda p:((p[0]-x0)*z,(p[1]-y0)*z); d.line([(0,89*z),(w*z,89*z)],fill=(110,130,110))
        for k in PAR:
            if PAR[k]: d.line([q(Q[PAR[k]]),q(Q[k])],fill=(120,255,120) if k in('buk','ncl','fcl','hai') else (255,150,80) if side(k)=='far' else (120,200,255) if side(k)=='near' else (255,255,255) if k!='nos' else (255,80,80),width=4)
        d.text((5,5),n,fill='yellow'); T.paste(c,(i%3*w*z,i//3*h*z))
    T.save('stickD.png')
