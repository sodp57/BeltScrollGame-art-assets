"""합성 비교 영상(게임 아님) [지금 / 새것], 게임과 같은 3배: 실제 속도 2번 → 4배 느리게. usage: python film.py [이름]"""
import sys; sys.dont_write_bytecode = True
src = open('../../review_1230_enemy_fx2/src/film.py', encoding='utf8').read().split('D, Z = (128, 188)')[0]
h_ = "put(c, hero.transpose(0), herox, FY, (96, 148))"; assert src.count(h_) == 1 and src.count("    put(c, b, x, FY, feet)\n") == 1
src = src.replace(h_, "pass").replace("    put(c, b, x, FY, feet)\n", "    herox and put(c, hero.transpose(0), herox, FY, (96, 148))\n    put(c, b, x, FY, feet)\n")      # 주인공은 몸 뒤 겹보다 앞
import power                                                                                          # fx2 복사본과 E·N 경로
HERE_ = power.HERE; exec(src); HERE = HERE_
BGA = M('stage6/s6_throne_bg')
D, Z = (128, 188), (0, 0)
def go(name, total, A, N, keep, w=320, h=240, stack=False):
    global W, H, FY, BG; W, H, FY, BG = w, h, h - 26, BGA; ims = []; tw, th = (w * 3, h * 3 * 2 + 64) if stack else (w * 6 + 4, h * 3 + 32)
    q = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{tw}x{th}', '-r', '60', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'veryfast', f'{HERE}/{name}.mp4'], stdin=subprocess.PIPE)
    fr = []
    for t in range(total):
        o = Image.new('RGB', (tw, th), (14, 12, 16)); d = ImageDraw.Draw(o)
        for c, (lab, kw) in enumerate((('지금', A), ('새것', N))):
            p = panel(t, **kw); x, y = (0, c * (h * 3 + 32)) if stack else (c * (w * 3 + 4), 0); o.paste(p.resize((w, h), 0).resize((w * 3, h * 3), 0), (x, y + 32)); d.text((x + 8, y + 3), lab, font=ft, fill=(240, 236, 230))
        fr.append(o.tobytes()); t in keep and ims.append(o)
    for f, n in [(f, 1) for f in fr] * 2 + [(f, 4) for f in fr]: [q.stdin.write(f) for _ in range(n)]
    q.stdin.close(); assert q.wait() == 0
    s = Image.new('RGB', (tw // 2, th // 2 * len(ims))); [s.paste(m.resize((tw // 2, th // 2), 0), (0, k * (th // 2))) for k, m in enumerate(ims)]; s.save(f'C:/temp/pw_{name}.png'); print(name, total)
n1 = lambda n, t0=0, off=Z: (new(n), t0, off, 0)
def cast(): a = dict(body='demon_awake/ranged', feet=D, ms=[67, 75, 83, 75, 67, 67, 100, 99999], x0=110); b = old('boss_dark_bolt'); g = old('boss_bolt_charge'); go('cast', 90, dict(a, front=[(g, 17, (46, -44), 0)] if g.o else [], shot=(b, 42, (46, -44))), dict(a, front=[n1('demon_cast')], shot=(b, 42, (46, -44))), (36, 43))
def summon(): a = dict(body='demon_awake/summon', feet=D, ms=[120, 110, 110, 160, 99999], x0=160); go('summon', 80, a, dict(a, back=[n1('demon_summon_impact', 20)], front=[n1('demon_summon_body')]), (24, 32))
def stop(): a = dict(body='demon_awake/idle', feet=D, ms=[167] * 3 + [99999], x0=130); go('charge_stop', 50, a, dict(a, back=[n1('demon_charge_stop')]), (3, 14))
def knock(): a = dict(body='../../../BeltScrollGame-art-assets/review_1230_demon_awake/frames/knockdown', feet=D, ms=[90, 99999], x0=160); go('knock', 60, a, dict(a, back=[n1('demon_knock')]), (4, 16))
def awaken(): a = dict(body='demon_awake/awaken', feet=D, ms=[150, 150, 150, 200, 300, 300, 200, 150], x0=213); go('awaken', 125, dict(a, back=[(old('demon_awaken_burst'), 0, Z, 0)]), dict(a, back=[n1('demon_awaken_burst')]), (28, 38), 426, 240, True)
# ---------- 2차. 지금 = 게임에 든 것
def cast(): a = dict(body='demon_awake/ranged', feet=D, ms=[67, 75, 83, 75, 67, 67, 100, 99999], x0=100); go('cast', 90, dict(a, front=[(old('boss_bolt_charge'), 17, (46, -44), 0)], shot=(old('boss_dark_bolt'), 42, (46, -44))), dict(a, front=[n1('demon_cast')], shot=(new('demon_bolt'), 42, (46, -44))), (38, 44))
def stop(): a = dict(body='demon_awake/idle', feet=D, ms=[167] * 3 + [99999], x0=130); go('charge_stop', 60, a, dict(a, back=[n1('demon_charge_stop')]), (6, 14))
def attack(): a = dict(body='demon_awake/attack', feet=D, ms=[67, 67, 67, 500, 267, 133, 100, 100, 67], x0=130, herox=192); go('attack', 95, dict(a, front=[(old('demon_awake_axe_se'), 0, Z, 0)]), dict(a, front=[n1('demon_awake_axe_se')]), (44, 50))
def slam(): a = dict(body='demon_awake/slam', feet=D, ms=[100, 50, 50, 300, 140, 99999], x0=130); go('slam', 75, dict(a, front=[(old('demon_awake_slam_se'), 0, Z, 0), (old('demon_slam_impact'), 12, (42, 2), 0)]), dict(a, back=[n1('demon_axe_impact', 12, (42, 2))], front=[n1('demon_awake_slam_se')]), (14, 24))
def charge(): a = dict(body='demon_awake/charge', feet=D, ms=None, x0=70, dash=(33, 620, 50)); e = (old('demon_charge_embers'), 0, Z, 0); go('charge', 105, dict(a, back=[(old('dk_charge_aura'), 33, Z, 1), e], tracks=(old('dk_drag_scrape'), 12)), dict(a, back=[(new('demon_charge_fire'), 33, Z, 1), e], tracks=(new('fire_track'), 8)), (54, 72))
def pillars(xs, bk, fr_, wn, t0=48, gap=9):                                                     # 예고(z 4, 캐릭터 앞) → 기둥 뒤 겹 → 앞 겹
    class W_:                                                                                  # 예고는 솟을 때 사라짐
        def __init__(s, f, n): s.f, s.n, s.o = f, n, f.o
        def at(s, t): return s.f.at(t) if 0 <= t < s.n else None
    return [(bk, t0 + k * gap, (x, 0), 0) for k, x in enumerate(xs)] if bk else [], [(W_(wn, t0), k * gap, (x, 0), 0) for k, x in enumerate(xs)] + [(fr_, t0 + k * gap, (x, 0), 0) for k, x in enumerate(xs)]
def pillar(xs=(145,), name='pillar', hx=215):
    a = dict(body='demon_awake/summon', feet=D, ms=[120, 110, 110, 160, 99999], x0=70, herox=hx); w = lambda: old('boss_pillar_warning'); _, f0 = pillars(xs, None, old('boss_dark_pillar'), w()); b1, f1 = pillars(xs, new('demon_pillar'), new('demon_pillar_front'), w())
    go(name, 125, dict(a, front=f0), dict(a, back=[n1('demon_summon_impact', 20)] + b1, front=[n1('demon_summon_body')] + f1), (30, 56, 62) if len(xs) == 1 else (40, 60, 70))
def pillar_line(): pillar((95, 132, 169), 'pillar_line', 202)
def bolt_hits():                                                                               # 탄이 맞음·바닥·벽·사라짐을 나란히
    a = dict(body='demon_awake/idle', feet=(9999, 9999), ms=[99999], x0=0); L = (('hit', 50, -70), ('floor', 130, -2), ('wall', 225, -70), ('fizzle', 285, -70)); go('bolt_hits', 45, dict(a, front=[(old('boss_bolt_' + n), 6, (x, y), 0) for n, x, y in L]), dict(a, front=[n1('demon_bolt_' + n, 6, (x, y)) for n, x, y in L]), (10, 18))
# ---------- 3차: 1페이즈(몸 배율 3.5지만 영상은 그림 크기 그대로 3배)
def p1(name, anim, x0, total, A, N, keep, herox=None):
    import power3; B_ = 'boss_tall_v5/' + anim; a = dict(body=B_, feet=(96, 188), ms=power3.MSB[anim][:-1] + [99999], x0=x0, herox=herox); go('p1_' + name, total, dict(a, **A), dict(a, **N), keep)
o1 = lambda n, t0=0, off=Z: (old(n), t0, off, 0)
def p1_attack(): p1('attack', 'attack', 130, 110, dict(front=[o1('dk5_attack_se_tall')]), dict(front=[n1('abyss1_attack_se')]), (60, 64), 200)
def p1_sweep(): p1('sweep', 'sweep', 130, 100, dict(front=[o1('dk5_sweep_se_tall')]), dict(front=[n1('abyss1_sweep_se')]), (45, 50), 205)
def p1_leap(): p1('leap', 'leap', 130, 100, dict(back=[o1('dk5_leap_impact', 59, (41, 5))], front=[o1('dk5_leap_se_tall')]), dict(back=[n1('abyss1_leap_impact', 59, (41, 5))], front=[o1('dk5_leap_se_tall')]), (60, 66))
def p1_charge():                                                                               # 몸은 제자리, 돌진 장 → 멈춤
    p1('charge', 'charge', 150, 80, dict(back=[(P1cut('dk5_charge_drag', 26, old), 0, Z, 0), o1('dk5_charge_stop', 26)]), dict(back=[(P1cut('abyss1_charge_drag', 26, new), 0, Z, 0), n1('abyss1_charge_stop', 26)]), (14, 33))
class P1cut:
    def __init__(s, n, end, src_): s.f = src_(n); s.end = end; s.o = s.f.o
    def at(s, t): return s.f.at(t) if 0 <= t < s.end else None
def p1_cast(): p1('cast', 'ranged_attack', 90, 80, dict(front=[o1('dk5_cast_se')], shot=(old('boss_dark_bolt'), 37, (55, -53))), dict(front=[n1('abyss1_cast_se')], shot=(old('boss_dark_bolt'), 37, (55, -53))), (38, 42))
def p1_summon():
    w = lambda: old('boss_pillar_warning'); b0, f0 = pillars((135,), None, old('boss_dark_pillar'), w(), 55); b1, f1 = pillars((135,), new('abyss1_pillar'), new('abyss1_pillar_front'), w(), 55); L = [o1('dk5_summon_light')]
    p1('summon', 'summon', 70, 115, dict(back=[o1('dk5_summon_impact', 56, (42, 2))], front=L + f0), dict(back=[n1('abyss1_summon_impact', 56, (42, 2))] + b1, front=L + f1), (50, 64), 205)
# ---------- 4차: 2페이즈 내려치기 지면파. 두 쪽 모두 새 내려치기, 지면파만 다름. 앞으로 하나(발에서 42), 뒤로 하나(-12.6), 420px/초, 80틱
class Wave:
    def __init__(s, f): s.f, s.o = f, (500, 100)
    def at(s, t):
        if not 0 <= t < 80: return None
        c = Image.new('RGBA', (1000, 150)); i = s.f.at(t)
        for x, d in ((42 + t * 7 / 3, 1), (-12.6 - t * 7 / 3, -1)): j = i if d > 0 else i.transpose(0); put(c, j, 500 + x, 100, (s.f.o[0] if d > 0 else i.width - s.f.o[0], s.f.o[1]))
        return c
def wave():
    a = dict(body='demon_awake/slam', feet=D, ms=[100, 50, 50, 300, 140, 99999], x0=213, herox=325, back=[n1('demon_axe_impact', 12, (42, 2))]); L = [n1('demon_awake_slam_se')]
    go('wave', 100, dict(a, front=L + [(Wave(old('boss_shockwave')), 12, Z, 0)]), dict(a, front=L + [(Wave(new('demon_ground_fire')), 12, Z, 0)]), (22, 48, 86), 426, 240, True)
P1 = ('p1_attack', 'p1_sweep', 'p1_leap', 'p1_charge', 'p1_cast', 'p1_summon')
ALL = ('cast', 'summon', 'stop', 'knock', 'awaken', 'attack', 'slam', 'charge', 'pillar', 'pillar_line', 'bolt_hits', 'wave')
if __name__ == '__main__': [globals()[k]() for k in (sys.argv[1:] or ALL + P1)]
