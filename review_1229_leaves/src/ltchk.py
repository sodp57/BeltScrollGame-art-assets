import sys,re; sys.path.insert(0,'.'); from leaves import *
O='C:/temp/fxpicks/lt/'; import itertools
for W,n,OX in (('yard','yard',5000),('entrance','pan',0)):
    bg,C,P=bake(W); M=[[k for k,_ in itertools.groupby(p)] for p in P]; ok=hid=off=0; tiles=[]; miss=[]
    for ln in open(O+n+'.log',encoding='utf-8',errors='ignore'):
        if not ln.startswith('F '): continue
        t=ln.split(); f=int(t[1]); ox=float(t[2]); im=np.array(Image.open(O+n+f'/{f:03d}.png').convert('RGB')).astype(int)
        for q in t[3:]:
            i,fr=map(int,re.match(r'leaf_(\d+):(\d+)',q).groups()); v=M[i][fr]
            if v is None or v[3]<1: continue
            k,x,y,_=v; l=leaf(k,C); sx=OX+(x-l.width//2)*3+ox; sy=(y-l.height)*3-51+im.shape[0]-648
            if not(0<=sx<im.shape[1]-20 and im.shape[0]-648<=sy<im.shape[0]-20): off+=1; continue
            # 잎 픽셀(밝은 색/어두운 색)이 그 자리에 그 순서로 있는지: 밝은 칸 평균 > 어두운 칸 평균
            a=np.array(l); g={c:[] for c in 'LMD'}
            for yy in range(l.height):
                for xx in range(l.width):
                    for c in 'LMD':
                        if a[yy,xx,3] and tuple(a[yy,xx,:3])==C[c]: g[c].append(im[round(sy)+yy*3+1,round(sx)+xx*3+1])
            u=[np.ptp(np.array(g[c]),axis=0).max() for c in 'LMD' if len(g[c])>1]; good=max(u or [0])<40 and np.mean(g['L'])>np.mean(g['D'])+15
            ok+=good; hid+=not good
            if not good: miss.append((f,i,round(sx),round(sy)))
            if len(tiles)<24 and (f*7+i)%5==0: tiles.append(Image.fromarray(im[max(0,round(sy)-40):round(sy)+50,max(0,round(sx)-40):round(sx)+58].astype('uint8')).resize((196,180),0))
    print(W,'자리 맞음',ok,'가려짐/안 맞음',hid,'화면 밖',off,miss[:14])
    S=Image.new('RGB',(8*200,3*184)); [S.paste(z,(j%8*200,j//8*184)) for j,z in enumerate(tiles)]; S.save(O+f'_t_{W}.png')
S=Image.new('RGB',(1152,1296)); [S.paste(Image.open(O+p).convert('RGB').crop((0,102,1152,750)),(0,j*648)) for j,p in enumerate(('yard/030.png','pan/040.png'))]; S.save(O+'_full.png')
