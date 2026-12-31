"""dead_down: 누운 채 마지막 힘(팔·가슴 들썩, 불꽃 확 커짐) -> 툭 떨어짐 -> 불꽃이 목을 떠나 꺼짐. 처음 = lying, 끝 = dead 마지막 장"""
import sys; sys.path[:0]=["C:/temp/ek2","C:/temp/dull"]
from dmove import *
A0,A1_,Z=M['knockdown'][2][0],M['knockdown'][1][0],M['dead'][6][0]
def mix(a,b,k,**o):
    r=dict(b)
    for n in b:
        x,y=a.get(n),b[n]
        if n in('k','two') or x is None: continue
        r[n]=tuple(p+(q-p)*k for p,q in zip(x,y)) if isinstance(y,tuple) else x+(y-x)*k if isinstance(y,(int,float)) else y
    r.update(o); return r
def fr(q,fl=None,lv=1,i=0,sh=0):   # fl = 불꽃이 목에서 떠난 높이
    B,r=pose(**{**q,'fire':0 if fl is not None else lv,'fi':i,'sh':sh,'fd':(0,0)})
    if fl is not None and lv: n=r['sk']['neck']; B.append(('fn',fire,((n[0]-1+fl*.12,n[1]-3-fl),i,lv,2,(0,0))))
    return draw(B)
UPQ=lambda k,**o:mix(A0,A1_,k,**o)
def down():
    f=lambda k:dict(fu=A0['fu']+(-26-A0['fu'])*k,ff=A0['ff']+(-44-A0['ff'])*k)
    return [(build('lying')[0][0],60),(fr(UPQ(.45,**f(.4)),lv=2,i=1,sh=1),50),(fr(UPQ(.85,**f(.8)),lv=3,i=2,sh=1),60),(fr(UPQ(1,**f(1)),lv=3,i=3),90),
      (fr(UPQ(.7,**f(.75)),lv=2,i=0,sh=-1),50),(fr(mix(Z,UPQ(.3,**f(.3)),.8),0,2,1),50),
      (fr(Z,6,2,2),60),(fr(mix(Z,A1_,.12,fu=0,ff=-9),13,1,3),60),(fr(Z,20,1,0),70),(fr(Z,27,1,1),70),(build('dead')[6][0],600)]
if __name__=='__main__':
    import os,shutil,json; from rev import tres,gif
    F=down(); O='C:/GameDev/BeltScrollGame-art-assets/review_0101_dullahan_down/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'frames/dead_down'); os.makedirs(O+'src')
    cur=tres('art_preview/dullahan_frames.tres'); ly=cur['knockdown'][2][0]
    print('첫 장=누움',F[0][0].tobytes()==ly.tobytes(),'끝 장=dead 끝',F[-1][0].tobytes()==cur['dead'][-1][0].tobytes(), F[0][0].size,ly.size)
    for i,(f,m) in enumerate(F): f.save(f'{O}frames/dead_down/f{i:02d}.png'); print(i,m,f.getbbox(),len(f.getcolors(9999)))
    json.dump(dict(ms=[m for _,m in F]),open(O+'frames/timing.json','w'))
    pre=[(ly,500)]
    gif(O+'dead_down_compare.gif',[('old',pre+cur['dead'][:-1]+[(cur['dead'][-1][0],700)]),('new',pre+F)],hold=500)
    gif(O+'dead_down_slow3x.gif',[('new',F)],slow=3,dt=60,hold=300)
    k=4; Bx=(20,84,180,156); w,h=160*k,72*k; S=Image.new('RGB',(4*w,3*h),(92,92,108)); d=ImageDraw.Draw(S)
    for i,(f,m) in enumerate(F): g=f.crop(Bx).resize((w,h),0); S.paste(g,(i%4*w,i//4*h),g); d.text((i%4*w+6,i//4*h+6),f'{i} {m}ms',fill='yellow')
    S.save(O+'dead_down_4x.png'); S.save('dd.png')
    for x in('ddown.py','dmove.py','drig.py','fix.json'): shutil.copy(x,O+'src/')
