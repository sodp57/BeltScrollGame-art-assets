extends Node
## 사본: 막기 다섯 동작 × 무기 층. -- <출력>
var a := OS.get_cmdline_user_args()
func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(a[0])
	var bad := 0; var n := 0; var F: SpriteFrames = load("res://art_preview/hero_frames_nosword.tres"); var F2: SpriteFrames = load("res://art_preview/hero_frames.tres")
	var bg := ColorRect.new(); bg.color = Color(0.35, 0.43, 0.35); bg.size = Vector2(1152, 750); add_child(bg)
	var body := AnimatedSprite2D.new(); body.sprite_frames = F; body.scale = Vector2(3, 3); body.position = Vector2(300, 330); body.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; add_child(body)
	var lay = load("res://systems/weapons/weapon_layer.gd").new(); lay.body = body; lay.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; body.add_child(lay)
	var W := Array(DirAccess.get_directories_at("res://art_preview/weapons")).filter(func(w): return FileAccess.file_exists("res://art_preview/weapons/%s/layer.json" % w))
	for an in ["guard_raise", "guard", "guard_light", "guard_heavy", "guard_lower"]:
		var ms := 0.0
		for i in F.get_frame_count(an): ms += F.get_frame_duration(an, i) / F.get_animation_speed(an) * 1000.0
		print("ANIM ", an, " ", F.get_frame_count(an), " ", ms, "ms loop=", F.get_animation_loop(an), " same_count=", F2.get_frame_count(an) == F.get_frame_count(an))
	for w in W:
		if not lay.set_weapon_dir("res://art_preview/weapons/" + w): bad += 1; continue
		for an in ["guard_raise", "guard", "guard_light", "guard_heavy", "guard_lower"]:
			for i in F.get_frame_count(an):
				body.animation = an; body.frame = i; body.pause(); lay._sync(); n += 1
				if lay.texture == null: bad += 1; print("NOLAYER ", w, an, i); continue
				# 무기 층 + 맨손 몸 = 합쳐 그린 그림(긴 검 c1)
				if w == "long_c1":
					var b: Image = F.get_frame_texture(an, i).get_image(); b.convert(Image.FORMAT_RGBA8); var l: Image = lay.texture.get_image(); b.blend_rect(l, Rect2i(0, 0, 192, 160), Vector2i.ZERO)
					var c: Image = F2.get_frame_texture(an, i).get_image(); c.convert(Image.FORMAT_RGBA8); var d := 0
					for y in 160:
						for x in 192:
							var p := b.get_pixel(x, y); var q := c.get_pixel(x, y)
							if (p.a > 0) != (q.a > 0) or (p.a > 0 and absf(p.r - q.r) + absf(p.g - q.g) + absf(p.b - q.b) > 0.01): d += 1
					if d > 0: print("DIFF ", an, i, " ", d)
				if w in ["long_a2", "axe_c3", "short_d1"] and i == 0:
					body.flip_h = w == "axe_c3"; lay._sync(); await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().get_region(Rect2i(40, 90, 540, 480)).save_png("%s/%s_%s.png" % [a[0], w, an]); body.flip_h = false
	print("RESULT weapons ", W.size(), " frames ", n, " bad ", bad); get_tree().quit()
