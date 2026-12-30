shader_type canvas_item;
// 발판 밑선의 밝은 테두리와 일렁임. 1x1 그림을 (발판 + 둘레 8칸) 크기로 늘려 그린다
uniform sampler2D line : filter_nearest;
uniform sampler2D pal : filter_nearest;
uniform vec2 size = vec2(76.0, 47.0);      // 발판 그림 + 16
uniform int y0 = -8;                       // 그리는 칸의 첫 줄(테두리가 있는 높이만 그림)
uniform int sink = 0;
uniform int step16 = 0;                    // 0~15 되풀이
uniform float seed = 0.0;
float wave(float x, float p1, float p2, float s) {
	float a = TAU * float(step16) / 16.0;
	return sin(TAU * x / p1 + a + s) * 0.6 + sin(TAU * x / p2 + 2.0 * a + s * 2.3) * 0.5;
}
bool col(int x, int w, out int b) {        // 이 열에 아직 돌이 보이고 용암에 닿는가
	b = 0;
	if (x < 0 || x >= w) return false;
	vec4 q = texelFetch(line, ivec2(x, 0), 0);
	b = int(q.r * 255.0 + 0.5);
	return q.b > 0.5 && int(q.g * 255.0 + 0.5) + sink <= b;
}
void fragment() {
	ivec2 p = ivec2(floor(UV * size)) + ivec2(-8, y0); int w = int(size.x) - 16; int b; int c = -1;
	bool on = col(p.x, w, b);
	if (on && (p.y < b - 2 || p.y > b + 4)) discard;
	if (on) {
		float v = wave(float(p.x), 17.0, 29.0, seed);
		int up = clamp(int(round(0.9 + v * 1.1)), 0, 2);
		int d = p.y - b;
		if (d == -up) c = v > 0.15 ? 16 : 15;
		else if (d > -up && d < 2) c = 14;
		else if (d == 2) c = v > -0.3 ? 12 : 9;
		else {
			float z = wave(float(p.x + 7), 23.0, 37.0, seed + 1.0);
			if (d == 4 && z > 0.35) c = 14;
			if (d == 3 && z < -0.6) c = 8;
		}
	} else {
		for (int q = 1; q <= 3; q++) {         // 양끝을 감싸는 꼬리
			int e = q > 2 ? 1 : 0;
			if ((col(p.x + q, w, b) && p.y == b + e && c < 0) || (col(p.x - q, w, b) && p.y == b + e && c < 0)) c = q < 3 ? 15 : 13;
		}
	}
	COLOR = c < 0 ? vec4(0.0) : vec4(texelFetch(pal, ivec2(c, 0), 0).rgb, 1.0) * COLOR;
}
