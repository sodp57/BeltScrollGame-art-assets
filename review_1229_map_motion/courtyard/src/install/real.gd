extends Node
## 실제 배경 오브젝트로 넣은 안뜰. -- <출력> <now|new> <still|wrap|perf>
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
	var stage: Node = load("res://scenes/main.tscn").instantiate()
	if a[1] == "now": stage.bg_objects_path = "C:/temp/yard/orig_objects.tres"
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	print("objects ", bo.data.objects.size())
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false)
	for _i in 230: await get_tree().process_frame
	var maps = stage.get_node("Maps"); var map = maps.get_node("MapCourtyard")
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	if a[2] != "still": p.visible = false
	for _j in 420:
		p.health = 9999; p.global_position = Vector2(5576, 560); await get_tree().process_frame
	print("canvas ", get_viewport().get_canvas_transform())
	if a[2] == "still":
		for t in 1200:
			p.health = 9999; p.global_position = Vector2(5576, 560)
			if t == 0: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[0] + "/big.png")
			if t % 4 == 0: await shot("%s/%03d.png" % [a[0], t / 4])
			await get_tree().process_frame
	elif a[2] == "wrap":
		for t in 440:
			for e in bo._entries:
				if e.has("drift"): e["drift"] += e["obj"].speed * 1.37
			p.global_position = Vector2(5576, 560); await shot("%s/%03d.png" % [a[0], t]); await get_tree().process_frame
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
	print("flyers ", bo.flyers_spawned); print("done"); get_tree().quit()
