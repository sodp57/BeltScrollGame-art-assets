shader_type canvas_item;
// 흐르는 용암: 줄마다 한 바퀴 길이가 다른 결 셋을 정수 칸만큼 밀어 겹친다(흐린 번짐 없음)
uniform sampler2D flow : filter_nearest;
uniform sampler2D rows : filter_nearest;
uniform sampler2D pal : filter_nearest;
uniform sampler2D lava_mask : filter_nearest;
uniform float speed = 14.0;      // 맨 앞줄 껍질이 1초에 가는 칸(1칸 = 화면 3px)
uniform float clock = 0.0;
uniform int row0 = 213;          // 그림의 이 줄이 flow 첫 줄
uniform int dim = 0;             // 색을 이만큼 어둡게(다리 밑)
int at(int x, int r, int k, int len, int ch) {
	int u = (x - 384 + int(floor(clock * speed / 6000.0 * float(k * len)))) % len;
	if (u < 0) u += len;
	return int(texelFetch(flow, ivec2(u, r), 0)[ch] * 255.0 + 0.5);
}
void fragment() {
	ivec2 p = ivec2(floor(UV / TEXTURE_PIXEL_SIZE));
	vec4 mk = texelFetch(lava_mask, p, 0);
	if (mk.r > 0.5) {
		int r = clamp(p.y - row0, 0, 115);
		vec4 q = texelFetch(rows, ivec2(0, r), 0);
		int len = int(q.r * 255.0 + 0.5) * 256 + int(q.g * 255.0 + 0.5);
		float v = (float(at(p.x, r, 2, len, 0)) * 0.6 + float(at(p.x, r, 4, len, 1)) * 0.4) / 255.0;
		int c = at(p.x, r, 3, len, 2) / 12;
		int m = v < 0.27 ? 8 : v < 0.34 ? 9 : v < 0.41 ? 10 : v < 0.47 ? 12 : v < 0.61 ? 13 : v < 0.66 ? 14 : v < 0.72 ? 15 : 16;
		int d = int(mk.g * 255.0 + 0.5);     // 물가에서 몇 칸 아래인지
		if (d < 9 && m < 14) m -= d < 4 ? 3 : 1;
		if (c > 0) m = c;
		COLOR = vec4(texelFetch(pal, ivec2(max(m - dim, 0), 0), 0).rgb, 1.0);
	}
}
