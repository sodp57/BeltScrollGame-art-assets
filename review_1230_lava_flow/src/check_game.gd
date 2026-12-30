extends Node
## 게임용 묶음 시험(사본에서만). -- <출력> <장 수> <시작 x칸> [perf]
const R := "C:/GameDev/BeltScrollGame-art-assets/"
const PLAT := [["big_1", 0, 240], ["sink384_1", 350, 262], ["sink384_2", 424, 268], ["mid_2", 500, 243], ["drift_1", 660, 246]]
var a := OS.get_cmdline_user_args(); var map: Node; var x0 := 0.0; var P := {}; var F := {}; var md := ""
func img(p: String) -> Texture2D: return ImageTexture.create_from_image(Image.load_from_file(p))
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func splash(n: String, x: float, y: float) -> void:
	var sf := SpriteFrames.new(); sf.add_animation("s"); sf.set_animation_loop("s", false); sf.set_animation_speed("s", 20)
	var j: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(R + "review_1230_lava_flow/game/vfx/%s/timing.json" % n))
	for i in j.durations.size(): sf.add_frame("s", img(R + "review_1230_lava_flow/game/vfx/%s/f%02d.png" % [n, i]))
	var s := AnimatedSprite2D.new(); s.sprite_frames = sf; s.animation = "s"; s.centered = false; s.offset = -Vector2(j.origin_in_frame[0], j.origin_in_frame[1]); s.scale = Vector2(3, 3); s.position = Vector2(x0 + x * 3, y * 3); s.z_index = 10
	map.add_child(s); s.play("s"); s.animation_finished.connect(s.queue_free)
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0]); seed(7); md = a[3] if a.size() > 3 else ""; var perf: bool = md != "" and not md.begins_with("foot")
	var stage: Node = load("res://scenes/stage6.tscn").instantiate()
	map = stage.get_node("Maps/MapLava"); x0 = map.stage_min.x; var bg: Sprite2D = map.get_node("Bg"); bg.texture = img(R + "review_1230_stage6_art/native/lava.png")
	for z in map.get_node("ZoneManager").get_children():
		if "lock_x" in z: z.lock_x = map.stage_max.x
	for n in map.get_children():
		if n.name.begins_with("Vent") or n.name == "LavaWave": map.remove_child(n); n.free()
	var back := Polygon2D.new(); back.color = Color8(18, 6, 10); back.z_index = -12
	back.polygon = PackedVector2Array([Vector2(x0, 0), Vector2(x0 + 2304, 0), Vector2(x0 + 2304, 990), Vector2(x0, 990)]); map.add_child(back)
	if a.size() > 3 and a[3].begins_with("wide"):      # 1536칸: 거울판을 이어 붙이고 카메라·한계도 늘림
		perf = false; map.stage_max.x = x0 + 4608
		var b2 := Sprite2D.new(); b2.name = "Bg2"; b2.texture = bg.texture; b2.centered = false; b2.flip_h = true; b2.scale = bg.scale; b2.z_index = bg.z_index; b2.position = bg.position + Vector2(2304, 0); bg.add_sibling(b2)
		if a[3] == "wideregion":     # 아트 배치: 둘째 판은 아래쪽(y 206부터)만 잘라 뒤집음
			b2.region_enabled = true; b2.region_rect = Rect2(0, 206, 768, 123); b2.position.y += 206 * 3
		var cp = map.get_node("FloorProfile").control_points.duplicate(); cp[1].x = x0 + 4608; map.get_node("FloorProfile").control_points = cp
		for z in map.get_node("ZoneManager").get_children():
			if "lock_x" in z: z.lock_x = map.stage_max.x
	var on: bool = not perf or a[3] != "off"
	if on:
		var lf := Node2D.new(); lf.name = "LavaFlow"; lf.set_script(load("res://art_preview/maps/stage6/lava_flow/lava_flow.gd")); lf._rng.seed = 3
		if map.has_node("Bg2"): lf.more_bg_paths.assign([^"../Bg2"])
		if perf:
			lf.rim_enabled = not a[3] in ["norim", "flowonly"]; lf.shore_enabled = not a[3] in ["noshore", "flowonly"]; lf.bubbles_per_10s = 0.0 if a[3] in ["nobub", "flowonly"] else 5.0
		bg.add_sibling(lf)
	for q in PLAT:
		var s := Sprite2D.new(); s.texture = img(R + "review_1230_stage6_art/rocks_v2/%s.png" % q[0]); s.centered = false; s.scale = Vector2(3, 3); s.position = Vector2(x0 + q[1] * 3, q[2] * 3); s.z_index = -9
		s.add_to_group("lava_platform"); P[q[0]] = s
		if md.begins_with("foot") and q[0].begins_with("sink"):   # 개발의 발판 노드(LavaFooting) 안에 넣어 시험. sink384_2는 뒤집은 그림
			var ft = load("res://systems/stage/lava_footing.gd").new(); ft.kind = 1; ft.position = s.position; s.position = Vector2.ZERO; s.flip_h = q[0] == "sink384_2"
			if md == "footc": s.centered = true; s.position = s.texture.get_size() * 1.5
			ft.z_index = -9; s.z_index = 0; ft.add_child(s); map.add_child(ft); F[q[0]] = ft
		else: map.add_child(s)
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 60: await get_tree().process_frame
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	if on: print("OFF phase(맵 꺼짐) ", map.get_node("LavaFlow")._phase, " material ", bg.material != null)
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var cam: Camera2D = p.get_node("Camera2D"); var n := int(a[1]); var sy: float = P.sink384_1.position.y; var dx: float = P.drift_1.position.x; var T := []; var T2 := []
	for i in 60 + n:
		var f := maxi(0, i - 60); var t := f / 15.0
		p.health = 9999; p.global_position = Vector2(x0 + float(a[2]) * 3, 268 * 3)
		# 가라앉는 돌: 1초 뒤 떨림 0.5초 → 1.2초 동안 내려감 → 0.8초 쉼 → 떠오름
		var d := 0.0
		if t > 1.5: d = clampf((t - 1.5) / 1.2, 0, 1)
		if t > 3.5: d = 1.0 - clampf((t - 3.5) / 1.0, 0, 1)
		if i == 60 and on:                      # 실행끼리 견줄 수 있게 시각을 맞춤
			var l3 = map.get_node("LavaFlow"); l3._phase = 0.1; l3._t = 0.0; l3._step = -1
			if md != "": l3.bubbles_per_10s = 0.0; l3.set_process(perf)
			if md != "" and not perf:
				for b in l3._bubbles: b.t = 99.0
		if md.begins_with("foot"):
			var kk := roundf(clampf((t - 0.3) / 1.2, 0, 1) * 31) / 31
			if md == "footmine":
				for q in F: P[q].position.y = roundf(P[q].texture.get_height() * kk) * 3; P[q].visible = kk < 1
			else:
				for q in F: F[q]._show_sink(kk, 0.0)
		else: P.sink384_1.position = Vector2(x0 + (350 + (f % 2 if t > 1.0 and t < 1.5 else 0)) * 3, sy + roundf(d * 32) * 3)
		P.drift_1.position.x = dx - roundf(t * 14) * 3
		if not perf:
			if f == 12: splash("lava_splash_l", 365 + 45, 256)
			if f == 45: splash("lava_splash", 470, 272)
			if f == 68: splash("lava_splash_s", 440, 250)
		if i >= 60 and on and md != "" and not perf: map.get_node("LavaFlow")._process(1.0 / 15.0)   # 한 장에 한 번(실행끼리 똑같게)
		cam.reset_smoothing()
		var t0 := Time.get_ticks_usec(); await get_tree().process_frame
		if perf and i == 91:
			for e in map.get_node("LavaFlow")._rims: e.clip = e.stone.material
		if perf and i > 119:                    # 60장마다 켬/끔을 바꿔 같은 실행 안에서 비교
			var half := (i / 60) % 2
			if i % 60 == 0:
				var lf2 = map.get_node("LavaFlow"); lf2.visible = half == 0; lf2.set_process(half == 0)
				for e in lf2._rims: e.rim.visible = half == 0; e.stone.material = e.clip if half == 0 else null
				bg.material = lf2._mats[0] if half == 0 else null
			elif i % 60 > 5: (T if half == 0 else T2).append(Time.get_ticks_usec() - t0)
		if not perf and i >= 60:
			await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%03d.png" % [a[0], i - 60])
	if perf: T.sort(); T2.sort(); print("PERF 켬 중앙 ", T[T.size() / 2] / 1000.0, " 99% ", T[int(T.size() * .99)] / 1000.0, " / 끔 중앙 ", T2[T2.size() / 2] / 1000.0, " 99% ", T2[int(T2.size() * .99)] / 1000.0)
	print("SHOT ok"); get_tree().quit()
