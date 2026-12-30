extends Node
var o := "C:/temp/s6q53/out/"
var pl: Player; var cam: Camera2D; var maps
func wait(n: int) -> void:
	for _i in n: await get_tree().physics_frame
func shot(n: String) -> void:
	await RenderingServer.frame_post_draw
	var a := get_viewport().get_texture().get_image(); a.save_png(o + n + ".png"); var e := 0
	for y in a.get_height():
		for x in range(0, a.get_width(), 2):
			var q := a.get_pixel(x, y)
			if q.r > .8 and q.b > .8 and q.g < .2: e += 1
	print("SHOT ", n, " empty ", e, " player ", pl.global_position, " cam ", cam.get_screen_center_position())
func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var stage: Node = load("res://scenes/stage6.tscn").instantiate(); get_tree().root.add_child.call_deferred(stage)
	await wait(40); get_tree().current_scene = stage; RenderingServer.set_default_clear_color(Color(1, 0, 1))
	pl = get_tree().get_first_node_in_group("player"); maps = stage.get_node("Maps"); cam = pl.get_node("Camera2D")
	var b = maps.get_node("MapLava"); await maps.advance_to(b, [], true); pl.health = 99999; pl.grant_invincibility(9999.0)
	var lf: LavaField = b.find_children("*", "LavaField", true, false)[0]; var zm = b.zone_manager
	b.get_node("LavaWave").process_mode = Node.PROCESS_MODE_DISABLED
	await wait(90)
	print("ZONE ", zm.current_zone_index(), " limit ", pl.stage_limit_x, " cam ", cam.limit_left, "..", cam.limit_right)
	for _k in 40:
		if zm.current_zone_index() != 0: break
		for e in get_tree().get_nodes_in_group("enemy"): if e is Enemy and e.health > 0: e.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		await wait(30)
	await wait(60); print("ZONE ", zm.current_zone_index(), " limit ", pl.stage_limit_x)
	for e in get_tree().get_nodes_in_group("enemy"): if e.health > 0: print("  EN ", e.scene_file_path.get_file(), " ", e.global_position, " lava ", lf.is_lava(e.global_position, false), " foot ", lf.footings.find(lf.footing_at(e.global_position)))
	await shot("z2")
	pl.global_position = lf.footings[1].clamp_point(Vector2(10440, 830)); await wait(80); await shot("z2b")
	pl.global_position = lf.footings[2].clamp_point(Vector2(11900, 820)); await wait(80); await shot("z2c")
	for _k in 40:
		if zm.current_zone_index() != 1: break
		for e in get_tree().get_nodes_in_group("enemy"): if e is Enemy and e.health > 0: e.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		await wait(30)
	await wait(120); print("ZONE ", zm.current_zone_index(), " limit ", pl.stage_limit_x)
	for e in get_tree().get_nodes_in_group("enemy"): if e.health > 0: print("  EN ", e.scene_file_path.get_file(), " ", e.global_position, " lava ", lf.is_lava(e.global_position, false), " foot ", lf.footings.find(lf.footing_at(e.global_position)))
	print("CLEAR3"); var tmp := 0
	for _k in 40:
		if zm.current_zone_index() != 2: break
		for e in get_tree().get_nodes_in_group("enemy"): if e is Enemy and e.health > 0: e.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		await wait(30)
	await wait(60); print("DONE ", zm.is_all_cleared(), " limit ", pl.stage_limit_x)
	# 실제 점프: 틈마다 끝에서 d px 뒤, 걷는 속도
	for q in get_tree().get_nodes_in_group("enemy"): q.process_mode = Node.PROCESS_MODE_DISABLED
	for i in lf.footings.size() - 1:
		var A: LavaFooting = lf.footings[i]; var B: LavaFooting = lf.footings[i + 1]; var line := "JUMP %d->%d " % [i, i + 1]
		for d in [0.0, 15.0, 40.0]:
			for f in lf.footings: f.reset(); f._t = 0.0
			if B.kind == 2: B.position = B._home; B._t = 0.0
			if A.kind == 2: A._t = A.drift_wait + A.drift.length() / A.drift_speed; A.position = A._home + A.drift
			# 가장 가까운 줄
			var best := 1e9; var y := 0.0; var x0 := 0.0
			for k in 160:
				var yy := 700.0 + k * 1.5; var ax := -1e9; var bx := 1e9
				for xx in range(int(A.x_range().y) - 120, int(A.x_range().y) + 1, 3): if A.contains(Vector2(xx, yy)): ax = maxf(ax, xx)
				for xx in range(int(B.x_range().x), int(B.x_range().x) + 120, 3): if B.contains(Vector2(xx, yy)): bx = minf(bx, xx)
				if bx - ax < best: best = bx - ax; y = yy; x0 = ax
			pl.global_position = Vector2(x0 - d, y); pl.velocity = Vector2.ZERO; await wait(3)
			var f0 := lf.player_falls; var p0 := pl.global_position
			Input.action_press(pl.action_right); Input.action_press(pl.action_jump); await wait(3); Input.action_release(pl.action_jump); await wait(45); Input.action_release(pl.action_right)
			line += "| %dpx뒤 틈%d %s " % [d, best, "빠짐" if lf.player_falls > f0 else "건넘" if lf.footings.find(lf.footing_at(pl.global_position)) != i else "제자리"]
			for w in 400:
				await wait(1)
				if pl.state_machine.get_state_name() != "LavaFall": break
			pl.velocity = Vector2.ZERO
		print(line)
	for q in get_tree().get_nodes_in_group("enemy"): q.queue_free()
	for x in [300, 900, 1300, 1560]:
		pl.global_position = lf.nearest(Vector2(10000 + x * 3, 810), false); await wait(100); await shot("x%d" % x)
	await wait(200)
	for t in [1498, 1646]:
		if maps.get_current_map() != b: await maps.advance_to(b, [], true)
		pl.global_position = lf.nearest(Vector2(10000 + t * 3, 780), false); await wait(20); if t == 1646: await shot("exit_main")
		Input.action_press(pl.action_up); await wait(60); Input.action_release(pl.action_up); await wait(80); print("EXIT ", t, " -> ", maps.get_current_map().name)
	get_tree().quit()
