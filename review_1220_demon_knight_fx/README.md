# 데몬 나이트 새 몸 — 이펙트 다시 맞춤 (12/20)

몸 = boss_new / boss_tall_new(= 위 40px 덧댐, 픽셀 동일). 숫자는 192x160 그림 px, 발 (96,148) 기준.

| 항목 | 새 몸 실측 | 고친 것 |
|---|---|---|
| ① attack 가로 휘두르기 | f03 도끼날 몸 뒤 (77,96) → f04 타격 몸 앞 (141,111), 앞끝 발+54 | `boss_axe_se`(·`_tall`) 다시 구움: f03 뒤에서 짧은 시작 → f04(16F) 몸 앞을 가로지르는 초승달, 끝 = 도끼 앞 (152,112). 몸 앞쪽(x≥126) 몸 위 궤적은 지워 도끼날·손이 보이게. f05~ 비움. 레시피 tools/enemy_arc_trail.py |
| ② slam 충격 | f03 도끼날 바닥 면 x 131~150(중심 발+44, 앞끝 +54~56, 옛 앞끝 +70) | `slam_impact_offset` (62,-1 기본) → **(48,-1)** — 옛 관계(앞끝 −8) 그대로. 충격·바닥 데칼(decal_crack_hell)·지면파 모두 이 자리 |
| charge 몸 뒤 기운 | 몸 앞끝 발+36~43(옛 +55), 기운 앞끝 +53~57 | **dk_charge_aura**(같은 그림, 16px 뒤로, tools/dk_charge_aura.py) → `charge_aura_fx`. boss_charge_aura 원본 그대로 |
| ③ summon | 박힌 반짝이 지움 | 고칠 것 없음(기둥 이펙트만) |
| ④ ranged | 손바닥 (발+49,-43) | projectile_origin (46,-44) 이미 들어감 — cast_fx 그 자리, 고칠 것 없음 |
| ⑤ 퇴각 불탐 | 타이밍 같음 | 고칠 것 없음 |

- 스탯 두 파일(enemy_stats_boss·_abyss) 같은 값. 스테이지 6 2페이즈(각성 데몬) 덮어쓰기 (42,2)는 그대로.
- 게임 로그(ec_trail): boss·abyss 1페이즈 모두 궤적 장 = 몸 장.
- 파일: `game_attack_trail.png`(위 boss, 아래 abyss 1페이즈: 예고·타격·유지), `boss_axe_se_new_sheet.png` / `boss_axe_se_old_sheet_oldbody.png`, `game_slam_impact_before_after.png`, `game_charge_aura_before_after.png`, GIF 4개(30fps).
