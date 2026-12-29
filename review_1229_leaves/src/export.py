"""잎을 배경 오브젝트로 내보냄. usage: python export.py <프로젝트 폴더(사본)>  → leaves/leaf_atlas_*.png + leaves_*.tres, 배경 오브젝트 tres 둘에 추가. 여러 번 돌려도 같음"""
import sys,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from leaves import *
R=sys.argv[1].rstrip('/')+'/'
J=dict(yard=('art_preview/maps/courtyard/leaves/','art/lighting/background_objects.tres',5000,(5000.0,6152.0)),entrance=('art_preview/maps/stage2/leaves/','art/lighting/stage2_background_objects.tres',0,(0.0,2664.0)))
for W,(D,T,OX,act) in J.items():
    bg,C,P=bake(W); os.makedirs(R+D,exist_ok=True); at=Image.new('RGBA',(8*8,16)); 
    def cut(k): l=leaf(k,C); [l.putpixel((i,j),(0,0,0,0)) for i in range(l.width) for j in range(l.height) if (i+j)%2]; return l
    for k in range(8): at.paste(leaf(k,C),(k*8,0)); at.paste(cut(k),(k*8,8))
    at.putpixel((63,15),(0,0,0,0)); at.save(R+D+'leaf_atlas.png'); sub=[]; an=[]; ob=[]; key={}
    for n,p in enumerate(P):
        B_=[(x-leaf(k,C).width//2,y-leaf(k,C).height,*leaf(k,C).size) for k,x,y,_ in filter(None,p)]; x0=min(b[0] for b in B_); y0=min(b[1] for b in B_); w=max(b[0]+b[2] for b in B_)-x0; h=max(b[1]+b[3] for b in B_)-y0; w+=w%2; h+=h%2
        fr=[]
        for f in p:
            if f is None: s=(63,15,1,1,0,0)
            else: k,x,y,r=f; l=leaf(k,C); s=(k*8,0 if r==1 else 8,l.width,l.height,x-l.width//2-x0,y-l.height-y0)
            q=(n,*s)
            if q not in key: key[q]=f'a{len(key)}'; sub.append(f'[sub_resource type="AtlasTexture" id="{key[q]}"]\natlas = ExtResource("1")\nregion = Rect2({s[0]}, {s[1]}, {s[2]}, {s[3]})\nmargin = Rect2({s[4]}, {s[5]}, {w-s[2]}, {h-s[3]})\n')
            if fr and fr[-1][0]==key[q]: fr[-1][1]+=1
            else: fr.append([key[q],1])
        an.append('{\n"frames": ['+', '.join('{\n"duration": %d.0,\n"texture": SubResource("%s")\n}'%(d,i) for i,d in fr)+'],\n"loop": true,\n"name": &"leaf_%d",\n"speed": %d.0\n}'%(n,FPS))
        ob.append(f'[sub_resource type="Resource" id="leaf_{n}"]\nscript = ExtResource("2")\nkind = 0\nframes = ExtResource("leaf")\nanimation = &"leaf_{n}"\nscale = 3.0\nz_index = -5\nposition = Vector2({OX+(x0+w/2)*3:.1f}, {(y0+h/2)*3:.1f})\nactive_x_min = {act[0]}\nactive_x_max = {act[1]}\n')
    open(R+D+'leaves.tres','w',encoding='utf-8',newline='\n').write(f'[gd_resource type="SpriteFrames" load_steps={len(sub)+2} format=3]\n\n[ext_resource type="Texture2D" path="res://{D}leaf_atlas.png" id="1"]\n\n'+'\n'.join(sub)+'\n[resource]\nanimations = ['+', '.join(an)+']\n')
    s=open('C:/GameDev/BeltScrollGame/'+T,encoding='utf-8').read(); assert 'leaf_0' not in s
    s=s.replace('[sub_resource',f'[ext_resource type="SpriteFrames" path="res://{D}leaves.tres" id="leaf"]\n\n[sub_resource',1); s=s.replace('[resource]\n','\n'.join(ob)+'\n[resource]\n',1)
    m=re.search(r'objects = Array\[ExtResource\("2"\)\]\(\[',s); s=s[:m.end()]+', '.join(f'SubResource("leaf_{i}")' for i in range(len(P)))+', '+s[m.end():]
    s=re.sub(r'load_steps=\d+','load_steps=%d'%(len(re.findall(r'^\[(?:sub|ext)_resource',s,re.M))+1),s,count=1); open(R+T,'w',encoding='utf-8',newline='\n').write(s); print(W,len(P),'잎, 조각',len(sub),'KB',os.path.getsize(R+D+'leaves.tres')//1024)
