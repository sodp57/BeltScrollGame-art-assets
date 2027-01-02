import json,re,copy,os,shutil,glob
B='C:/GameDev/BeltScrollGame/'; O='C:/GameDev/BeltScrollGame-art-assets/review_0102_text4/'; LG=['ko','en','ja','zh_cn']; os.makedirs(O+'src',exist_ok=True)
src=json.load(open(B+'art/story/game_text_ko.json',encoding='utf8')); R={}; bad=[]
for l in open('t4.txt',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p=[x.strip() for x in l.rstrip('\n').split(' ; ')]; assert len(p)==5,l; assert p[0] not in R,l; R[p[0]]=[x.split('|') for x in p[1:]]
LIM=[12,24,12,12]
for k,v in R.items():
    n={len(x) for x in v}; 
    if len(n)>1: bad.append((k,'줄 수 다름'))
    for L,x,m in zip(LG,v,LIM):
        if len(x)>2: bad.append((k,L,'3줄'))
        bad+=[(k,L,len(s),s) for s in x if len(s)>m]
def old(k):
    a=k.split('.',1)
    if a[0]=='items': e=src['items'].get(a[1]); return e[1:] if e else None
    o=src
    for q in k.split('.'):
        if q=='name': q='name_ko'
        if isinstance(o,list): o=o[int(q)] if int(q)<len(o) else None
        else: o=o.get(q) if o else None
        if o is None: return None
    if isinstance(o,dict): o=o['lines']
    return o if isinstance(o,list) else [o]
def put(d,k,v,i):
    a=k.split('.',1)
    if a[0]=='items': d['items'][a[1]]=[R[k][1][0],*v]; return
    q=k.split('.'); o=d
    for x in q[:-1]: o=o[int(x)] if isinstance(o,list) else o.setdefault(x,{})
    z=q[-1]
    if z=='name': o['name_en']=R[k][1][0]; o['name_ko']=v[0]
    elif isinstance(o,list): o[int(z)]['lines']=v
    else: o[z]=v[0] if z in('phase2','summon','blurb','ki_burst','title') or len(q)==1 else v
def clean(o): return {k:clean(v) for k,v in o.items() if not k.endswith('note') and k not in('_note','stage')} if isinstance(o,dict) else [clean(x) for x in o] if isinstance(o,list) else o
D={}
for i,L in enumerate(LG):
    d=copy.deepcopy(src)
    for k,v in R.items(): put(d,k,v[i],i)
    d['credits'][1]['lines']=['Calderan Team']
    if L!='ko': d=clean(d); d['credits'][6]['lines']=['Galmuri — quiple (OFL 1.1)']
    else: d['_note']='art-owned game text v2 (2027-01-02, four languages). Keys are stable ids, same in every game_text_<lang>.json. Max 2 lines per screen; per line ko/ja/zh 12 chars, en 24 (spaces included). name_ko and items[1] hold the name in THAT file\'s language.'
    D[L]=d; json.dump(d,open(f'{O}game_text_{L}.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
# 검사: 구조 같음, 옛 낱말, 빠진 칸, 한글 섞임
def paths(o,p=''): 
    if isinstance(o,dict): return {x for k,v in o.items() for x in paths(v,p+'/'+k)}
    if isinstance(o,list): return {x for k,v in enumerate(o) for x in paths(v,f'{p}/{k}')}
    return {p}
P=[paths(clean(D[L])) for L in LG]; print('구조 같음',all(x==P[0] for x in P),len(P[0]),'지금 키 모두 있음(줄 수 제외)')
def leaves(o): return [x for v in (o.values() if isinstance(o,dict) else o) for x in leaves(v)] if isinstance(o,(dict,list)) else [str(o)]
for L in LG:
    t=leaves(clean(D[L])); print(L,'옛 이름',[x for x in t if re.search('발레리아|아서|valeria|ARTHUR',x,re.I) and 'res://' not in x],'다른 글자',[x for x in t if L!='ko' and re.search('[가-힣]',x) or L in('ko','en') and re.search('[぀-ヿ一-鿿]',x) or L=='zh_cn' and re.search('[぀-ヿ]',x)])
miss=[k for k in paths(clean(src)) if re.search('[가-힣]',k)]; 
# 옛 글 중 표에 안 든 것
chg=json.dumps(clean(D['ko']),ensure_ascii=False); cov=set(); 
for k in R: cov|=set(old(k) or [])
print('표에 안 든 지금 글',[x for x in leaves(clean(src)) if re.search('[가-힣]',x) and x not in cov and 'Galmuri' not in x]); print('넘침',bad)
W=[]
for l in open('w4.txt',encoding='utf8'):
    if not l.strip(): continue
    k,j,z=[x.strip() for x in l.split(' ; ')]; s=open(f'{B}items/weapons/arthur/{k}.tres',encoding='utf8').read(); g=lambda n:re.search(rf'^{n} = "(.*)"',s,re.M)[1]; W.append((k,g('name_ko'),g('weapon_name'),j,z))
assert len(W)==len(glob.glob(B+'items/weapons/arthur/*.tres')); print('무기',len(W),[w for w in W if len(w[2])>24 or len(w[1])>12 or len(w[3])>12])
json.dump({k:dict(ko=a,en=b,ja=c,zh_cn=d) for k,a,b,c,d in W},open(O+'weapon_names.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
SEC=[('1. 오프닝',['title_world','opening.']),('2. 보스 대사 (이름 · 등장 · 2페이즈 · 처치)',['bosses.']),('3. 스테이지 시작 · 클리어',['stage_intro.','stage_clear.']),('4. 길 안내 자막',['captions.']),('5. 엔딩 · 게임 오버',['ending.','game_over','continue','the_end']),('6. 주인공',['characters.']),('7. 아이템 (이름 / 설명)',['items.']),('8. 적 이름',['enemies.']),('9. 크레딧 제목',['credits.'])]
NM={'intro':'등장','phase2':'2페이즈','summon':'소환','defeat':'처치','defeat_final':'마지막(안 씀)','name':'이름','blurb':'소개','ki_burst':'기폭파'}
def lab(k):
    q=k.split('.'); 
    if q[0]=='opening' or q[0]=='ending': return f'{q[0]} {int(q[1])+1}'
    if q[0]=='bosses': return f"{R['bosses.'+q[1]+'.name'][0][0]} · {NM[q[2]]}"
    if q[0]=='characters': return f"{R['characters.'+q[1]+'.name'][0][0]} · {NM[q[2]]}"
    if q[0]=='enemies': return q[1]
    if q[0]=='stage_intro': return q[1]+' 시작'
    if q[0]=='stage_clear': return q[1]+' 클리어'
    return k.split('.',1)[-1]
j=lambda v:'<br>'.join(v) if v else '(새로 넣음)'
md=[open('head.md',encoding='utf8').read()]
for t,ps in SEC:
    ks=[k for k in R if any(k==p or p.endswith('.') and k.startswith(p) for p in ps)]
    md+=[f'## {t}','','**한국어**','','| 자리 | 지금 | 새 글 |','|---|---|---|']+[f'| {lab(k)} | {j(old(k))} | **{j(R[k][0])}** |' for k in ks]
    md+=['','**영어 · 일본어 · 중국어**','','| 자리 | English | 日本語 | 简体中文 |','|---|---|---|---|']+[f'| {lab(k)} | '+' | '.join(j(x) for x in R[k][1:])+' |' for k in ks]+['']
md+=['## 10. 무기 이름 48개 (한국어·영어는 지금 그대로)','','| 한국어 | English | 日本語 | 简体中文 |','|---|---|---|---|']+[f'| {a} | {b} | {c} | {d} |' for _,a,b,c,d in W]
open(O+'README.md','w',encoding='utf8',newline='\n').write('\n'.join(md)+'\n'); [shutil.copy(x,O+'src/') for x in('t4.txt','w4.txt','build.py','head.md')]
