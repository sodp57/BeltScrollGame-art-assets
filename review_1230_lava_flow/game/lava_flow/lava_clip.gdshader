shader_type canvas_item;
// 발판 그림에 붙임: 용암 높이(line)보다 아래는 안 그린다. sink = 가라앉은 칸 수
uniform sampler2D line : filter_nearest;   // 열마다 R = 용암 높이, G = 그림 맨 위, B = 용암에 닿는 열
uniform int sink = 0;
void fragment() {
	ivec2 p = ivec2(floor(UV / TEXTURE_PIXEL_SIZE));
	if (p.y + sink > int(texelFetch(line, ivec2(p.x, 0), 0).r * 255.0 + 0.5)) COLOR.a = 0.0;
}
