from PIL import Image;import numpy as np
from scipy import ndimage as N
e=np.array(Image.open('e.png')).astype(int); H,W=e.shape[:2]
def isin(L): 
    m=np.zeros((H,W),bool)
    for c in L: m|=(abs(e-np.array(c)).sum(2)<=2)
    return m
SKY=[(19,18,26),(19,19,26),(18,18,26),(17,17,24),(37,27,36),(58,52,59),(51,37,49),(42,32,43),(32,25,31),(32,25,33),(30,22,29),(32,24,30),(31,24,31),(34,26,33),(147,37,43),(36,23,31)]
FOG=[(92,79,83),(120,98,101),(99,87,91),(139,123,123),(110,90,92),(99,84,87)]
TREE=[(78,30,33),(59,26,31),(88,36,40),(64,32,37)]
sky,fog,tr=isin(SKY),isin(FOG),isin(TREE)
sky[142:]=0; 
def big(m,n):
    l,k=N.label(m,np.ones((3,3))); s=N.sum(m,l,range(k+1)); return s[l]>=n
near=~(sky|fog|tr)
if __name__=='__main__':
    o=np.zeros((H,W,3),np.uint8); o[sky]=(40,60,140); o[fog]=(170,170,170); o[tr]=(230,170,40); o[near]=(170,30,60)
    o=np.where((near)[...,None],np.clip(e*2,0,255),o).astype(np.uint8)
    for i in range(3): Image.fromarray(o[:150,i*296:i*296+296]).resize((1776,900),0).save(f'm{i}.png')
