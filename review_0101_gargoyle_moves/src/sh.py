import sys,glob
from PIL import Image,ImageDraw
# sh.py out k cols dirs/files
out,k,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
for p in sys.argv[4:]: L+=sorted(glob.glob(p+'/*.png')) if not p.endswith('.png') else [p]
I=[Image.open(f).convert('RGBA') for f in L]; w,h=I[0].size; rows=-(-len(I)//cols)
S=Image.new('RGB',(cols*w*k,rows*h*k),(92,92,108)); d=ImageDraw.Draw(S)
for n,(a,f) in enumerate(zip(I,L)):
    x,y=n%cols*w*k,n//cols*h*k; g=a.resize((a.width*k,a.height*k),0); S.paste(g,(x,y),g); d.text((x+3,y+3),f.replace('\\','/').split('raw/')[-1],fill='yellow')
S.save(out)
