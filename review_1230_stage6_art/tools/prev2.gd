extends Node
## -- <case> : 6스테이지 새 그림 미리보기(씬 파일은 안 고침)
const O := "C:/temp/s6art/out/"
var a := OS.get_cmdline_user_args()
var foes: Array = []
func tex(n: String) -> Texture2D: return ImageTexture.create_from_image(Image.load_from_file(O + n + ".png"))
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"):
		if not n in foes: n.queue_free()
func _ready() -> void:
	var c: String = a[0]
	var stage: Node = load("res://scenes/stage6.tscn").instantiate()
	var mname: String = {"b": "MapBridge", "d": "MapDen", "l": "MapLava"}[c[0]]
	var map = stage.get_node("Maps/" + mname); var x0: float = map.stage_min.x; var bg: Sprite2D = map.get_node("Bg")
	bg.texture = tex({"b": "bridge", "d": "den384", "l": "lava"}[c[0]] if c != "d12" else "den461")
	var floor_pts = map.get_node("FloorProfile").control_points.duplicate()
	if c[0] == "b":
		floor_pts.clear()
		for q in [[0, 194], [618, 194], [626, 201], [722, 203], [730, 221], [768, 237]]: floor_pts.append(Vector3(x0 + q[0] * 3, q[1] * 3, 246 * 3))
		map.stage_min.y = 194 * 3; map.stage_max.y = 246 * 3; map.camera_bottom = (288 if c.begins_with("bcut") else 329) * 3
	if c == "d12":
		floor_pts.clear()
		for q in [[0, 170], [461, 170]]: floor_pts.append(Vector3(x0 + q[0] * 3, q[1] * 3, 252 * 3))
		map.stage_min.y = 170 * 3; map.stage_max = Vector2(x0 + 461 * 3, 252 * 3); map.camera_bottom = 259 * 3; map.camera_zoom = 0.833333
	if c.begins_with("bmid"): map.camera_bottom = 308 * 3
	for z in map.get_node("ZoneManager").get_children():
		if "lock_x" in z: z.lock_x = map.stage_max.x
	map.get_node("FloorProfile").control_points = floor_pts
	for n in map.get_children():
		if n.name.begins_with("Vent") or n.name in ["LavaWave", "BridgeDebris"]: map.remove_child(n); n.free()
		elif n.name.begins_with("Tier"): n.control_points.assign(floor_pts)
	if stage.has_node("Characters/BridgePlank"): stage.get_node("Characters/BridgePlank").visible = false
	var back := Polygon2D.new(); back.color = Color8(18, 6, 10); back.z_index = -12
	back.polygon = PackedVector2Array([Vector2(x0, 0), Vector2(x0 + 2304, 0), Vector2(x0 + 2304, 990), Vector2(x0, 990)]); map.add_child(back)
	if c[0] == "l":
		for q in [["big384_1", 0, 241], ["sink384_1", 283, 264], ["mid384_1", 366, 248], ["drift384_1", 552, 246], ["sink384_4", 716, 266]]:
			var s := Sprite2D.new(); s.texture = tex(q[0]); s.centered = false; s.scale = Vector2(3, 3); s.position = Vector2(x0 + q[1] * 3, q[2] * 3); s.z_index = -9; s.add_to_group("plat"); map.add_child(s)
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	RenderingServer.set_default_clear_color(Color(1, 0, 1))
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 60: await get_tree().process_frame
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var set_: Dictionary = {"bfullL": [150, 225, [["skeleton", 230, 210], ["skeleton", 275, 236]]], "bfullR": [560, 225, [["elite_knight", 640, 222], ["skeleton", 480, 238]]],
		"bcutL": [150, 225, [["skeleton", 230, 210], ["skeleton", 275, 236]]], "bcutR": [560, 225, [["elite_knight", 640, 222], ["skeleton", 480, 238]]],
		"bmidL": [150, 225, [["skeleton", 230, 210], ["skeleton", 275, 236]]], "bmidR": [560, 225, [["elite_knight", 640, 222], ["skeleton", 480, 238]]], "lE": [384, 268, []], "bcutDoor": [712, 208, []], "d10": [130, 180, [["hell_hound", 250, 178]]], "d12": [150, 215, [["hell_hound", 300, 215]]],
		"lL": [120, 268, [["skeleton", 200, 275], ["fire_spirit", 440, 268]]], "lR": [630, 268, [["skeleton", 440, 266], ["fire_spirit", 690, 268]]]}
	for cc in a:
		c = cc
		for s in get_tree().get_nodes_in_group("plat"): s.visible = c != "lE"
		for e in foes: e.queue_free()
		foes = []
		var v: Array = set_[c]
		for f in v[2]:
			var e = load("res://actors/enemy/enemy_%s.tscn" % f[0]).instantiate(); var st := "res://actors/enemy/enemy_stats_%s.tres" % f[0]
			if ResourceLoader.exists(st): e.set("stats", load(st))
			foes.append(e); e.position = Vector2(x0 + f[1] * 3, f[2] * 3); stage.get_node("Characters").add_child(e)
		var cam: Camera2D = p.get_node("Camera2D")
		for i in 100:
			p.health = 9999; p.global_position = Vector2(x0 + v[0] * 3, v[1] * 3)
			for k in foes.size(): foes[k].global_position = Vector2(x0 + v[2][k][1] * 3, v[2][k][2] * 3)
			if i == 60:
				for e in foes: e.process_mode = Node.PROCESS_MODE_DISABLED
			cam.reset_smoothing(); await get_tree().process_frame
		await RenderingServer.frame_post_draw
		var im := get_viewport().get_texture().get_image(); var bad := 0
		for y in range(104, im.get_height(), 2):
			for x in range(0, im.get_width(), 2):
				var q := im.get_pixel(x, y)
				if q.r > .8 and q.b > .8 and q.g < .2: bad += 1
		im.save_png("C:/temp/s6art/shots/%s.png" % c)
		print("SHOT ", c, " ", im.get_size(), " zoom ", cam.zoom.x, " limits ", cam.limit_left, " ", cam.limit_right, " ", cam.limit_top, " ", cam.limit_bottom, " empty ", bad, " player ", p.global_position)
	get_tree().quit()
