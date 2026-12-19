# 새 산적 게임 교체 (12/20)

- `art_preview/bandit_frames.tres` = 4차 새 산적(같은 캐릭터 290cb830 v3, 타격 장 +19px). 옛 것은 `art_preview/enemy_v2/_wip/bandit_old/bandit_frames_old.tres`(그림 `enemy_v2/bandit/` 그대로 있음).
- 씬 `actors/enemy/enemy.tscn`·스탯 `enemy_stats.tres`는 안 바꿈(애니 이름 같음, attack_windup 0.567·attack_lunge 36 그대로).
- 영상 = 진짜 적 씬(enemy.tscn)을 스테이지 1 맵에 두고 30fps(enemy_check):
  - `stage1_bandit_attack_30fps.gif` 주인공 가만히 — 산적 공격 2번(예고 25F → 휘두름 → 타격 맞음)
  - `stage1_bandit_fight_30fps.gif` 주인공 공격 — 산적 피격·사망
  - `stage1_tell_vs_hit.png` 예고(주먹 앞) | 타격(칼이 주인공에 닿고 맞음 불꽃)
- 남은 일: 빨간 베기 궤적은 옛 산적용(bandit_slash_se) → 이펙트에 다시 굽기 요청. 판정 상자(melee_hitbox 94.5/141 = 칼끝까지 약 55 그림 px)는 새 칼끝(발에서 74 그림 px)보다 짧음 → 개발에 알림.
