"""한 벌 궤적(<출력>/long|short|axe)을 설치. long -> vfx/<애니>, short/axe -> vfx_weapon/_<폴더>/<종류>/ + wt_short_*·wt_axe_* 묶음에 끼움.
usage: python shared_trail_install.py <렌더 출력> <애니 이름> <폴더 이름, 예 jump_slash> <id 앞글자, 예 js> [시험용 vfx_weapon 폴더]
여러 번 돌려도 같음(있던 같은 이름은 빼고 다시 끼움). 시험 폴더를 주면 long은 건너뜀. 뒤에 gen_vfx_frames + import 2번"""
import os, sys, re, glob, json, shutil, subprocess
SRC, N, FD, ID = sys.argv[1].rstrip("/\\"), *sys.argv[2:5]; T = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); VW = sys.argv[5] if len(sys.argv) > 5 else "C:/GameDev/BeltScrollGame/art_preview/vfx_weapon"
if len(sys.argv) <= 5:
    tmp = f"{SRC}/{N}"; shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(f"{SRC}/long", tmp); subprocess.check_call([sys.executable, T + "/fx_install.py", tmp])
for kind in ("short", "axe"):
    d = f"{VW}/_{FD}/{kind}"; os.makedirs(d, exist_ok=True); [os.remove(q) for q in glob.glob(d + "/f*.png")]; [shutil.copy(q, d) for q in glob.glob(f"{SRC}/{kind}/*")]
    dur = json.load(open(d + "/timing.json"))["durations"]
    ext = "".join(f'[ext_resource type="Texture2D" path="res://art_preview/vfx_weapon/_{FD}/{kind}/f{i:02d}.png" id="{ID}{i}"]\n' for i in range(len(dur)))
    an = ', {\n"frames": [' + ", ".join('{"duration": %s, "texture": ExtResource("%s%d")}' % (x, ID, i) for i, x in enumerate(dur)) + '],\n"loop": false,\n"name": &"%s",\n"speed": 20.0\n}' % N
    for p in sorted(glob.glob(f"{VW}/wt_{kind}_*.tres")):
        s = open(p, encoding="utf-8", newline="").read(); crlf = "\r\n" in s; s = s.replace("\r\n", "\n"); s = re.sub(r', \{\n"frames": \[[^\]]*\],\n"loop": false,\n"name": &"%s",\n"speed": 20.0\n\}' % N, "", s)
        s, rm = re.subn(r'\[ext_resource [^\n]*/_%s/[^\n]*\n' % FD, "", s); assert N not in s and s.endswith("}]\n") and s.count("\n\n[resource]") == 1, p
        s = re.sub(r"load_steps=(\d+)", lambda m: "load_steps=%d" % (int(m[1]) - rm + len(dur)), s, count=1).replace("\n\n[resource]", "\n" + ext + "\n[resource]", 1)[:-2] + an + "]\n"
        assert int(re.search(r"load_steps=(\d+)", s)[1]) == s.count("[ext_resource") + 1, p
        open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", "\r\n") if crlf else s); print("ok", os.path.basename(p), end=" ")
print()
