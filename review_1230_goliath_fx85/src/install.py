"""85% 골리앗 이펙트 13종을 프로젝트에 설치. usage: python install.py <프로젝트> <bake.sh 출력>   뒤에 gen_vfx_frames.py + import 2번, slam_impact_offset = Vector2(30, 2)
폴더 그림을 바꾸고 vfx_anchors.json은 해당 항목의 숫자 넷만 바꿈(다른 줄은 안 건드림)."""
import sys,os,re,json,glob,shutil
V=sys.argv[1].rstrip('/')+'/art_preview/vfx'; S=sys.argv[2].rstrip('/'); p=V+'/vfx_anchors.json'; b=open(p,encoding='utf-8',newline='').read(); old=json.loads(b)
G=dict(b='thrust_se drill_wind drill_spin drill_spin_end slam drill_dust overheat roar_wave quake_blast',j='jet_ready jet_flame jet_blast',l='dive_land')
for k,ns in G.items():
    for n in ns.split():
        n='goliath5_'+n; s=f'{S}/{k}/{n}'; F=sorted(glob.glob(s+'/f*.png')); t=json.load(open(s+'/timing.json')); assert F and len(F)==len(t['durations']),n; d=f'{V}/{n}'
        for q in glob.glob(d+'/f*.png'):
            os.path.basename(q) in {os.path.basename(f) for f in F} or (os.remove(q),os.path.exists(q+'.import') and os.remove(q+'.import'))
        [shutil.copy(q,d) for q in F+[s+'/timing.json']]; a=[*t['frame_size'],*t['origin_in_frame']]; i=iter(a)
        m=re.search(r'"%s": \[[^\]]*\]'%n,b); assert m,n; b=b[:m.start()]+f'"{n}": '+re.sub(r'-?\d+(?:\.\d+)?',lambda _:str(next(i)),m.group()[len(n)+4:])+b[m.end():]; print(n,len(F),old[n],'->',a)
new=json.loads(b); assert {k for k in old if old[k]!=new[k]}<={'goliath5_'+x for v in G.values() for x in v.split()} and old.keys()==new.keys(); open(p,'w',encoding='utf-8',newline='').write(b)
