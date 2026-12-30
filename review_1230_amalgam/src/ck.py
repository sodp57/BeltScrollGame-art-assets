"""아말감 눕는 장 다시: 상체(척추·머리·어깨)를 선 자세 그대로 통째로 돌림"""
from ak import *
def lay(pel,t,ht,N,Nh,F,Fh,nk,na,nt,fk,fa,ft,sq=1.):   # t 상체 각, ht 머리 더 돌림, 나머지는 자리
    f=lambda k,o,O,d:add(O,R(sub(P[k],P[o]),d)); Q=dict(pel=pel)
    for k in('spi','nec','nsh','fsh'): Q[k]=f(k,'pel',pel,t)
    Q['hea']=f('hea','nec',Q['nec'],t+ht*.6)
    for k in('hdt','nos','jaw'): Q[k]=f(k,'hea',Q['hea'],t+ht)
    Q['nhi']=f('nhi','pel',pel,t*.6); Q['fhi']=f('fhi','pel',pel,t*.6)
    for s,(e,w,h) in(('n',(*N,Nh)),('f',(*F,Fh))): Q[s+'el'],Q[s+'wr'],Q[s+'ha']=e,w,h
    Q.update(nkn=nk,nan=na,nto=nt,fkn=fk,fan=fa,fto=ft); return Q,[]
C=[(n,m,*q) for n,m,q in[
 ('land',90,lay((104,127),-68,10,((62,136),(56,122)),(50,110),((92,101),(102,92)),(110,84),(120,122),(133,130),(141,122),(122,112),(134,114),(141,105))),
 ('bounce',80,lay((106,132),-76,8,((60,140),(48,132)),(38,124),((90,106),(104,104)),(114,97),(122,127),(135,136),(143,129),(124,118),(137,121),(144,113))),
 ('lie',460,lay((107,138),-82,6,((66,146),(52,147)),(39,147),((96,122),(110,128)),(120,133),(124,133),(133,145),(143,141),(126,127),(137,137),(146,132))),
 ('lie2',460,lay((107,138),-82,14,((66,146),(52,147)),(39,147),((94,128),(104,134)),(114,137),(125,136),(137,145),(146,139),(127,130),(141,136),(149,130))),
 ('rise',100,lay((103,138),-50,18,((66,132),(60,144)),(50,148),((106,121),(118,127)),(128,133),(119,130),(125,144),(136,145),(122,124),(130,136),(140,137))),
 ('sit',100,lay((99,136),-24,14,((66,126),(62,142)),(56,148),((112,122),(120,132)),(130,138),(114,129),(118,144),(129,146),(119,123),(126,136),(137,137)))]]
if __name__=='__main__':
    cl=lambda Q:{k:(v[0],min(v[1],148)) for k,v in Q.items()}; C=[(n,m,cl(q),o) for n,m,q,o in C]
    q2=lambda Q:[{k:(v if isinstance(v,str) else v) for k,v in d.items()} for d in kp(Q)]
    json.dump([q2(q) for _,_,q,_ in C],open('callC.json','w'),separators=(',',':')); print(open('callC.json').read())
    b=Image.open('base_in.png').convert('RGBA'); g=b.copy(); g.putalpha(g.getchannel('A').point(lambda a:a//5)); z=4; x0,y0,w,h=28,70,134,82; T=Image.new('RGB',(3*w*z,2*h*z))
    for i,(n,m,Q,no) in enumerate(C):
        c=Image.new('RGBA',(W,H),(40,44,52,255)); c.alpha_composite(g); c=c.crop((x0,y0,x0+w,y0+h)).resize((w*z,h*z),0); d=ImageDraw.Draw(c); q=lambda p:((p[0]-x0)*z,(p[1]-y0)*z); d.line([(0,(149-y0)*z),(w*z,(149-y0)*z)],fill=(110,130,110))
        for k in PAR:
            if PAR[k]: d.line([q(Q[PAR[k]]),q(Q[k])],fill=(255,150,80) if SIDE(k)=='far' else (120,200,255) if SIDE(k)=='near' else (255,255,255) if k!='nos' else (255,80,80),width=4)
        d.text((5,5),n,fill='yellow'); T.paste(c.convert('RGB'),(i%3*w*z,i//3*h*z))
    T.save('stickC.png')
