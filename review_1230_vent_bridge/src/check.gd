extends Node
## 사본에서만. -- <출력> <장 수> bridge|vent|ventold
const R := "C:/GameDev/BeltScrollGame-art-assets/"
var a := OS.get_cmdline_user_args(); var br := false
func img(p: String) -> Texture2D: return ImageTexture.create_from_image(Image.load_from_file(p))
func _process(_d: float) -> void:
	for n in get_tree().get_nodes_in_group("story_ui"):
		if n is CanvasItem: n.visible = false
	for n in get_tree().get_nodes_in_group("enemy"): n.queue_free()
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0]); seed(7); br = a[2] == "bridge"
	var stage: Node = load("res://scenes/stage6.tscn").instantiate()
	var map: Node = stage.get_node("Maps/MapBridge" if br else "Maps/MapLava"); var x0: float = map.stage_min.x; var bg: Sprite2D = map.get_node("Bg")
	bg.texture = img(R + "review_1230_stage6_art/native/%s.png" % ("bridge" if br else "lava"))
	for z in map.get_node("ZoneManager").get_children():
		if "lock_x" in z: z.lock_x = map.stage_max.x
	var back := Polygon2D.new(); back.color = Color8(38, 14, 18); back.z_index = -12
	back.polygon = PackedVector2Array([Vector2(x0, 0), Vector2(x0 + 2304, 0), Vector2(x0 + 2304, 990), Vector2(x0, 990)]); map.add_child(back)
	var vent: Node2D = null
	if br: map.camera_bottom = 924
	else:
		for n in map.get_children():
			if n.name == "LavaWave" or n.name == "Vent2": map.remove_child(n); n.free()
			elif n.name == "Vent1": vent = n
		vent.position = Vector2(x0 + 400 * 3, 268 * 3); vent.interval = 0.6; vent.warn_time = 0.4; vent.first_delay = 0.2; vent.damage = 0; vent.launch_height = 0
		vent.active_zones = PackedInt32Array(); vent.radius = 1.0
		if a[2] == "vent":
			var sf: SpriteFrames = vent.sprite_frames.duplicate(); sf.clear("vent_burst")
			for i in 20: sf.add_frame("vent_burst", img(R + "review_1230_vent_bridge/game/vfx/vent_burst/f%02d.png" % i))
			vent.sprite_frames = sf
	var lf := Node2D.new(); lf.name = "LavaFlow"; lf.set_script(load("res://art_preview/maps/stage6/lava_flow/lava_flow.gd")); lf._rng.seed = 3
	if br:
		lf.lava_mask = load("res://art_preview/maps/stage6/lava_flow/bridge_mask.png"); lf.shore_sheet = load("res://art_preview/maps/stage6/lava_flow/bridge_shore.png")
		lf.shore_y = 300; lf.row0 = 270; lf.dim = 3; lf.bubbles_per_10s = 0.0
	bg.add_sibling(lf)
	get_tree().root.add_child.call_deferred(stage)
	for _i in 30: await get_tree().process_frame
	get_tree().current_scene = stage
	var p: Node2D = get_tree().get_first_node_in_group("player"); var maps = stage.get_node("Maps")
	for _i in 60: await get_tree().process_frame
	map.zone_manager.process_mode = Node.PROCESS_MODE_DISABLED
	if maps.get_current_map() != map: await maps.advance_to(map, [], true)
	var cam: Camera2D = p.get_node("Camera2D"); var n := int(a[1])
	for i in 60 + n:
		p.health = 9999
		if br: p.global_position = Vector2(x0 + (330 + clampf((i - 60) * 0.5, 0, 100)) * 3, 262 * 3)
		else: p.global_position = Vector2(x0 + 345 * 3, 268 * 3)
		cam.reset_smoothing(); await get_tree().process_frame
		if i >= 60: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%03d.png" % [a[0], i - 60])
	print("SHOT ok ", lf._shores.size(), " ", lf._phase); get_tree().quit()
