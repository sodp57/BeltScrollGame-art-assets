extends Node
## 설치된 보호막을 게임의 플레이어 위에 겹쳐 확인. -- <출력>
var a := OS.get_cmdline_user_args(); var foot := Vector2(10400, 840)
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0]); seed(7)
	var stage: Node = load("res://scenes/stage6.tscn").instantiate(); get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps"); var map = maps.get_node("MapLava")
	for _i in 60: await get_tree().process_frame
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	for _i in 40: p.health = 9999; p.global_position = foot; await get_tree().process_frame
	var k := 0
	for q in [["save_form", 7, false], ["save_loop", 3, false], ["save_pop", 3, false], ["save_loop", 9, true]]:
		p.sprite.flip_h = q[2]; var L: Array = []
		for s in ["_back", "_front", "motes", "rise"]:
			var fx := ImpactFx.make(StringName(q[0] + s) if s.begins_with("_") else &"save_motes" if s == "motes" else &"lava_rise", q[2] and s != "rise")
			if fx == null: print("없음 ", q[0], s); continue
			fx.frame = q[1]; fx.pause(); p.get_parent().add_child(fx); L.append(fx)
			fx.z_index = p.z_index + (0 if s == "_back" else 1); fx.global_position = foot + (Vector2(-36 if q[2] else 36, -105) if s == "motes" else Vector2.ZERO)
			if s == "_back": p.get_parent().move_child(fx, p.get_index()); fx.global_position.y -= 0.5
			if s == "motes" and q[0] != "save_loop": fx.visible = false
			if s == "rise": fx.visible = q[0] == "save_form"
		for _i in 3: p.global_position = foot; p.sprite.flip_h = q[2]; await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%d.png" % [a[0], k]); k += 1
		for fx in L: fx.queue_free()
	print("SHOT ok ", k); get_tree().quit()
