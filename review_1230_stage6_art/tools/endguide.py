"""14번(용암 맵 오른쪽 끝) 첨부 둘: 지금 화면(문·캐릭터·UI 뺌) + 자리 안내. 원본 칸 x 1075~1536, y 70~329 (461x259), 4배."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, json
M='C:/GameDev/BeltScrollGame/art_preview/maps/stage6/'; o=lambda p:Image.open(M+p).convert('RGBA')
W=Image.new('RGBA',(1536,329)); sky=o('s6_sky.png'); W.paste(sky,(0,0)); W.paste(sky,(768,0))
c=o('s6_clouds.png'); [W.alpha_composite(c,(x,60)) for x in range(0,1536,384)]
b=np.asarray(o('s6_lava_bg.png')).copy(); b[40:206,640:768]=np.asarray(o('s6_lava_seam.png')); W.alpha_composite(Image.fromarray(b[:,::-1].copy()),(768,0))
L=json.load(open(M+'tools/lava_layout.json'))
for n,x,y,k in L['order']:
    if x>900: a=o(f'lava_rocks/{n}.png'); W.paste(a,(x,y),a)
X0,Y0,S=1075,70,4; now=W.crop((X0,Y0,1536,329)).convert('RGB').resize((1844,1036),0); R='C:/GameDev/BeltScrollGame-art-assets/prompts/gemini/refs/'
now.save(R+'stage6_end_now.png')
P=lambda pts:[((x-X0)*S,(y-Y0)*S) for x,y in pts]
g=Image.new('RGB',now.size,(0,255,0)); d=ImageDraw.Draw(g)
cliff=[(1262,250),(1258,238),(1268,229),(1272,214),(1284,205),(1288,186),(1301,176),(1306,154),(1321,146),(1330,131),(1349,127),(1362,113),(1381,117),(1398,103),(1420,107),(1437,91),(1462,95),(1481,84),(1509,90),(1536,81),(1536,251),(1505,247),(1478,252),(1450,247),(1425,252),(1405,249),(1335,250),(1300,253)]
ground=[(1235,268),(1244,258),(1262,250),(1300,251),(1335,249),(1405,249),(1425,251),(1450,247),(1478,251),(1505,246),(1536,250),(1536,300),(1510,303),(1480,299),(1452,304),(1420,301),(1390,297),(1362,302),(1330,300),(1300,303),(1275,296),(1252,288),(1238,279)]
face=[(1235,268),(1238,279),(1252,288),(1275,296),(1300,303),(1330,300),(1362,302),(1390,297),(1420,301),(1452,304),(1480,299),(1510,303),(1536,300),(1536,322),(1500,318),(1470,323),(1440,316),(1405,319),(1372,314),(1340,320),(1305,317),(1275,312),(1250,300),(1238,290)]
cave=[(1343,250),(1338,232),(1342,208),(1353,190),(1372,183),(1390,190),(1400,206),(1403,230),(1398,250)]
d.polygon(P(cliff),fill=(74,66,72)); d.polygon(P(face),fill=(58,46,48)); d.polygon(P(ground),fill=(132,114,104)); d.polygon(P(cave),fill=(16,12,18)); d.line(P(cliff[:20]),fill=(220,210,220),width=4)
f=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',26)
def lab(x,y,t):
    q=d.textbbox((x,y),t,font=f); d.rectangle([q[0]-7,q[1]-7,q[2]+7,q[3]+7],fill=(0,0,0)); d.text((x,y),t,font=f,fill=(255,255,255))
lab(40,30,'GUIDE: positions only'); lab(60,330,'ALL GREEN: sky, far hills,\nlava (added in the game)'); lab(1240,290,'CLIFF, one mass with the ground'); lab(1105,560,'CAVE MOUTH'); lab(1010,800,'GROUND: plain, empty, runs off the right edge'); lab(1040,955,'FRONT: broken rock, ragged bottom'); 
g.save(R+'stage6_end_guide.png')
print([ (k,[round(100*(min(p[0] for p in v)-X0)/461),round(100*(max(p[0] for p in v)-X0)/461),round(100*(min(p[1] for p in v)-Y0)/259),round(100*(max(p[1] for p in v)-Y0)/259)]) for k,v in dict(cliff=cliff,ground=ground,face=face,cave=cave).items()])
s=Image.new('RGB',(1844,2080)); s.paste(now,(0,0)); s.paste(g,(0,1044)); s.resize((1383,1560)).save('endlook.png')
