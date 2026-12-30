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
	var log = SoundManager.folder_log
	# 1) 천둥: 다리에서 12초
	await maps.advance_to(maps.get_node("MapBridge"), [], true); log.clear()
	for i in 360:
		await wait(1); pl.health = 99999
		if log.has("sky_thunder"): print("THUNDER at tick ", i); break
	print("LOG bridge ", log)
	# 2) 불기둥 + 구멍: 굴
	for t in [["MapDen", "Vent1"], ["MapLava", "Vent1"]]:
		var m = maps.get_node(t[0]); await maps.advance_to(m, [], true); await wait(30)
		var v = null
		for q in stage.find_children("*Vent*", "", true, false): if q.has_method("trigger_now") and m.is_ancestor_of(q): v = q; break
		if v == null:
			for q in stage.find_children("*Vent*", "", true, false):
				if q.has_method("trigger_now") and q.global_position.x > m.stage_min.x and q.global_position.x < m.stage_max.x: v = q; break
		if v == null: print("NO VENT ", t[0]); continue
		pl.global_position = v.global_position + Vector2(170, 20); pl.health = 99999; await wait(15)
		await shot(t[0] + "_v0"); v.trigger_now(); await wait(int(v.warn_time * 30) + 7); await shot(t[0] + "_v1"); await wait(6); await shot(t[0] + "_v2")
		print("VENT ", t[0], " ", v.global_position, " erupts ", v.erupts)
	# 3) 회랑: 오른쪽으로 달리며 적은 바로 없앤다
	var c = maps.get_node("MapCorridor"); await maps.advance_to(c, [], true); log.clear()
	var ch = c.get_node("Collapse"); var fh = c.get_node("CorridorDebris"); var bad := 0; var hp0 := 0
	var landed := []; pl.health = 99999; hp0 = pl.health; var px := 0.0; var stuck := 0; var ts := []
	Input.action_press(pl.action_right)
	for i in 2400:
		var t0 := Time.get_ticks_usec(); await wait(1); ts.append(Time.get_ticks_usec() - t0)
		if i % 25 == 0:
			for q in get_tree().get_nodes_in_group("enemy"): if q is Enemy and q.health > 0: q.take_damage(999999, Vector2.RIGHT, 0.0, false, "")
		if fh.last_target != Vector2.INF and (landed.is_empty() or landed[-1] != fh.last_target): landed.append(fh.last_target)
		if pl.global_position.y < c.stage_min.y - 90 or pl.global_position.y > c.stage_max.y + 5: bad += 1
		stuck = stuck + 1 if absf(pl.global_position.x - px) < 0.5 else 0; px = pl.global_position.x
		if i in [120, 300, 500]: await shot("chase%d" % i)
		if maps.get_current_map() != c or px > 20000 + 710 * 3 : print("RUN reached x ", px, " tick ", i); break
	Input.action_release(pl.action_right); await wait(30); await shot("chase_end")
	print("RUN x ", px, " wall ", ch.wall_x, " wall_hits ", ch.player_hits, " crushed ", ch.enemies_crushed, " offfloor ", bad, " lost ", hp0 - pl.health, " drops ", fh.drops, " hits ", fh.hits)
	print("DROPS ", landed, " area ", fh.area); print("LOG corridor ", log)
	# 4) 옥좌: 보스 60초. 1초마다 자리 기록, 절반 뒤 체력 40%
	var th = maps.get_node("MapThrone"); await maps.advance_to(th, [], true); log.clear(); var out := 0; var lo := INF; var hi := -INF; var st := {}
	var bs = null
	for i in 1800:
		await wait(1); pl.health = 99999
		for q in get_tree().get_nodes_in_group("enemy"):
			if q is Enemy and q.health > 0:
				lo = minf(lo, q.global_position.y); hi = maxf(hi, q.global_position.y)
				if q.global_position.y < 208 * 3 - 5 or q.global_position.y > 270 * 3 + 5: out += 1
				if bs == null: bs = q
		if is_instance_valid(bs): st[bs.state_machine.get_state_name()] = st.get(bs.state_machine.get_state_name(), 0) + 1
		if i == 900 and is_instance_valid(bs): bs.health = int(bs.stats.max_health * 0.4)
		if i % 60 == 0: pl.global_position = Vector2(25000 + 200 + (i * 7) % 750, 640 + (i * 3) % 160)
		if i in [200, 700, 1100, 1500]: await shot("boss%d" % i)
	print("BOSS ", bs.name if is_instance_valid(bs) else null, " y ", lo, "..", hi, " outside ", out, " states ", st); print("LOG throne ", log)
	if is_instance_valid(bs): bs.take_damage(9999999, Vector2.RIGHT, 0.0, false, "")
	await wait(150); await shot("boss_dead"); print("LOG end ", log.slice(-8))
	get_tree().quit()
