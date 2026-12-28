from review import *
from moves import M,build
t=lambda n,fps,d:old(n,[round(x*1000/fps) for x in d])
h2=old('hurt2',[100,400,150,400]); dn=old('down',[150,150,150,1200])
OLD=dict(attack=t('attack',60,[4,6,20,2,3,13,16]),chop2=t('chop2',10,[1.5,2,1,1,1.5,1.5,1,1,2,1.5]),thrust=t('thrust',10,[1.2,1.2,1.5,.8,1,2,1.5,1.5]),hurt=t('hurt',12,[1,2,1.5]),down=h2[:2]+h2[2:]+[(h2[3][0],50)],dead=dn)
NEW={n:build(n)[0] for n in M}; NEW['down']=NEW['launched']+NEW['knockdown']+NEW['wake_up']
import re
tr=open(G+'../../skeleton_frames.tres',encoding='utf-8').read(); ids={}
for l in tr.split('\n'):
    if l.startswith('[ext_resource'):
        a=re.search(r'path="res://([^"]+)"',l); b=re.search(r' id="([^"]+)"',l); ids[b[1]]='C:/GameDev/BeltScrollGame/'+a[1]
def tres(n):
    m=re.search(r'"frames": \[([^\n]*)\],\n"loop": \w+,\n"name": &"%s",\n"speed": ([\d.]+)'%n,tr); return [(Image.open(ids[i]).convert('RGBA'),round(float(d)*1000/float(m[2]))) for d,i in re.findall(r'"duration": ([\d.]+), "texture": ExtResource\("(\w+)"\)',m[1])]
OLD={n:tres(n) for n in M}; OLD['down']=OLD['launched']+OLD['knockdown']+OLD['wake_up']
if __name__=='__main__':
    for n in('down','attack','chop2','hurt','thrust','dead'):
        A,B=OLD[n],NEW[n]; a,b=(sum(m for _,m in F) for F in(A,B)); T=max(a,b); print(n,'지금',len(A),a,'새',len(B),b)
        pre=o[:2],new[:3]; q=[hold(list(p),350)+hold(F,sum(m for _,m in F))+([] if n=='dead' else rep(i,900)) for p,F,i in((pre[0],A,o),(pre[1],B,new))]
        big(q[0],q[1],350+T+700,O+n+'_compare.gif') if 0 else side(q[0],q[1],350+T+700,O+n+'_compare.gif',b=(30,14,192,160),k=3)
        side(A,B,T,O+n+'_slow3x.gif',speed=3,b=(30,14,192,160),k=3) if n in('attack','chop2','down') else None
        anim.sheet(B,O+n+'_sheet.png',6,4,(36,16,192,160))
