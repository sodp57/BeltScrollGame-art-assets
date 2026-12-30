# QA 52 준비: 분출구 연기 + 다리 밑 용암 (12/30, 생성 0, vent_burst는 QA 51에서 BSG 설치 끝)

## 1. 분출구 `vent_burst` 다시 그림 — `game/vfx/vent_burst/`
- 볼 것: `vent_compare.mp4`(왼쪽 지금 / 오른쪽 새것, 게임의 FloorVent로 촬영), `vent_compare.png`, `vent_frames.png`(위 지금 / 아래 새것, f07~f18)
- 바뀐 것: 납작한 회색 원 세 개 → 기둥이 내려앉은 자리를 따라 피는 뭉게구름이 올라가며 흩어짐. 끝에 공중에 뜨던 불꽃 조각 → 바닥 웅덩이와 함께 줄어듦.
- 그대로: 20장, 30fps, 48x120, 기준점 (24,112), f00~f06은 화소까지 같음. 기둥 높이는 f15까지 같음 → 판정·코드 고칠 것 없음. 반투명 0.
- 설치: `fx_install.py` → `gen_vfx_frames.py` → import 2번. 도구 `src/vent.py`.
  `tools/stage6_fx.py vent_burst`를 다시 돌리면 옛 그림으로 덮임.

## 2. 다리 밑 용암 — 새 파일 없음(재료와 스크립트가 이미 BSG `art_preview/maps/stage6/lava_flow/`에 있음)
- 볼 것: `bridge_lava.mp4`, `bridge_lava.png`. 게임용 `lava_flow.gd`를 사본의 MapBridge에 새 다리 그림과 함께 얹어 촬영. 오류 0.
- 하늘의 단색 바탕은 시험용.
- MapBridge의 `Bg` 바로 다음에 Node2D `LavaFlow`(스크립트 `lava_flow.gd`):
  `lava_mask = bridge_mask.png` · `shore_sheet = bridge_shore.png` · `shore_y = 300` · `row0 = 270` · `dim = 3` · `bubbles_per_10s = 0` · `speed`는 기본 20
- 거품을 끄는 이유: 보이는 용암이 몇 줄뿐이고, 거품 색에는 `dim`이 안 걸림.
- `Bg`는 새 `bridge.png` 768칸 한 장, 카메라 아래 끝 924(308칸)로 시험.

## 아트가 볼 것(새 다리 그림을 넣을 때)
- 비밀 판자 `Characters/BridgePlank`(900, 852)가 새 그림에서는 바닥 앞면 아래 허공에 뜬다. 바닥 앞 가장자리 ≈ 262칸(y 786).
- 같은 이유로 MapBridge `stage_max.y` 870과 바닥선(708~870)도 새 그림에 맞춰야 한다.

## 안 한 것
- 실제 배치에서의 확인과 프레임 시간. 새 연기는 설치 뒤 MapDen에서 확인(`installed_den.png`).
