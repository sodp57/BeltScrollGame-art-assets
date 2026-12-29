extends Node
## 배경 이펙트 촬영(사본에서). -- <출력> <swamp|mine|nest> <now|new|목록 경로> <fight|still|perf|loop> <x> <y> <층>
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	if a[3] != "fight" and a[1] == "nest":   # 여왕을 지우면 스테이지가 끝나 화면이 사라짐 → 숨기고 멈춤
		for n in get_tree().get_nodes_in_group("enemy"): n.visible = false; n.process_mode = Node.PROCESS_MODE_DISABLED
	elif a[3] != "fight":
		for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0]); seed(7)
	var ne: bool = a[1] == "nest"; var sw: bool = a[1] == "swamp" or ne
	var stage: Node = load("res://scenes/stage2.tscn" if sw else "res://scenes/stage3.tscn").instantiate()
	if a[2] == "now": stage.bg_objects_path = "C:/temp/mapfx/base2n.tres" if ne else "C:/temp/mapfx/base2.tres" if sw else "C:/temp/mapfx/base3.tres"
	elif a[2] != "new": stage.bg_objects_path = a[2]
	print("T load ", Time.get_ticks_msec()); get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false)
	for _i in 200: await get_tree().process_frame
	var maps = stage.get_node("Maps"); var map = maps.get_node("MapNest" if ne else "MapSwamp" if sw else "MapDig")
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var pos := Vector2(float(a[4]), float(a[5])); var tier := int(a[6])
	if not sw and pos.x > 41200:   # 화로 쪽: 첫 구역 잠금을 풀고 적 둘을 직접 세움
		map.get_node("ZoneManager").process_mode = Node.PROCESS_MODE_DISABLED
		for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
		if a[3] == "fight":
			for q in [["enemy_goblin", "goblin", 200], ["enemy_rust_golem", "rust_golem", -260]]:
				var e = load("res://actors/enemy/%s.tscn" % q[0]).instantiate(); e.stats = load("res://actors/enemy/enemy_stats_%s.tres" % q[1])
				p.get_parent().add_child(e); e.global_position = pos + Vector2(q[2], 0)
	for _j in 300:
		if not sw: p.tier = tier
		if not sw and pos.x > 41200: get_viewport().get_camera_2d().limit_right = 42304
		p.health = 9999; p.global_position = pos; await get_tree().process_frame
	var L: Array = bo._entries.filter(func(e): return e.has("sprite") and String(e["obj"].animation).begins_with(a[1] + "_"))
	print("T ready ", Time.get_ticks_msec())
	print("OBJ all=", bo._entries.size(), " mine=", L.size(), " visible=", L.filter(func(e): return e["sprite"].is_visible_in_tree()).size(), " light=", L.filter(func(e): return e.has("light")).size(), " map=", maps.get_current_map().name, " canvas=", get_viewport().get_canvas_transform().origin)
	if a[3] == "fight":
		for t in 600:
			if not sw: p.tier = tier
			p.health = 9999; p.global_position = pos
			if ne and a.size() > 7 and t >= 80:   # 착지한 뒤에는 멀리 세워 뱉기 공격만 내게
				for n in get_tree().get_nodes_in_group("enemy"):
					if not n.get("stats"): continue
					if t == 80:
						n.stats = n.stats.duplicate(); n.stats.pattern_chance = 1.0; n.stats.speed = 0.0
						for w in ["slam_weight", "dive_weight", "egg_weight"]: n.stats.set(w, 0.0)
					n.global_position = pos + Vector2(520, 60)
			if t % 40 == 20: Input.action_press("ui_accept")
			if t % 40 == 24: Input.action_release("ui_accept")
			if t % 4 == 0:
				await RenderingServer.frame_post_draw
				var im := get_viewport().get_texture().get_image(); im.resize(384, 250, Image.INTERPOLATE_NEAREST); im.save_png("%s/%03d.png" % [a[0], t / 4])
			await get_tree().process_frame
	elif a[3] == "still":   # 싸움 없이 16초(초당 8장), 위쪽 정보창은 숨김
		for n in get_tree().root.find_children("*", "CanvasLayer", true, false):
			print("LAYER ", n.name, " ", n.layer); if String(n.name).to_lower().contains("hud"): n.visible = false
		for t in 960:
			p.health = 9999; p.global_position = pos
			if t % 15 == 0 or t % 15 == 8:
				await RenderingServer.frame_post_draw
				var im := get_viewport().get_texture().get_image(); im.resize(384, im.get_height() / 3, Image.INTERPOLATE_NEAREST); im.save_png("%s/%03d.png" % [a[0], int(t / 7.5)])
			await get_tree().process_frame
	elif a[3] == "loop":
		# 반복: 한 바퀴(40초) 넘게 돌며 되돌아가는 순간의 앞뒤 장과 동시에 보이는 거품·먼지 수
		var prev := L.map(func(e): return e["sprite"].frame); var wraps := {}; var bad := 0; var most := 0
		for t in (1200 if ne else 2700):
			p.health = 9999; p.global_position = pos; await get_tree().process_frame
			var on := 0
			for i in L.size():
				var s: AnimatedSprite2D = L[i]["sprite"]; var n := String(s.animation)
				if (n.contains("bubble") or n.contains("dust")) and s.sprite_frames.get_frame_texture(n, s.frame).region.size != Vector2.ONE: on += 1
				if s.frame < prev[i]:
					wraps[i] = wraps.get(i, 0) + 1
					if s.frame != 0 or prev[i] != s.sprite_frames.get_frame_count(n) - 1: bad += 1
				prev[i] = s.frame
			most = maxi(most, on)
		print("LOOP wrapped=", wraps.size(), "/", L.size(), " bad=", bad, " most_at_once=", most)
	else:
		var rid := get_viewport().get_viewport_rid(); RenderingServer.viewport_set_measure_render_time(rid, true); var acc := {true: [], false: []}
		for r in 24:
			for on in [true, false]:
				for e in L:
					RenderingServer.canvas_item_set_visible(e["sprite"].get_canvas_item(), on)
					if e.has("light"): e["light"].enabled = on
				for _i in 6: await get_tree().process_frame
				for _i in 40:
					await get_tree().process_frame
					acc[on].append(RenderingServer.viewport_get_measured_render_time_gpu(rid))
		for on in acc: acc[on].sort(); var n: int = acc[on].size(); print("PERF on=", on, " gpu p10 %.2f median %.2f" % [acc[on][n / 10], acc[on][n / 2]])
	print("T end ", Time.get_ticks_msec()); print("done"); get_tree().quit()
