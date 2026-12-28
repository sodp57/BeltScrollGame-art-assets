import json,itertools,sys
for d in sys.argv[1]:
    L=[json.loads(l) for l in open(f'C:/temp/skl/{d}/frames.jsonl')]
    for cs,g in itertools.groupby(L,lambda r:r['cs']):
        g=list(g); out=[]; hp=g[0]['hp']; hits=[]
        for r in g:
            if r['hp']!=hp: hits.append((r['t'],hp-r['hp'],r.get('key'))); hp=r['hp']
        for k,q in itertools.groupby(g,lambda r:(r.get('key') or '-').split(':')[0]): q=list(q); out.append(f'{k}x{len(q)}')
        fx=[(r['t'],r['key'],r['fx']) for r in g if r.get('fx')]
        bad=[x for x in fx if any(f.split(':')[1]!=x[1].split(':')[1] for f in x[2])]
        print(cs,' '.join(out),'| 맞음',hits,'| 궤적',len(fx),'틱, 장 다름',len(bad),bad[:2],'flip',{r.get('flip') for r in g})
