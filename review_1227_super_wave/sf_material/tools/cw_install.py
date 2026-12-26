"""찌르기 줄기 설치: python cw_install.py <재료 폴더> <art_preview/weapon_fx 폴더>. 접두사 cw_ 이름만"""
import sys,json,glob,os,shutil
S,D=sys.argv[1:3];pre=sys.argv[3] if len(sys.argv)>3 else 'cw_';box=json.loads(sys.argv[4]) if len(sys.argv)>4 else [432,160,216,148]
os.makedirs(D,exist_ok=True);A=os.path.join(D,'weapon_fx_anchors.json');an=json.load(open(A,encoding='utf-8')) if os.path.exists(A) else {}
for d in sorted(glob.glob(f'{S}/{pre}*/')):
    n=os.path.basename(d.rstrip('/\\'));t=json.load(open(d+'/timing.json',encoding='utf-8'));ms=t['durations'];assert t['speed_fps']==20 and not t['loop']
    fs=sorted(glob.glob(d+'/f*.png'));assert len(fs)==len(ms),(n,len(fs),len(ms));o=f'{D}/{n}';os.makedirs(o,exist_ok=True)
    for f in fs+[d+'/timing.json']: shutil.copy(f,o)
    R=[f'[ext_resource type="Texture2D" path="res://art_preview/weapon_fx/{n}/{os.path.basename(f)}" id="{i+1}"]' for i,f in enumerate(fs)]
    F=', '.join('{\n"duration": %s,\n"texture": ExtResource("%d")\n}'%(m,i+1) for i,m in enumerate(ms))
    open(f'{D}/{n}.tres','w',encoding='utf-8',newline='\n').write(f'[gd_resource type="SpriteFrames" load_steps={len(fs)+1} format=3]\n\n'+'\n'.join(R)+f'\n\n[resource]\nanimations = [{{\n"frames": [{F}],\n"loop": false,\n"name": &"{n}",\n"speed": 20.0\n}}]\n')
    an[n]=box
json.dump(an,open(A,'w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=1);shutil.copy(f'{S}/weapon_fx_palettes.json',D);print(len(an),'개')
