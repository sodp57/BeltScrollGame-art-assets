exec(open('C:/temp/mapmo/scene.py',encoding='utf-8').read().split("if __name__")[0])
S=Image.new('RGB',(888,152*5),(255,0,255))
def put(i,m,im): o=np.full((H,W,3),(40,120,60),np.uint8); o[m]=im[m].astype(np.uint8); S.paste(Image.fromarray(o[:150]),(0,i*152))
base=np.broadcast_to(SKY,(H,W,3)).copy(); base[md<23]=(72,26,34); base[md<14.8]=(147,37,43); put(0,np.ones((H,W),bool),base)
def st(i,L):
    a_=np.zeros((H,W,3),int); m=np.zeros((H,W),bool)
    for q,c in L: c=np.broadcast_to(c,(H,W,3)); a_[q]=c[q]; m|=q
    put(i,m,a_)
st(1,((bank(T_CLD,0),CLD),(P_SKY[:,(xx-420)%PS]>0,np.where((xx<XB)[None,:,None],CC_L[P_SKY[:,(xx-420)%PS]],CC[P_SKY[:,(xx-420)%PS]])),(bank(T_FD,0),FD),(bank(T_FM,0),FM))); put(2,FAR2,solid)
st(3,((P_WSP[:,xx%520]|P_WS2[:,xx%520],FL),(bank(T_FL,0),FB_),(bank(T_F2,0),FL)))
fl=np.zeros((H,W),bool); im=solid.copy()
for q,_,g_ in FLAG: im[q]=g_[q]; fl|=q
put(4,NEAR2|fl,im); S.save('C:/GameDev/BeltScrollGame-art-assets/review_1229_map_motion/layers.png')
