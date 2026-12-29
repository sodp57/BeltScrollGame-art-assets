"""세게 막을 때 이펙트를 몇 장 따라가게 할지 비교. usage: python follow.py <이펙트 폴더> <출력 폴더>  (몸 = 아트 막기 시안 review_1229_guard)"""
from sheet import *; A_=H+'/../../../review_1229_guard/'; T=json.load(open(A_+'table.json',encoding='utf-8')); HV=T['heavy']
def pic(u):                      # u틱 → 몸 장 번호
    s=0
    for i,f in enumerate(HV):
        s+=f['ms']*.06
        if u<s: return i
    return None
def push(u): t=min(max(u,0)/60,210/900); return (210*t-450*t*t)/3     # 게임 밀림 식, 힘 600×0.35
def body(u): i=pic(u); return -push(u)+(HV[i]['dx'] if i is not None else 0)
def off(u,n): return body(min(u,n*2-1))-body(0) if n else 0           # n장까지 몸을 따라감
def con(u): i=pic(u); return HV[i]['contact'][0]-push(u),HV[i]['contact'][1]
if __name__=='__main__':
    OUT=sys.argv[2]+'/'; NS=(0,2,3,99); NM={0:'제자리',2:'2장 따라감',3:'3장 따라감',99:'계속 따라감'}
    print('장  시각   '+'  '.join(NM[n] for n in NS)+'   (이펙트 중심과 무기 접점의 가로 거리 px)')
    for f in range(10): c=con(f*2)[0]; print(f'f{f:02d} {f*2/60:.3f}s  '+'  '.join(f'{CX_+off(f*2,n)-c:+6.1f}' for n in NS))
    B3=[Image.open(A_+f'frames/long_c1/heavy_f{i:02d}.png').convert('RGBA') for i in range(len(HV))]; h0=Image.open(A_+'frames/long_c1/hold_f00.png').convert('RGBA'); fs=[]
    for t in range(0,66,2):
        S=Image.new('RGB',(4*284,2*300),(18,18,24)); d=ImageDraw.Draw(S)
        for j,k in enumerate(('slash','blunt')):
            F=fr(f'guard_{k}_l')
            for i,n in enumerate(NS):
                im=Image.new('RGBA',(140,140),(44,44,60,255)); u=t-10; p=pic(u) if u>=0 else None; x=65-round(push(u)); im.alpha_composite(h0 if p is None else B3[p],(0,0)) if 0 else put(im,(h0 if p is None else B3[p],96,148),x,130)
                if u>=0 and u//2<len(F): put(im,F[u//2],round(65+CX_+off(u,n)),130+CY_)
                S.paste(im.convert('RGB').resize((280,280),0),(i*284,j*300+20)); d.text((i*284+4,j*300),f'{KO[k]} 보스: {NM[n]}',font=FT,fill=(255,232,130))
        fs.append(S)
    s=Image.new('RGB',(4*284,4*300))
    for a,q in enumerate((7,9,11,13)): s.paste(fs[q].crop((0,0,1136,300)),(0,a*300))
    s.save(OUT+'_chk_7.png'); q=[f.quantize(128,dither=0) for f in fs]; q[0].save(OUT+'7_guard_follow.gif',save_all=True,append_images=q[1:],duration=[70]*(len(q)-1)+[500],loop=0)
