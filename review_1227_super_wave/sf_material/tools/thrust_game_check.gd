extends SceneTree
# [파일 이름, 무기 id, 등급(-1 = 그대로), 속성 이름(""=그대로)]
var CASES := [["none_n","long_c1",1,"NONE"],["none_r","long_c1",2,"NONE"],["none_l","long_c1",4,"NONE"],["holy_l","long_c1",4,"HOLY"],["holy_short_l","short_a1",4,"HOLY"],["holy_axe_n","axe_a1",1,"HOLY"],
 ["own_long_s2","long_s2",-1,""],["own_long_a1","long_a1",-1,""],["own_axe_s1","axe_s1",-1,""],["own_axe_d1","axe_d1",-1,""],["own_short_a2","short_a2",-1,""],["own_short_s1","short_s1",-1,""],["bare","",0,""]]
var out := "C:/temp/cwgame/shots"
func _initialize() -> void:
	_run.call_deferred()
func _run() -> void:
	DirAccess.make_dir_recursive_absolute(out)
	root.add_child(load("res://scenes/main.tscn").instantiate())
	for i in 400:
		if i > 20:
			for n in get_nodes_in_group("enemy"): n.queue_free()
		await process_frame
	for n in get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	var p = get_first_node_in_group("player")
	for c in CASES:
		if c[1] == "":
			p.unequip_weapon()
		else:
			p.equipped_weapon = null
			var w = load("res://items/weapons/arthur/%s.tres" % c[1]).duplicate()
			if c[2] >= 0:
				w.grade = c[2]
				w.element = w.get_script().get_script_constant_map()["Element"][c[3]]
			p.equip_weapon(w)
		for side in [1, -1]:
			p.global_position.x = 900.0 - side * 330.0
			p.facing = Vector2(side, 0)
			for i in 45: await process_frame
			p.facing = Vector2(side, 0)
			p.ki_gauge = p.stats.ki_gauge_max
			p.state_machine.transition_to("CommandWave")
			var seen := {}
			for t in 30:
				for n in get_nodes_in_group("enemy"): n.queue_free()
				await process_frame
				await RenderingServer.frame_post_draw
				var ff := []
				for ch in p.get_children():
					if ch is AnimatedSprite2D and ch.visible and (String(ch.name).begins_with("WeaponFx") or ch.name == "AttackTrail"): ff.append(ch.frame)
				if p.state_machine.current_state.name == "CommandWave": print("TICK ", c[0], side, " ", t, " st=%.4f" % p.state_machine.current_state._t, " body=", p.sprite.frame, " fx=", ff)
				if String(p.sprite.animation) != "command_wave" or p.sprite.frame < 4 or (seen.has(p.sprite.frame) and t != 10): continue
				seen[p.sprite.frame] = true
				var fx := []
				for ch in p.get_children():
					if ch is AnimatedSprite2D and ch.visible and (String(ch.name).begins_with("WeaponFx") or ch.name == "AttackTrail"): fx.append("%s:%d" % [ch.animation, ch.frame])
				var img := root.get_texture().get_image()
				var k := Vector2(img.get_size()) / root.get_visible_rect().size
				var o: Vector2 = p.get_global_transform_with_canvas().origin * k
				var n := "%s_%s_f%d_t%02d" % [c[0], "R" if side > 0 else "L", p.sprite.frame, t]
				print("SHOT ", n, " t=", t, " foot=", o, " img=", img.get_size(), " fx=", fx)
				img.save_png(out + "/" + n + ".png")
	print("done")
	quit()
