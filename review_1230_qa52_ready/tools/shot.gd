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
	for m in ["MapBridge", "MapUnder", "MapDen", "MapCorridor", "MapThrone"]:
		var map = maps.get_node(m); await maps.advance_to(map, [], true); pl.health = 99999; await wait(100)
		print("MAP ", m, " entry ", pl.global_position, " en ", get_tree().get_nodes_in_group("enemy").map(func(e): return [e.name, e.global_position]))
		await shot(m + "_in")
		for h in map.get_children(): if h.name in ["Collapse", "BridgeDebris", "CorridorDebris"]: h.process_mode = Node.PROCESS_MODE_DISABLED
		if m == "MapThrone": continue
		for _k in 6:
			for e in get_tree().get_nodes_in_group("enemy"): if e is Enemy and e.health > 0: e.take_damage(99999, Vector2.RIGHT, 0.0, false, "")
			await wait(70); pl.health = 99999
		for f in ([[330, "mid"], [690, "end"]] if m in ["MapBridge", "MapCorridor"] else [[320, "end"]]):
			var x: float = map.stage_min.x + f[0] * 3; pl.global_position = Vector2(x, map.stage_max.y - 45); await wait(70)
			await shot(m + "_" + f[1])
	get_tree().quit()
