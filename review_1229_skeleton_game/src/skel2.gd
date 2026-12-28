extends Node
## 해골 병사 게임 촬영. -- <출력> <이름:종류:거리:틱,...>  세 틱마다 한 장(20fps). 거리 < 0이면 해골이 왼쪽
var g = null
var keep := false
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("enemy"):
		if n != g and not (keep and g != null and n in g.minions):
			n.queue_free()
func fx_names(n: Node, o: Array) -> void:
	for c in n.get_children():
		if c is AnimatedSprite2D and c.is_visible_in_tree() and String(c.animation).begins_with("skeleton"):
			o.append("%s:%d" % [c.animation, c.frame])
		fx_names(c, o)
func _ready() -> void:
	var a := OS.get_cmdline_user_args()
	var out := a[0]
	DirAccess.make_dir_recursive_absolute(out)
	var log_f := FileAccess.open(out.path_join("frames.jsonl"), FileAccess.WRITE)
	add_child(load("res://scenes/main.tscn").instantiate())
	for _i in 20:
		await get_tree().process_frame
	var p = get_tree().get_first_node_in_group("player")
	for _i in 150:
		await get_tree().process_frame
	var y0: float = p.global_position.y
	for cs in a[1].split(","):
		var c := cs.split(":")
		for n in get_tree().get_nodes_in_group("story_ui"):
			if n is CanvasItem:
				n.visible = false
		p.health = 9999
		p.state_machine.transition_to("Idle")
		p.global_position.x = 850.0
		p.global_position.y = y0 + 48.0
		var d := float(c[2])
		keep = c[1] == "Summon"
		g = load("res://actors/enemy/%s.tscn" % ("enemy_commander" if keep else "enemy_skeleton")).instantiate()
		p.get_parent().add_child(g)
		g.global_position = p.global_position + Vector2(d, 0)
		p.facing = Vector2(signf(d), 0)
		g.process_mode = Node.PROCESS_MODE_DISABLED
		for _i in 40:
			await get_tree().process_frame
		g.process_mode = Node.PROCESS_MODE_INHERIT
		g.facing = Vector2(-signf(d), 0)
		var away := Vector2(signf(d), 0)
		match c[1]:
			"Hurt": g.take_damage(5, away, 190.0, false)
			"Knockdown": g.take_damage(5, away, 340.0, true)
			"Collapse": g.take_damage(9999, away, 190.0, false)
			"Dead":
				g.revives_left = 0
				g.take_damage(9999, away, 190.0, false)
			"Free": pass
			"Summon":
				g.health = int(g.stats.max_health * 0.5) + 1
				g.take_damage(2, away, 0.0, false)
				for _i in 60:
					await get_tree().process_frame
				g.global_position = p.global_position + Vector2(d, 0)
				g.state_machine.transition_to("BossMinions")
			_: g.state_machine.transition_to(c[1])
		for t in int(c[3]):
			await RenderingServer.frame_post_draw
			var r := {"cs": c[0], "t": t, "hp": p.health}
			var ms := []
			for n in (g.minions if is_instance_valid(g) else []):
				if is_instance_valid(n):
					ms.append("%s:%d" % [n.sprite.animation, n.sprite.frame])
			r["minions"] = ms
			if is_instance_valid(g):
				var o := []
				fx_names(get_tree().root, o)
				r.merge({"key": "%s:%d" % [g.sprite.animation, g.sprite.frame], "st": g.state_machine.current_state.name, "flip": g.sprite.flip_h, "x": g.global_position.x, "px": p.global_position.x, "cx": g.get_global_transform_with_canvas().origin.x, "cy": g.get_global_transform_with_canvas().origin.y, "fx": o})
			log_f.store_line(JSON.stringify(r))
			if t % 3 == 0:
				get_viewport().get_texture().get_image().save_png(out.path_join("%s_%03d.png" % [c[0], t]))
		if is_instance_valid(g):
			g.queue_free()
		keep = false
		g = null
		for _i in 60:
			await get_tree().process_frame
	log_f.close()
	print("done")
	get_tree().quit()
