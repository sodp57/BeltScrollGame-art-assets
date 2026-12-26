extends SceneTree
var WEAPONS := ["long_c1","short_a1","short_s1","axe_a1","axe_s1","long_s2"]
var PRESS := [0.05, 0.3, 0.53]     # 뜬 뒤 누르는 때(초). 마지막은 치기 전에 착지
var out := "C:/temp/jumpgame/shots"
var p
var dust := {}
func _initialize() -> void: _run.call_deferred()
func scan(tag: String) -> void:
	for n in p.get_parent().get_children():
		if n is AnimatedSprite2D and String(n.animation).begins_with("dust") and not dust.has(n.get_instance_id()):
			dust[n.get_instance_id()] = 1
			print("DUST ", tag, " ", n.animation, " state=", p.state_machine.current_state.name, " h=%.1f" % p.sprite.position.y, " node-foot=", n.global_position - p.global_position, " offset=", n.offset, " centered=", n.centered, " scale=", n.scale, " flip=", n.flip_h, " z=", n.z_index, " pz=", p.z_index)
func shot(name: String) -> void:
	var img := root.get_texture().get_image()
	var o: Vector2 = p.get_global_transform_with_canvas().origin * Vector2(img.get_size()) / root.get_visible_rect().size
	print("SHOT ", name, " ", int(round(o.x)), " ", int(round(o.y)))
	img.save_png(out + "/" + name + ".png")
func _run() -> void:
	DirAccess.make_dir_recursive_absolute(out)
	root.add_child(load("res://scenes/main.tscn").instantiate())
	for i in 400:
		if i > 20:
			for n in get_nodes_in_group("enemy"): n.queue_free()
		await process_frame
	for n in get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	p = get_first_node_in_group("player")
	for w in WEAPONS:
		p.equipped_weapon = null
		p.equip_weapon(load("res://items/weapons/arthur/%s.tres" % w))
		for side in [1, -1]:
			for pi in PRESS.size():
				p.global_position.x = 900.0
				p.facing = Vector2(side, 0)
				for i in 40: await process_frame
				p.facing = Vector2(side, 0)
				var tag := "%s_%s_p%d" % [w, "R" if side > 0 else "L", pi]
				p.state_machine.transition_to("Jump")
				var pressed := false
				var seen := {}
				for t in 70:
					var st = p.state_machine.current_state
					if st.name == "Jump" and not pressed and st.air_time() >= PRESS[pi]:
						pressed = true
						Input.action_press(p.action_attack)
					await process_frame
					await RenderingServer.frame_post_draw
					Input.action_release(p.action_attack)
					scan(tag)
					var tr = p.attack_trail
					var tv: bool = tr != null and tr.visible and tr.animation == &"gs_jump_slash_se"
					st = p.state_machine.current_state
					if st.name == "JumpAttack":
						print("TICK ", tag, " ", t, " body=", p.sprite.frame, " trail=", tr.frame if tv else -1, " dpos=", (tr.position - p.sprite.position) if tv else Vector2.ZERO, " h=%.1f" % p.sprite.position.y, " hit=", int(st.hit_done()), " n=", tr.sprite_frames.get_frame_count("gs_jump_slash_se") if tv else 0)
						var key := "b%d_t%d" % [p.sprite.frame, tr.frame if tv else -1]
						if not seen.has(key) and p.sprite.frame >= 2:
							seen[key] = true
							await shot("%s_%02d_%s" % [tag, t, key])
					elif st.name == "Jump" and w == "long_c1" and pi == 0: await shot("%s_%02d_jump%d" % [tag, t, p.sprite.frame])
					if pressed and st.name != "JumpAttack" and st.name != "Jump" and t > 20: break
				# 착지 뒤 먼지 한 장
				if w == "long_c1" and pi == 1: await shot("%s_99_after" % tag)
	# 공격 없는 점프 한 번(먼지 확인용)
	for side in [1, -1]:
		p.facing = Vector2(side, 0)
		for i in 60: await process_frame
		p.state_machine.transition_to("Jump")
		for t in 65:
			await process_frame
			await RenderingServer.frame_post_draw
			scan("plain%d" % side)
			if t % 2 == 0: await shot("plain_%s_%02d" % ["R" if side > 0 else "L", t])
	print("done")
	quit()
