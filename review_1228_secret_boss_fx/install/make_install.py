"""통과한 검객 이펙트를 설치용 폴더로 모음(그림은 그대로, 일섬 선만 한 번/반복 둘로 나눔) + 장마다 눈·칼집 자리 표. BSG에는 안 씀"""
import json,os,shutil,glob
A='C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss_fx/'; O=A+'install/'; shutil.rmtree(O,ignore_errors=True)
def put(src,n,pick=None,loop=None):
    t=json.load(open(src+'/timing.json',encoding='utf-8')); F=sorted(glob.glob(src+'/f*.png')); assert len(F)==len(t['durations']); pick=pick or range(len(F)); os.makedirs(O+n)
    for i,k in enumerate(pick): shutil.copyfile(F[k],f'{O}{n}/f{i:02d}.png')
    t.update(animation=n,durations=[t['durations'][k] for k in pick],opaque_px=[t['opaque_px'][k] for k in pick],recipe='secret_boss_fx.py / secret_boss_fx3.py (art-assets review_1228_secret_boss_fx)')
    if loop is not None: t['loop']=loop
    t['duration_ms']=round(sum(t['durations'])*1000/60,1); t.pop('note',None); json.dump(t,open(O+n+'/timing.json','w'),indent=1)
for n in('eye','eye_p2','eye_trail','eye_trail_p2','issen_burst'): put(A+'sboss_'+n,'sboss_'+n)
put(A+'sboss_issen_line','sboss_issen_line',range(0,3),False); put(A+'sboss_issen_line','sboss_issen_hold',range(3,7),True)
for n in('eye_flash_a','slash_1','slash_2','slash_3','iai','iai_sheath'): put(A+'v3/sboss_'+n,'sboss_'+n)
for n in('eye_out','eye_light','eye_flare'): put(A+'react/fx/sboss_'+n,'sboss_'+n)   # 먼저: python ../react/eye_react_fx.py ../react/fx
T=json.load(open('C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss/v4/tips.json',encoding='utf-8'))
r=lambda p,ox=96,oy=148:[round(p[0]-ox,1),round(p[1]-oy,1)]
J={'note':'원본 px, 발 기준, 오른쪽 보기(왼쪽이면 x 반전). eye=가까운 눈, null=눈빛이 꺼진 장. mouth=칼집 입구'}
for m,R in T.items(): J[m]={'eye':[r(q['eyes'][0]) if q.get('eyes') and q['eyes'][0] else None for q in R],'mouth':[r(q['mouth']) if q.get('mouth') else None for q in R]}
s=json.dumps(J,ensure_ascii=False); json.dump(J,open(O+'eye_offsets.json','w',encoding='utf-8'),ensure_ascii=False)
for m in T: print(m,len(J[m]['eye']),'꺼짐',[i for i,e in enumerate(J[m]['eye']) if e is None])
print(sorted(os.listdir(O)))
