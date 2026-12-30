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
	for t in [["MapBridge", "BridgeDebris"], ["MapCorridor", "CorridorDebris"]]:
		var c = maps.get_node(t[0]); await maps.advance_to(c, [], true); var fh = c.get_node(t[1]); await wait(60)
		for q in get_tree().get_nodes_in_group("enemy"): q.process_mode = Node.PROCESS_MODE_DISABLED
		for p in [Vector2(1000, 640), Vector2(1000, 730)]:
			pl.global_position = Vector2(c.stage_min.x, 0) + p; pl.health = 99999; await wait(100); var h0: int = fh.hits
			fh.drop_now(pl.global_position); await wait(95); print("ROCK ", t[0], " ", p, " hits +", fh.hits - h0, " lost ", 99999 - pl.health)
	get_tree().quit()
