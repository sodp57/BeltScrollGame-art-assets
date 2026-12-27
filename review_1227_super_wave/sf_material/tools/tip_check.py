import sys;sys.argv=['x']
exec(open('sf_sheet.py',encoding='utf-8').read().split("S=Image.new('RGB',(320*7")[0])
W='C:/GameDev/BeltScrollGame/art_preview/';TT=[112.5,18.75,18.75]+[25]*7+[75];BD={3:112.5,4:150,5:225,6:287.5}
rows=[('long','long_c1',0,'none'),('long','long_c1',2,'holy'),('short','short_a1',0,'none'),('short','short_a1',2,'poison'),('axe','axe_a1',0,'none'),('axe','axe_a1',2,'fire')];Z=3;w,h=150,78
S=Image.new('RGB',(w*Z*4,h*Z*6))
for r,(c,wp,t,e) in enumerate(rows):
    J=json.load(open(W+f'weapons/{wp}/layer.json'))['frames'];kn=[k for k in J if 'wave' in k][0]
    for q,k in enumerate((1,2,4,6)):
        ms=sum(TT[:k])+1;f=next(b for b,v in BD.items() if ms<v);im=Image.new('RGBA',(300,160),(40,36,48,255))
        im.alpha_composite(Image.open(W+f'hero_v2_nosword/command_wave_se/f{f:02d}.png').convert('RGBA').crop((40,0,192,160)))
        L=J[kn][f];g=Image.open(W+f"weapons/{wp}/{L['png']}").convert('RGBA');im.alpha_composite(g,(L['x']-40,L['y']))
        key=e if e!='none' else 'normal'
        for n in [f'cw_{c}_{G[t]}']+([f'cw_spark_{e}_{G[t]}'] if t else []):
            l=Image.new('RGBA',im.size);l.paste(sw(f'cw/{n}/f{k:02d}.png',key),(96-40-216,0));im.alpha_composite(l)
        cr=im.crop((25,70,175,148)).resize((w*Z,h*Z),0);ImageDraw.Draw(cr).text((3,2),f'{KO[c]} {TN[t]} {KO[e]} {ms:.0f}ms 몸 f{f:02d}',font=FN,fill=(255,240,150));S.paste(cr.convert('RGB'),(q*w*Z,r*h*Z))
S.save('tip_check.png')
