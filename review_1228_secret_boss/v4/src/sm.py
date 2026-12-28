from atk import *
R=[(n,i) for n in AT for i,(q,_) in enumerate(AT[n]) if 'sm' in q]; S=Image.new('RGB',(5*184*3,2*150*3),(60,64,80))
for k,(n,i) in enumerate(R):
    g=rend(AT[n][i][0])[0]; B=draw([b for b in pose(**AT[n][i][0])[0] if b[0]=='smear']); print(n,i,B.getbbox(),[sum(1 for x in range(192) if B.getpixel((x,y))[3]) for y in range(140,149)])
    g=g.crop((6,8,190,158)).resize((552,450),0); S.paste(g,(k%5*552,k//5*450),g)
S.save('sm.png')
