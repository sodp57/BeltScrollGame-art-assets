import re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from masks import *
D='C:/temp/bsg_map/art_preview/maps/stage2/camp_layers/'
import json
L=lambda f:np.array(Image.open(f).convert('RGB')).astype(int)
# 움직이는 자리 = 오브젝트 그림이 한 번이라도 칠하는 곳(목록에서 읽음)
t=open('C:/temp/bsg_map/art/lighting/stage2_background_objects.tres',encoding='utf8').read(); dyn=FAR.copy(); import glob
for m in re.finditer(r'id="camp_\d+"\]\n(.*?)\n\n',t,re.S):
    s=m[1]; k=re.search(r'animation = &"(\w+)"',s)[1]; p=[float(v) for v in re.search(r'\nposition = Vector2\(([-\d.]+), ([-\d.]+)\)',s).groups()]
    if 'kind = 1' in s or k in('near','patch'): continue
    for f in glob.glob(D+k+'_*.png'):
        al=np.array(Image.open(f))[...,3]>0; x=round((p[0]-10000)/3-al.shape[1]/2); y=round(p[1]/3-al.shape[0]/2); dyn[y:y+al.shape[0],x:x+al.shape[1]]|=al
dyn|=(np.hypot((xx-250),(yy-115))<55)|(np.hypot(xx-205,yy-168)<14)|(np.hypot(xx-232,yy-172)<14)
dyn=N.binary_dilation(dyn,E8,2); C=[tuple(map(float,v)) for v in re.findall(r'CAM \d+ ([-\d.]+) ([-\d.]+)',open('r_pn.log').read())]; C2=[tuple(map(float,v)) for v in re.findall(r'CAM \d+ ([-\d.]+) ([-\d.]+)',open('r_po.log').read())]
bad=[]; big=np.repeat(np.repeat(~dyn,3,0),3,1)
for k in range(80):
    p,q=L(f'pn/{k:03d}.png'),L(f'po/{k:03d}.png'); h,w=p.shape[:2]; ox,oy=C[k]; Y=np.floor(np.arange(h)-oy-102).astype(int); X=np.floor(np.arange(w)-ox-10000).astype(int); ok=(Y>=0)&(Y<H*3)&(np.arange(h)>105)&(np.arange(h)<695); M=np.zeros((h,w),bool); M[np.ix_(ok,(X>=0)&(X<W*3))]=big[np.ix_(Y[ok],X[(X>=0)&(X<W*3)])]; d=np.abs(p-q).max(2)>12; bad.append(100*(d&M).sum()/M.sum())
    if k==40: Image.fromarray(np.where((d&M)[...,None],(255,0,255),p).astype(np.uint8)).save('d.png')
print('카메라 같음',C==C2,'움직인 거리',C[0],C[-1],'멈춘 곳이 다른 픽셀 최대 %.3f%% 중앙 %.3f%% (%d)'%(max(bad),np.median(bad),int(np.argmax(bad))))
