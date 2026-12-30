from pathlib import Path
p=Path('C:/temp/s6q52/make_stage6.py'); s=Path('C:/GameDev/BeltScrollGame/art_preview/maps/stage6/tools/make_stage6.py').read_bytes().decode().replace('\r\n','\n')
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('Backgrounds = PLACEHOLDERS (make_placeholder_bg.py) until the Gemini paintings (20_stage6_art.md)\narrive -> then refit floors/positions here. MapLava = final art since 12/30 (QA 50):','Backgrounds = final art (Gemini 20_stage6_art.md): MapLava QA 50/51, the other five QA 52. MapLava =')
r('WIDE = [(0, 236, 290), (768, 236, 290)]','''# floors measured on the pictures: the gatehouse wall comes forward at the right end
BRIDGE = [(0, 194, 246), (615, 194, 246), (660, 199, 246), (700, 205, 246), (735, 221, 246), (768, 238, 246)]
CORR = [(0, 198, 246), (620, 198, 246), (665, 201, 246), (705, 206, 246), (738, 223, 246), (768, 238, 246)]''')
r('"bridge", (768, 326), WIDE, (40, 262)','"bridge", (768, 329), BRIDGE, (40, 220)'); r('"corridor", (768, 326), WIDE, (40, 262)','"corridor", (768, 329), CORR, (40, 222)')
r('[("MapExit", (720, 250), "MapLava"','[("MapExit", (712, 212), "MapLava"'); r('[("MapExit", (720, 250), "MapThrone"','[("MapExit", (712, 213), "MapThrone"')
r('[(400, [(SK, (250, 250), WALK, 0), (SK, (320, 275), WALK, 0), (SK, (360, 258), WALK, 0), (FS, (300, 245), FLY_R, 0.4)], [])','[(400, [(SK, (250, 207), WALK, 0), (SK, (320, 232), WALK, 0), (SK, (360, 215), WALK, 0), (FS, (300, 203), FLY_R, 0.4)], [])')
r('(EK, (650, 262), WALK, 0), (GA, (560, 255), FLY_L, 0.3), (GA, (700, 275), FLY_R, 0.6)','(EK, (650, 219), WALK, 0), (GA, (560, 212), FLY_L, 0.3), (GA, (690, 232), FLY_R, 0.6)')
r('(FS, (260, 255), FLY_R, 0), (FS, (290, 280), FLY_R, 0.4)','(FS, (260, 214), FLY_R, 0), (FS, (290, 237), FLY_R, 0.4)')
r('(GA, (480, 250), FLY_L, 0), (GA, (540, 278), FLY_R, 0.4)','(GA, (480, 210), FLY_L, 0), (GA, (540, 235), FLY_R, 0.4)')
r('(FS, (700, 262), FLY_R, 0), (GA, (660, 280), FLY_L, 0.3)','(FS, (690, 221), FLY_R, 0), (GA, (650, 237), FLY_L, 0.3)')
r('[(0, 180, 270), (384, 180, 270)], (60, 240), []','[(0, 208, 270), (384, 208, 270)], (60, 246), []'); r('(BS, (260, 225), WALK, 0)','(BS, (260, 243), WALK, 0)')
r('([(0, WIDE, 4 | 8)], [])','([(0, BRIDGE, 4 | 8)], [])')
r('props/plank_crack.png','props/plank.png'); r('"MapBridge", (300, 284)','"MapBridge", (PLANK_X, PLANK_Y)'); r('collision_size = Vector2(144, 66)','collision_size = Vector2(132, 66)')
r('\'arrival_story_key = "stage6_secret"\'','\'arrival_story_key = "stage6_secret"\', "show_prompt = false"')
r('# open_edges flags','PLANK_X, PLANK_Y = 300, 231   # wooden patch on the stone deck, all of it on the floor (front edge y 262)\n# open_edges flags')
r('"camera_top = 0", "camera_bottom = %d" % max(648, Y(nh))]','"camera_top = 0", "camera_bottom = %d" % (Y(308) if bg in ("bridge", "corridor") else Y(276) if bg == "throne" else max(648, Y(nh)))]')
r('''    if name == "MapLava":
        L += lava_art(P, x0)
''','''    if name == "MapLava":
        L += lava_art(P, x0)
    elif name in SKY_MAPS:
        L += ['[node name="Sky" type="Sprite2D" parent="%s"]' % P, "z_index = -13", "position = Vector2(%d, 0)" % x0,
              "scale = Vector2(3, 3)", "texture = %s" % Ref("tex_sky"), "centered = false"] + (
              ["region_enabled = true", "region_rect = Rect2(192, 0, 384, 288)"] if nw < 768 else []) + [""]
    if name == "MapBridge":   # lava under the arch (values: VFX 12/30)
        L += ['[node name="LavaFlow" type="Node2D" parent="%s"]' % P, "script = %s" % Ref("lava_flow"), "bubbles_per_10s = 0.0",
              "lava_mask = %s" % Ref("bridge_mask"), "shore_sheet = %s" % Ref("bridge_shore"), "shore_y = 300", "row0 = 270", "dim = 3", ""]
''')
r('    ("PackedScene", "res://actors/enemy/enemy.tscn", "enemy"),','    ("Texture2D", "res://art_preview/maps/stage6/lava_flow/bridge_mask.png", "bridge_mask"),\n    ("Texture2D", "res://art_preview/maps/stage6/lava_flow/bridge_shore.png", "bridge_shore"),\n    ("PackedScene", "res://actors/enemy/enemy.tscn", "enemy"),')
r('ROOMS = set()','ROOMS = set()\nSKY_MAPS = ("MapBridge", "MapCorridor", "MapThrone")   # pictures with holes: sky picture + rift + clouds behind')
r('    if name == "MapBridge":   # lava','    for node, tex, (px, py), (tw, th) in PROPS.get(name, []):   # drawn on the floor, under everybody\n        L += [\'[node name="%s" type="Sprite2D" parent="%s"]\' % (node, P), "z_index = -9", "position = Vector2(%d, %d)" % (W(name, px) - tw // 2 * S, Y(py) - th // 2 * S),\n              "scale = Vector2(3, 3)", "texture = %s" % Ref(tex), "centered = false", ""]\n    if name == "MapBridge":   # lava')
r('# open_edges flags','HOLE = (59, 24)\nPROPS = {"MapBridge": [("PlankHole", "tex_hole", (PLANK_X, PLANK_Y), (44, 24))],   # hidden by the plank until it breaks\n         "MapLava": [("Hole1", "tex_vent", (150, 272), HOLE), ("Hole2", "tex_vent", (1290, 272), HOLE)],\n         "MapDen": [("Hole1", "tex_vent", (130, 182), HOLE), ("Hole2", "tex_vent", (270, 165), HOLE)]}   # same spots as the FloorVents\n# open_edges flags')
r('"tex_plank"),\n','"tex_plank"),\n    ("Texture2D", "res://art_preview/maps/stage6/props/hole.png", "tex_hole"),\n    ("Texture2D", "res://art_preview/maps/stage6/props/vent.png", "tex_vent"),\n')
r('"MapBridge", (10, 236, 748, 54)','"MapBridge", (10, 194, 690, 52)'); r('"MapCorridor", (10, 236, 748, 54)','"MapCorridor", (10, 198, 690, 48)')
a=s.index('# --- background objects: torn sky'); b=s.index('if bgo_out:\n    objs = []'); c=s.index('    # MapLava (12/30)')
s=s[:a]+'''# --- background objects behind the pictures with holes: sky picture (scene) < purple rift < drifting clouds (384 tiles, wrap) < buildings -----
RIFT = {"MapBridge": (470, 88), "MapCorridor": (384, 95), "MapThrone": (192, 88)}
CLOUD_Y = {"MapThrone": 118}
'''+s[b:b+len('if bgo_out:\n    objs = []\n')]+'''    for name, x0, key, (nw, nh), *_ in MAPS:
        if name not in SKY_MAPS:
            continue
        rng = (x0, x0 + nw * S); n = (nw + 383) // 384 + 2
        objs.append(dict(animation="s6_sky_rift", z=-12, pos=(x0 + RIFT[name][0] * S, RIFT[name][1] * S), rng=rng, extra=['sfx_folder = "sky_thunder"', "sfx_frame = 12"], offset="0.5, 0.5"))
        for k in range(n):
            objs.append(dict(animation="clouds", z=-11, pos=(x0 - 1152 + 1152 * k, CLOUD_Y.get(name, 123) * S), rng=rng, frames="4", kind=1,
                             extra=["speed = 9.0", "parallax = 1.0", "wrap_min_x = %d.0" % (x0 - 1152), "wrap_max_x = %d.0" % (x0 - 1152 + 1152 * n)]))
'''+s[c:]
p.write_text(s,encoding='utf-8',newline='\n')
