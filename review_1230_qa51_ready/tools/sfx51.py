import sys,json,re,glob
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding='utf-8'); sys.path[:0]=['C:/GameDev/BeltScrollGame/audio_src/tools']; import sfx_lib as L
A=Path('C:/GameDev/BeltScrollGame-art-assets'); R=A/'review_1230_openassets_sfx'; O=A/'review_1230_qa51_ready'; RAW=Path('C:/GameDev/BeltScrollGame/audio_src/openassets')
# 가장 큰 50ms 구간(dBFS) 목표. 기준 = 지금 게임의 비슷한 소리(폭발 -8, 운석·번개 -10~-11, 김 -11, 바닥 무너짐 -13, 상태 -16)
T=dict(lava_splash=-11,lava_stone=-14,lava_raft=-13,lava_rescue=-14,lava_rescue_end=-15,corridor_collapse=-9,vent_burst=-11,plank_break=-9,sky_rift=-13,sky_thunder=-14,teleport=-12,howl=-11,ghost_wail=-13,boss_roar_undead=-10,boss_roar=-9,enemy_death_human=-11,enemy_death_monster=-11,magic_cast=-12,status_slow_on=-16,spell_thunder_strike=-10,level_up=-9.9)
LOOP=dict(lava_ambience=-27,throne_ambience=-27,ruins_wind=-27)   # 되풀이는 평균 기준
CLIP={'oga/big-scary-troll-sounds/troll-roars_0.ogg#7.08':((7.08,8.75),60),'oga/grunts-male-death-and-pain/death_pain_grunts.wav#27.57':((27.57,28.47),40)}
info={c['id']:c for f in('list.json','list2.json') for s in json.loads((R/f).read_text('utf-8')) for c in s['candidates']}
def src(i):
    if i.startswith('review_1230_lava_sfx/'): return A/(i+'.ogg')
    if i.startswith('oga/'): return Path('C:/temp/oga_dl')/i[4:].split('#')[0]
    p=RAW/(i.replace('/','__')+'.wav'); return p if p.exists() else Path('C:/temp/ov_raw2')/(i.split('/')[1]+'.wav')
todo=[];keep=[]
for p in json.loads((R/'picks.json').read_text('utf-8')):
    if p['pick'] is None: continue
    (keep if p['current'] else todo).append((p['id'],p['pick']))
for p in json.loads((R/'picks2.json').read_text('utf-8')):
    for i,c in enumerate(p['picks']): todo.append((p['id'] if p['id']!='enemy_death' else ('enemy_death_human','enemy_death_monster')[0 if 'grunts-male' in c['id'] else 1],c['id']))
assert len(todo)==24,len(todo); out=[];cred=[]
for d,i in todo:
    x=L.load(src(i)); note=''
    if d in LOOP:
        # 원본이 이미 이어지는 되풀이라 자르거나 겹치지 않는다(음량만)
        x=x-x.mean(); x=x*10**(min(LOOP[d]-L.db(np.sqrt(np.mean(x**2))),-1-L.true_peak(x))/20)
    else:
        if i in CLIP: (a,b),fo=CLIP[i]; x=x[int(a*L.SR):int(b*L.SR)]
        else: fo=20
        x=L.ff(L.trim(x),'highpass=f=40:poles=2'); g=T[d]-L.loud(x); h=-1-L.true_peak(x)
        if g>h: note=f'피크 한도로 {g-h:.1f}dB 작음'
        x=L.trim(L.fade(x*10**(min(g,h)/20),fo),1.0)
    f=O/'sfx'/d/(f'{d}_1.ogg'); f.parent.mkdir(parents=True,exist_ok=True); L.save_ogg(x,f); z=L.load(f); m=L.measure(z); r=dict(folder=d,file=f.name,source=i,loop=d in LOOP,note=note,**m)
    if d in LOOP:
        w=np.concatenate([z[-4800:],z[:4800]]); s=np.abs(np.diff(w)); r['seam_jump_vs_p99']=round(float(abs(z[0]-z[-1])/np.percentile(np.abs(np.diff(z)),99)),2)
        q=[L.db(np.sqrt(np.mean(b**2))) for b in np.array_split(np.concatenate([z[-24000:],z[:24000]]),10)]; r['seam_rms']=[round(v,1) for v in q]; r['len_diff']=len(z)-len(x); r['jump_before_ogg']=round(float(abs(x[0]-x[-1])/np.percentile(np.abs(np.diff(x)),99)),2); r['jump_db']=round(L.db(abs(z[0]-z[-1])),1); r['seam_rms']=[float(v) for v in r['seam_rms']]
    out.append(r); c=info[i]; lic='CC0 1.0'
    who=dict(re.findall(r'(\S+)=(.+)','')); link=c.get('page') or '(직접 합성, review_1230_lava_sfx)'
    cred.append(f"| {d} | {f.name} | {c.get('title') or i.split('/')[-1]} — {link} | {lic if 'page' in c else '자체 제작'} |"); print({k:r[k] for k in r if k not in('source','file')})
(O/'sfx.json').write_text(json.dumps(dict(new=out,keep=[dict(folder=a,file=b.split('/')[-1],remove=[Path(p).name for p in glob.glob(f'C:/GameDev/BeltScrollGame/audio/sfx/{a}/*.ogg') if Path(p).name!=b.split('/')[-1]]) for a,b in keep]),ensure_ascii=False,indent=1),'utf-8')
(O/'CREDITS_add.md').write_text('## 12/30 사용자가 고른 소리 (QA 51)\n\n| 폴더 | 파일 | 원본 | 라이선스 |\n|---|---|---|---|\n'+'\n'.join(cred)+'\n','utf-8')
print(json.dumps(json.loads((O/'sfx.json').read_text('utf-8'))['keep'],ensure_ascii=False))
