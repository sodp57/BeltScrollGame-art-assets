"""새 막기 A 자세(review_1229_guard/v3_a)에 맞춘 가드 이펙트. usage: python scene_a.py <이펙트 폴더> <출력> <cmp|kinds|weapons|table>
자리 = 막은 순간의 contact. 처음 3장은 무기의 부딪히는 자리(contact)를 따라가고 그 뒤 제자리"""
from sheet import *; from PIL import ImageOps
A_=H+'/../../../review_1229_guard/v3_a/'; T=json.load(open(A_+'table.json',encoding='utf-8')); OUT=sys.argv[2]+'/'; WHO=sys.argv[3]
PH={'s':'light','m':'heavy','l':'heavy'}; V0={'light':77,'heavy':210}; WN={'long_c1':'긴 검','short_a1':'짧은 검','axe_a1':'도끼'}
C=functools.lru_cache(None)(fr); im_=functools.lru_cache(None)(lambda w,p,i:Image.open(A_+f'frames/{w}/{p}_f{i:02d}.png').convert('RGBA'))
def idx(p,u):
    s=0
    for i,f in enumerate(T[p]):
        s+=f['ms']*.06
        if u<s-1e-6: return i
    return None
def push(p,u): v=V0[p]; t=min(max(u,0)/60,v/900); return (v*t-450*t*t)/3
def con(p,u):
    i=idx(p,u); c=(T[p][i] if i is not None else T['hold'][0])['contact']; return c[0]-push(p,u),c[1]
def pos(p,u,n=3,how='contact'):
    k=u//2; k=min(k,n-1) if n else 0; q=k*2
    if how=='contact': return con(p,q)
    x,y=T[p][0]['contact']; i=idx(p,q); f=T[p][i]; return x+f['dx']-T[p][0]['dx']-push(p,q),y+f['sink']-T[p][0]['sink']
BG_=Image.open(B+'art_preview/maps/throne_room/throne_room_bg.png').convert('RGBA').crop((90,100,210,216)); X,Y=44,104
def cell(w,k,z,e,u,flip=False,n=3,how='contact'):
    im=(ImageOps.mirror(BG_) if flip else BG_).copy(); p=PH[z]; x=X-round(push(p,u)); ImageDraw.Draw(im).ellipse((x-22,Y-4,x+22,Y+4),fill=(12,10,18,255))
    i=idx(p,u) if u>=0 else None; b=im_(w,'hold',0) if i is None else im_(w,p,i); put(im,(b,96,148),x,Y)
    if u>=0:
        px_,py_=pos(p,u,n,how)
        for nm in [f'guard_{k}_{z}'+('' if e=='none' else '_'+e)]+([] if e=='none' else [f'guard_el_{e}_{z}']):
            F=C(nm); u//2<len(F) and put(im,F[u//2],X+px_,Y+py_)
    return (ImageOps.mirror(im) if flip else im).convert('RGB')
def grid(rows,u,s=2):                      # rows=[[(글, cell 인자...)]]
    w,h=BG_.width*s,BG_.height*s; S=Image.new('RGB',(len(rows[0])*(w+4),len(rows)*(h+22)),(18,18,24)); d=ImageDraw.Draw(S)
    for j,R in enumerate(rows):
        for i,(n,a,kw) in enumerate(R): S.paste(cell(*a,u,**kw).resize((w,h),0),(i*(w+4),j*(h+22)+20)); d.text((i*(w+4)+4,j*(h+22)),n,font=FT,fill=(255,232,130))
    return S
def gif(name,rows,s=2,ms=40):
    fs=[grid(rows,u,s) for u in range(-16,44,2)]; P=Image.new('RGB',(fs[0].width,fs[0].height*2)); P.paste(fs[9],(0,0)); P.paste(fs[11],(0,fs[0].height)); P=P.quantize(255,dither=0); q=[f.quantize(palette=P,dither=0) for f in fs]
    q[0].save(OUT+name+'.gif',save_all=True,append_images=q[1:],duration=[ms]*(len(q)-1)+[400],loop=0); K=(8,9,10,12); c=Image.new('RGB',(fs[0].width,fs[0].height)); fs[9].save(OUT+f'_chk_{name}.png'); print(name,os.path.getsize(OUT+name+'.gif')//1024,'KB')
if __name__=='__main__':
    if WHO=='table':
        for z in 'sl':
            p=PH[z]; print(p)
            for f in range(len(C(f'guard_slash_{z}'))): c=con(p,2*f); print(f'  f{f:02d} 몸{idx(p,2*f)} 접점({c[0]:.1f},{c[1]:.1f}) 따라감 contact={tuple(round(v,1) for v in pos(p,2*f))} 거리 '+' '.join(f'{h}{n}:{math.hypot(pos(p,2*f,n,h)[0]-c[0],pos(p,2*f,n,h)[1]-c[1]):.1f}' for h,n in(('contact',0),('dx',3),('contact',2),('contact',3))))
    if WHO=='cmp':
        O=[('제자리',{'n':0}),('dx 3장',{'how':'dx'}),('접점 2장',{'n':2}),('접점 3장',{})]; S=[grid([[(f'{k} {n} f{u//2}',('long_c1',k,'l','none'),kw) for n,kw in O] for k in('slash','blunt')],u,2) for u in(0,2,4,6,8)]
        W=Image.new('RGB',(S[0].width*2,S[0].height*3)); [W.paste(s,(i%2*s.width,i//2*s.height)) for i,s in enumerate(S)]; W.save(OUT+'_chk_cmp.png')
    if WHO=='kinds': gif('8_guard_newpose',[[(f'{KO[k]} {w}'+(' · 불' if e=='fire' else ''),('long_c1',k,z,e),{}) for e in('none','fire') for z,w in(('s','약'),('m','강'),('l','보스'))] for k in KO])
    if WHO=='weapons': gif('9_guard_weapons_lr',[[(f'{WN[w]} {KO[k]} {t}'+(' · 왼쪽' if fl else ''),(w,k,z,'none'),{'flip':fl}) for k,z,t in(('slash','s','약'),('blunt','l','보스'),('magic','l','보스')) for w in WN] for fl in(False,True)])
