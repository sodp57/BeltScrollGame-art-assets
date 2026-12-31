import sys; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/scat')
from kmove import *; from scatter import *; import parts as _p
hd=RAW['e_head']; BONE={PAL[c] for c in 'BNOY'}|{(190,96,70,255),(250,226,190,255)}
def hollow():     # 빈 투구: 얼굴 자리가 어두움
    o=dict(hd); f={k for k,c in hd.items() if c in BONE}
    g={(x+i,y+j) for x,y in f for i in(-1,0,1) for j in(-1,0,1)}
    for q in g&set(hd): o[q]=PAL['a'] if q in f else K if hd[q]==K else PAL['b']
    return o
add('k_helm',hollow()); C['k_helm']=C['e_head']
sk={k:(K if c in(LO.A['E'],LO.A['F']) else c) for k,c in RAW['skull'].items()}; add('k_skull',sk,C['skull'])
for n in('fthigh','fup','farm'): add('k_b_'+n,dict(RAW[n]),C[n])
bot=lambda n,a:max(y for _,y in LO.rot(n,round(a/3)*3%360))
#            중심 x, 바닥 줄, 각도 — 뒤(위 줄)부터 앞
REST=dict(e_cape=(92,145,70),e_fpa=(126,142,28),e_torso=(101,146,-78),e_fth=(66,144,-62),k_b_farm=(140,144,72),e_hip=(118,146,12),e_fsh=(136,147,80),e_skirt=(110,148,-72),e_fup=(54,146,74),e_ffa=(148,148,-70),
 e_ffo=(158,148,0),e_nth=(79,149,82),k_b_fthigh=(122,149,74),e_paul=(72,146,-28),k_helm=(48,149,-96),e_uarm=(60,150,64),e_nsh=(132,150,-82),e_nfo=(38,150,0),e_sword=(100,151,-2),k_skull=(114,146,10),e_farm=(88,151,80))
PILE=list(REST)
FLY=dict(e_nfo=(.03,60,2,0),e_ffo=(.03,50,2,0),e_nsh=(.04,80,3,0),e_fsh=(.04,70,3,0),e_nth=(.05,70,3,0),e_fth=(.05,90,3,0),e_hip=(.06,30,3,0),e_skirt=(.06,40,1,0),e_cape=(.06,60,1,0),e_torso=(.07,60,4,0),
 k_b_farm=(.07,150,4,-1),k_b_fthigh=(.07,110,4,0),e_paul=(.03,170,5,-1),e_fpa=(.03,150,4,0),e_uarm=(.05,130,4,0),e_fup=(.05,150,4,0),e_farm=(.05,90,4,0),e_ffa=(.05,140,4,0),k_helm=(.03,230,7,-1),k_skull=(.05,120,6,0),e_sword=(.04,130,5,0))
def home(q):
    B,_=pose(**q); draw(B); up=UP[0]; H_={n:(x,y-up,a) for n,(x,y,a) in ((n,v) for n,v in B if n!='*')}; h=next(n for n in H_ if n.startswith('e_head')); hx,hy,ha=H_.pop(h)
    v=R2((2,4),ha); H_['k_helm']=(hx,hy,ha); H_['k_skull']=(hx+v[0],hy+v[1],ha); tx,ty,ta=H_['e_torso']; H_['k_b_farm']=(tx+2,ty,ta); H_['k_b_fthigh']=(tx-1,ty+2,ta)
    od=['k_b_farm','k_b_fthigh']+[n for n,_ in B if n!='*' and n in H_]; i=[n for n,_ in B if n!='*'].index(h)+2; od[i:i]=['k_skull','k_helm']
    if 'e_sword' not in od: od.append('e_sword'); H_['e_sword']=(*pose(**q)[1]['hand'],pose(**q)[1]['s'])
    return H_,od
def mk(q): H_,od=home(q); return Scatter(H_,{n:(x,b-(bot(n,a) if n!='e_sword' else 3),a) for n,(x,b,a) in REST.items()},FLY,od,PILE)
put=lambda it:draw([(n,s) for n,s in it])
HIT=dict(M['hurt'][0][0],h='e_head0'); HIT2=dict(M['launched'][0][0],h='e_head0'); DOWN=dict(M['knockdown'][2][0],h='e_head0')
def fall(q0,ms0,q1,ms1):
    S=mk(q1); return ([(draw(pose(**q0)[0]),ms0)] if q0 else [])+[(draw(pose(**q1)[0]),ms1)]+[(put(S.items(t)),ms) for t,ms in TS]
def allof():
    c=fall(HIT,50,HIT2,60); d=fall(None,0,DOWN,60); S=mk(HIT2); f=draw(pose()[0])
    return dict(dead=c,collapse=c,dead_down=d,revive=revive(lambda k:put(S.shake(k)),c[-1][0],c,f))
if __name__=='__main__':
    A=allof(); from PIL import Image,ImageDraw
    L=A['collapse']+A['dead_down']; k=3; B=(22,40,182,156); w,h=(B[2]-B[0])*k,(B[3]-B[1])*k; S=Image.new('RGB',(6*w,-(-len(L)//6)*h),(92,92,108))
    for i,(f,_) in enumerate(L): g=f.crop(B).resize((w,h),0); S.paste(g,(i%6*w,i//6*h),g)
    S.save('C:/temp/scat/k.png'); print({n:(len(v),sum(m for _,m in v)) for n,v in A.items()},S.size,[f.getbbox() for f,_ in A['dead']][5:12])
