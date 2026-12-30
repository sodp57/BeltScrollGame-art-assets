extends Node
var o := "C:/temp/s6q52/out/"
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
	var b = maps.get_node("MapBridge"); var th = maps.get_node("MapThrone")
	await maps.advance_to(b, [], true); pl.health = 99999; await wait(90)
	b.get_node("BridgeDebris").process_mode = Node.PROCESS_MODE_DISABLED
	# 적 떨어뜨리기: 앞 가장자리 밖으로
	var e: Enemy = null
	for q in get_tree().get_nodes_in_group("enemy"): if "Skeleton" in str(q.scene_file_path) or e == null: e = q
	e.global_position = Vector2(700, 725); await wait(2); e.take_damage(3, Vector2(0.3, 1).normalized(), 700.0, true, ""); var my := 0.0
	for _i in 60:
		await wait(1)
		if is_instance_valid(e): my = maxf(my, e.global_position.y)
	print("RING max y ", my, " hp ", e.health if is_instance_valid(e) else "freed", " st ", e.state_machine.get_state_name() if is_instance_valid(e) else "", " alive ", is_instance_valid(e) and e.health > 0)
	for _k in 12:
		for q in get_tree().get_nodes_in_group("enemy"): if q is Enemy and q.health > 0: q.take_damage(99999, Vector2.RIGHT, 0.0, false, "")
		await wait(60); pl.health = 99999
	# 오른쪽 끝 벽 따라 걷기
	var plank = null
	for q in get_tree().get_nodes_in_group("destructible") + stage.get_node("Characters").get_children(): if q.name == "BridgePlank": plank = q
	print("PLANK ", plank.global_position if plank else null)
	pl.global_position = Vector2(850, 700); await wait(20); await shot("plank0")
	Input.action_press(pl.action_jump); await wait(3); Input.action_release(pl.action_jump); await wait(7)
	Input.action_press(pl.action_attack); await wait(3); Input.action_release(pl.action_attack)
	for i in 40:
		await wait(1)
		if not is_instance_valid(plank) or plank.is_queued_for_deletion(): print("BROKEN at ", i); await shot("plank1"); break
	for i in 150:
		await wait(1)
		if maps.get_current_map() != b: break
	await wait(60); print("PLANK -> ", maps.get_current_map().name, " ", pl.global_position); await shot("under")
	await wait(200)
	for t in [["MapDen", 1035]]:
		var m = maps.get_node(t[0]); await maps.advance_to(m, [], true); pl.health = 99999; await wait(60); await shot(t[0] + "_h")
		for _k in 5:
			for q in get_tree().get_nodes_in_group("enemy"): if q is Enemy and q.health > 0 and not (_k == 99): q.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
			await wait(60)
		await wait(200)
		pl.global_position = Vector2(m.stage_min.x + t[1], 500); await wait(5); Input.action_press(pl.action_up); await wait(50); Input.action_release(pl.action_up); await wait(60); print(t[0], " -> ", maps.get_current_map().name)
	var c = maps.get_node("MapCorridor"); await maps.advance_to(c, [], true); pl.health = 99999
	c.get_node("Collapse").process_mode = Node.PROCESS_MODE_DISABLED; c.get_node("CorridorDebris").process_mode = Node.PROCESS_MODE_DISABLED
	for _k in 14:
		for q in get_tree().get_nodes_in_group("enemy"): if q is Enemy and q.health > 0 and not (_k == 99): q.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		await wait(50); pl.health = 99999
	pl.global_position = Vector2(20000 + 712 * 3, 650); await wait(5); Input.action_press(pl.action_up); await wait(50); Input.action_release(pl.action_up); await wait(60); print("MapCorridor -> ", maps.get_current_map().name)
	if maps.get_current_map() != th: await maps.advance_to(th, [], true)
	await wait(60); await shot("throne2")
	get_tree().quit()
