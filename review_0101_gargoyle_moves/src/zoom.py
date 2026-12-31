import sys
from PIL import Image
# zoom.py out cols name:i,j,..
L=[]
for a in sys.argv[3:]:
    n,i=a.split(':'); L+=[f'frames/{n}/f{int(k):02d}.png' for k in i.split(',')]
c=int(sys.argv[2]); S=Image.new('RGB',(c*170*3,-(-len(L)//c)*136*3),(92,92,108))
for j,f in enumerate(L): g=Image.open(f).crop((11,18,181,154)).resize((510,408),0); S.paste(g,(j%c*510,j//c*408),g)
S.save(sys.argv[1])
