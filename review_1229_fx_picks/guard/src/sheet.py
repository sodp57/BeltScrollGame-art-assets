import sys,os,math; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../v2/src']
from lib import *; from PIL import ImageFont
IN=sys.argv[1]+'/'; FT=ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf',15)
def fr(n):
    t=json.load(open(IN+n+'/timing.json',encoding='utf-8')); return [(Image.open(p).convert('RGBA'),*t['origin_in_frame']) for p in sorted(glob.glob(IN+n+'/f*.png'))]
KO={'slash':'베기','blunt':'둔기','pierce':'찌르기','shot':'투사체','magic':'마법'}; G=hero('guard_se')[-1]; CX_,CY_=19,-62
if __name__=='__main__':
    S=Image.new('RGB',(9*200,5*190),(40,40,54)); d=ImageDraw.Draw(S)
    for j,k in enumerate(KO):
        for i,z in enumerate('sml'):
            F=fr(f'guard_{k}_{z}')
            for m,f in enumerate((1,3,5)):
                im=Image.new('RGBA',(100,95),(44,44,60,255)); put(im,G,38,92); put(im,F[min(f,len(F)-1)],38+CX_,92+CY_); S.paste(im.convert('RGB').resize((200,190),0),((i*3+m)*200,j*190)); d.text(((i*3+m)*200+4,j*190+2),f'{KO[k]} {"약강보"["sml".index(z)]} f{f}',font=FT,fill=(255,232,130))
    S.save(sys.argv[2]+'_kind.png'); E=('fire','ice','lightning','poison','dark'); S=Image.new('RGB',(9*200,5*190)); d=ImageDraw.Draw(S)
    for j,e in enumerate(E):
        for i,k in enumerate(('slash','blunt','magic')):
            A,L=fr(f'guard_{k}_m_{e}'),fr(f'guard_el_{e}_m')
            for m,f in enumerate((1,3,6)):
                im=Image.new('RGBA',(100,95),(44,44,60,255)); put(im,G,38,92); f<len(A) and put(im,A[f],38+CX_,92+CY_); put(im,L[f],38+CX_,92+CY_); S.paste(im.convert('RGB').resize((200,190),0),((i*3+m)*200,j*190)); d.text(((i*3+m)*200+4,j*190+2),f'{e} {KO[k]} f{f}',font=FT,fill=(255,232,130))
    S.save(sys.argv[2]+'_el.png')
