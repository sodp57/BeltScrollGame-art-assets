"""배경 오브젝트로 내보냄(날리는 잎 export.py와 같은 방식을 여러 맵이 쓰게). usage: python bgexport.py <사본 프로젝트> <swamp|mine|nest|nest2>
원본 목록은 BSG에서 읽고, 사본에만 씀. 같은 그림은 한 번만 저장(아틀라스 + 여백)."""
import sys,os,re
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[2]; sys.path.insert(0,HERE+f'/../{W.rstrip("2")}/src'); BSG='C:/GameDev/BeltScrollGame/'
def export(R,D,T,PRE,anims,act,light=False):
    """anims = [(이름, fps, 왼쪽 위 x, y(원본 px, 월드 x는 더한 값), [RGBA|None], z, 추가 줄)]"""
    os.makedirs(R+D,exist_ok=True); U={}; order=[]; cells=[]
    for n,(name,fps,ox,oy,fr,z,ex) in enumerate(anims):
        w=max(f.width for f in fr if f); h=max(f.height for f in fr if f); seq=[]
        for f in fr:
            b=f.getbbox() if f else None; k=(b and f.crop(b).tobytes(),b and (b[2]-b[0],b[3]-b[1]))
            if k not in U: U[k]=len(order); order.append(f.crop(b) if b else Image.new('RGBA',(1,1)))
            seq.append((U[k],(b[0],b[1]) if b else (0,0)))
        cells.append((w,h,seq))
    AW=1024; pos={}; x=y=rh=0
    for i in sorted(range(len(order)),key=lambda i:-order[i].height):
        w,h=order[i].size
        if x+w>AW: x=0; y+=rh+1; rh=0
        pos[i]=(x,y); x+=w+1; rh=max(rh,h)
    at=Image.new('RGBA',(AW,y+rh)); [at.paste(order[i],pos[i]) for i in pos]; at.save(R+D+PRE+'_atlas.png',optimize=True)
    sub=[];key={};an=[];ob=[]
    for (name,fps,ox,oy,fr,z,ex),(w,h,seq) in zip(anims,cells):
        run=[]; w+=w%2; h+=h%2
        for i,(mx,my) in seq:
            q=(i,mx,my,w,h); s=order[i].size
            if q not in key: key[q]=f'a{len(key)}'; sub.append(f'[sub_resource type="AtlasTexture" id="{key[q]}"]\natlas = ExtResource("1")\nregion = Rect2({pos[i][0]}, {pos[i][1]}, {s[0]}, {s[1]})\nmargin = Rect2({mx}, {my}, {w-s[0]}, {h-s[1]})\n')
            if run and run[-1][0]==key[q]: run[-1][1]+=1
            else: run.append([key[q],1])
        an.append('{\n"frames": ['+', '.join('{\n"duration": %d.0,\n"texture": SubResource("%s")\n}'%(d,i) for i,d in run)+'],\n"loop": true,\n"name": &"%s",\n"speed": %d.0\n}'%(name,fps))
        ob.append(f'[sub_resource type="Resource" id="{name}"]\nscript = ExtResource("2")\nkind = 0\nframes = ExtResource("{PRE}")\nanimation = &"{name}"\nscale = 3.0\nz_index = {z}\nposition = Vector2({(ox+w/2)*3:.1f}, {(oy+h/2)*3:.1f})\nactive_x_min = {act[0]:.1f}\nactive_x_max = {act[1]:.1f}\n'+ex)
    open(R+D+PRE+'_frames.tres','w',encoding='utf-8',newline='\n').write(f'[gd_resource type="SpriteFrames" load_steps={len(sub)+2} format=3]\n\n[ext_resource type="Texture2D" path="res://{D}{PRE}_atlas.png" id="1"]\n\n'+'\n'.join(sub)+'\n[resource]\nanimations = ['+', '.join(an)+']\n')
    s=open(BSG+T,encoding='utf-8').read(); assert f'id="{PRE}"' not in s,'이미 들어 있음'
    s=s.replace('[sub_resource',f'[ext_resource type="SpriteFrames" path="res://{D}{PRE}_frames.tres" id="{PRE}"]\n\n[sub_resource',1).replace('[resource]\n','\n'.join(ob)+'\n[resource]\n',1)
    if light:   # 화로 빛: 갱도 등불과 같은 그림·색, 세기는 조금 낮게
        a=anims[0]; w,h,_=cells[0]; L=f'[ext_resource type="Script" path="res://systems/stage/lighting/torch_light.gd" id="mine_ls"]\n[ext_resource type="Texture2D" path="res://art_preview/vfx/lights/light_torch.png" id="mine_lt"]\n\n[sub_resource type="Resource" id="mine_light"]\nscript = ExtResource("mine_ls")\nposition = Vector2({(a[2]+w/2)*3:.1f}, {(a[3]+h/2)*3:.1f})\ncolor = Color(1, 0.66, 0.34, 1)\nenergy = 0.5\ntexture = ExtResource("mine_lt")\ntexture_scale_to_radius = false\ntexture_scale = 3.0\nflicker = 0.08\n\n'
        s=s.replace('[sub_resource',L+'[sub_resource',1)
    m=re.search(r'objects = Array\[ExtResource\("2"\)\]\(\[',s); s=s[:m.end()]+', '.join(f'SubResource("{a[0]}")' for a in anims)+', '+s[m.end():]
    s=re.sub(r'load_steps=\d+','load_steps=%d'%(len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1),s,count=1); open(R+T,'w',encoding='utf-8',newline='\n').write(s)
    print(W,'오브젝트',len(anims),'그림',len(order),'아틀라스',at.size,os.path.getsize(R+D+PRE+'_atlas.png')//1024,'KB, tres',os.path.getsize(R+D+PRE+'_frames.tres')//1024,'KB')
if __name__=='__main__':
    R=sys.argv[1].rstrip('/')+'/'; assert os.path.abspath(R)!=os.path.abspath(BSG),'BSG 설치는 총괄 신호 뒤에 이 줄을 지우고'
    if W=='swamp':
        from swamp import *
        A=[(f'swamp_wave_{i}',WF,X+5000/3,Y,fr,-7,'') for i,(X,Y,fr) in enumerate(waves(masks()))]          # 안개(-6)보다 뒤
        for i,(x,y,f) in enumerate(bubbles()):
            c={k:Image.new('RGBA',(12,8)) for k in 'abcdpr'}; [put(c[k],6,6,k) for k in c]; A.append((f'swamp_bubble_{i}',BF,x-6+5000/3,y-6,[c[k] if k else None for k in f],-7,''))
        export(R,'art_preview/maps/stage2/swamp_fx/','art/lighting/stage2_background_objects.tres','swamp',A,(5000,6152))
    elif W in('nest','nest2'):   # nest2 = 2px 판
        from nest import *
        export(R,'art_preview/maps/stage2/nest_fx/','art/lighting/stage2_background_objects.tres',W,anims(2 if W=='nest2' else 1),(25000,26152))
    else:
        from mine import *
        export(R,'art_preview/maps/stage3/mine_fx/','art/lighting/stage3_background_objects.tres','mine',anims(40000/3),(40000,42304),light=True)
