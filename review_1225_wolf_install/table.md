# 늑대 48차·용병 49차 설치 (2026-12-25)
| 늑대 스탯(wolf·wolf_pack 둘 다) | 전 | 후 | 까닭 |
|---|---|---|---|
| melee_hitbox offset / size | 104.5 / (161, 44) | 117 / (186, 44) | 타격 장 f06 주둥이 끝 = 발에서 210px |
| leap_hitbox offset / size | 없음(물기 판정을 씀) | 106 / (164, 44) | 착지 장 주둥이 끝 = 189px |
| wake_up_duration | 0.3 | 0.6 | 일어서기 7장 = 600ms |
| death_land_frame | 없음 | 7 | 몸이 닿는 장 |
| howl_fx_offset (wolf만) | (32, -54) | (25, -81) | 새 주둥이 자리 |

늑대 씬(피격 상자 190x97)과 용병 스탯은 그대로. 되돌리기 = `_wip/wolf_v5/tres_before/`, `_wip/merc_v5/tres_before/`.
왼쪽을 보는 화면만 확인. 늑대의 다운·일어서기와 오른쪽 화면은 게임에서 아직 안 봄.
