"""12/28 해골 병사 새 몸 궤적 3종. 몸 = art-assets review_1227_skeleton/frames/<동작>(192x160, 발 (96,148)), 칼 자리 = 같은 폴더 tips.json.
skeleton_chop_se(attack 12장, 판정 f07) / skeleton_chop2_se(chop2 15장, 판정 f05 아래로·f10 위로) / skeleton_thrust_se(thrust 8장, 판정 f04). 몸과 장 수·시간이 같음.
띠 = 손 위치와 칼 각도를 장 사이에서 보간해 칼끝이 지난 자리, 앞은 두껍고 꼬리는 가늘게. 몸·칼 픽셀은 뺌.
usage: python skeleton_v5_fx.py <출력 폴더> [steel|red]   뒤에 fx_install.py → gen → import 2번(기준점 (96,148)은 옛것과 같음)"""
import sys,os,json,math
import numpy as np
from PIL import Image
R='C:/GameDev/BeltScrollGame-art-assets/review_1227_skeleton/'; W,H,FEET=192,160,(96,148)
PAL={'steel':((255,255,255),(220,226,232),(158,168,180),(78,86,102)),'red':((244,248,252),(204,208,220),(206,120,122),(150,48,56))}
REACH=48.0                                    # 손 → 칼끝
T=json.load(open(R+'tips.json',encoding='utf-8'))
def cr(a,b,c,d,u): return .5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def pose(rows,q):                             # q = 장 번호(소수)
    i=int(math.floor(q)); u=q-i; g=lambda k:rows[max(0,min(len(rows)-1,k))]
    f=lambda get:cr(*[get(g(i+j)) for j in(-1,0,1,2)],u) if u else get(g(i))
    return f(lambda r:r['hand'][0]),f(lambda r:r['hand'][1]),f(lambda r:r['angle'])
def band(rows,q0,q1,th,pal,fade=False):       # q0 꼬리 → q1 앞(지금 장의 칼). fade = 칼이 멈춘 장: 칼에서 떼고 양끝 가늘게, 회색(붙이면 낫처럼 보임)
    best={}
    N=900
    for n in range(N+1):
        s=n/N; x,y,a=pose(rows,q0+(q1-q0)*s); c,d=math.cos(math.radians(a)),math.sin(math.radians(a)); t=th*(math.sin(math.pi*s)**.8 if fade else s**.75)
        for m in range(int(t*3)+1):
            v=m/3; p=(round(x+(REACH-v)*c),round(y+(REACH-v)*d))
            if 0<=p[0]<W and 0<=p[1]<H:
                e=v/max(t,1)
                if p not in best or e<best[p][0]: best[p]=(e,s)
    im=np.zeros((H,W,4),np.uint8)
    for (x,y),(e,s) in best.items():
        k=0 if e<.36 else 1 if e<.7 else 2
        if fade: k=1 if e<.45 and .3<s<.8 else 2
        elif s<.3: k=2
        elif s<.55: k=max(k,1)
        im[y,x]=(*pal[k],255)
    on=im[...,3]>0; z=np.pad(on,1); nb=z[:-2,1:-1]|z[2:,1:-1]|z[1:-1,:-2]|z[1:-1,2:]
    im[nb&~on]=(*pal[3],255)                  # 1px 어두운 테두리
    return im
def streaks(L,pal):                           # 찌르기: 칼 위아래로 칼끝을 향해 모이는 바람 선
    im=np.zeros((H,W,4),np.uint8)
    for x0,y0,x1,y1,th in L:
        for x in range(x0,x1+1):
            s=(x-x0)/max(1,x1-x0); t=max(1,round(th*math.sin(math.pi*min(1,s*.85+.08))**.7)); y=y0+(y1-y0)*s
            for j in range(t):
                yy=round(y-(t-1)/2+j)
                if 0<=x<W and 0<=yy<H: im[yy,x]=(*pal[2 if s<.35 else 1 if s<.65 or (t>2 and j==t-1) else 0],255)
    return im
def despeck(a,n):
    on=a[...,3]>0; seen=np.zeros_like(on)
    for y,x in zip(*np.nonzero(on)):
        if seen[y,x]: continue
        st=[(y,x)];seen[y,x]=1;c=[]
        while st:
            p=st.pop();c.append(p)
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    q=(p[0]+dy,p[1]+dx)
                    if 0<=q[0]<H and 0<=q[1]<W and on[q] and not seen[q]: seen[q]=1;st.append(q)
        if len(c)<n:
            for p in c:a[p]=0
S={'skeleton_chop_se':('attack',{6:('b',4.55,6,13),7:('b',4.9,7,17),8:('b',5.75,6.72,5,1)}),
   'skeleton_chop2_se':('chop2',{4:('b',2.5,4,12),5:('b',2.9,5,16),6:('b',3.75,4.72,5,1),10:('b',8.6,10,11),11:('b',9.0,11,15),12:('b',9.7,11.0,5,1)}),
   'skeleton_thrust_se':('thrust',{3:('s',[(92,110,140,113,2),(88,125,138,123,2)]),
        4:('s',[(100,98,176,103,4),(92,117,178,113,4),(120,92,158,96,1),(116,123,160,119,1),(186,108,191,108,1)])})}
def main(out,pn='steel'):
    assert 'GameDev/BeltScrollGame/' not in out.replace('\\','/'),'BSG 밖에 만들고 fx_install.py로 설치'
    for n,(mv,fr) in S.items():
        rows=T[mv]; d=f'{out}/{n}'; os.makedirs(d,exist_ok=True); px=[]
        for k,r in enumerate(rows):
            a=np.zeros((H,W,4),np.uint8)
            if k in fr:
                f=fr[k]; a=band(rows,*f[1:4],PAL[pn],len(f)>4) if f[0]=='b' else streaks(f[1],PAL[pn])
                b=np.array(Image.open(f'{R}frames/{mv}/f{k:02d}.png').convert('RGBA')); assert b.shape==(H,W,4),b.shape
                a[b[...,3]>0]=0; despeck(a,5)
                yy,xx=np.nonzero(a[...,3]); print(n,k,'칼끝',r['tip'],'bbox',xx.min(),yy.min(),xx.max(),yy.max(),'px',len(xx))
            px.append(int((a[...,3]>0).sum())); Image.fromarray(a,'RGBA').save(f'{d}/f{k:02d}.png')
        du=[r['ticks'] for r in rows]
        json.dump({'animation':n,'fps':60,'speed_fps':60.0,'loop':False,'durations':du,'duration_ms':round(sum(du)*1000/60,1),'frame_size':[W,H],'origin':'feet','origin_in_frame':list(FEET),'frame_centre_from_origin_east':[0.0,-68.0],'biggest_frame':int(np.argmax(px)),'opaque_px':px,'scale':3,'facing':'east; flip_h with the body','layer':'front','recipe':'tools/skeleton_v5_fx.py','note':f'SYNCED: same canvas/anchor/frames/durations as the new skeleton {mv}'},open(d+'/timing.json','w',encoding='utf-8'),indent=1)
if __name__=='__main__': main(*sys.argv[1:])
