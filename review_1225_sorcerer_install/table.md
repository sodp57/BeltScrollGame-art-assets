# 흑주술사 새 몸 설치 (44차 4번)

적용: `enemy_v2/sorcerer_v5/` 78장, `sorcerer_frames.tres`, `boss_b.tscn`, `enemy_stats_boss_b.tres`. 옛 판 = `_wip/sorcerer_v5/tres_before/`.

| 동작 | 장별 ms | 합 |
|---|---|---|
| idle | 167 167 167 167 167 167 | 1002 |
| move | 150 150 150 150 150 150 150 150 150 150 150 150 | 1800 |
| attack | 60 83 140 200 120 40 40 90 177 110 120 170 | 1350 |
| ranged_attack | 90 110 200 200 84 90 180 130 130 136 | 1350 |
| summon | 70 70 80 120 100 80 60 60 | 640 |
| hurt | 60 90 110 115 | 375 |
| launched | 60 90 120 90 | 360 |
| knockdown | 150 90 400 | 640 |
| wake_up | 120 110 100 90 90 | 510 |
| dead | 60 90 120 90 150 90 160 500 90 90 90 90 90 100 | 1810 |

| 스탯 | 전 | 후 | 근거 |
|---|---|---|---|
| projectile_origin | (34,-50) | (60,-56) | 발사 손끝 x+65, y-62~-51 |
| idle_fx_offset | (20,-44) | (27,-59) | 대기 손끝 x+32, y-67~-44 |
| wake_up_duration | 0.3 | 0.51 | 일어서기 5장 합 510ms |
| death_fx_time | 0.27 | 1.11 | 흩어짐 8번 장 약 0.24초 전 |
| death_land_frame | -1 | 4 | 무릎이 닿는 장 |
| boss_b.tscn anim_overrides RangedAttack | attack(부모 씬 값) | ranged_attack | 원거리 때 베기 그림이 나오던 것 |

박자: 베기 타격 683ms, 원거리 발사 684ms(attack_windup 0.683), 소환 340ms(minion_cast_time 0.34).
판정(melee_hitbox) 값은 안 바꿈. 베기 타격 장의 몸 앞끝 x+73(원본 px, 화면 x3.25 = 237px).

게임 확인: 좌우·근접·피격·무릎·일어서기·사망 끝 장까지, 스크립트 오류 0, 두 번째 import 오류 0. launched(뜸)는 이 시험에서 안 나와 게임에서 못 봄.

남은 것: 원거리 준비 중 구체(cast_fx)가 손보다 약 47px(원본) 앞에 뜬다. 준비 때 손은 x+13, 발사 때는 x+65라 한 자리로 못 맞춘다. 이펙트 세션에 몸을 따라가는 것(ranged_body_fx)을 요청.
