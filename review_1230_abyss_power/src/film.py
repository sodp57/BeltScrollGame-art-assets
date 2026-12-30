"""합성 비교 영상(게임 아님) [지금 / 새것], 게임과 같은 3배: 실제 속도 2번 → 4배 느리게. usage: python film.py [이름]"""
import sys; sys.dont_write_bytecode = True
src = open('../../review_1230_enemy_fx2/src/film.py', encoding='utf8').read().split('D, Z = (128, 188)')[0]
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
if __name__ == '__main__': [globals()[k]() for k in (sys.argv[1:] or ('cast', 'summon', 'stop', 'knock', 'awaken'))]
