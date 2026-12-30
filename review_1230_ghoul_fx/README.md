# 구울·유령 새 몸 궤적 (QA 54 준비, 12/30, 생성 0, BSG 미설치)

모두 합성 화면이고 게임에서는 아직 안 돌렸다. 영상은 실제 속도 2번 → 4배 느리게 1번. 정지 화면 = `check.png`.

| 이름 | 볼 것 | 내용 |
|---|---|---|
| `ghoul_claw_se` (새것) | `ghoul_claw.mp4` 왼쪽 뼈색 / 오른쪽 오수색 | 손톱 자국 세 줄. 몸과 같은 8장, 판정 = f04 시작(0.57초). 자국 앞끝은 발에서 174px, 제안 판정 앞끝 165px |
| `ghoul_slam_se` (다시) | `ghoul_slam.mp4` 왼쪽 지금 / 오른쪽 새것 | 배가 닿는 0.55초에 오수가 튀고 퍼졌다 마름. 총괄 검수로 다시 그림: 낮고 둥근 물결 + 떨어지는 방울, 느린 화면은 `ghoul_slam_sheet.png`. 물결 앞끝 141px, 방울 156px(판정 앞끝 130px), 높이 21칸(어깨 22칸), 몸과 겹침 0. 수치는 `src/measure.py` |
| `wraith_claw_se` (다시 맞춤) | `wraith_claw.mp4` 왼쪽 옛것 / 오른쪽 다시 맞춤 | 모양은 같음. 13장으로 다시 나누고, 손이 1~2칸 더 나가는 장을 따라가게 함 |

- **할퀴기 = 뼈색 확정**(총괄 12/30, `sewage/`는 안 씀): 오수색은 독 공격처럼 보이고, 할퀴기에는 독이 없음. 박치기와 유령은 두 폴더가 같음(박치기는 공중 바람 줄 색만 다름).
- 유령 대조: 새 f07은 옛 f04와 화소까지 같음(다른 화소 0) → 판정 장의 궤적은 옛것 그대로. 예고도 27틱으로 같음.
- **박치기 궤적은 일부러 15장**: 새 몸의 엎드린 장이 260ms라 장을 맞추면 물보라가 멈춰 보임. 장 수가 다르면 게임이 궤적을 제 시계로 돌림(`SpriteAnimator.follow_body`). 12장이나 13장으로 바꾸지 말 것. 박치기 시간이 바뀌면 `SLAM`을 고쳐 다시 구울 것.
- 시간은 아트 확정값(12/30).

설치(QA 53 커밋 → 아트 몸 설치 뒤): `src/ghoul_v2_fx.py`를 `art_preview/vfx/tools/`에 복사 → `fx_install.py bone/ghoul_claw_se bone/ghoul_slam_se bone/wraith_claw_se` → gen → import 2번.
스탯: `attack_trail_animation = ghoul_claw_se`, `long_attack_trail_animation = ghoul_slam_se`, 유령은 이름 그대로.
