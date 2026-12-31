from build import *
L=[('claw2',7),('claw',8),('claw3',3),('hurt',2),('hurt',4),('hurt',6)]+[('fly',i) for i in range(2,13)]+[('dive',i) for i in range(1,9)]+[('land',i) for i in range(0,8)]
S=Image.new('RGB',(6*W*2,-(-len(L)//6)*H*2),(92,92,108))
for j,(n,i) in enumerate(L):
    g=load(n,i).resize((W*2,H*2),0); S.paste(g,(j%6*W*2,j//6*H*2),g); ImageDraw.Draw(S).text((j%6*W*2+4,j//6*H*2+4),f'{n}{i}',fill='yellow')
S.save('v1.png')
