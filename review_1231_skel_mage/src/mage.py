import sys; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/smage'); sys.path.insert(0,'C:/temp/scat')
from mmove import *; import mrig; from scatter import *; import parts as _p
from mpile import _q,_s,_s as S0      # m_slv·m_fslv(대기 모습 소매 부품)도 여기서 구워짐
hd=RAW['m_head']; CLO={PAL[c] for c in CL}|{K}
f={k for k,c in hd.items() if c not in CLO}; g={(x+i,y+j) for x,y in f for i in(-1,0,1) for j in(-1,0,1)}
add('x_hood',{k:(PAL['g'] if k in g else c) for k,c in hd.items()},NECK)
add('x_skull',{k:(K if c in(LO.A['E'],LO.A['F']) else c) for k,c in RAW['skull'].items()},C['skull'])
for n in('fthigh','fup','farm'): add('x_b_'+n,dict(RAW[n]),C[n])
bot=lambda n,a:max(y for _,y in LO.rot(n,round(a/3)*3%360))
REST=dict(m_back=(97,148,70),m_fth=(62,146,-40),x_b_farm=(140,145,66),m_skirt=(92,149,76),m_fslv=(134,148,48),m_fsh=(146,148,72),m_torso=(108,146,-74),m_slv=(70,149,-62),x_b_fthigh=(120,148,76),x_b_fup=(82,148,-70),m_nsh=(86,149,-72),
 m_ffo=(156,148,6),m_nfo=(44,149,0),x_hood=(54,148,-40),staff=(104,147,-3),m_ffist=(148,149,30),m_nhand=(62,149,60),x_skull=(112,144,10))
PILE=list(REST)
FLY=dict(m_nfo=(.03,60,2,0),m_ffo=(.03,50,2,0),m_nsh=(.04,90,3,0),m_fsh=(.04,80,3,0),m_fth=(.05,90,3,0),m_skirt=(.06,40,1,0),m_back=(.06,40,1,0),m_torso=(.07,60,4,0),m_slv=(.05,120,2,0),m_fslv=(.05,120,2,0),
 m_nhand=(.05,150,4,-1),m_ffist=(.05,150,4,0),x_b_farm=(.07,150,4,-1),x_b_fthigh=(.07,110,4,0),x_b_fup=(.07,140,4,-1),x_hood=(.03,190,1,-1),x_skull=(.05,130,6,0),staff=(.04,130,5,0))
def home(q):
    B,r=pose(**q); draw(B); up=mrig.UP[0]; H_={it[1][0]:tuple(it[1][1:]) for it in B if it[0]=='part'}; h=next(n for n in H_ if n.startswith('m_head')); hx,hy,ha=H_.pop(h); v=R2((3,-7),ha)
    z=r['sk']; w=lambda a:(a+180)%360-180
    H_['x_hood']=(hx,hy,ha); H_['x_skull']=(hx+v[0],hy+v[1],ha); H_['m_slv']=(*z['e'],(w(r['u']-_q['u'])+w(r['f']-_q['f']))/2); H_['m_fslv']=(*z['fe'],(w(r['fu']-_q['fu'])+w(r['ff']-_q['ff']))/2); H_['staff']=(*z['o'],r['s'])
    tx,ty,ta=H_['m_torso']
    for i,n in enumerate(('x_b_farm','x_b_fthigh','x_b_fup')): H_[n]=(tx+i*2-2,ty-4+i*3,ta)
    H_={n:(x,y-up,a) for n,(x,y,a) in H_.items()}
    od=['x_b_farm','x_b_fthigh','x_b_fup','m_fslv']+[it[1][0] for it in B if it[0]=='part' and it[1][0] in H_]; i=od.index('m_torso')+1; od[i:i]=['x_skull','x_hood']; od.insert(od.index('m_ffist'),'staff'); od.append('m_slv'); return H_,od
def mk(q): H_,od=home(q); return Scatter(H_,{n:(x,b-(bot(n,a) if n!='staff' else 3),a) for n,(x,b,a) in REST.items()},FLY,od,PILE)
put=lambda it,orb=0:draw([('fn',staff,(s[:2],s[2],orb)) if n=='staff' else ('part',(n,*s)) for n,s in it])
HIT=dict(M['hurt'][0][0],h='m_head0'); HIT2=dict(M['launched'][0][0],h='m_head0'); DOWN=dict(M['knockdown'][2][0],h='m_head0')
def fall(q0,ms0,q1,ms1):
    S=mk(q1); return ([(draw(pose(**q0)[0]),ms0)] if q0 else [])+[(draw(pose(**q1)[0]),ms1)]+[(put(S.items(t)),ms) for t,ms in TS]
def allof():
    c=fall(HIT,50,HIT2,60); d=fall(None,0,DOWN,60); S=mk(HIT2); f=draw(pose(**M['idle'][0][0])[0])
    return dict(dead=c,collapse=c,dead_down=d,revive=revive(lambda k:put(S.shake(k)),c[-1][0],c,f))
