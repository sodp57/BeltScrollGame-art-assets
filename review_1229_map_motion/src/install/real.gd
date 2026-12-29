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
	if a[1] == "now": stage.bg_objects_path = "C:/temp/mapmo/orig_objects.tres"
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	print("objects ", bo.data.objects.size() if bo else -1)
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false)
	for _i in 230: await get_tree().process_frame
	var x: float = 2664.0 * (float(a[3]) if a.size() > 3 else 0.27)
	if a[2] != "still":
		p.visible = false
		var zm = stage.get_node("Maps/MapEntrance/ZoneManager"); zm.process_mode = Node.PROCESS_MODE_DISABLED
	if a[2] == "pan": x = 300.0
	for _j in 420:
		p.health = 9999; p.global_position = Vector2(x, 522); await get_tree().process_frame
	if a[2] == "still":
		for t in 600:
			p.health = 9999; p.global_position = Vector2(x, 522)
			if t % 4 == 0: await shot("%s/%03d.png" % [a[0], t / 4])
			await get_tree().process_frame
	elif a[2] == "pan":
		var cam := get_viewport().get_camera_2d(); print("limits ", cam.limit_left, " ", cam.limit_right)
		cam.limit_right = 2664
		for t in 480:
			x = 300.0 + t * 4.3; p.global_position = Vector2(x, 522)
			if t % 6 == 0:
				await RenderingServer.frame_post_draw
				var im := get_viewport().get_texture().get_image(); im.save_png("%s/%03d.png" % [a[0], t / 6]); print("CAM %d %f" % [t / 6, get_viewport().get_canvas_transform().origin.x])
			await get_tree().process_frame
	elif a[2] == "wrap":
		# 시간을 빨리 감아(한 장에 1.37초) 10분 치
		for t in 440:
			for e in bo._entries:
				if e.has("drift"): e["drift"] += e["obj"].speed * 1.37
			p.global_position = Vector2(x, 522); await shot("%s/%03d.png" % [a[0], t]); await get_tree().process_frame
	else:
		var rid := get_viewport().get_viewport_rid(); RenderingServer.viewport_set_measure_render_time(rid, true)
		var sets := {"all": "", "none": "*", "strips": "S", "statics": "P", "noclip": "C"}
		var acc := {}
		for k in sets: acc[k] = []
		for round_ in 12:
			for k in sets:
				for e in bo._entries:
					if not e.has("sprite") or e["obj"].z_index != -9: continue
					var isS: bool = e["obj"].kind == 1; var on: bool = k == "all" or k == "noclip" or (k == "strips" and isS) or (k == "statics" and not isS)
					e["sprite"].modulate.a = 1.0
					e["sprite"].position.y = absf(e["sprite"].position.y) if on else absf(e["sprite"].position.y)
					e["sprite"].self_modulate = Color.WHITE
					e["sprite"].use_parent_material = k == "noclip" and isS
					e["sprite"].z_index = -9 if on else -9
					RenderingServer.canvas_item_set_visible(e["sprite"].get_canvas_item(), on)
				for _i in 6: await get_tree().process_frame
				for _i in 40:
					await get_tree().process_frame
					acc[k].append(RenderingServer.viewport_get_measured_render_time_gpu(rid))
		for k in sets:
			acc[k].sort(); print("PERF gpu %s min %.2f p10 %.2f p25 %.2f median %.2f" % [k, acc[k][0], acc[k][48], acc[k][120], acc[k][240]])
	print("done"); get_tree().quit()
