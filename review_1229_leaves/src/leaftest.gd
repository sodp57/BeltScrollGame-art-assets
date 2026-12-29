extends Node
## -- <출력> <yard|entrance> <still|pan|perf> <x>
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func leaves(bo) -> Array:
	return bo._entries.filter(func(e): return e.has("sprite") and String(e["obj"].animation).begins_with("leaf_"))
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0])
	var yard: bool = a[1] == "yard"
	var stage: Node = load("res://scenes/main.tscn" if yard else "res://scenes/stage2.tscn").instantiate()
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false)
	for _i in 230: await get_tree().process_frame
	if yard:
		var maps = stage.get_node("Maps"); var map = maps.get_node("MapCourtyard")
		if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	else: stage.get_node("Maps/MapEntrance/ZoneManager").process_mode = Node.PROCESS_MODE_DISABLED
	var y := 560.0 if yard else 522.0; var x := float(a[3])
	for _j in 420:
		p.health = 9999; p.global_position = Vector2(x, y); await get_tree().process_frame
	var L := leaves(bo); print("LEAF n=", L.size(), " visible=", L.filter(func(e): return e["sprite"].is_visible_in_tree()).size(), " z=", L[0]["sprite"].z_index, " canvas=", get_viewport().get_canvas_transform())
	if a[2] == "perf":
		var rid := get_viewport().get_viewport_rid(); RenderingServer.viewport_set_measure_render_time(rid, true); var acc := {true: [], false: []}; var cpu := {true: [], false: []}
		for r in 24:
			for on in [true, false]:
				for e in L: RenderingServer.canvas_item_set_visible(e["sprite"].get_canvas_item(), on)
				for _i in 6: await get_tree().process_frame
				for _i in 40:
					await get_tree().process_frame
					acc[on].append(RenderingServer.viewport_get_measured_render_time_gpu(rid)); cpu[on].append(Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0)
		for on in acc:
			acc[on].sort(); cpu[on].sort(); var n: int = acc[on].size(); print("PERF leaves=", on, " gpu p10 %.2f median %.2f | cpu median %.2f" % [acc[on][n / 10], acc[on][n / 2], cpu[on][n / 2]])
	else:
		for t in 600:
			if a[2] == "pan": x = float(a[3]) + t * 3.4
			p.health = 9999; p.global_position = Vector2(x, y)
			if t % 6 == 0:
				await RenderingServer.frame_post_draw
				get_viewport().get_texture().get_image().save_png("%s/%03d.png" % [a[0], t / 6])
				var s := "F %d %.3f" % [t / 6, get_viewport().get_canvas_transform().origin.x]
				for e in L: s += " %s:%d" % [e["obj"].animation, e["sprite"].frame]
				print(s)
			await get_tree().process_frame
	print("done"); get_tree().quit()
