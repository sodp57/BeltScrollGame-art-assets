extends Node
## 설치한 용암 맵 확인: 자리별 화면·빈 픽셀, 실제 구역 진행 + 봇으로 건너기, 출구 둘
var o := "C:/temp/s6art/inst/"
var pl: Player; var map; var maps; var fld: LavaField; var cam: Camera2D
var held := {}
func hold(a: String, on: bool) -> void:
	if on: Input.action_press(a)
	else: Input.action_release(a)
func off() -> void:
	for a in [pl.action_right, pl.action_left, pl.action_up, pl.action_down, pl.action_jump]: Input.action_release(a)
func shot(n: String) -> void:
	await RenderingServer.frame_post_draw
	var a := get_viewport().get_texture().get_image(); a.save_png(o + n + ".png")
	var e := 0; var ys := {}
	for y in range(0, a.get_height()):
		for x in range(0, a.get_width(), 2):
			var q := a.get_pixel(x, y)
			if q.r > .8 and q.b > .8 and q.g < .2: e += 1; ys[y] = 1
	var inv := get_viewport().get_canvas_transform().affine_inverse()
	print("SHOT ", n, " empty ", e, " rows ", ys.keys().slice(0, 3), " view ", inv * Vector2.ZERO, " ", inv * Vector2(a.get_size()), " player ", pl.global_position)
func wait(n: int) -> void:
	for _i in n: await get_tree().physics_frame
func kill() -> void:
	var z: int = map.zone_manager.current_zone_index()
	for _i in 60:
		await wait(5)
		if map.zone_manager.current_zone_index() != z or map.zone_manager.is_all_cleared(): return
		_kill()
	print("KILL FAIL ", z)
func _kill() -> void:
	for e in get_tree().get_nodes_in_group("enemy"):
		if e is Enemy and e.health > 0: e.take_damage(99999, Vector2.RIGHT, 0.0, false, "")
func bot(limit: int, stop: LavaFooting) -> Array:
	var f0 := fld.player_falls; var order := fld.footings.duplicate(); order.sort_custom(func(a, b): return a.position.x < b.position.x)
	var n := 0; var seq := []; var nf := f0; var last := [[0, '', Vector2.ZERO]]
	while n < limit:
		await get_tree().physics_frame; n += 1
		var p := pl.global_position; var here := fld.footing_at(p); var air := LavaField.is_airborne(pl)
		if here != null and not air and (seq.is_empty() or seq[-1][0] != here.name): seq.append([String(here.name), n])
		if here == stop and not air: break
		if fld.player_falls > nf: nf = fld.player_falls; print("FALL n ", n, " at ", p, " prev ", last, " hp ", pl.health, " drift x ", fld.get_node("Drift2").x_range(), " en ", get_tree().get_nodes_in_group("enemy").map(func(e): return e.global_position))
		if pl.state_machine.get_state_name() != last[-1][1]: last.append([n, pl.state_machine.get_state_name(), pl.global_position]); last = last.slice(-6)
		var next: LavaFooting = null
		for f in order:
			if f != here and f.x_range().x > (here.x_range().y if here != null else p.x) - 1.0: next = f; break
		var gap := 0.0; var edge: float = here.x_range().y if here != null else p.x; var aim := p.y; var nx := edge
		if next != null:
			nx = next.x_range().x; var ny := next.y_range(nx + 30.0); aim = (ny.x + ny.y) * .5; gap = nx - edge
		var go := true
		if air:
			go = here == null or here.kind == LavaFooting.Kind.SINK and fld.footing_at(p) == null or p.x < nx
			if here != null and p.x > here.x_range().x + 12.0 and p.x < here.x_range().y and pl.sprite.position.y > -45.0: go = false
		elif gap > 82.0: go = p.x < edge - 30.0
		hold(pl.action_right, go); hold(pl.action_up, p.y > aim + 6.0); hold(pl.action_down, p.y < aim - 6.0)
		hold(pl.action_jump, not air and p.x > edge - 9.0 and gap <= 82.0 and n % 10 < 5)
		if n in [150, 400]: await shot("bot_%d" % n)
	off(); return [n if n < limit else -1, fld.player_falls - f0, seq]
func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var stage: Node = load("res://scenes/stage6.tscn").instantiate()
	get_tree().root.add_child.call_deferred(stage)
	await wait(40)
	get_tree().current_scene = stage; RenderingServer.set_default_clear_color(Color(1, 0, 1))
	pl = get_tree().get_first_node_in_group("player"); maps = stage.get_node("Maps"); map = maps.get_node("MapLava"); fld = map.get_node("LavaField"); cam = pl.get_node("Camera2D")
	await maps.advance_to(map, [], true)
	var hp := pl.health
	await wait(150); await shot("start")
	print("ZONE ", map.zone_manager.current_zone_index(), " enemies ", get_tree().get_nodes_in_group("enemy").map(func(e): return [e.name, e.global_position, fld.is_lava(e.global_position, false)]))
	pl.health = 9999; await kill(); await wait(150); await shot("zone2")
	print("ZONE ", map.zone_manager.current_zone_index(), " enemies ", get_tree().get_nodes_in_group("enemy").map(func(e): return [e.name, e.global_position, fld.is_lava(e.global_position, false)]))
	await kill(); await wait(60)
	print("ZONE ", map.zone_manager.current_zone_index(), " limits ", pl.stage_limit_left, " ", pl.stage_limit_x, " cam ", cam.limit_left, " ", cam.limit_right)
	map.get_node("LavaWave").process_mode = Node.PROCESS_MODE_DISABLED
	for e in get_tree().get_nodes_in_group("enemy"): print("  far ", e.name, " ", e.global_position)
	print("BOT ", await bot(2600, fld.get_node("Big1")))
	await shot("big1"); pl.health = 9999
	var fly: Enemy = null
	for e in get_tree().get_nodes_in_group("enemy"):
		if fly == null or e.global_position.x > fly.global_position.x: fly = e
	pl.global_position = fly.global_position + Vector2(-60, 0); await wait(3)
	var mx := 0.0; fly.take_damage(5, Vector2.RIGHT, 900.0, true, "")
	for _i in 60:
		await wait(1)
		if is_instance_valid(fly): mx = maxf(mx, fly.global_position.x)
		if _i == 8: await shot("fly")
	print("FLY max x ", mx, " alive ", is_instance_valid(fly) and fly.health > 0)
	print("ZONE ", map.zone_manager.current_zone_index(), " enemies ", get_tree().get_nodes_in_group("enemy").map(func(e): return [e.name, e.global_position, fld.is_lava(e.global_position, false)]))
	await kill(); await wait(90)
	for e in ["MapExitMain", "MapExitSide"]: print("EXIT ", e, " ", map.get_node(e).is_available())
	for z in [["seam", 10000 + 912 * 3], ["seam2", 10000 + 640 * 3], ["mid", 10000 + 600 * 3]]:
		get_tree().paused = false; pl.global_position = fld.nearest(Vector2(z[1], 800), false, true); cam.reset_smoothing(); await wait(12); get_tree().paused = true; await shot(z[0]); get_tree().paused = false
	pl.global_position = Vector2(10000 + 1370 * 3, 800); await wait(30); await shot("gate")
	pl.global_position = Vector2(14560, 800); await wait(60); await shot("right")
	hold(pl.action_right, true); await wait(150); off(); print("MAIN -> ", maps.get_current_map().name)
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	get_tree().quit()
