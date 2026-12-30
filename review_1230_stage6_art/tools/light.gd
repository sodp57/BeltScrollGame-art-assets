extends Node2D
## 용암 맵(1536칸)과 옆 맵(굴)만 놓고 이음새·비침 확인. 자리·카메라 한계·줌은 게임 값과 같게.
const O := "C:/temp/s6art/out"
func spr(par: Node, p: String, pos: Vector2, z: int, flip := false) -> void:
	var s := Sprite2D.new(); s.texture = ImageTexture.create_from_image(Image.load_from_file(p)); s.centered = false; s.scale = Vector2(3, 3); s.position = pos; s.z_index = z; s.flip_h = flip; par.add_child(s)
func grab() -> Image:
	for _i in 2: await get_tree().process_frame
	await RenderingServer.frame_post_draw
	return get_viewport().get_texture().get_image()
func _ready() -> void:
	RenderingServer.set_default_clear_color(Color(1, 0, 1)); var lava := Node2D.new(); var den := Node2D.new(); add_child(lava); add_child(den)
	var back := Polygon2D.new(); back.color = Color8(18, 6, 10); back.z_index = -12; back.polygon = PackedVector2Array([Vector2(10000, 0), Vector2(14608, 0), Vector2(14608, 987), Vector2(10000, 987)]); lava.add_child(back)
	spr(lava, O + "/lava.png", Vector2(10000, 0), -10); spr(lava, O + "/lava.png", Vector2(12304, 0), -10, true); spr(den, O + "/den384.png", Vector2(15000, 0), -10)
	for q in JSON.parse_string(FileAccess.get_file_as_string(O + "2/plan.json")).order: spr(lava, O + "2/" + q[0] + ".png", Vector2(10000 + q[1] * 3, q[2] * 3), -9)
	spr(lava, "C:/temp/bsg_map/art_preview/hero_v2/combat_idle_se/f00.png", Vector2(12304 - 200 * 3 - 288, 838 - 444), 0)
	var cam := Camera2D.new(); add_child(cam); cam.make_current()
	# [이름, 카메라 x, 줌, 왼쪽 한계, 오른쪽 한계, 흔들림 px, 끌 옆 맵]
	for c in [["seam", 12304, .833333, 10000, 14608, 0, den], ["right", 14600, .833333, 10000, 14608, 0, den], ["right_shake", 14600, .833333, 10000, 14608, 60, den], ["den_shake", 15000, 1.0, 15000, 16152, -60, lava]]:
		cam.zoom = Vector2.ONE * c[2]; cam.limit_left = c[3]; cam.limit_right = c[4]; cam.limit_top = 0; cam.limit_bottom = 987 if c[2] < 1 else 648; cam.position = Vector2(c[1], 800); cam.offset = Vector2(c[5], 0); cam.reset_smoothing()
		if c[5] != 0: cam.limit_left -= 100; cam.limit_right += 100; cam.position.x = (c[4] - 691.2) if c[5] > 0 else (c[3] + 576.0)   # 흔들림이 한계를 넘는 최악의 경우
		c[6].visible = true; var a := await grab(); c[6].visible = false; var b := await grab(); var n := 0; var e := 0
		var da := a.get_data(); var db := b.get_data(); var ch := da.size() / (a.get_width() * a.get_height())
		for i in range(0, da.size(), ch * 3):
			if da[i] != db[i] or da[i + 1] != db[i + 1]: n += 1
			if da[i] > 240 and da[i + 1] < 10 and da[i + 2] > 240: e += 1
		a.save_png("C:/temp/s6art/shots/wide_%s.png" % c[0]); var inv := get_viewport().get_canvas_transform().affine_inverse()
		print("WIDE ", c[0], " size ", a.get_size(), " neighbour_diff ", n, " empty ", e, " view_x ", inv.origin.x, " ~ ", (inv * Vector2(a.get_width(), 0)).x)
	get_tree().quit()
