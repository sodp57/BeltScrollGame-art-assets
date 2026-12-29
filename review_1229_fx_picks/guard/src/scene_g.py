"""가드 비교 GIF. usage: python scene_g.py <이펙트 폴더> <출력 폴더> <1|2>"""
from sheet import *; import sys
OUT,WHO=sys.argv[2]+'/',sys.argv[3]; os.makedirs(OUT,exist_ok=True); BG_=Image.open(B+'art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA').crop((100,100,200,216)); EN={'none':'무','fire':'불','ice':'얼음','lightning':'번개','poison':'독','dark':'어둠'}
def cell(t,spec):
    im=BG_.copy(); u=t-12; k,z,e=spec if spec else(None,'s','none'); R_=lambda u:0 if u<0 or not spec else {'s':1,'m':2,'l':4}[z]*max(0,1-u/{'s':10,'m':16,'l':26}[z]); x=36-round(R_(u)); fx=36-round(R_(min(u,5))); ImageDraw.Draw(im).ellipse((x-20,99,x+20,107),fill=(12,10,18,255)); put(im,G,x,103)
    if u>=0:
        if not spec: put(im,vat('guard_spark',u),x+10,103-39)
        else:
            i=u//2; A=C(f'guard_{k}_{z}'+('' if e=='none' else '_'+e)); i<len(A) and put(im,A[i],fx+CX_,103+CY_)
            if e!='none': L=C(f'guard_el_{e}_{z}'); i<len(L) and put(im,L[i],fx+CX_,103+CY_)
    return im.convert('RGB').resize((200,232),0)
C=functools.lru_cache(None)(fr)
if WHO=='1': ROW=[[('지금',None)]+[(f'{KO[k]} {w}{" · 불" if e=="fire" else ""}',(k,z,e)) for e in('none','fire') for z,w in(('s','약'),('m','강'),('l','보스'))] for k in KO]; name='5_guard_step1'
else: ROW=[[(f'{KO[k]} · {EN[e]}',(k,'m',e)) for e in EN] for k in KO]; name='6_guard_step2'
fs=[]
for t in range(0,56,2):
    S=Image.new('RGB',(len(ROW[0])*204,len(ROW)*254),(18,18,24)); d=ImageDraw.Draw(S)
    for j,R in enumerate(ROW):
        for i,(n,s) in enumerate(R): S.paste(cell(t,s),(i*204,j*254+20)); d.text((i*204+4,j*254),n,font=FT,fill=(255,232,130) if s else (200,204,214))
    fs.append(S)
fs[8].save(OUT+f'_chk_{name}.png'); pal=Image.new('RGB',(fs[0].width,fs[0].height*2)); pal.paste(fs[7],(0,0)); pal.paste(fs[10],(0,fs[0].height)); pal=pal.quantize(255,dither=0); q=[f.quantize(palette=pal,dither=0) for f in fs]
q[0].save(OUT+name+'.gif',save_all=True,append_images=q[1:],duration=[40]*(len(q)-1)+[400],loop=0); print(name,os.path.getsize(OUT+name+'.gif')//1024,'KB')
