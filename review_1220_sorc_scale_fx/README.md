# 흑주술사 0.75배 — 시전 고리·구슬 이펙트 크기 맞춤 (12/20)

몸이 0.75배(warlock_small)가 되어 손 위 구슬 지름 28 → 20px(그림 px)인데, 이펙트는 원래 크기 그대로였음.
원본은 흑주술사 보스(boss_b)·리치도 같이 쓰므로 그대로 두고, **흑주술사 전용 0.75배 판 6개**를 새로 만듦
(`art_preview/vfx/tools/sorc_small_fx.py` — 아트 몸 축소와 같은 방식: 기준점 중심 면적 축소 + 원래 팔레트, 보라 외곽선 1px 다시 그림).

| 이름 | 원본 | 높이(그림 px) |
|---|---|---|
| sorc_cast_charge_s | sorc_cast_charge | 22~28 → 18~22 (구슬 20) |
| sorc_orb_projectile_s | sorc_orb_projectile | 20~23 → 15~17 |
| sorc_orb_s_hit / _wall / _floor / _fizzle | sorc_orb_* | 0.75배 |

- 연결: `enemy_stats_warlock.tres` cast_fx·projectile_animation·impact_fx_prefix(= sorc_orb_s) 세 줄. 위치는 projectile_origin (46,-90)(개발 값) 그대로.
- `fx_orig_vs_small_x3.png` — 원본 | 작은 판(가장 큰 장 + 2장 뒤).
- `game_before_after.png` — 위 2줄 옛 이펙트 / 아래 2줄 작은 판, f014~f028(enemy_check 30fps, 원거리만). f022 시전 고리가 구슬 크기로, f028 투사체가 작아짐.
- `game_ranged_before_30fps.gif` / `game_ranged_after_30fps.gif`.
