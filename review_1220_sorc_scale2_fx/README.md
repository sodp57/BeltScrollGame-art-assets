# 흑주술사 0.65배 — 시전 고리·구슬 이펙트 다시 (12/20 2차)

_s 판 6개를 **원본에서 바로 0.65배**로 다시 만듦(0.75 판을 또 줄이지 않음). 도구 `art_preview/vfx/tools/sorc_small_fx.py` S = 0.65. 이름·연결은 그대로.
- 몸 구슬(warlock_small ranged f02) 16x18px, 중심 발 기준 (38.8,-77) — projectile_origin (39,-78)(개발 값)과 맞음.
- sorc_cast_charge_s 높이 15~18px(0.75 판 18~22), sorc_orb_projectile_s 14~16px.
- `fx_100_075_065_x3.png` — 원본 | 0.75 | 0.65(가장 큰 장). `game_cast_065.png` — 게임 f009~f022(2배, 시전 고리가 구슬에 겹침). `game_ranged_065_30fps.gif`.
