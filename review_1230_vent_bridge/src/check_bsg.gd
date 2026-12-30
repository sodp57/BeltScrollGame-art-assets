extends Node
## 설치 확인(BSG, 읽기만): 불러온 그림 = 파일인지 + MapDen의 실제 분출구 촬영. -- <출력>
var a := OS.get_cmdline_user_args()
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0])
	var sf: SpriteFrames = load("res://art_preview/vfx/vfx_frames.tres"); var bad := 0
	for i in sf.get_frame_count("vent_burst"):
		var x := sf.get_frame_texture("vent_burst", i).get_image(); x.convert(Image.FORMAT_RGBA8)
		var y := Image.load_from_file("C:/GameDev/BeltScrollGame-art-assets/review_1230_vent_bridge/game/vfx/vent_burst/f%02d.png" % i); y.convert(Image.FORMAT_RGBA8)
		for py in 120: for px in 48:
			var c := x.get_pixel(px, py); var d := y.get_pixel(px, py)
			if c.a != d.a or (c.a > 0 and c != d): bad += 1
	print("RES 장 ", sf.get_frame_count("vent_burst"), " fps ", sf.get_animation_speed("vent_burst"), " 다른 화소 ", bad)
	var stage: Node = load("res://scenes/stage6.tscn").instantiate(); var map: Node = stage.get_node("Maps/MapDen"); var v: Node2D = map.get_node("Vent1")
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 30: await get_tree().process_frame
	await maps.advance_to(map, [], true)
	var e0: int = v.erupts; var k := -1
	for i in 400:
		p.health = 9999; p.global_position = v.global_position + Vector2(-170, 10)
		await get_tree().process_frame
		if k < 0 and v.erupts > e0: k = 0
		if k >= 0:
			await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%02d.png" % [a[0], k]); k += 1
			if k > 21: break
	print("SHOT ", k, " erupts ", v.erupts, " phase ", v.phase, " 분출구 화면 위치 ", v.get_global_transform_with_canvas().origin); get_tree().quit()
