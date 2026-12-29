extends Node
## 입구 맵: 배경을 fr/ 장면으로 바꿔 찍음. -- <출력> <now|new> <x 비율>  15fps 150장, 원본 384x216
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); DirAccess.make_dir_recursive_absolute(a[0])
	var stage: Node = load("res://scenes/main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player")
	for h in p.find_children('*', 'Area2D', true, false):
		if String(h.name).to_lower().contains('hurt'): h.set_deferred('monitorable', false); h.set_deferred('monitoring', false); print('hurt off ', h.name)
	for _i in 230: await get_tree().process_frame
	var maps = stage.get_node("Maps"); var map = maps.get_node("MapCourtyard")
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var CH := []
	for i in 4: CH.append(ImageTexture.create_from_image(Image.load_from_file("C:/temp/yard/ch%d.png" % i)))
	var x: float = 5576.0; var bg: Sprite2D = map.get_node("CourtyardBg"); var T := []
	if a[1] == "new":
		for i in 150: T.append(ImageTexture.create_from_image(Image.load_from_file("C:/temp/yard/fr/%03d.png" % i)))
	print("bg ", bg.position, bg.scale, bg.centered, bg.texture.get_size())
	p.global_position = Vector2(x, 560)
	for _j in 420:
		p.health = 9999; p.global_position = Vector2(x, 560); await get_tree().process_frame
	for t in 600:
		if not is_instance_valid(p): break
		p.health = 9999; p.global_position = Vector2(x, 560)
		if a[1] == "new":
			bg.texture = T[t / 4]
			var cs = stage.get_node_or_null("Characters/BruteChandelier/Sprite")
			if cs != null and "texture" in cs: cs.texture = CH[(t / 8) % 4]
			for o in stage.find_children("BackgroundObjects*", "", true, false): o.visible = false
			for o in get_tree().root.find_children("BackgroundObjects*", "", true, false): o.visible = false
		if t % 4 == 0:
			await RenderingServer.frame_post_draw
			var im := get_viewport().get_texture().get_image()
			if t == 0: im.save_png(a[0] + "/big.png")
			im.resize(384, 216, Image.INTERPOLATE_NEAREST); im.save_png("%s/%03d.png" % [a[0], t / 4])
		await get_tree().process_frame
	print("enemies ", get_tree().get_nodes_in_group("enemy").size(), " chand ", stage.get_node_or_null("Characters/BruteChandelier/Sprite"))
	print("state ", p.state_machine.current_state.name)
	print("cam ", get_viewport().get_canvas_transform().origin)
	print("done"); get_tree().quit()
