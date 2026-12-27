extends SceneTree
func _init():
	var D="res://art_preview/weapon_fx/"; var J=JSON.parse_string(FileAccess.get_file_as_string(D+"weapon_fx_anchors.json")); var P=JSON.parse_string(FileAccess.get_file_as_string(D+"weapon_fx_palettes.json"))["swap"]
	var n=0; var bad=[]; var grays={}
	for k in P["fire"]: grays[k]=1
	for f in DirAccess.get_files_at(D):
		if not (f.begins_with("sf") and f.ends_with(".tres")): continue
		n+=1; var a=f.get_basename(); var sf:SpriteFrames=load(D+f)
		if sf==null or not sf.has_animation(a): bad.append(a); continue
		var tot=0.0
		for i in sf.get_frame_count(a):
			tot+=sf.get_frame_duration(a,i)/20.0; var t=sf.get_frame_texture(a,i)
			if t==null or t.get_width()!=int(J[a][0]) or t.get_height()!=int(J[a][1]): bad.append(a+str(i))
		var want=0.5 if a.begins_with("sfswing") else 0.58
		if absf(tot-want)>0.0001: bad.append([a,tot])
	print("sf tres ",n," 이상 ",bad)
	var v:SpriteFrames=load("res://art_preview/vfx/vfx_frames.tres"); var s=[]
	for i in v.get_frame_count("hero_super_finisher_se"): s.append(v.get_frame_duration("hero_super_finisher_se",i))
	print(s)
	var b:SpriteFrames=load("res://art_preview/hero_frames_nosword.tres"); s=[]
	for i in b.get_frame_count("super_finisher"): s.append(b.get_frame_duration("super_finisher",i))
	print("몸 ",s," ",b.get_animation_speed("super_finisher"))
	quit()
