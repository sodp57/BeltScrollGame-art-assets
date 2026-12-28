from review2 import *
def world(path,rev,secs=4.0,fps=25,wx=760):
    A,B=OLD['move'],NEW['move']; h=290; I=[]
    for t in range(int(secs*fps)):
        T=t*1000/fps; S=Image.new('RGBA',(wx,2*h),(60,64,80,255)); d=ImageDraw.Draw(S); x=(T/1000*130)*(-1 if rev else 1)+(wx-140 if rev else 130)
        for r,F in enumerate((A,B)):
            y=r*h; n=sum(m for _,m in F); tt=T%n; tt=(n-1e-3-tt) if rev else tt
            for f,m in F:
                if tt<m: break
                tt-=m
            d.rectangle([0,y+h-36,wx,y+h-1],fill=(84,80,84,255))
            for gx in range(0,wx,48): d.line([gx,y+h-36,gx-14,y+h-1],fill=(120,114,112,255),width=2)
            im=f.resize((576,480),0); S.alpha_composite(im,(0,0)) if 0 else S.paste(im.crop((60,190,450,480)),(round(x)-288+60,y+h-24-148*3+190),im.crop((60,190,450,480)))
            d.text((8,y+4),('지금 게임','새 시안')[r]+(' (뒤로 물러남 = 거꾸로 재생)' if rev else ' (실제 속도 130px/초)'),font=fo,fill=(255,240,170))
        I.append(S)
    gifpal.save(I,[round(1000/fps)]*len(I),path); print(path,len(I))
if __name__=='__main__':
    print('지금 move 한 바퀴',sum(m for _,m in OLD['move']),'새',sum(m for _,m in NEW['move']))
    world(O+'move_compare.gif',False); world(O+'move_back_compare.gif',True); anim.sheet(NEW['move'],O+'move_sheet.png',5,4,(36,16,192,160))
    # 대기 ↔ 걷기 이음과 크기
    m=[(f,ms) for f,ms in NEW['move']]; side(rep(o,900)[:5]+rep(OLD['move'],1800)+rep(o,900),new+rep(m,1800)+new,3600,O+'idle_move_idle.gif',b=(30,60,160,156),k=3)
    # 칼끝 표
    L=['# 해골 병사 새 공격: 장마다의 칼 자리 (이펙트용)','','좌표 = 192x160 캔버스 픽셀(왼쪽 위가 0,0, 발 기준 (96,148), 화면은 3배, 오른쪽을 볼 때). 각도 = 화면 각도(0 오른쪽, 90 아래, -90 위). 틱 = 1/60초.','칼뿌리 = 손잡이 막이 바로 앞 날이 시작하는 곳, 칼끝 = 날 끝. ★ = 판정이 켜지는 장.','`tips.json`에 같은 값이 있다. 원본 장은 `frames/<동작>/f00.png`부터.','']
    import json,math,shutil; J={}
    for n,hits in(('attack',(32,)),('chop2',(29,59)),('thrust',(30,))):
        F,Q=build(n); tk=0; L+=['## '+n,'','| 장 | 시작 틱 | 길이(틱) | 손 | 칼뿌리 | 칼끝 | 각도 |','|---|---|---|---|---|---|---|']; J[n]=[]
        for i,(q,(_,t)) in enumerate(zip(Q,M[n])):
            c,s=math.cos(math.radians(q['s'])),math.sin(math.radians(q['s'])); hx,hy=q['hand']; ba=(round(hx+9*c,1),round(hy+9*s,1)); tp=(round(hx+48*c,1),round(hy+48*s,1)); hit=tk in hits
            L.append(f"| f{i:02d}{' ★' if hit else ''} | {tk} | {t} | {hx:.0f},{hy:.0f} | {ba[0]:.0f},{ba[1]:.0f} | {tp[0]:.0f},{tp[1]:.0f} | {q['s']:.0f} |"); J[n].append(dict(frame=i,start=tk,ticks=t,hand=[round(hx,1),round(hy,1)],base=ba,tip=tp,angle=round(q['s'],1),hit=hit)); tk+=t
            p=F[i][0]; near=[1 for a in range(-3,4) for b in range(-3,4) if 0<=tp[0]+a<192 and 0<=tp[1]+b<160 and p.getpixel((int(tp[0]+a),int(tp[1]+b)))[3]]
            if not near: print('칼끝 어긋남',n,i,tp)
        L.append('')
    open(O+'tips.md','w',encoding='utf-8').write('\n'.join(L)); json.dump(J,open(O+'tips.json','w'),indent=1)
    for n in list(M)+['idle','collapse','revive']: shutil.copytree(n,O+'frames/'+n,dirs_exist_ok=True)
