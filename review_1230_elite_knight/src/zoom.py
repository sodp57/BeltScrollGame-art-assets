import sys
from kmove import *
from PIL import ImageDraw
def zoom(items,out,k=6,cols=4,bx=(36,24,176,152),bg=(92,92,108,255)):
    w,h=(bx[2]-bx[0])*k,(bx[3]-bx[1])*k; S=Image.new('RGBA',(cols*w,-(-len(items)//cols)*h),bg); d=ImageDraw.Draw(S)
    for i,(t,f) in enumerate(items): S.alpha_composite(f.crop(bx).resize((w,h),0),(i%cols*w,i//cols*h)); d.text((i%cols*w+6,i//cols*h+6),t,fill='yellow')
    S.convert('RGB').save(out)
if __name__=='__main__':
    n=sys.argv[1]; F=build(n); ix=[int(v) for v in sys.argv[2].split(',')]
    zoom(([('OLD',SRC)] if n=='idle' else [])+[(f'{n} {i}',F[i][0]) for i in ix],'zz.png',k=int(sys.argv[3]) if len(sys.argv)>3 else 5,cols=3 if len(ix)<7 else 4)
