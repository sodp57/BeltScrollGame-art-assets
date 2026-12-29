extends Node
## 실제 배경 오브젝트로 넣은 입구. -- <출력> <now|new> <still|pan|wrap|perf> [x비율]
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	if a[2] != "still":
		for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func shot(path: String) -> void:
	await RenderingServer.frame_post_draw
	var im := get_viewport().get_texture().get_image(); im.resize(384, 250, Image.INTERPOLATE_NEAREST); im.save_png(path)
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0])
	var stage: Node = load("res://scenes/stage2.tscn").instantiate()
	if a[1] == "bare": stage.bg_objects_path = "C:/temp/mapmo/orig_nofog.tres"
	if a[1] == "now": stage.bg_objects_path = "C:/temp/camp/base.tres"
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	print("objects ", bo.data.objects.size() if bo else -1)
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false)
	for _i in 230: await get_tree().process_frame
	var maps = stage.get_node("Maps"); var map = maps.get_node("MapCamp")
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var x: float = 10000.0 + 2304.0 * float(a[3]); var yf := func(px): return map.get_node("FloorProfile").call("y_range_at", px) if false else Vector2.ZERO
	var P := [[10000,860],[10384,820],[10768,745],[11056,650],[11344,570],[11728,507],[12304,470]]
	var gy := func(px: float) -> float:
		for i in P.size() - 1:
			if px <= P[i + 1][0]: return lerpf(P[i][1], P[i + 1][1], (px - P[i][0]) / (P[i + 1][0] - P[i][0]))
		return 470.0
	if a[2] != "still":
		p.visible = false; map.get_node("ZoneManager").process_mode = Node.PROCESS_MODE_DISABLED
	if a[2] == "pan": x = 10200.0
	if a[2] == "still" and x > 11200.0:
		for _k in 300:
			for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
			p.health = 9999; p.global_position = Vector2(11000 + _k * 0.6, gy.call(11000 + _k * 0.6)); await get_tree().process_frame
	for _j in 420:
		p.health = 9999; p.global_position = Vector2(x, gy.call(x)); await get_tree().process_frame
	print("canvas ", get_viewport().get_canvas_transform())
	if a[2] == "still":
		for t in 600:
			p.health = 9999; p.global_position = Vector2(x, gy.call(x))
			if t % 4 == 0: await shot("%s/%03d.png" % [a[0], t / 4])
			await get_tree().process_frame
	elif a[2] == "pan":
		var cam := get_viewport().get_camera_2d(); print("limits ", cam.limit_left, " ", cam.limit_right)
		cam.limit_right = 12304
		for t in 480:
			x = 10200.0 + t * 4.0; p.global_position = Vector2(x, gy.call(x))
			if t % 6 == 0:
				await RenderingServer.frame_post_draw
				var im := get_viewport().get_texture().get_image(); im.save_png("%s/%03d.png" % [a[0], t / 6]); print("CAM %d %f %f" % [t / 6, get_viewport().get_canvas_transform().origin.x, get_viewport().get_canvas_transform().origin.y])
			await get_tree().process_frame
	elif a[2] == "wrap":
		# 시간을 빨리 감아(한 장에 1.37초) 10분 치
		for t in (150 if a[0].contains("bg_") else 440):
			for e in bo._entries:
				if e.has("drift"): e["drift"] += e["obj"].speed * (0.0 if a[0].contains("bg_") else 1.37)
			p.global_position = Vector2(x, gy.call(x)); await shot("%s/%03d.png" % [a[0], t]); await get_tree().process_frame
	else:
		var rid := get_viewport().get_viewport_rid(); RenderingServer.viewport_set_measure_render_time(rid, true)
		var acc := {true: [], false: []}
		for round_ in 24:
			for on in [true, false]:
				for e in bo._entries:
					if e.has("sprite") and e["obj"].z_index == -10: RenderingServer.canvas_item_set_visible(e["sprite"].get_canvas_item(), on)
				for _i in 6: await get_tree().process_frame
				for _i in 40:
					await get_tree().process_frame
					acc[on].append(RenderingServer.viewport_get_measured_render_time_gpu(rid))
		for on in acc:
			acc[on].sort(); var n: int = acc[on].size(); print("PERF gpu ", on, " p10 %.2f median %.2f" % [acc[on][n / 10], acc[on][n / 2]])
	print("done"); get_tree().quit()
