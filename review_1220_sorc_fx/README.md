# 흑주술사 새 몸 — 시전 이펙트·구슬 위치 (12/20)

새 몸(warlock_new) ranged 예고 장 f01~f03의 구슬 심 중심 = 발 기준 **(61.6, -118.5)** (Pillow, 256x208, 발 (128,197)).
스탯 `projectile_origin`이 옛 자리 (70,-126)라 시전 고리(sorc_cast_charge)와 발사 지점이 구슬보다 앞 8·위 6 px(게임 24·18 px) 어긋남.

**고침**: `actors/enemy/enemy_stats_warlock.tres` projectile_origin = **(62, -120)** (아트 요청 값). 이펙트 그림은 그대로.

- `cast_old_vs_new.png` — 위 옛 값 / 아래 새 값, f009~f017(30fps, 2배). f017 어두운 시전 고리가 옛 값은 왼쪽 위로 떠 있고 새 값은 구슬에 겹침.
- `game_ranged_old_30fps.gif` / `game_ranged_new_30fps.gif` — enemy_check, 원거리만(ranged_attack_chance 1.0 사본).
