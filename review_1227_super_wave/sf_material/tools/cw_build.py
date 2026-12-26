"""커맨드 찌르기 설치 재료(12/27, 미설치): 회색 원본 5색 + 색표 JSON. usage: python cw_build.py <출력>
cw_<long|short|axe>_<n|r|l> 줄기 9벌, cw_spark_<속성>_<r|l> 알갱이 14벌, weapon_fx_palettes.json"""
import sys; sys.dont_write_bytecode = True
import os, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import wave_fx as F
O = sys.argv[1]; EL = ['fire', 'ice', 'lightning', 'holy', 'poison', 'blood', 'none']; M = F.RAMPS['none0']; hx = lambda c: '#%02x%02x%02x' % tuple(c)
for c in ('long', 'short', 'axe'):
    for t in range(3): F.thrust(c, t, 'none', f"cw_{c}_{'nrl'[t]}", O, 'body', M)
for e in EL:
    for t in (1, 2): F.thrust('long', t, e, f"cw_spark_{e}_{'nrl'[t]}", O, 'spark', M)
P = {k: {hx(a): hx(b) for a, b in zip(M, F.RAMPS[r])} for k, r in [(e, e) for e in EL[:-1]] + [('normal', 'none0'), ('rare', 'none1'), ('legend', 'none2')]}
GRAY = ('#3f434c', '#666c77', '#8b919b', '#b3b9c2', '#eef1f4')     # 무속성은 등급과 상관없이 회색(사용자 12/27, 총괄 전달). 신성 흰빛과 갈리게 한 단계 어둡게
for g in ('normal', 'rare', 'legend'): P[g] = {hx(a): b for a, b in zip(M, GRAY)}
json.dump({"note": "원본 색 -> 바꿀 색. 속성이 있으면 속성, 없으면 등급(normal/rare/legend). 셰이더 palette_swap.gdshader. 무속성 세 등급은 같은 회색", "swap": P}, open(O + '/weapon_fx_palettes.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
# 검사
ok = set(map(tuple, M)); n = 0
for p in glob.glob(O + '/cw_*/f*.png'):
    a = np.array(Image.open(p)); n += 1; assert set(np.unique(a[..., 3])) <= {0, 255} and set(map(tuple, a[a[..., 3] > 0][:, :3].tolist())) <= {tuple(map(int, c)) for c in ok}, p
print('그림', n, '색', [hx(c) for c in M], '반투명 0')
for c in ('long', 'short', 'axe'):
    a = np.array(Image.open(f'{O}/cw_{c}_n/f02.png'))[..., 3] > 0; print(c, '노말 끝', np.where(a.any(0))[0].max() - 216, '굵기', int(a[:, 216 + 100].sum()), '알파 칸', int(a.sum()))
# 색표를 적용한 전체 표: 게임과 같은 방법(정확히 같은 색만 바꿈)
def sw(p, key):
    a = np.array(Image.open(p)); b = a.copy()
    for s, d in P[key].items():
        m = (a[..., :3] == [int(s[i:i + 2], 16) for i in (1, 3, 5)]).all(-1) & (a[..., 3] > 0); b[m, :3] = [int(d[i:i + 2], 16) for i in (1, 3, 5)]
    return Image.fromarray(b)
B = {k: Image.open(f'C:/temp/thrust/body/command_wave_se/f{k:02d}.png').convert('RGBA') for k in (5,)}; FN = ImageFont.truetype('C:/Windows/Fonts/malgun.ttf', 11); KO = dict(fire='화염', ice='냉기', lightning='번개', holy='신성', poison='독', blood='피', none='무속성', long='롱', short='숏', axe='도끼')
def cell(c, t, e, k=3):
    im = Image.new('RGBA', (280, 100), (52, 48, 62, 255)); key = e if e != 'none' else ('normal', 'rare', 'legend')[t]; l = Image.new('RGBA', im.size); l.paste(B[5], (40 - 96, 92 - 148)); im.alpha_composite(l)
    for n in [f"cw_{c}_{'nrl'[t]}"] + ([f"cw_spark_{e}_{'nrl'[t]}"] if t else []): l = Image.new('RGBA', im.size); l.paste(sw(f'{O}/{n}/f{k:02d}.png', key), (40 - 216, 92 - 148)); im.alpha_composite(l)
    ImageDraw.Draw(im).text((4, 2), f"{KO[c]} {('노말', '레어', '레전드')[t]} {KO[e]}", font=FN, fill=(255, 240, 150)); return im.convert('RGB')
rows = [(c, 0) for c in F.REACH] ; cols = EL
S = Image.new('RGB', (280 * 7, 100 * 9))
for r, (c, t) in enumerate([(c, t) for t in range(3) for c in F.REACH]):
    for q, e in enumerate(EL): S.paste(cell(c, t, e), (q * 280, r * 100))
S.save(O + '/all_63_preview.png')
