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
	for t in ["MapDen", "MapLava"]:
		var m = maps.get_node(t); await maps.advance_to(m, [], true); await wait(60)
		for q in get_tree().get_nodes_in_group("enemy"): q.process_mode = Node.PROCESS_MODE_DISABLED; q.visible = false
		var vs := stage.find_children("*Vent*", "", true, false).filter(func(q): return q.has_method("trigger_now") and q.global_position.x > m.stage_min.x and q.global_position.x < m.stage_max.x)
		for k in vs.size():
			var v = vs[k]; pl.global_position = v.global_position + Vector2(170 if k == 0 else -170, 10); pl.health = 99999; await wait(60)
			var n0: int = v.erupts; v.trigger_now()
			while v.erupts == n0: await wait(1)
			await wait(12); await shot("%s_fire%d" % [t, k]); print("VENT ", t, " ", v.name, " ", v.global_position)
			await wait(20); await shot("%s_smoke%d" % [t, k])
	var c = maps.get_node("MapCorridor"); await maps.advance_to(c, [], true); var ch = c.get_node("Collapse"); var fh = c.get_node("CorridorDebris"); var fl := 0
	pl.health = 99999; var done := false
	for i in 1500:
		await wait(1)
		if i % 25 == 0:
			for q in get_tree().get_nodes_in_group("enemy"): if q is Enemy and q.health > 0: q.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		if pl.global_position.y > c.stage_max.y + 5: fl += 1
		if ch.player_hits > 0 and not done: done = true; await wait(4); await shot("wall_hit"); print("WALL hit tick ", i, " wall ", ch.wall_x)
		if i == 700: await shot("wall700")
	print("WALL hits ", ch.player_hits, " pl ", pl.global_position, " under floor ", fl, " drops ", fh.drops, " hits ", fh.hits, " lost ", 99999 - pl.health)
	get_tree().quit()
