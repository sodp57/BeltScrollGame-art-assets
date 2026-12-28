extends Node
## 검객 그림+이펙트 촬영(상태 코드 없음, 틱표대로 띄움). -- <출력> <이름:동작:방향(1 오른쪽|-1 왼쪽):p2(0|1):카메라 이동(px/틱),...>
const S := 3.0
const REF := "C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss_fx/install/eye_offsets.json"
var BF: SpriteFrames; var FX: SpriteFrames; var AN := {}; var EO := {}
var root: Node2D; var body: Sprite2D; var pool := {}; var D := 1.0
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func total(f: SpriteFrames, a: String) -> float:
	var s := 0.0
	for i in f.get_frame_count(a): s += f.get_frame_duration(a, i) / f.get_animation_speed(a) * 60.0
	return s
func at(f: SpriteFrames, a: String, t: float, loop := false) -> int:
	var T := total(f, a)
	if t < 0.0: return -1
	if loop: t = fmod(t, T)
	elif t >= T - 0.001: return -1
	for i in f.get_frame_count(a):
		t -= f.get_frame_duration(a, i) / f.get_animation_speed(a) * 60.0
		if t < -0.001: return i
	return f.get_frame_count(a) - 1
func spr(id: String, z: int) -> Sprite2D:
	if not pool.has(id):
		var s := Sprite2D.new(); s.centered = false; s.scale = Vector2(S, S); s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		root.add_child(s); pool[id] = s
	pool[id].z_index = z; pool[id].visible = true
	return pool[id]
func put(id: String, tex: Texture2D, foot: Vector2, anc: Vector2, z: int, flip: bool) -> Sprite2D:
	var s := spr(id, z); s.texture = tex; s.flip_h = flip; s.modulate = Color.WHITE
	var ax := tex.get_width() - anc.x if flip else anc.x
	s.global_position = foot - Vector2(ax, anc.y) * S
	return s
func fx(n: String, t: float, pos: Vector2, z: int, loop := false) -> int:
	var i := at(FX, n, t, loop)
	if i >= 0:
		var a: Array = AN[n]
		put(n, FX.get_frame_texture(n, i), pos, Vector2(a[2], a[3]), z, D < 0)
		used.append("%s:%d" % [n, i])
	return i
var used := []
func off(a: String, f: int, k: String, up := 0.0) -> Variant:
	var v = EO[a][k][f]
	return null if v == null else Vector2(v[0] * D, v[1] - up) * S
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var out := a[0]
	DirAccess.make_dir_recursive_absolute(out)
	BF = load("res://art_preview/ronin_frames.tres"); FX = load("res://art_preview/vfx/vfx_frames.tres")
	AN = JSON.parse_string(FileAccess.get_file_as_string("res://art_preview/vfx/vfx_anchors.json")); EO = JSON.parse_string(FileAccess.get_file_as_string(REF)); EO["dead"] = EO["collapse"]
	var log_f := FileAccess.open(out.path_join("frames.jsonl"), FileAccess.WRITE)
	add_child(load("res://scenes/main.tscn").instantiate())
	for _i in 170: await get_tree().process_frame
	var p = get_tree().get_first_node_in_group("player")
	var y0: float = p.global_position.y
	root = Node2D.new(); p.get_parent().add_child(root)
	for cs in a[1].split(","):
		var c := cs.split(":"); D = float(c[2]); var p2 := c[3] == "1"; var cam := float(c[4]); var mv := c[1]
		for n in get_tree().get_nodes_in_group("story_ui"):
			if n is CanvasItem: n.visible = false
		p.health = 9999; p.global_position = Vector2(850.0, y0 + 48.0); p.facing = Vector2(-D, 0)
		p.state_machine.transition_to("Idle")
		for _i in 50: await get_tree().process_frame
		# seq = [동작, 틱, 반복]
		var seq := []; var bx := -110.0; var pre := 30
		match mv:
			"issen": bx = -150.0; seq = [["idle", 30, true], ["issen", 0, false], ["idle", 30, true]]
			"flurry": bx = -110.0; seq = [["idle", 30, true], ["flurry", 0, false], ["idle", 30, true]]
			"iai": bx = -66.0; seq = [["idle", 30, true], ["iai", 0, false], ["idle", 30, true]]
			"move": bx = -150.0; pre = 40; seq = [["idle", 40, true], ["move", 90, true], ["idle", 30, true]]
			"hit": bx = -80.0; seq = [["idle", 30, true], ["hurt", 0, false], ["idle", 20, true], ["launched", 0, false], ["knockdown", 0, false], ["wake_up", 0, false], ["idle", 30, true]]
			"revive": bx = -90.0; seq = [["idle", 30, true], ["collapse", 0, false], ["revive", 0, false], ["idle", 50, true]]
			"dead": bx = -90.0; seq = [["idle", 30, true], ["dead", 0, false], ["hold", 40, false]]
		var x0: float = p.global_position.x; var k := 0; var base := -1; var eye_fix = null; var fix_t := 0; var cur := bx; var last_f := 0
		for q in seq:
			var nm: String = q[0]; var an: String = "dead" if nm == "hold" else nm; var N: int = q[1] if q[1] > 0 else int(round(total(BF, nm)))
			for t in N:
				used = []
				for s in pool.values(): s.visible = false
				p.global_position.x += cam
				if nm == "move": cur += 0.9
				if nm == "launched": cur -= 1.6
				if nm == "issen" and t == 40: cur = 90.0
				var f := BF.get_frame_count("dead") - 1 if nm == "hold" else at(BF, an, k if nm == "idle" else t, q[2])
				last_f = f
				var foot := Vector2(x0 + cur * D * S, p.global_position.y + 1.0)
				var up: float = roundf(26.0 * maxf(0.0, 1.0 - pow((t - 9.0) / 9.0, 2))) if nm == "launched" else 0.0
				put("body", BF.get_frame_texture(an, f), foot - Vector2(0, up * S), Vector2(96, 148), 3, D < 0)
				var e = off(an, f, "eye", up)
				var T0 := {"issen": 20, "flurry": 24, "iai": 20}
				if T0.has(nm) and e != null: fx("sboss_eye_flash_a", t - T0[nm], foot + e, 5)
				var hide: bool = T0.has(nm) and t >= T0[nm] and t < T0[nm] + 14
				if nm == "issen":
					var inv := get_viewport().get_canvas_transform().affine_inverse()
					var ex: float = (inv * Vector2(0.0 if D > 0 else 1152.0, 0)).x; var lp := Vector2(ex, foot.y - 38 * S)
					if t < 73 and fx("sboss_issen_line", t - 40, lp, 2) < 0: fx("sboss_issen_hold", t - 45, lp, 2, true)
					fx("sboss_issen_burst", t - 73, lp, 2)
					var u := t - 40
					var gs := [[-108.0, .38, 8], [-48.0, .52, 11], [12.0, .68, 14]]
					for gi in 3:
						if u >= 0 and u < gs[gi][2]:
							var g := put("ghost%d" % gi, BF.get_frame_texture("issen", 5), Vector2(x0 + gs[gi][0] * D * S, foot.y), Vector2(96, 148), -1, D < 0)
							g.modulate = Color(.6, .62, .75, gs[gi][1] * (1.0 - float(u) / gs[gi][2]))
				if nm == "flurry":
					fx("sboss_slash_1", t - 44, foot, 4); fx("sboss_slash_2", t - 70, foot, 4); fx("sboss_slash_3", t - 104, foot, 2)
				if nm == "iai":
					fx("sboss_iai", t - 40, foot, 4)
					var m = off(an, f, "mouth")
					if m != null: fx("sboss_iai_sheath", t - 74, foot + m, 4)
				if (nm == "collapse" or nm == "dead") and t == 0: eye_fix = foot + off(an, 0, "eye"); fix_t = k
				if eye_fix != null: fx("sboss_eye_out", k - fix_t, eye_fix, 5)
				if e != null and nm not in ["collapse", "dead", "hold"]:
					if nm == "revive" and t >= 4 and t < 29: fx("sboss_eye_light", t - 4, foot + e, 5)
					elif nm == "revive" and t >= 51 and t < 69: fx("sboss_eye_flare", t - 51, foot + e, 5)
					elif not hide: fx(("sboss_eye_trail" if nm == "move" else "sboss_eye") + ("_p2" if p2 else ""), k, foot + e, 5, true)
				if nm == "revive" and t == 68: p2 = true
				await RenderingServer.frame_post_draw
				log_f.store_line(JSON.stringify({"cs": c[0], "k": k, "mv": nm, "t": t, "f": f, "fx": used, "bx": (get_viewport().get_canvas_transform() * foot).x, "px": p.get_global_transform_with_canvas().origin.x}))
				if k % 3 == 0 or a.size() > 2: get_viewport().get_texture().get_image().save_png(out.path_join("%s_%03d.png" % [c[0], k]))
				k += 1
				await get_tree().process_frame
		for s in pool.values(): s.visible = false
	log_f.close(); print("done"); get_tree().quit()
