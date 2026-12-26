# 뺀 검기(초승달) 백업 — 사용자 결정 12/27, 다른 곳에 다시 쓸 수 있음
게임 원본은 BSG `art_preview/vfx/ki_wave_loop`·`ki_wave_end`에도 그대로 있음. 모두 오른쪽 기준, 3배.

| 폴더 | 캔버스 / 바닥 기준점 | 장 | 앞면(기준점에서) |
|---|---|---|---|
| game/ki_wave_loop, _end | 64x48 / (36,46) | 루프 4장, 끝 3장, 50ms | +27px, 높이 약 46 |
| sketch_v1/ki_<종류>_<등급>_<속성>_loop, _end | 112x72 / (70,66) | 루프 4, 끝 3, 50ms | +27px, 높이 46 |
| sketch_v2/ki_..._birth, _loop, _end | 172x92 / (82,84) | 태어남 13(25ms), 루프 4, 끝 3(50ms) | +27px, 높이 68 |

- 이름: 종류 long·short·axe, 등급 n·r·l(노말·레어·레전드), 속성 none·ice·fire·lightning. 네 조합만 있음.
- 나머지 조합: `tools/wave_fx_v2.py`의 `ki(cls, tier, el, name, out)`(v1 크기는 `wave_fx_v1.py`). 둘 다 BSG `art_preview/vfx/tools/weapon_trail.py`를 import함.
- `_birth`는 투사체 속도 520px/s·출발 발 앞 20px(화면)에 맞춰 그려짐. 값이 다르면 다시 그릴 것.
- 색표 5칸(테두리·몸·중간·밝음·심): 속성 6은 weapon_trail.py `RAMPS`, 무속성 등급색은 wave_fx의 none0·none1·none2. 도끼는 돌 2색(#a08c78·#5a4a44) 추가.
