extends Node
## -- <출력> <yard|entrance> <x>  : 반복이 돌아가는 순간 + 적과의 앞뒤
var a := OS.get_cmdline_user_args()
var clean := true
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	if clean:
		for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func shot() -> Image:
	for _i in 2: await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var im := get_viewport().get_texture().get_image(); im.convert(Image.FORMAT_RGB8); return im
func empty(sp: AnimatedSprite2D, f: int) -> bool:
	var t: AtlasTexture = sp.sprite_frames.get_frame_texture(sp.animation, f)
	var im := t.atlas.get_image(); var r := t.region
	for y in int(r.size.y):
		for x in int(r.size.x):
			if im.get_pixel(int(r.position.x) + x, int(r.position.y) + y).a > 0: return false
	return true
func leafpos(sp: AnimatedSprite2D) -> Vector2:
	var t: AtlasTexture = sp.sprite_frames.get_frame_texture(sp.animation, sp.frame)
	return sp.global_position + (t.margin.position + t.region.size / 2 - t.get_size() / 2) * 3.0
func _ready() -> void:
	process_mode = PROCESS_MODE_ALWAYS
	DirAccess.make_dir_recursive_absolute(a[0])
	var yard: bool = a[1] == "yard"
	var stage: Node = load("res://scenes/main.tscn" if yard else "res://scenes/stage2.tscn").instantiate()
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var bo = stage.bg_objects
	for _i in 230: await get_tree().process_frame
	if yard:
		var maps = stage.get_node("Maps"); var map = maps.get_node("MapCourtyard")
		if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	else: stage.get_node("Maps/MapEntrance/ZoneManager").process_mode = Node.PROCESS_MODE_DISABLED
	var pos := Vector2(float(a[2]), 560.0 if yard else 522.0)
	for _j in 300:
		p.health = 9999; p.global_position = pos; await get_tree().process_frame
	var L: Array = bo._entries.filter(func(e): return e.has("sprite") and String(e["obj"].animation).begins_with("leaf_")).map(func(e): return e["sprite"])
	print("LEAF n=", L.size(), " visible=", L.filter(func(s): return s.is_visible_in_tree()).size())
	var prev := L.map(func(s): return s.frame); var wraps := {}; var bad := 0; var skip := 0
	for t in (0 if a.size() > 3 else 1500):
		p.health = 9999; p.global_position = pos; await get_tree().process_frame
		for i in L.size():
			var f: int = L[i].frame
			if f == prev[i]: continue
			var last: int = L[i].sprite_frames.get_frame_count(L[i].animation) - 1
			if f < prev[i]:
				wraps[i] = wraps.get(i, 0) + 1
				if prev[i] != last or f != 0 or not empty(L[i], last) or not empty(L[i], 0): bad += 1; print("WRAPBAD leaf ", i, " ", prev[i], "/", last, "->", f)
			elif f != prev[i] + 1: skip += 1
			prev[i] = f
	print("WRAP leaves=", wraps.size(), "/", L.size(), " count=", wraps.values(), " bad=", bad, " skipped_frames=", skip)
	clean = false
	var names := ["enemy", "enemy_brute", "enemy_skeleton", "goliath"]; var done := 0
	for t in 2400:
		if done >= names.size(): break
		p.health = 9999; p.global_position = pos; await get_tree().process_frame
		if t % 90 != 0: continue
		var xf := get_viewport().get_canvas_transform(); var pick = null
		for s in L:
			if empty(s, s.frame): continue
			var q: Vector2 = xf * leafpos(s)
			if q.x > 150 and q.x < 1000 and q.y > 60 and q.y < 560 and absf(q.x - (xf * pos).x) > 150: pick = s; break
		if pick == null: continue
		var e = load("res://actors/enemy/%s.tscn" % names[done]).instantiate(); var lp := leafpos(pick)
		p.get_parent().add_child(e); e.global_position = lp + Vector2(0, 90)
		get_tree().paused = true
		var e1 := await shot(); pick.visible = false; var e0 := await shot()
		e.visible = false; var n0 := await shot(); pick.visible = true; var n1 := await shot(); e.visible = true
		var leaf := 0; var cov := 0; var front := 0; var c: Vector2 = xf * lp + Vector2(0, n1.get_height() - 648)
		for y in range(int(c.y) - 30, int(c.y) + 30):
			for x in range(int(c.x) - 30, int(c.x) + 30):
				if n1.get_pixel(x, y) == n0.get_pixel(x, y): continue
				leaf += 1
				if e0.get_pixel(x, y) != n0.get_pixel(x, y):
					cov += 1
					if e1.get_pixel(x, y) != e0.get_pixel(x, y): front += 1
		print("ORDER ", names[done], " ", pick.animation, " y=", lp.y, " leaf_px=", leaf, " under_enemy=", cov, " drawn_over_enemy=", front)
		var r := Rect2i(int(c.x) - 120, int(c.y) - 120, 240, 240)
		n1.get_region(r).save_png("%s/%d_leaf.png" % [a[0], done]); e1.get_region(r).save_png("%s/%d_enemy.png" % [a[0], done])
		if done == 0: n1.save_png(a[0] + "/full.png")
		get_tree().paused = false; e.queue_free(); done += 1
	print("done"); get_tree().quit()
