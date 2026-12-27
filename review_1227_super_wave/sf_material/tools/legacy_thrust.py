"""맨손(기본 칼 long_c1)·옛 무기용 hero_command_wave_se: cw_long_n을 회색으로 입혀 몸 장(9 + 빈 1)에 맞춤. usage: python legacy_thrust.py <cw 재료> <출력>"""
import sys,os,json,numpy as np
from PIL import Image
S,O=sys.argv[1:3];N='hero_command_wave_se';d=f'{O}/{N}';os.makedirs(d,exist_ok=True);P=json.load(open(S+'/weapon_fx_palettes.json',encoding='utf-8'))['swap']['normal'];h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
M={4:2,5:4,6:6,7:8};op=[]          # 몸 장 -> 줄기 장. 나머지는 빈 장
for f in range(10):
    a=np.array(Image.open(f'{S}/cw_long_n/f{M.get(f,0):02d}.png'));b=a.copy()
    for s,t in P.items(): b[(a[...,:3]==h(s)).all(-1)&(a[...,3]>0),:3]=h(t)
    Image.fromarray(b).save(f'{d}/f{f:02d}.png');op.append(int((b[...,3]>0).sum()));x=np.where((b[...,3]>0).any(0))[0]
    if len(x):print(f,'앞',x.min()-216,'~',x.max()-216,'(화면 끝',(x.max()-216+1)*3-3,')')
t=json.load(open('C:/GameDev/BeltScrollGame/art_preview/vfx/'+N+'/timing.json',encoding='utf-8'));assert len(t['durations'])==10
t['opaque_px']=op;t['biggest_frame']=int(np.argmax(op));json.dump(t,open(d+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False);print(op)
