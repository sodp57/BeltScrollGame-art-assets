import sys,os
R='C:/GameDev/BeltScrollGame/art_preview/hero_v2/_wip/arthur_units/'
sys.dont_write_bytecode=True
sys.path[:0]=[R+'jump',R+'thrust']
import jp_fin as J
os.chdir('C:/temp/guard'); sys.path.insert(0,'C:/temp/guard')
import numpy as np
from PIL import Image
import cand
from concurrent.futures import ThreadPoolExecutor
Z=Image.new('RGBA',(192,160))
def al(m):return np.array(m)[...,3]>0
def fit(d,i,hs,was,two=False):
    t=al(cand.wl(d,i)); best=[]
    for wa in was:
        for hx in np.arange(hs[0]-6,hs[0]+6.1,1):
            for hy in np.arange(hs[1]-6,hs[1]+6.1,1):
                l=np.array(J.layer(Z,(hx,hy),wa,two))[...,3]>0
                best.append((int((t&~l).sum())*3+int((l&~t).sum()),hx,hy,wa))
    best.sort();return best[:3],int(t.sum())
