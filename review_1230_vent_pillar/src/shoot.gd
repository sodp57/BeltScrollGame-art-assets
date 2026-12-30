extends Node
## 실제 맵의 실제 FloorVent로 [지금/A/B]를 차례로 촬영(BSG 읽기만). -- <출력> <MapLava|MapDen>
const R := "C:/GameDev/BeltScrollGame-art-assets/review_1230_vent_pillar/game/"
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	seed(7); var stage: Node = load("res://scenes/stage6.tscn").instantiate(); var map: Node = stage.get_node("Maps/" + a[1]); var v: Node2D = map.get_node("Vent1")
	for q in ["LavaWave", "Vent2"]:
		if map.has_node(q): var n: Node = map.get_node(q); map.remove_child(n); n.free()
	v.interval = 0.4; v.first_delay = 0.3; v.active_zones = PackedInt32Array()
	var sf: SpriteFrames = v.sprite_frames.duplicate()
	for q in ["a", "b"]:
		var nm: String = "vent_burst_" + q; sf.add_animation(nm); sf.set_animation_speed(nm, 30); sf.set_animation_loop(nm, false)
		for i in 20: sf.add_frame(nm, ImageTexture.create_from_image(Image.load_from_file(R + "%s/vent_burst/f%02d.png" % [q, i])))
	v.sprite_frames = sf
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 30: await get_tree().process_frame
	await maps.advance_to(map, [], true)
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	for q in ["now", "a", "b"]:
		v.erupt_animation = &"vent_burst" if q == "now" else StringName("vent_burst_" + q)
		DirAccess.make_dir_recursive_absolute(a[0] + "/" + q); var e0: int = v.erupts; var k := -1; var pre := []
		for i in 400:
			p.health = 9999; p.global_position = v.global_position + Vector2(-140, 6); p.get_node("Camera2D").reset_smoothing()
			v._art.position.y = 36 if q != "now" and v.erupts > e0 else 0      # 새 그림은 기준점 등록 전이라 여기서 맞춤(124-112칸)
			await get_tree().process_frame
			if k < 0 and v.erupts > e0: k = 0
			await RenderingServer.frame_post_draw; var im := get_viewport().get_texture().get_image()
			if k < 0:
				pre.append(im)
				if pre.size() > 16: pre.pop_front()
				continue
			if k == 0:
				for j in pre.size(): pre[j].save_png("%s/%s/%02d.png" % [a[0], q, j])
			im.save_png("%s/%s/%02d.png" % [a[0], q, pre.size() + k]); k += 1
			if k > 25: break
		print("SHOT ", q, " ", k, " 분출구 ", v.get_global_transform_with_canvas().origin, " 배율 ", v.get_global_transform_with_canvas().get_scale().x, " 맞음 ", v.hits)
	get_tree().quit()
