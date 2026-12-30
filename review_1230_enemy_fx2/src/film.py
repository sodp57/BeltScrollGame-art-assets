"""합성 비교 영상(게임 아님) [지금 / 새것]: 실제 속도 2번 → 4배 느리게. usage: python film.py"""
import sys, subprocess; sys.dont_write_bytecode = True
from PIL import ImageDraw, ImageFont
from fx2 import *
B = 'C:/GameDev/BeltScrollGame/art_preview/'; E = B + 'enemy_v2/'; ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 20); M = lambda n: Image.open(f'{B}maps/{n}.png').convert('RGBA'); BGS = {'abyss': M('stage6/s6_throne_bg'), 'hound': M('stage6/s6_den_bg'), 'x': M('stage4/s4_corridor_open_bg')}; BG = None
hero = Image.open('C:/GameDev/BeltScrollGame/art_preview/hero_v2/combat_idle_se/f00.png').convert('RGBA')
IM = {}
def im(p):
    q = p.replace(E, 'C:/GameDev/BeltScrollGame-art-assets/review_1230_enemy_fix0/frames/'); p = q if os.path.exists(q) else p      # 아트가 고친 장이 있으면 그것으로
    if p not in IM: IM[p] = Image.open(p).convert('RGBA')
    return IM[p]
class Fx:
    def __init__(s, d):
        s.d = d; t = json.load(open(d + '/timing.json')); q = [x / t.get('speed_fps', t['fps']) * 60 for x in t['durations']]; s.c = np.rint(np.cumsum(q)).astype(int); s.o = t.get('origin_in_frame') or ORG[t['animation']]; s.loop = t['loop']
    def at(s, t):
        if t < 0 or (not s.loop and t >= s.c[-1]): return None
        return im(f'{s.d}/f{int(np.searchsorted(s.c, t % s.c[-1], "right")):02d}.png')
ORG = {'dk_charge_aura': (86 - 16, 92)}
new = lambda n: Fx(f'{HERE}/fx/{n}'); old = lambda n: Fx(V + n)
W, H, FY = 330, 210, 190
def put(c, i, x, y, o):
    if i is not None: s = Image.new('RGBA', c.size); s.paste(i, (round(x - o[0]), round(y - o[1]))); c.alpha_composite(s)
def panel(t, body, feet, ms, x0, back=(), front=(), dash=None, herox=None, tracks=None, shot=None):
    c = Image.new('RGBA', (W, H)); c.paste(BG.crop((BG.width // 2 - W // 2, BG.height - H, BG.width // 2 - W // 2 + W, BG.height)), (0, 0)); x = x0
    if dash: wind, spd, run = dash; u = min(max(t - wind, 0), run); x = x0 + spd * u / 60 / 3; run_now = wind <= t < wind + run
    if tracks:
        f, every = tracks
        for k in range(0, run if dash else 0, every):
            put(c, f.at(t - wind - k), x0 + spd * k / 60 / 3, FY, f.o)
    d = ImageDraw.Draw(c); d.ellipse([x - 30, FY - 5, x + 30, FY + 5], fill=(16, 14, 20, 255))
    if herox: d.ellipse([herox - 14, FY - 3, herox + 14, FY + 3], fill=(16, 14, 20, 255)); put(c, hero.transpose(0), herox, FY, (96, 148))
    if dash: k = 1 + (t - wind) * 100 // 600 % 4 if run_now else 0
    else: k = int(np.searchsorted(np.rint(np.cumsum(ms) * .06), t, 'right'))
    b = im(f'{E}{body}/f{k:02d}.png') if dash or k < len(ms) else im(f'{E}{body.split("/")[0]}/idle/f00.png')
    for f, t0, off, w in back:
        if not w or run_now: put(c, f.at(t - t0), x + off[0], FY + off[1], f.o)
    put(c, b, x, FY, feet)
    for f, t0, off, w in front: put(c, f.at(t - t0), x + off[0], FY + off[1], f.o)
    if shot and t >= shot[1]: put(c, shot[0].at(t - shot[1]), x + shot[2][0] + 380 * (t - shot[1]) / 60 / 3, FY + shot[2][1], shot[0].o)
    return c.resize((W * 2, H * 2), 0).convert('RGB')
def film(name, total, A, N, keep):
    global BG; BG = BGS.get(name.split('_')[0], BGS['x']); fr = []
    for t in range(total):
        o = Image.new('RGB', (W * 4 + 4, H * 2 + 30), (14, 12, 16)); d = ImageDraw.Draw(o)
        for c, (lab, kw) in enumerate((('지금', A), ('새것', N))): o.paste(panel(t, **kw), (c * (W * 2 + 4), 30)); d.text((c * (W * 2 + 4) + 8, 2), lab, font=ft, fill=(240, 236, 230))
        fr.append(o)
    q = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{fr[0].width}x{fr[0].height}', '-r', '60', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', f'{HERE}/{name}.mp4'], stdin=subprocess.PIPE)
    for f, n in [(f, 1) for f in fr] * 2 + [(f, 4) for f in fr]: [q.stdin.write(f.tobytes()) for _ in range(n)]
    q.stdin.close(); assert q.wait() == 0; return fr[keep]
D, Z = (128, 188), (0, 0); K = []
a = dict(body='demon_awake/attack', feet=D, ms=[67, 67, 67, 500, 267, 133, 100, 100, 67], x0=140, herox=215)
K.append(film('abyss_attack', 90, dict(a, front=[(old('demon_awake_axe_se'), 0, Z, 0)]), dict(a, front=[(new('demon_awake_axe_se'), 0, Z, 0)]), 48))
a = dict(body='demon_awake/slam', feet=D, ms=[100, 50, 50, 300, 140, 140], x0=140); tr = (old('demon_awake_slam_se'), 0, Z, 0)
K.append(film('abyss_slam', 60, dict(a, front=[tr, (old('demon_slam_impact'), 12, (42, 2), 0)]), dict(a, front=[tr, (new('demon_axe_impact'), 12, (42, 2), 0)]), 20))
a = dict(body='demon_awake/charge', feet=D, ms=None, x0=80, dash=(33, 620, 50)); e = (old('demon_charge_embers'), 0, Z, 0)
K.append(film('abyss_charge', 100, dict(a, back=[(old('dk_charge_aura'), 33, Z, 1), e], tracks=(old('dk_drag_scrape'), 12)), dict(a, back=[(new('demon_charge_fire'), 33, Z, 1), e], tracks=(new('fire_track'), 12)), 66))
a = dict(body='hell_hound/charge', feet=(128, 148), ms=None, x0=80, dash=(21, 620, 50)); e = (old('hound_charge_embers'), 0, Z, 0)
K.append(film('hound_charge', 90, dict(a, back=[e]), dict(a, back=[(new('hound_charge_fire'), 21, Z, 1), e], tracks=(new('fire_track'), 12)), 56))
a = dict(body='commander/sweep', feet=(96, 164), ms=[100, 67, 433, 50, 200, 117, 117, 100], x0=130, herox=200)
K.append(film('commander_sweep', 85, a, dict(a, front=[(new('commander_sweep_se'), 0, Z, 0)]), 40))
a = dict(body='amalgam/ranged', feet=(96, 148), ms=[150, 150, 200, 150, 150, 150, 120, 100], x0=100); g = old('ghoul_sludge_fly')
K.append(film('amalgam_spit', 85, dict(a, shot=(g, 30, (40, -70))), dict(a, front=[(new('amalgam_spit_se'), 0, Z, 0)], shot=(g, 30, (38, -46))), 35))
w, hh = K[0].size; o = Image.new('RGB', (w * 2, hh * 3)); [o.paste(f, (i % 2 * w, i // 2 * hh)) for i, f in enumerate(K)]; o.save(f'{HERE}/check.png'); print(o.size)
for n in ('demon_awake_axe_se', 'demon_axe_impact', 'commander_sweep_se', 'amalgam_spit_se'):
    q = json.load(open(f'{HERE}/fx/{n}/timing.json')); ox = q['origin_in_frame'][0] - (42 if n == 'demon_axe_impact' else 0); r = []
    for f in sorted(os.listdir(f'{HERE}/fx/{n}')):
        if f.endswith('png'): bb = im(f'{HERE}/fx/{n}/{f}').getbbox(); r.append(((bb[0] - ox) * 3, (bb[2] - ox) * 3) if bb else None)
    print(n, r)
