import json
from PIL import Image,ImageDraw
W='C:/GameDev/BeltScrollGame/art_preview/';MS=[64,20,15,30,30,35,35,50];B=[35,65,85,100,160,999]
R=[('long','long_c1'),('short','short_a1'),('axe','axe_a1'),('axe','axe_s1')];Z=3;S=Image.new('RGB',(130*Z*6,130*Z*4))
for r,(k,w) in enumerate(R):
    J=json.load(open(W+f'weapons/{w}/layer.json'))['frames'];K=[x for x in J if x.startswith('jump_a')][0]
    for q,f in enumerate((1,2,3,4,5,6)):
        ms=sum(MS[:f])+1;b=next(i for i,v in enumerate(B) if ms<v)
        im=Image.new('RGBA',(192,170),(40,36,48,255));im.alpha_composite(Image.open(W+f'hero_v2_nosword/jump_cleave_se/f{b:02d}.png').convert('RGBA'));L=J[K][b]
        im.alpha_composite(Image.open(W+f"weapons/{w}/{L['png']}").convert('RGBA'),(L['x'],L['y']));im.alpha_composite(Image.open(f'fx/{k}/f{f:02d}.png').convert('RGBA'))
        c=im.crop((55,35,185,165)).resize((390,390),0);ImageDraw.Draw(c).text((3,3),f'{w} {ms}ms body f{b:02d}',fill=(255,240,150));S.paste(c.convert('RGB'),(q*390,r*390))
S.save('tip_check.png');print(K)
