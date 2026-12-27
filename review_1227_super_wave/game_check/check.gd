extends SceneTree
# usage: -s check.gd -- air|hit
var AIR := [["long_n_none","long_c1",1,"NONE"],["long_l_none","long_c1",4,"NONE"],["long_l_holy","long_c1",4,"HOLY"],["long_r_poison","long_a1",2,"POISON"],
 ["short_n_none","short_a1",1,"NONE"],["short_l_ice","short_a1",4,"ICE"],["short_r_blood","short_s1",2,"BLOOD"],
 ["axe_n_none","axe_a1",1,"NONE"],["axe_l_fire","axe_a1",4,"FIRE"],["axe_r_lightning","axe_s1",2,"LIGHTNING"],["bare","",0,""]]
var HIT := [["long_n_none","long_c1",1,"NONE"],["long_l_holy","long_c1",4,"HOLY"],["short_l_ice","short_a1",4,"ICE"],["axe_l_fire","axe_a1",4,"FIRE"],["bare","",0,""]]
var DIST := [60.0, 200.0, 350.0, 500.0]
var out := "C:/temp/sfgame/shots_"
var imgs := {}
func img_of(s: AnimatedSprite2D) -> Image:
	var t := s.sprite_frames.get_frame_texture(s.animation, s.frame)
	if t == null: return null
	if not imgs.has(t): imgs[t] = t.get_image()
	return imgs[t]
func alpha_at(s: AnimatedSprite2D, g: Vector2) -> bool:
	var im := img_of(s)
	if im == null: return false
	var q := s.get_global_transform().affine_inverse() * g - s.offset
	if s.centered: q += Vector2(im.get_size()) * 0.5
	if s.flip_h: q.x = im.get_width() - q.x
	var x := int(floor(q.x)); var y := int(floor(q.y))
	return x >= 0 and y >= 0 and x < im.get_width() and y < im.get_height() and im.get_pixel(x, y).a > 0.0
func cover(e: AnimatedSprite2D, layers: Array) -> float:
	var im := img_of(e)
	if im == null: return 0.0
	var n := 0; var c := 0; var tr := e.get_global_transform()
	for y in range(0, im.get_height(), 2):
		for x in range(0, im.get_width(), 2):
			if im.get_pixel(x, y).a <= 0.0: continue
			n += 1
			var q := Vector2(im.get_width() - x - 0.5 if e.flip_h else x + 0.5, y + 0.5) + e.offset
			if e.centered: q -= Vector2(im.get_size()) * 0.5
			var g := tr * q
			for l in layers:
				if alpha_at(l, g): c += 1; break
	return float(c) / maxf(n, 1)
func _initialize() -> void: _run.call_deferred()
func _run() -> void:
	var mode: String = OS.get_cmdline_user_args()[0]; out += mode
	DirAccess.make_dir_recursive_absolute(out)
	root.add_child(load("res://scenes/main.tscn").instantiate())
	for i in 400:
		if i > 20:
			for n in get_nodes_in_group("enemy"): n.queue_free()
		await process_frame
	for n in get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	var p = get_first_node_in_group("player")
	if mode in ["flat", "old"]: p.stats.super_finisher_wave = mode != "old"
	if mode == "flat":
		for n in root.find_children("*", "CanvasModulate", true, false) + root.find_children("*", "Light2D", true, false): n.visible = false
	var SW = load("res://actors/player/super_wave.gd"); var WF = load("res://systems/weapons/weapon_fx.gd")
	var jobs := []
	for c in (AIR if mode in ["air", "flat"] else HIT):
		if mode in ["one", "old"]:
			if c[0] in ["short_l_ice", "bare"]: continue
			for d in DIST: jobs.append([c, [d]])
		else: jobs.append([c, DIST if mode == "hit" else []])
	for jb in jobs:
		var c = jb[0]; var ds: Array = jb[1]
		if c[1] == "": p.unequip_weapon()
		else:
			p.equipped_weapon = null
			var w = load("res://items/weapons/arthur/%s.tres" % c[1]).duplicate()
			w.grade = c[2]; w.element = w.get_script().get_script_constant_map()["Element"][c[3]]
			p.equip_weapon(w)
		for side in ([1] if mode in ["one", "old"] else [1, -1]):
			p.global_position.x = 900.0 - side * 330.0; p.facing = Vector2(side, 0)
			for n in get_nodes_in_group("enemy"): n.queue_free()
			for i in 90: await process_frame
			p.facing = Vector2(side, 0)
			var es := []
			if not mode in ["air", "flat"]:
				for d in ds:
					var e = load("res://actors/enemy/enemy.tscn").instantiate(); p.get_parent().add_child(e); es.append(e)
				for i in 3: await process_frame
				for i in es.size():
					es[i].state_machine.frozen = true; es[i].health = 5000; es[i].global_position = p.global_position + Vector2(side * ds[i], 0)
				p.grant_invincibility(5.0)
			p.ki_gauge = p.stats.ki_gauge_max
			var foot: Vector2 = p.global_position
			p.state_machine.transition_to("SuperFinisher")
			for t in (75 if mode in ["air", "flat"] else 240):
				if mode in ["air", "flat"]:
					for n in get_nodes_in_group("enemy"): n.queue_free()
				await process_frame
				await RenderingServer.frame_post_draw
				var wv = null
				for ch in p.get_parent().get_children():
					if ch.get_script() == SW and not ch.is_queued_for_deletion(): wv = ch
				var act: bool = p.state_machine.current_state.name == "SuperFinisher"
				if wv == null and not act: continue
				var fx := []; var fr := []
				for ch in p.get_children():
					if ch is AnimatedSprite2D and ch.visible and (String(ch.name).begins_with("WeaponFx") or ch.name == "AttackTrail"): fx.append(["%s" % ch.animation, ch.frame, ch.z_index]); fr.append(ch)
				if wv != null:
					for ch in wv.get_children():
						if ch is AnimatedSprite2D and ch.visible:
							fx.append(["%s" % ch.animation, ch.frame, ch.z_index])
							if ch.z_index > 0: fr.append(ch)
				var boxes := []
				if wv != null:
					for b in wv._boxes:
						if is_instance_valid(b):
							var s = b.get_node("CollisionShape2D").shape.size
							boxes.append([snappedf((b.global_position.x - foot.x) * side - s.x / 2, .1), snappedf((b.global_position.x - foot.x) * side + s.x / 2, .1), b.get_node("Polygon2D").visible])
				var hp := []; var cv := []
				for e in es:
					hp.append(e.health if is_instance_valid(e) else -1)
					cv.append(snappedf(cover(e.sprite, fr), .001) if is_instance_valid(e) else 0.0)
				var body = p.sprite.frame if String(p.sprite.animation) == "super_finisher" else -1
				print("TICK ", JSON.stringify({"c": c[0] + ("-%d" % ds[0] if mode in ["one", "old"] else ""), "side": side, "t": t, "act": act, "st": p.state_machine.current_state._t if act else -1.0, "shown": WF.shown_time(p.sprite, &"super_finisher"), "wt": wv._t if wv != null else -1.0, "art": wv._art_t if wv != null else -1.0, "body": body, "fx": fx, "boxes": boxes, "hp": hp, "cv": cv, "ts": Engine.time_scale, "flash": p.sprite.modulate.to_html()}))
				if t in [4, 7, 10, 12, 14, 16, 18, 20, 23, 26, 30, 36]:
					var img := root.get_texture().get_image(); var k := Vector2(img.get_size()) / root.get_visible_rect().size
					var layers := []
					for s in fr:
						var g: Vector2 = s.get_global_transform_with_canvas().origin * k
						layers.append([String(s.animation), s.frame, g.x, g.y, s.offset.x, s.offset.y, s.flip_h, s.scale.x])
					var nm := "%s_%s_t%02d" % [c[0] + ("-%d" % ds[0] if mode in ["one", "old"] else ""), "R" if side > 0 else "L", t]
					print("SHOT ", JSON.stringify({"n": nm, "layers": layers, "k": k.x}))
					img.save_png(out + "/" + nm + ".png")
			for e in es:
				if is_instance_valid(e): e.queue_free()
	print("done"); quit()
