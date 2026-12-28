import glob
from PIL import Image
S=Image.new('RGBA',(1200,560),(60,64,80,255))
for i,p in enumerate(('v1/idle/f00.png','idle/f00.png')):
    f=Image.open(p); S.alpha_composite(f.crop((46,64,146,157)).resize((600,558),0),(i*600,0))
S.save('cmp.png')
