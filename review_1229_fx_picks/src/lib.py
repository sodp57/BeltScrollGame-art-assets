import re,json,glob,functools
from PIL import Image,ImageDraw
B='C:/GameDev/BeltScrollGame/'; V=B+'art_preview/vfx/'; CAT=json.load(open(V+'flashy/catalog.json',encoding='utf-8'))
@functools.lru_cache(None)
def flashy(n):
    """→ [(그림, 기준점x, 기준점y)] 자르지 않은 조각 그대로, 기준점은 조각 안 좌표"""
    t=open(V+f'flashy/{n}.tres',encoding='utf-8').read(); at=Image.open(V+f'flashy/{n}.png').convert('RGBA'); A={}
    for m in re.finditer(r'\[sub_resource type="AtlasTexture" id="([^"]+)"\](.*?)(?=\n\[|\Z)',t,re.S):
        g=lambda k:[float(x) for x in re.search(k+r' = Rect2\(([^)]*)\)',m[2])[1].split(',')]
        r=g('region'); q=g('margin') if 'margin' in m[2] else [0,0,0,0]; A[m[1]]=(at.crop((int(r[0]),int(r[1]),int(r[0]+r[2]),int(r[1]+r[3]))),q[0],q[1])
    fr=re.findall(r'SubResource\("([^"]+)"\)',t[t.index('"frames"'):]); o=CAT[n]['origin_in_canvas']
    return [(A[k][0],o[0]-A[k][1],o[1]-A[k][2]) for k in fr]
@functools.lru_cache(None)
def vfx(n,org=None):
    t=json.load(open(V+n+'/timing.json',encoding='utf-8')); k=60/float(t.get('speed_fps') or t['fps']); o=org or t['origin_in_frame']
    return [(Image.open(p).convert('RGBA'),o[0],o[1]) for p in sorted(glob.glob(V+n+'/f*.png'))],[d*k for d in t['durations']],t.get('loop')
def put(im,f,x,y,flip=False):
    if f is None: return
    g,ox,oy=f; l=Image.new('RGBA',im.size); l.paste(g,(round(x-ox),round(y-oy))); im.alpha_composite(l)
def fat(n,t,speed=1.0,loop=False,lo=None):          # t=틱(60fps), 원래 20fps
    F=flashy(n); k=int(t*speed/3)
    if t<0: return None
    return F[k%len(F)] if loop else (F[k] if k<len(F) else None)
def vat(n,t):
    F,D,loop=vfx(n)
    if t<0: return None
    if loop: t%=sum(D)
    for f,d in zip(F,D):
        if t<d: return f
        t-=d
HD=B+'art_preview/hero_v2/'
@functools.lru_cache(None)
def hero(a):
    fs=sorted(glob.glob(HD+a+'/f*.png')); return [(Image.open(p).convert('RGBA'),96,148) for p in fs]
