import json,sys
for k in ('long','short','axe'):
    d=json.load(open(f'{sys.argv[1]}/{k}/timing.json'))['durations'];left=0.1*20
    for i,x in enumerate(d):
        if left<x: break
        left-=x
    print(k,'0.1초의 장 =',i,'시작',sum(d[:i])*50,'ms')
