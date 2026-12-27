"""새 대기 8장: 숨(어깨·머리가 시차를 두고 오르내림) + 어깨 덜그럭 + 턱 딱딱 + 칼끝 끄덕 + 눈빛. 발은 고정"""
import os
from PIL import Image,ImageDraw
from parts import *
MS=[150,110,110,110,150,70,70,110]
torso=[0,0,1,1,2,2,1,0]; head=[0,0,0,1,2,2,2,1]; hip=[0,0,0,1,1,1,1,0]
arm  =[0,1,1,2,2,1,1,0]; armx=[0,0,0,0,0,-1,0,0]        # 칼 든 어깨: f05에서 툭
far  =[0,0,1,1,2,2,2,1]; tip=[0,0,1,1,2,1,0,0]; jaw=[0,0,0,0,0,1,0,1]
eye  =[0,0,0,1,2,2,1,0]
E1,E2,E3=(83,204,204,255),(120,232,228,255),(194,250,244,255)
def frame(i):
    t,h,a,ax=torso[i],head[i],arm[i],armx[i]
    def sw(x,y): return ax,a+(0 if x<98 else (tip[i]+1)//2 if x<112 else tip[i])
    def tor(x,y): return 0,(t if y<107 else min(t,hip[i]+1) if y<110 else hip[i])
    def thigh(x,y): return 0,(hip[i] if y<121 else 0)
    def hp(x,y): return (1 if i in(3,4,5) and y>=121 and x<=98 else 0),hip[i]
    def fa(x,y): return 0,(t if y<107 else far[i])
    m=dict(torso=tor,skull=(0,h),helmet=(0,h if i!=5 else h-1),jaw=(0,h+jaw[i]),uarm=lambda x,y:(ax if y<101 else ax,a if y>=99 else t),farm=(ax,a),hand=(ax,a),sword=sw,hip=hp,far_arm=fa,far_thigh=thigh,near_leg=(0,0))
    def extra(o):
        if jaw[i]:                                         # 벌린 입 속
            for x in range(99,105):
                if P[x,95][3]: o[x,95+h]=(37,31,36,255)
        for k in [k for k,c in o.items() if c==E1]: o[k]=(E1,E2,E3)[eye[i]]
    return compose(m,extra=extra)
if __name__=='__main__':
    os.makedirs('idle',exist_ok=True); F=[frame(i) for i in range(8)]
    for i,f in enumerate(F): f.save('idle/f%02d.png'%i)
    B=(66,68,130,152); S=Image.new('RGBA',(64*4*6,84*2*6),(60,64,80,255))
    for i,f in enumerate(F): S.alpha_composite(f.crop(B).resize((64*6,84*6),0),(i%4*384,i//4*504))
    S.convert('RGB').save('idle.png'); print('색',len({p for f in F for p in f.get_flattened_data() if p[3]}) if hasattr(F[0],'get_flattened_data') else '')
