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
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
	for m in ["MapBridge", "MapUnder", "MapDen", "MapLava", "MapCorridor", "MapThrone"]:
		await maps.advance_to(maps.get_node(m), [], true); pl.health = 99999; await wait(60); var ts := []
		for i in 300:
			var t0 := Time.get_ticks_usec(); await get_tree().process_frame; ts.append((Time.get_ticks_usec() - t0) / 1000.0); pl.health = 99999
		ts.sort(); print("FT ", m, " median %.2f p99 %.2f ms draw %d" % [ts[150], ts[296], Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)])
	get_tree().quit()
