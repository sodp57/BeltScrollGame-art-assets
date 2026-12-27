import re,collections,sys
want=lambda f:{0:None,1:4,2:4,3:5,4:5,5:5}.get(f,6)
bad=collections.Counter();tot=0;runs=set();stop=0;prev=None
for l in open(sys.argv[1],encoding='utf-8',errors='ignore'):
    m=re.match(r'TICK (\S+) (\d+) st=([\d.]+)\s+body=(\d+)\s+fx=\[(\d*)',l)
    if not m or not m[5]: continue
    b,f=int(m[4]),int(m[5]);tot+=1;runs.add(m[1]);stop+=(prev==(m[1],m[3]));prev=(m[1],m[3])
    if 'bare' in m[1]:
        if b!=f: bad['bare',b,f]+=1
    elif (want(f) in (4,5) and b!=want(f)) or (b in (4,5) and want(f)!=b) or (b==6 and f<6): bad[(m[3],b,f)]+=1
print(sys.argv[1],'화면',tot,'찌르기',len(runs),'멈춘 화면',stop,'어긋남',dict(bad))
