import sys,os,subprocess; from view import *; from fg import layer
from concurrent.futures import ThreadPoolExecutor
OUT='C:/GameDev/BeltScrollGame-art-assets/review_1228_map_layers/'; os.makedirs(OUT,exist_ok=True)
n=sys.argv[1]; name={'ent':'stage2_entrance','br':'stage5_bridge'}[n]; y0={'ent':0,'br':110}[n]; FY={'ent':182,'br':172}[n]   # 발 높이(화면 px)
z={k:v for k,v in np.load(n+'.npz').items()}; W=z['F'].shape[1]; fgo,fga,TR,f=layer(n); SM,SS=40,100
run=[Image.open(f'C:/GameDev/BeltScrollGame/art_preview/hero_v2/run_se/f0{i}.png').convert('RGBA') for i in range(8)]
FPS=25; V=200*1.6/3; x,X1=30.0,W-34; k=0; ps=[]
while x<X1: ps.append(x); x+=V/FPS
hold=8; ps=[ps[0]]*hold+ps+[ps[-1]]*hold; frames=[]; cov=[]; miss=0
if not np.array_equal(comp(z,0,TR,SM,SS),z['e'][:,:384]): print('c=0 다름!')
if fga[:,:384].any(): print('앞 층이 c=0에 보임')
for i,p in enumerate(ps):
    c=int(min(max(round(p)-192,0),TR)); a=z['e'][y0:y0+216,c:c+384].astype(np.uint8); b=comp(z,c,TR,SM,SS)[y0:y0+216]; g=c+round(c*f/TR)
    hero=run[int(max(i-hold,0)/FPS*14)%8] ; pic=[]
    for lay,img in enumerate((a,b)):
        im=Image.fromarray(img).convert('RGBA'); im.alpha_composite(hero,(0,0)) if 0 else im.paste(hero,(round(p)-c-96,FY-148),hero)
        if lay:
            al=fga[:,g:g+384]; o=np.array(im); h=np.zeros((216,384),bool); H_=Image.new('L',(384,216)); H_.paste(hero.getchannel('A'),(round(p)-c-96,FY-148)); h=np.array(H_)>0
            cov.append((h&al).sum()/h.sum()); o[al,:3]=fgo[:,g:g+384][al]; im=Image.fromarray(o)
        pic.append(im.convert('RGB'))
    fr=Image.new('RGB',(384,216*2+4),(230,230,230)); fr.paste(pic[0],(0,0)); fr.paste(pic[1],(0,220)); frames.append(fr.resize((768,872),0))
print(name,'프레임',len(ps),'앞 층이 아서를 가리는 최대',round(max(cov)*100,1),'%','가려진 프레임',sum(v>.02 for v in cov))
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','768x872','-r',str(FPS),'-i','-','-lavfi','split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',OUT+name+'_compare.gif'],stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print(p.returncode,os.path.getsize(OUT+name+'_compare.gif')//1024,'KB')
L=len(ps); sel=[0,L//4,L//2,3*L//4,L-1]; im=Image.new('RGB',(768*3,872*2)); [im.paste(frames[j],((i%3)*768,(i//3)*872)) for i,j in enumerate(sel+[L*3//5])]; im.resize((1152*2*3//4,872*2*3//4),0).save(n+'_g.png')
# 층 펼친 그림: 빈 곳은 회색 바둑판, 위에서부터 1~4
def chk(h,w): q=((np.mgrid[0:h,0:w][0]//8+np.mgrid[0:h,0:w][1]//8)%2)[...,None]; return np.where(q,np.full((h,w,3),92),np.full((h,w,3),112)).astype(np.uint8)
WW=fga.shape[1]; sheet=Image.new('RGB',(WW,220*4),(230,230,230)); F,M=z['F'][y0:y0+216],z['M'][y0:y0+216]
vis=z['ns'][y0:y0+216]|~(F|z['M'][y0:y0+216]); rows=[(z['Si'][y0:y0+216],vis),(z['Mi'][y0:y0+216],M),(z['e'][y0:y0+216],F),(fgo,fga)]
for i,(src,m) in enumerate(rows):
    q=chk(*m.shape); q[m]=src[m].astype(np.uint8); sheet.paste(Image.fromarray(q),(0,220*i)); 
    os.makedirs(OUT+'layers',exist_ok=True); Image.fromarray(np.dstack([src.astype(np.uint8),(m*255).astype(np.uint8)])).save(OUT+f'layers/{name}_{i+1}.png')
sheet.resize((WW*2,220*8),0).save(OUT+name+'_layers.png')
s=set(map(tuple,z['e'].reshape(-1,3))); bad=0
for src,m in rows: bad+=sum(tuple(q) not in s for q in np.unique(src[m].reshape(-1,3),axis=0))
print('원본에 없는 색',bad)
