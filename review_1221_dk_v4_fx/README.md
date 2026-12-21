# 데몬 나이트 v4 — 이펙트 (12/21, 20차)

몸 = boss_v4_baked / boss_tall_v4_baked(= 위 40px 덧댐, 픽셀 같음), 192x160 발 (96,148). 날 끝 좌표 = `art_preview/weapons_enemy/dk_axe/blade_tips.json`.

| | 표(날 끝) | 이펙트 |
|---|---|---|
| attack 내려 베기 | f02 (98,23) → f03 (134,27) → **f04 (163,110)** → f05 (165,138) | `boss_axe_se(_tall)`: f03 짧은 시작 · f04(16F) 머리 위 → 앞 위 → 날 끝 초승달 · f05 날 따라 내려가는 꼬리. 손 앞(x≥140) 몸 위 궤적 지움. 레시피 enemy_arc_trail.py |
| attack_heavy 양손 내려찍기 | f03 정점 (136,25) → f04 (157,128) → **f05·f06 바닥 (168~169,149)** | `boss_axe_heavy_se(_tall)`: f03 시작 · f04(14F) 세로 초승달 · f05 바닥으로 들어가는 끝 + **날 박힌 자리 (166,149)부터 패인 자국·식어 가는 금·불티·먼지 f05~f08**(작게, slam과 다르게). tools/dk_heavy_fx.py |
| slam | 날 끝 바닥 (158,149) = 발 +62 | 스탯 slam_impact_offset (48,-1) → **(54,0)**(날 끝 −8, 전과 같은 관계) |
| heavy 데칼 | 박힌 자리 발 +70 | heavy_decal_offset 225 → **210**(월드 px) |
| charge | 아트가 뒤로 끌리는 도끼로 고치는 중 | **표 오면** 몸 뒤 바닥 끌림 불티·긁힘 꼬리 |

- 게임 로그(ec_trail): attack·heavy 궤적 장 = 몸 장(heavy T0B0…T8B8). 보스가 화면 왼쪽 끝에서 베어 호 앞부분이 화면 밖으로 잘림(그림 문제 아님).
- 파일: 시트 2개, `game_attack_heavy_slam.png`(위 공격 · 가운데 내려찍기 f031~f051 · 아래 강타), GIF 3개.
