"""합성 시트(게임 아님): 몸 위 / 뒤에 얹어 봄 → ../sheet.png"""
import sys; sys.dont_write_bytecode = True
from fx2 import *
E = 'C:/GameDev/BeltScrollGame/art_preview/enemy_v2/'
def im(p):
    q = p.replace(E, 'C:/GameDev/BeltScrollGame-art-assets/review_1230_enemy_fix0/frames/'); p = q if os.path.exists(q) else p      # 아트가 고친 장이 있으면 그것으로
    return Image.open(p).convert('RGBA')
def row(name, body, ms, picks, box, feet, behind=False):
    t = json.load(open(f'{HERE}/fx/{name}/timing.json')); d = np.cumsum([x / .06 for x in t['durations']]); o = t['origin_in_frame']; o = (o[0] - 42, o[1] - 2) if name == 'demon_axe_impact' else o; B = np.cumsum(ms); out = []
    for p in picks:  # 9ms = 틱 반올림 여유
        b = im(f'{E}{body}/f{min(int(np.searchsorted(B, p + 9)), len(ms) - 1) if not behind else 1 + int(p / 100) % 4:02d}.png'); f = im(f'{HERE}/fx/{name}/f{min(int(np.searchsorted(d, (p % d[-1]) + 9)), len(d) - 1):02d}.png')
        c = Image.new('RGBA', (360, 220), (96, 84, 92, 255)); X, Y = 220, 200
        L = [(b, feet), (f, o)]
        for q, (ax, ay) in (L[::-1] if behind else L): s = Image.new('RGBA', c.size); s.paste(q, (X - ax, Y - ay)); c.alpha_composite(s)
        out.append(c.crop((X + box[0], Y + box[1], X + box[2], Y + box[3])))
    return out
if __name__ == '__main__':
    R = [row('demon_awake_axe_se', 'demon_awake/attack', [67, 67, 67, 500, 267, 133, 100, 100, 67], [700, 750, 800, 850, 900, 950, 1050, 1150], (-70, -165, 90, 10), (128, 188)),
         row('demon_axe_impact', 'demon_awake/slam', [1, 1, 1, 100, 140, 140], [0, 50, 100, 150, 200, 250, 350, 450], (-70, -165, 90, 10), (128, 188)),
         row('demon_charge_fire', 'demon_awake/charge', [1], [0, 50, 100, 150, 200, 250], (-215, -125, 60, 10), (128, 188), True),
         row('hound_charge_fire', 'hell_hound/charge', [1], [0, 50, 100, 150, 200, 250], (-175, -100, 60, 10), (128, 148), True),
         row('commander_sweep_se', 'commander/sweep', [100, 67, 433, 50, 200, 117, 117, 100], [100, 300, 600, 650, 700, 750, 850, 910], (-90, -120, 98, 10), (96, 164)),
         row('amalgam_spit_se', 'amalgam/ranged', [150, 150, 200, 150, 150, 150, 120, 100], [350, 450, 500, 550, 600, 650, 750, 900], (-60, -105, 90, 10), (96, 148))]
    W = max(sum(i.width + 2 for i in r) for r in R); o = Image.new('RGB', (W, sum(r[0].height + 2 for r in R))); y = 0
    for r in R:
        x = 0
        for i in r: o.paste(i, (x, y), i); x += i.width + 2
        y += r[0].height + 2
    o = o.resize((o.width * 2, o.height * 2), 0); o.save(f'{HERE}/sheet.png'); print(o.size)
