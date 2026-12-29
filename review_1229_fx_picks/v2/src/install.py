"""설치 묶음(총괄 신호 뒤에만). usage: python install.py <이펙트 폴더> <BSG의 art_preview/vfx>   뒤에 gen_vfx_frames.py + import 2번
 1) 새 이펙트 9종 = fx_install.py  2) 신속 시작 빛기둥 = flashy/holy_pillar의 색만 바꾼 holy_pillar_haste(그림·tres·catalog)"""
import sys,os,json,subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import v2_fx as X; from PIL import Image
I,V=sys.argv[1].rstrip('/'),sys.argv[2].rstrip('/'); N=['potion_hp_back','potion_hp_front','potion_mp_back','potion_mp_front','buff_power_back','buff_power_front','buff_haste_back','buff_haste_front','loot_beam_rare']
subprocess.run([sys.executable,'-X','utf8',V+'/tools/fx_install.py',*[f'{I}/{n}' for n in N]],check=True)
F=V+'/flashy/'; X.recolor(Image.open(F+'holy_pillar.png').convert('RGBA'),X.P['haste']).save(F+'holy_pillar_haste.png')
t=open(F+'holy_pillar.tres',encoding='utf-8',newline='').read(); assert t.count('flashy/holy_pillar.png')==1 and t.count('&"holy_pillar"')==1
open(F+'holy_pillar_haste.tres','w',encoding='utf-8',newline='').write(t.replace('flashy/holy_pillar.png','flashy/holy_pillar_haste.png').replace('&"holy_pillar"','&"holy_pillar_haste"'))
p=F+'catalog.json'; b=open(p,encoding='utf-8',newline='').read(); C=json.loads(b)
if 'holy_pillar_haste' not in C:
    e={**C['holy_pillar'],'note':'holy_pillar recolored (review_1229_fx_picks/v2/src/install.py)'}; k=next(iter(C)); m=b.index(f'"{k}"'); b=b[:m]+'"holy_pillar_haste": '+json.dumps(e)+',\n '+b[m:]; json.loads(b); open(p,'w',encoding='utf-8',newline='').write(b)
print('끝: 9종 +',F+'holy_pillar_haste')
