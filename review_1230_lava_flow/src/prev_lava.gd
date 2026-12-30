extends Node
## -- <출력 폴더> <장면 lL|lR|b> <속도, 0=지금 그림> <장 수>  (사본에서만. 씬 파일은 안 고침)
const O := "C:/GameDev/BeltScrollGame-art-assets/review_1230_stage6_art/native/"
const T := "C:/temp/lavafx/tex/"
const SRC := "C:/GameDev/BeltScrollGame-art-assets/review_1230_lava_flow/src/"
const PLAT := [["big384_1", 0, 241], ["sink384_1", 283, 264], ["mid384_1", 366, 248], ["drift384_1", 552, 246], ["sink384_4", 716, 266]]
var a := OS.get_cmdline_user_args()
var foes: Array = []; var clock := 0.0; var on := false; var speed := 0.0
var mat: ShaderMaterial; var loops: Array = []; var bubs: Array = []; var lens: Image; var map: Node; var x0 := 0.0; var bridge := false
func img(p: String) -> Texture2D: return ImageTexture.create_from_image(Image.load_from_file(p))
func seq(n: String, k: int) -> Array: return range(k).map(func(i): return img("%s%s_%02d.png" % [T, n, i]))
func spr(tx: Texture2D, x: float, y: float, z: int) -> Sprite2D:
	var s := Sprite2D.new(); s.texture = tx; s.centered = false; s.scale = Vector2(3, 3); s.position = Vector2(x0 + x * 3, y * 3); s.z_index = z; map.add_child(s); return s
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"):
		if not n in foes: n.queue_free()
func lava(t: float) -> void:
	if speed <= 0.0: return
	mat.set_shader_parameter("clock", t)
	for q in loops: q[0].texture = q[1][int(t * 8.0 + q[2]) % 16]
	for b in bubs:   # [그림, 장들, 시작초, x, y] : 용암과 같은 속도로 떠내려가며 부풀고 터짐
		var k: float = (t - b[2]) * 9.0; b[0].visible = k >= 0 and k < 12
		if b[0].visible:
			b[0].texture = b[1][int(k)]
			var c := lens.get_pixel(0, clampi(b[4] - 213, 0, 115)); var ln := roundi(c.r * 255) * 256 + roundi(c.g * 255)
			b[0].position = Vector2(x0 + (b[3] - 12 - floorf((t - b[2]) * speed / 2000.0 * ln)) * 3, (b[4] - 15) * 3)
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0]); seed(7); speed = float(a[2]); bridge = a[1] == "b"
	var stage: Node = load("res://scenes/stage6.tscn").instantiate()
	map = stage.get_node("Maps/" + ("MapBridge" if bridge else "MapLava")); x0 = map.stage_min.x; var bg: Sprite2D = map.get_node("Bg"); var nm := "bridge" if bridge else "lava"
	bg.texture = img(O + nm + ".png")
	var floor_pts = map.get_node("FloorProfile").control_points.duplicate()
	if bridge:
		floor_pts.clear()
		for q in [[0, 194], [618, 194], [626, 201], [722, 203], [730, 221], [768, 237]]: floor_pts.append(Vector3(x0 + q[0] * 3, q[1] * 3, 246 * 3))
		map.stage_min.y = 194 * 3; map.stage_max.y = 246 * 3; map.camera_bottom = 329 * 3
	for z in map.get_node("ZoneManager").get_children():
		if "lock_x" in z: z.lock_x = map.stage_max.x
	map.get_node("FloorProfile").control_points = floor_pts
	for n in map.get_children():
		if n.name.begins_with("Vent") or n.name in ["LavaWave", "BridgeDebris"]: map.remove_child(n); n.free()
		elif n.name.begins_with("Tier"): n.control_points.assign(floor_pts)
	if stage.has_node("Characters/BridgePlank"): stage.get_node("Characters/BridgePlank").visible = false
	var back := Polygon2D.new(); back.color = Color8(18, 6, 10); back.z_index = -12
	back.polygon = PackedVector2Array([Vector2(x0, 0), Vector2(x0 + 2304, 0), Vector2(x0 + 2304, 990), Vector2(x0, 990)]); map.add_child(back)
	if speed > 0:
		mat = ShaderMaterial.new(); mat.shader = Shader.new(); mat.shader.code = FileAccess.get_file_as_string(SRC + "lava_flow.gdshader")
		for q in ["flow", "rows", "pal"]: mat.set_shader_parameter(q, img(T + q + ".png"))
		mat.set_shader_parameter("lava_mask", img(T + nm + "_mask.png")); mat.set_shader_parameter("speed", speed); lens = Image.load_from_file(T + "rows.png")
		if bridge: mat.set_shader_parameter("dim", 3); mat.set_shader_parameter("row0", 270)
		bg.material = mat
		var sh := seq("shore_" + nm, 16); loops.append([spr(sh[0], 0, 0, -9), sh, 0])
		if bridge: loops[0][0].modulate = Color(0.72, 0.62, 0.62)
	if not bridge:
		var bl := seq("bubble_l", 12); var bs := seq("bubble_s", 12)
		if speed > 0:
			for q in [[bl, 0.7, 262, 292], [bs, 2.6, 340, 246], [bs, 4.6, 232, 238], [bl, 6.4, 352, 300], [bs, 8.4, 300, 250], [bs, 1.6, 545, 240], [bl, 3.6, 548, 288], [bs, 5.6, 730, 243], [bl, 7.6, 712, 300], [bs, 9.2, 540, 250]]:
				var b := spr(q[0][0], 0, 0, -9); b.visible = false; bubs.append([b, q[0], q[1], q[2], q[3]])
		var i := 0
		for q in PLAT:
			spr(img(O + q[0] + ".png"), q[1], q[2], -9)
			if speed > 0: var r := seq("rim_" + q[0], 16); loops.append([spr(r[0], q[1] - 6, q[2] - 6, -9), r, i * 5])
			i += 1
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 60: await get_tree().process_frame
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var v: Array = {"b": [330, 225, [["skeleton", 420, 215], ["skeleton", 250, 238]]], "lL": [120, 268, [["skeleton", 200, 275], ["fire_spirit", 440, 268]]], "lR": [630, 268, [["skeleton", 440, 266], ["fire_spirit", 690, 268]]]}[a[1]]
	for f in v[2]:
		var e = load("res://actors/enemy/enemy_%s.tscn" % f[0]).instantiate(); var st := "res://actors/enemy/enemy_stats_%s.tres" % f[0]
		if ResourceLoader.exists(st): e.set("stats", load(st))
		foes.append(e); e.position = Vector2(x0 + f[1] * 3, f[2] * 3); stage.get_node("Characters").add_child(e)
	var cam: Camera2D = p.get_node("Camera2D"); var n := int(a[3])
	for i in 60 + n:
		p.health = 9999; p.global_position = Vector2(x0 + v[0] * 3, v[1] * 3)
		for k in foes.size():
			if is_instance_valid(foes[k]): foes[k].global_position = Vector2(x0 + v[2][k][1] * 3, v[2][k][2] * 3)
		if i == 50:
			for e in foes:
				if is_instance_valid(e): e.set_physics_process(false)
		lava(maxf(0, (i - 60) / 15.0)); cam.reset_smoothing(); await get_tree().process_frame
		if i >= 60:
			await RenderingServer.frame_post_draw
			get_viewport().get_texture().get_image().save_png("%s/%03d.png" % [a[0], i - 60])
	print("SHOT ok ", a[1], " ", speed, " cam ", get_viewport().get_canvas_transform().origin, " x0 ", x0); get_tree().quit()
