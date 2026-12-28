import sys,glob,os
sys.path.insert(0,'C:/temp/skl'); import gifpal
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
O='C:/GameDev/BeltScrollGame-art-assets/review_1229_ronin_game/'; os.makedirs(O,exist_ok=True)
J=[('issen','A',['issen_r','issen_l'],0),('issen_camera_moving','A',['issen_cam'],0),('move','A',['move_r','move_l'],0),('flurry_p2','B',['flurry_r','flurry_l'],0),('iai','B',['iai_r','iai_l'],0),('hurt_down','C',['hit_r','hit_l'],0),('collapse_revive','C',['revive_r','revive_l'],0),('dead','C',['dead_r'],0)]
for n,d,cs,_ in J:
    F=[]
    for k in range(0,900,3):
        ps=[f'{d}/{c}_{k:03d}.png' for c in cs]
        if not all(map(os.path.exists,ps)): break
        ims=[Image.open(p).convert('RGB').crop((0,100,1152,690)) for p in ps]; w=1152; o=Image.new('RGB',(w,590*len(ims)+6*(len(ims)-1)),'white')
        for i,m in enumerate(ims): o.paste(m,(0,i*596))
        F.append(o.resize((o.width*2//3,o.height*2//3),0))
    gifpal.save(F,[50]*len(F),O+n+'.gif'); print(n,len(F),F[0].size,os.path.getsize(O+n+'.gif')//1024,'KB')
import shutil
for a,b in(('s1','sheet_issen_move'),('s2','sheet_flurry_iai'),('s3','sheet_hurt_revive_dead')): shutil.copy(a+'.png',O+b+'.png')
