"""맨손·옛 무기용 hero_super_finisher_se: sfswing_long_n_wind를 노말 회색으로 입혀 몸 장(12 + 빈 1)에 맞춤. usage: python legacy_super.py <sf 재료> <출력>"""
import sys,os,json,numpy as np
from PIL import Image
S,O=sys.argv[1:3];N='hero_super_finisher_se';d=f'{O}/{N}';os.makedirs(d,exist_ok=True);P=json.load(open(S+'/weapon_fx_palettes.json',encoding='utf-8'))['swap']['normal'];h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
M={2:2,3:4,4:5,5:6,6:8};op=[]      # 몸 장 -> 궤적 장. 나머지는 빈 장
for f in range(13):
    a=np.array(Image.open(f'{S}/sfswing_long_n_wind/f{M.get(f,0):02d}.png'));b=a.copy()
    for s,t in P.items(): b[(a[...,:3]==h(s)).all(-1)&(a[...,3]>0),:3]=h(t)
    n=int((b[...,3]>0).sum());c=np.zeros((160,432,4),np.uint8);c[:,72:360]=b[16:176]      # 발 (144,164) -> (216,148)
    k=int((c[...,3]>0).sum());Image.fromarray(c).save(f'{d}/f{f:02d}.png');op.append(k)
    if n!=k: print(f,'잘린 px',n-k)
t=json.load(open('C:/GameDev/BeltScrollGame/art_preview/_backup_1227_super_finisher_fx/'+N+'/timing.json',encoding='utf-8'))
t.update(durations=[.5,.5,1,1,.5,.75,1,1.25,1.25,.75,.75,.75,1.0],duration_ms=550.0,opaque_px=op,biggest_frame=int(np.argmax(op)),note='맨손·옛 무기용. 몸 super_finisher 12장과 같은 길이 + 빈 1장')
json.dump(t,open(d+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False);print(op)
