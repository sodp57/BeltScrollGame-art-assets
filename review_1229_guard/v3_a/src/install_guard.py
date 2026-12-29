"""막기 A 설치. python install_guard.py bake | <dry|backup|install|verify|restore>. 환경변수 BSG=뿌리(기본 = 사본 C:/temp/bsg_map)
bake = staged/ 에 몸 17장(칼 든/맨손) + 무기 층 48종. 순서: dry -> backup -> install -> Godot --import -> verify"""
import sys,os,json,re,shutil,glob,hashlib
U='C:/temp/guard/'; S=U+'staged/'; R=os.environ.get('BSG','C:/temp/bsg_map').rstrip('/')+'/'; A='art_preview/'; mode=sys.argv[1]; BK=R+A+'_backup_1229_arthur_guard_install/'
# (애니, 폴더, 표의 이름, 반복, 장 길이 = ms/50)
AN=[('guard_raise','guard_raise_se','raise_',False),('guard','guard_se','hold',True),('guard_light','guard_light_se','light',False),('guard_heavy','guard_heavy_se','heavy',False),('guard_lower','guard_lower_se','lower',False)]
sha=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest(); rt=lambda f:open(R+f,encoding='utf8',newline='').read()
def bake():
    import guard_a as G,numpy as np
    from PIL import Image
    from concurrent.futures import ThreadPoolExecutor
    shutil.rmtree(S,ignore_errors=True); B={(k,i):np.array(G.body(r)) for k,R_ in G.MV.items() for i,r in enumerate(R_)}
    def one(w):
        os.makedirs(S+'weapons/'+w); out={}; n=0; edge=[]; lo=9999
        for a,d,k,_ in AN:
            for i,r in enumerate(G.MV[k]):
                b=B[k,i]; m=np.array(G.frame(r,w)); q=(m!=b).any(-1); n+=int((q&(m[...,3]==0)).sum()); q&=m[...,3]>0; ys,xs=np.nonzero(q); x0,y0,x1,y1=[int(v) for v in(xs.min(),ys.min(),xs.max()+1,ys.max()+1)]; l=np.zeros_like(b); l[q]=m[q]; f=f'{d}_f{i:02d}.png'
                Image.fromarray(l[y0:y1,x0:x1]).save(f'{S}weapons/{w}/{f}'); out.setdefault(a,[]).append(dict(png=f,x=x0,y=y0)); lo=min(lo,int(q.sum()))
                if x0==0 or y0==0 or x1==192 or y1==160: edge.append(f)
                if w=='long_c1':
                    for s,im in(('hero_v2',m),('hero_v2_nosword',b)): os.makedirs(S+s+'/'+d,exist_ok=True); Image.fromarray(im).save(f'{S}{s}/{d}/f{i:02d}.png')
        json.dump(out,open(f'{S}weapons/{w}/patch.json','w'),indent=1); return w,n,edge,lo
    with ThreadPoolExecutor(6) as p: Q=list(p.map(one,sorted(G.J.comp.SP)))
    print(len(Q),'종, 몸에서 지워야 할 픽셀',sum(q[1] for q in Q),'잘림',[q for q in Q if q[2]],'층 픽셀 최소',min((q[3],q[0]) for q in Q))
def dur():
    import guard_a as G
    return {k:[r[4]/50 for r in G.MV[k]] for *_,k,_ in AN}
def tres(f):
    def go(t):
        D=dur(); v2='hero_v2_frames' in f; root=re.search(r'path="(res://[^"]*/)guard_se/f00\.png"',t)[1]; ids=dict((m[1],m[2]) for m in re.finditer(r'path="[^"]*/guard_se/(f0\d)\.png" id="(t\d+)"',t)); assert len(ids)==3; last=re.search(r'\[ext_resource[^\n]*/guard_se/f02\.png"[^\n]*\n',t); add='';I={};c=0
        for a,d,k,_ in AN:
            for i in range(len(D[k])):
                if d=='guard_se' and i<3: I[a,i]=ids['f%02d'%i]; continue
                c+=1; I[a,i]='gd%d'%c; add+='[ext_resource type="Texture2D" path="%s%s/f%02d.png" id="gd%d"]\n'%(root,d,i,c)
        t=t[:last.end()]+add+t[last.end():]; n=int(re.search(r'load_steps=(\d+)',t)[1]); t=t.replace('load_steps=%d'%n,'load_steps=%d'%(n+c),1)
        nm='guard_se' if v2 else 'guard'; k0=re.search(r'"name": &"%s",\n"speed": [\d.]+\n\}'%nm,t); i0=t.rfind('"frames"',0,k0.start()); ent=[]
        for a,d,k,lp in AN: ent.append('"frames": [%s],\n"loop": %s,\n"name": &"%s",\n"speed": 20.0\n}'%(', '.join('{"duration": %s, "texture": ExtResource("%s")}'%(float(x),I[a,i]) for i,x in enumerate(D[k])),str(lp).lower(),d if v2 else a))
        return t[:i0]+', {\n'.join(ent)+t[k0.end():]
    return go
def gen(t):
    D=dur(); nl='\r\n' if '\r\n' in t else '\n'; a='    ("guard_se", "guard_se", 12.0, False, [1, 1, 1]),'; b='    ("guard", "guard_se", None),'; assert t.count(a)==1 and t.count(b)==1
    t=t.replace(a,nl.join(['    # 12/29 guard A: raise -> hold (loop) -> light / heavy block -> lower. ms / 50 at 20 fps.']+['    ("%s", "%s", 20.0, %s, %s),'%(d,d,lp,[float(x) for x in D[k]]) for _,d,k,lp in AN]))
    return t.replace(b,'    '+' '.join('("%s", "%s", None),'%(a_,d) for a_,d,*_ in AN))
EDIT={A+f+'.tres':tres(f) for f in('hero_frames','hero_frames_nosword','hero_v2_frames')}; EDIT[A+'hero_v2/gen_frames.py']=gen
def layer(w):
    f=A+f'weapons/{w}/layer.json'; t=rt(f); j=json.loads(t); assert len(j['frames']['guard'])==3 and 'guard_raise' not in j['frames'],w; j['frames'].update(json.load(open(S+f'weapons/{w}/patch.json'))); s=json.dumps(j,indent=1); return s.replace('\n','\r\n') if '\r\n' in t else s
def plan():
    png=[p.replace('\\','/')[len(S):] for p in glob.glob(S+'**/*.png',recursive=True)]; W=sorted(os.listdir(S+'weapons')); return png,W
def hashes(): 
    H={}
    for top in('art_preview','actors','art'):
        for d,ds,fs in os.walk(R+top):
            ds[:]=[x for x in ds if x!='_wip' and not x.startswith('_backup') and x!='__pycache__']
            for f in fs:
                if f.endswith(('.png','.tres','.json','.tscn','.gd','.py')): p=os.path.join(d,f).replace('\\','/'); H[p[len(R):]]=sha(p)
    return H
if mode=='bake': bake()
elif mode in('dry','backup','install'):
    png,W=plan(); out={f:fn(rt(f)) for f,fn in EDIT.items()}; out.update({A+f'weapons/{w}/layer.json':layer(w) for w in W}); T=[A+p for p in png]+list(out); new=[t for t in T if not os.path.exists(R+t)]
    if mode=='dry': print('대상',len(T),'새 파일',len(new),{f:(len(rt(f).splitlines()),len(s.splitlines())) for f,s in out.items() if 'layer' not in f})
    if mode=='backup':
        assert not os.path.exists(BK); 
        for t in T:
            if t not in new: os.makedirs(os.path.dirname(BK+t),exist_ok=True); shutil.copyfile(R+t,BK+t)
        open(BK+'.gdignore','w').close(); json.dump(dict(new=new,T=T,hash=hashes()),open(BK+'state.json','w')); print('백업',len(T)-len(new),'새 파일',len(new))
        open(BK+'README.md','w',encoding='utf8').write('# 아서 막기 A 설치 전 백업(12/29)\n되돌리기: art_preview/를 BeltScrollGame 위에 덮어쓰고 state.json의 new에 적힌 파일(과 .import)을 지운 뒤 Godot --import.\n')
    if mode=='install':
        assert os.path.exists(BK+'state.json')
        for p in png: os.makedirs(os.path.dirname(R+A+p),exist_ok=True); shutil.copyfile(S+p,R+A+p)
        for f,s in out.items(): open(R+f,'w',encoding='utf8',newline='').write(s)
        print('설치',len(T))
elif mode=='verify':
    b=json.load(open(BK+'state.json')); a,c=b['hash'],hashes(); ch={k for k in set(a)|set(c) if a.get(k)!=c.get(k)}; T=set(b['T']); print('바뀐 파일',len(ch),'목록 밖',sorted(ch-T)[:9],'안 바뀐 대상',sorted(T-ch)[:9]); ok=0
    for w in plan()[1]:
        f=A+f'weapons/{w}/layer.json'; x,y=json.load(open(BK+f)),json.load(open(R+f)); ok+=all(os.path.exists(R+A+f'weapons/{w}/'+e['png']) for L in y['frames'].values() for e in L if e) and all(x['frames'][k]==y['frames'][k] for k in x['frames'] if k!='guard')
    print('다른 동작 층 그대로 + 그림 있음',ok)
elif mode=='restore':
    b=json.load(open(BK+'state.json'))
    for t in b['T']:
        if t in b['new']: [os.remove(R+t+x) for x in('','.import') if os.path.exists(R+t+x)]
        else: shutil.copyfile(BK+t,R+t)
    c=hashes(); print('되돌린 뒤 다른 파일',sum(b['hash'].get(k)!=c.get(k) for k in set(b['hash'])|set(c)))
