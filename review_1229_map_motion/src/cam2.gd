extends Node
## 맵마다 카메라를 멈춘 화면 6초. -- <씬> <출력> [맵 이름 ...]  원본 384x216, 10fps 60장
var stage: Node
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var out := a[1]
	DirAccess.make_dir_recursive_absolute(out)
	stage = load(a[0]).instantiate()
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	for _i in 200: await get_tree().process_frame
	var maps = stage.get_node("Maps"); var p: Node2D = get_tree().get_first_node_in_group("player")
	for map in maps.get_children():
		if not (map is StageMap): continue
		if a.size() > 2 and not a.slice(2).has(String(map.name)): continue
		p.process_mode = Node.PROCESS_MODE_INHERIT
		if maps.get_current_map() != map: await maps.advance_to(map, [], true)
		for c in stage.find_children("*", "Node", true, false):
			var sp: String = c.get_script().resource_path.get_file() if c.get_script() != null else ""
			if sp in ["zone_manager.gd", "zone.gd", "hazard_zone.gd", "trap.gd", "steam_vent.gd", "floor_vent.gd", "lane_sweep.gd", "falling_hazard.gd", "rising_hazard.gd", "scroll_chase.gd", "minecart_trap.gd", "ambush_trigger.gd", "zone_cue.gd", "edge_crumble.gd", "gas_cloud.gd", "secret_boss_gate.gd", "map_exit.gd", "door_trigger.gd"]: c.process_mode = Node.PROCESS_MODE_DISABLED

		var x0: float = map.stage_min.x; var x1: float = map.stage_max.x
		var xs := [0.5] if x1 - x0 <= 1300 else [0.27, 0.73]
		for i in xs.size():
			var x := lerpf(x0, x1, xs[i]); var prof = map.get_node_or_null("FloorProfile"); var y: float = map.entry_point.y
			if prof != null and prof.has_method("get_y_range"):
				var b = prof.get_y_range(x); y = b.x * 0.5 + b.y * 0.5
			p.global_position = Vector2(x, y)
			for _j in 420: await get_tree().process_frame
			for t in 360:
				p.global_position = Vector2(x, y)
				if t % 6 == 0:
					await RenderingServer.frame_post_draw
					var im := get_viewport().get_texture().get_image()
					if t == 0: im.save_png("%s/%s_%d_big.png" % [out, map.name, i])
					im.resize(384, 216, Image.INTERPOLATE_NEAREST); im.save_png("%s/%s_%d_%02d.png" % [out, map.name, i, t / 6])
				await get_tree().process_frame
			var inv := get_viewport().get_canvas_transform().affine_inverse()
			print("SHOT %s %d cam0 %s x %s y %s stage %s %s" % [map.name, i, inv * Vector2.ZERO, x, y, x0, x1])
	print("done"); get_tree().quit()
