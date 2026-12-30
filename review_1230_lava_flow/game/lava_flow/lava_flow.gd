extends Node2D
## 흐르는 용암(12/30, 6스테이지). 맵(StageMap) 밑, Bg 바로 다음에 둔다 → 맵이 꺼지면 같이 멈춘다.
## 하는 일: Bg 그림의 용암 부분을 흐르게 함 · 물가 일렁임 · 가끔 거품 · 발판 밑선 테두리.
## 발판: Sprite2D를 그룹 "lava_platform"에 넣기만 하면 그림의 밑선을 읽어 테두리를 붙인다(그림이 바뀌어도 그대로).
##  - 떠내려가는 바위: 그림을 옆으로 옮기면 테두리도 따라간다.
##  - 가라앉는 돌: 그림을 아래로 내리면 테두리는 용암 높이에 남고, 용암 밑으로 들어간 부분은 안 그려진다.
##    (처음 붙을 때의 높이 = 떠 있는 높이. 내려간 채 시작하면 그림에 meta "lava_rest_y" = 떠 있을 때 그림 위 끝의 부모 안 y)
##    LavaFooting이 region_rect로 아래를 잘라도 된다(용암 선보다 늘 아래를 자르므로 결과가 같다)
## 그림에 다른 material이 이미 있으면 덮지 않는다(잘라 내기만 빠지고 테두리는 나옴).

const DIR := "res://art_preview/maps/stage6/lava_flow/"
const LAP := 6000.0          # 맨 앞줄 칸 수(2000) × 껍질 3바퀴
const PLATFORM_GROUP := &"lava_platform"
const PAD := 8
const CLIP := preload("lava_clip.gdshader")
const RIM := preload("lava_rim.gdshader")
const FLOW := preload("lava_flow.gdshader")
const PAL := preload("pal.png")
const ROWS := preload("rows.png")
const ROWS_WIDE := preload("rows_wide.png")   # 768칸보다 넓은 맵: 원근을 약하게(양 끝 껍질이 눕지 않게)

## 맨 앞줄 껍질이 1초에 가는 칸(1칸 = 3px). B안 = 20, 0이면 멈춤.
@export var speed := 20.0
## 10초에 거품 몇 개(화면 안에서만). 0이면 없음.
@export var bubbles_per_10s := 5.0
@export var rim_enabled := true
@export var shore_enabled := true
@export_group("그림")
@export var bg_path: NodePath = ^"../Bg"
## 맵이 넓어 배경을 이어 붙였으면 나머지 판들(flip_h 거울판 가능). 1536칸 한 장짜리 그림이면 비워 둔다.
## 폭은 판들에서 저절로 잰다. 홀수 번째 768칸은 물가가 거울로 뒤집힌 것으로 보고, 흐름 방향은 그대로 둔다.
@export var more_bg_paths: Array[NodePath] = []
@export var lava_mask: Texture2D = preload("lava_mask.png")
## 물가 장(16장, 아래로 이어 붙임)과 그 첫 줄의 그림 y.
@export var shore_sheet: Texture2D = preload("lava_shore.png")
@export var shore_y := 214
## 배경 그림의 이 줄 = 흐름 재료 첫 줄(다리 밑 = 270).
@export var row0 := 213
## 색을 몇 단계 어둡게(다리 밑 = 3).
@export var dim := 0

var _mats: Array[ShaderMaterial] = []
var _width := 768
var _bg: Sprite2D
var _shores: Array[Sprite2D] = []
var _step := -1
var _mask: Image
var _rows: Image
var _phase := 0.0
var _t := 0.0
var _scan := 0.0
var _next_bubble := 1.0
var _rims: Array[Dictionary] = []
var _bubbles: Array[Dictionary] = []
var _white: ImageTexture
var _rng := RandomNumberGenerator.new()     # 게임 난수를 건드리지 않게 따로
static var _lines := {}                     # 그림 → [밑선 그림] (같은 그림은 한 번만 읽음)


func _ready() -> void:
	_bg = get_node_or_null(bg_path) as Sprite2D
	if _bg == null:
		push_warning("LavaFlow: Bg를 못 찾음 " + str(bg_path))
		set_process(false)
		return
	_mask = lava_mask.get_image()
	var one := Image.create(1, 1, false, Image.FORMAT_RGBA8)
	one.fill(Color.WHITE)
	_white = ImageTexture.create_from_image(one)
	z_index = _bg.z_index
	position = _bg.position
	scale = _bg.scale
	var bgs: Array[Sprite2D] = [_bg]
	for q in more_bg_paths:
		var s := get_node_or_null(q) as Sprite2D
		if s != null:
			bgs.append(s)
	_width = 0
	for s in bgs:
		_width = maxi(_width, _cell_x(s) + int(s.get_rect().size.x))
	var wide := _width > 900
	var rows: Texture2D = ROWS_WIDE if wide else ROWS
	_rows = rows.get_image()
	for s in bgs:
		var m := ShaderMaterial.new()
		m.shader = FLOW
		m.set_shader_parameter("flow", preload("flow_wide.png") if wide else preload("flow.png"))
		m.set_shader_parameter("rows", rows)
		m.set_shader_parameter("pal", PAL)
		m.set_shader_parameter("lava_mask", lava_mask)
		m.set_shader_parameter("row0", row0)
		m.set_shader_parameter("dim", dim)
		m.set_shader_parameter("x0", _cell_x(s))
		m.set_shader_parameter("center", _width / 2)
		m.set_shader_parameter("flipped", s.flip_h)
		s.material = m
		_mats.append(m)
	if shore_enabled and shore_sheet != null:
		var tw := int(shore_sheet.get_width())
		for n in ceili(float(_width) / tw):
			var h := _make(shore_sheet, 1, 16)
			h.position = Vector2(n * tw, shore_y)
			h.flip_h = n % 2 == 1
			if dim > 0:
				h.modulate = Color(0.72, 0.62, 0.62)
			_shores.append(h)
	_attach_all.call_deferred()


func _cell_x(s: Sprite2D) -> int:
	return roundi((s.global_position.x + s.get_rect().position.x * s.global_scale.x - _bg.global_position.x) / _bg.global_scale.x)


## 물가 가림판에서 이 칸이 물가 몇 칸 아래인지(홀수 번째 판은 거울)
func _depth(x: int, y: int) -> int:
	var mw := _mask.get_width()
	var mx := x % mw
	return _mask.get_pixel(mw - 1 - mx if (x / mw) % 2 == 1 else mx, y).g8


func _make(tex: Texture2D, h: int, v: int) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = tex
	s.centered = false
	s.hframes = h
	s.vframes = v
	add_child(s)
	return s


func _process(delta: float) -> void:
	_t += delta
	_phase = fposmod(_phase + delta * speed / LAP, 1.0)
	for m in _mats:
		m.set_shader_parameter("phase", _phase)
	var k := int(_t * 8.0) % 16
	if k != _step:
		for s in _shores:
			s.frame = 15 - k if s.flip_h else k       # 거울판은 거꾸로 돌려야 물결이 같은 쪽으로 간다
	_scan += delta
	if _scan >= 0.5:
		_scan = 0.0
		_attach_all()
	_update_rims(k)
	_step = k
	_update_bubbles(delta)


# ---- 발판 ----

func _attach_all() -> void:
	if not rim_enabled or not is_inside_tree():
		return
	for n in get_tree().get_nodes_in_group(PLATFORM_GROUP):
		if n is Sprite2D and get_parent().is_ancestor_of(n) and not n.has_meta(&"lava_rim"):
			attach(n)


## 발판 하나에 테두리를 붙인다(그룹에 넣으면 저절로 불린다).
func attach(stone: Sprite2D) -> void:
	if stone.texture == null:
		return
	stone.set_meta(&"lava_rim", true)
	var line := _line_of(stone.texture)
	if stone.material == null:
		var cl := ShaderMaterial.new()
		cl.shader = CLIP
		cl.set_shader_parameter("line", line)
		stone.material = cl
	var m := ShaderMaterial.new()
	m.shader = RIM
	var sz := stone.texture.get_size()
	m.set_shader_parameter("line", line)
	m.set_shader_parameter("pal", PAL)
	# 테두리가 나오는 높이만 그린다
	var li := line.get_image()
	var lo := 999
	var hi := 0
	for x in li.get_width():
		var c := li.get_pixel(x, 0)
		if c.b8 > 0:
			lo = mini(lo, c.r8)
			hi = maxi(hi, c.r8)
	lo -= 3
	var box := Vector2(sz.x + PAD * 2, hi + 6 - lo)
	m.set_shader_parameter("size", box)
	m.set_shader_parameter("y0", lo)
	m.set_shader_parameter("seed", fmod(stone.global_position.x * 0.37, TAU))
	var r := Sprite2D.new()
	r.name = "LavaRim"
	r.texture = _white
	r.centered = false
	r.scale = box
	r.material = m
	stone.add_child(r)
	if stone.flip_h:       # 뒤집은 그림은 테두리도 뒤집는다
		r.flip_h = true
	_rims.append({"stone": stone, "rim": r, "mat": m, "off": int(_rims.size() * 5), "sink": -1,
		"rest": float(stone.get_meta(&"lava_rest_y", _top_of(stone))), "at": Vector2(-PAD, lo)})


## 부모(발판 노드) 안에서 그림 위 끝 y. 가라앉은 깊이는 이것으로만 잰다 → 발판 노드째 떠내려가도, region으로 아래를 잘라도, 가운데 정렬이어도 같다.
static func _top_of(s: Sprite2D) -> float:
	return s.position.y + s.get_rect().position.y * s.scale.y


func _update_rims(k: int) -> void:
	for i in range(_rims.size() - 1, -1, -1):
		var e := _rims[i]
		if not is_instance_valid(e.stone):
			_rims.remove_at(i)
			continue
		var stone: Sprite2D = e.stone
		var sink := maxi(0, roundi((_top_of(stone) - float(e.rest)) / maxf(absf(stone.scale.y), 0.01)))
		(e.rim as Sprite2D).position = stone.get_rect().position + e.at - Vector2(0, sink)
		if k != _step:
			var f := (k + int(e.off)) % 16
			e.mat.set_shader_parameter("step16", 15 - f if stone.flip_h else f)
		if sink != int(e.sink):
			e.sink = sink
			e.mat.set_shader_parameter("sink", sink)
			if stone.material is ShaderMaterial and (stone.material as ShaderMaterial).shader == CLIP:
				(stone.material as ShaderMaterial).set_shader_parameter("sink", sink)


## 열마다 용암 높이를 정한다: 그림 밑선을 부드럽게 이어 들쭉날쭉한 끝은 용암 밑에 묻는다.
static func _line_of(tex: Texture2D) -> ImageTexture:
	if _lines.has(tex):
		return _lines[tex]
	var img := tex.get_image()
	if img.is_compressed():
		img.decompress()
	var w := img.get_width()
	var h := img.get_height()
	var bot := PackedInt32Array()
	var top := PackedInt32Array()
	var low := 0
	for x in w:
		var b := -1
		for y in range(h - 1, -1, -1):
			if img.get_pixel(x, y).a > 0.5:
				b = y
				break
		var t := 255
		if b >= 0:
			for y in h:
				if img.get_pixel(x, y).a > 0.5:
					t = y
					break
		bot.append(b)
		top.append(t)
		low = maxi(low, b)
	var reach := roundi(h * 0.75)       # 맨 아래에서 이만큼 안쪽까지 용암에 닿은 것으로 봄(비스듬한 옆면까지)
	var out := Image.create(w, 1, false, Image.FORMAT_RGB8)
	for x in w:
		var ok := bot[x] >= low - reach
		var v := bot[x]
		if ok:
			var sum := 0
			var n := 0
			for j in range(maxi(0, x - 5), mini(w, x + 6)):
				if bot[j] >= low - reach:
					sum += bot[j]
					n += 1
			v = mini(bot[x], roundi(float(sum) / n))
		out.set_pixel(x, 0, Color8(maxi(v, 0), top[x], 255 if ok else 0))
	var it := ImageTexture.create_from_image(out)
	_lines[tex] = it
	return it


# ---- 거품 ----

func _update_bubbles(delta: float) -> void:
	for i in range(_bubbles.size() - 1, -1, -1):
		var b := _bubbles[i]
		b.t += delta
		var f := int(b.t * 9.0)
		if f >= 12:
			b.s.queue_free()
			_bubbles.remove_at(i)
			continue
		b.s.frame = f
		b.s.position.x = b.x - 12 - floorf(b.t * speed / 2000.0 * b.len)
	if bubbles_per_10s <= 0.0:
		return
	_next_bubble -= delta
	if _next_bubble > 0.0 or _bubbles.size() >= 2:
		return
	_next_bubble = 10.0 / bubbles_per_10s * _rng.randf_range(0.6, 1.4)
	var inv := get_global_transform_with_canvas().affine_inverse()
	var view := inv * Rect2(Vector2.ZERO, get_viewport_rect().size)
	for _try in 10:
		var x := int(_rng.randf_range(view.position.x + 10, view.end.x - 10))
		var y := int(_rng.randf_range(maxf(view.position.y, row0), minf(view.end.y, _mask.get_height()) - 4))
		if x < 8 or x >= _width - 8 or y < 0 or y >= _mask.get_height():
			continue
		if _depth(x, y) < 12 or _under_platform(to_global(Vector2(x, y))):
			continue
		var c := _rows.get_pixel(0, clampi(y - row0, 0, _rows.get_height() - 1))
		var s := _make(preload("bubble_l.png") if y - row0 > 55 else preload("bubble_s.png"), 12, 1)
		s.position = Vector2(x - 12, y - 15)
		_bubbles.append({"s": s, "t": 0.0, "x": x, "len": c.r8 * 256 + c.g8})
		return


func _under_platform(at: Vector2) -> bool:
	for e in _rims:
		if is_instance_valid(e.stone) and (e.stone as Sprite2D).get_rect().grow(8).has_point((e.stone as Sprite2D).to_local(at)):
			return true
	return false
