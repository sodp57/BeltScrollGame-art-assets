from PIL import Image,ImageDraw
import json
A='C:/GameDev/BeltScrollGame/art_preview/'
J=json.load(open(A+'weapons/long_c1/layer.json'))['frames']
print({k:len(v) for k,v in J.items()})
S=3
def body(d,i):return Image.open(A+f'hero_v2_nosword/{d}_se/f{i:02d}.png').convert('RGBA')
def wl(d,i,w='long_c1'):
    j=json.load(open(A+f'weapons/{w}/layer.json'))['frames'][d][i];c=Image.new('RGBA',(192,160))
    if j:c.paste(Image.open(A+f'weapons/{w}/'+j['png']).convert('RGBA'),(j['x'],j['y']))
    return c
if __name__=='__main__':
    L=[('guard',2)]+[('smash',i) for i in(3,4,5,6,7,8)]+[('attack_1',7),('attack_2',6),('finisher',0),('finisher',2),('mega_crush',7)]+[('launcher',2),('attack_3',6)]
    W=7;Q=Image.new('RGB',(W*90*S,4*100*S),(90,110,90));D=ImageDraw.Draw(Q)
    for n,(d,i) in enumerate(L):
        b=body(d,i);f=b.copy();f.alpha_composite(wl(d,i))
        for r,m in enumerate((b,f)):
            c=Image.new('RGBA',m.size,(90,110,90,255));c.alpha_composite(m);Q.paste(c.crop((65,58,155,158)).resize((90*S,100*S),0).convert('RGB'),(n%W*90*S,(n//W*2+r)*100*S))
        D.text((n%W*90*S+3,n//W*200*S+3),d+str(i),fill='yellow')
    Q.save('cand.png')
