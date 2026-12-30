extends Node
## 설치 확인(BSG 읽기만): 그림 = 파일인지, 기준점, 맞는 폭(가까이/바깥), 촬영. -- <출력> <맵>
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	seed(7); DirAccess.make_dir_recursive_absolute(a[0]); var sf: SpriteFrames = load("res://art_preview/vfx/vfx_frames.tres"); var bad := 0
	for i in sf.get_frame_count("vent_burst"):
		var x := sf.get_frame_texture("vent_burst", i).get_image(); x.convert(Image.FORMAT_RGBA8)
		var y := Image.load_from_file("C:/GameDev/BeltScrollGame-art-assets/review_1230_vent_pillar/game/a/vent_burst/f%02d.png" % i); y.convert(Image.FORMAT_RGBA8)
		if x.get_size() != y.get_size(): bad += 99999; continue
		for py in y.get_height(): for px in y.get_width():
			var c := x.get_pixel(px, py); var d := y.get_pixel(px, py)
			if c.a != d.a or (c.a > 0 and c != d): bad += 1
	print("RES 장 ", sf.get_frame_count("vent_burst"), " fps ", sf.get_animation_speed("vent_burst"), " 다른 화소 ", bad)
	var stage: Node = load("res://scenes/stage6.tscn").instantiate(); var map: Node = stage.get_node("Maps/" + a[1]); var v: Node2D = map.get_node("Vent1")
	if map.has_node("LavaWave"): var w: Node = map.get_node("LavaWave"); map.remove_child(w); w.free()
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 30: await get_tree().process_frame
	await maps.advance_to(map, [], true)
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED; v.active_zones = PackedInt32Array(); v.interval = 0.5
	var im := []                                            # 1) 촬영: 옆에 서 있음(원래 간격보다 짧게)
	for i in 150:
		p.health = 9999; p.global_position = v.global_position + Vector2(-140, 6); p.get_node("Camera2D").reset_smoothing(); await get_tree().process_frame
		await RenderingServer.frame_post_draw; im.append(get_viewport().get_texture().get_image())
	for i in im.size(): im[i].save_png("%s/%03d.png" % [a[0], i])
	print("SHOT 분출 ", v.erupts, " 그림 offset ", v._art.offset, " 자리 ", v._art.position, " 화면 ", v.get_global_transform_with_canvas().origin)
	for dx in [0, 30, 44, 52, 70, -44, -52]:                # 2) 맞는 폭
		var h0: int = v.hits; var e0: int = v.erupts
		for i in 240:
			p.health = 9999
			if v.hits == h0: p.global_position = v.global_position + Vector2(dx, 0)
			await get_tree().process_frame
			if v.erupts > e0 and v.phase == 0: break
		print("HIT 가운데에서 ", dx, "px: ", "맞음" if v.hits > h0 else "안 맞음")
		for i in 60: p.health = 9999; await get_tree().process_frame
	get_tree().quit()
