# 심연(마지막 보스) 이펙트 강화 시안 (12/30, 생성 0)

사용자: "최종보스이기 때문에 이펙트들이 하나하나 강력해야 해. 압도적인 느낌이 들도록."
시안이라 게임에 설치하지 않았고, 게임 화면에서 확인하지 않음(합성만). 영상은 실제 속도 2번 → 4배 느리게.

## 1차: 2페이즈 빈칸 다섯 + 각성
| 영상 | 이펙트(`fx/`) | 넣을 칸 | 모양 |
|---|---|---|---|
| `awaken.mp4` | `demon_awaken_burst` | `phase2_fx`(지금 이름 그대로) | 0.45초 빨아들임 → 하얀 폭발 → 불 고리와 불기둥이 화면 끝까지 → 금과 재 |
| `summon.mp4` | `demon_summon_body` + `demon_summon_impact` | `summon_body_fx`, `summon_impact_fx` | 양옆 불벽 + 발밑에서 퍼지는 불 고리와 금 |
| `cast.mp4` | `demon_cast` | `ranged_body_fx` | 도끼날에 불씨가 모여 커짐 → 0.70초에 앞으로 터짐 |
| `charge_stop.mp4` | `demon_charge_stop` | `charge_stop_fx` | 발이 바닥을 긁고 앞으로 불물결이 밀려 나감 |
| `knock.mp4` | `demon_knock` | `down_fx` | 무릎이 닿으며 금이 가고 양옆으로 낮은 불 |

- 판정이 있는 것은 없음(빈칸 다섯과 각성은 모두 장식). 소환의 실제 공격은 기둥이고 2차에서 함.
- 하얀 큰 면은 0.1초(각성·소환 충격·급정거 첫 두 장). 각성·소환 충격·급정거·넘어짐은 몸 뒤에 그려 몸을 가리지 않음.
- 설치할 때 `phase2_overrides`에 더할 값: 위 이름들, `summon_impact_time` 0.34(1페이즈 값 0.94가 그대로 쓰이면 늦음), `summon_impact_offset` (0,0). 원거리 발사 시각은 지금 0.70초라 바꿀 것 없음.
- `demon_cast`를 넣으면 지금 기 모으기(`boss_bolt_charge`)는 코드가 끔.
- 급정거 영상의 몸은 대기 그림으로 대신했음.

## 2차: 2페이즈 공격(12/30)
원거리와 돌진 멈춤은 1차 검수대로 다시 그림(1차의 `demon_cast`·`demon_charge_stop`을 바꿈).
| 영상 | 이펙트(`fx/`) | 넣을 칸(`phase2_overrides`) | 모양 |
|---|---|---|---|
| `cast.mp4` | `demon_cast` | `ranged_body_fx` | 불덩이 1.7배, 불씨가 멀리서 감겨 들고 발밑이 붉게 갈라짐. 쏘는 순간 앞뒤로 터짐 |
| `cast.mp4` | `demon_bolt` | `projectile_animation` | 발사 직전 불덩이와 같은 크기의 탄 |
| `bolt_hits.mp4` | `demon_bolt_hit`·`_floor`·`_wall`·`_fizzle` | `impact_fx_prefix` = `demon_bolt` | 맞음·바닥·벽·사라짐 |
| `charge_stop.mp4` | `demon_charge_stop` | `charge_stop_fx` | 등 뒤 불이 앞으로 쏠려 몸을 넘어 치솟음, 앞 불물결은 높이로 키움(앞으로 98px, 1차와 비슷) |
| `attack.mp4` | `demon_awake_axe_se` | 지금 이름 | 하얀 심지 → 용암 두 갈래 → 금 |
| `slam.mp4` | `demon_axe_impact` + `demon_awake_slam_se` | `slam_fx_layers` = `["demon_axe_impact:floor"]`, 궤적은 지금 이름 | 몸 뒤 = 불 고리·용암 벽·금, 몸 앞 = 낮은 불 |
| `charge.mp4` | `demon_charge_fire` + `fire_track` | `charge_aura_fx`, `charge_dust_fx` | 불 앞머리 + 두꺼운 꼬리, 지나간 자리의 불 |
| `pillar.mp4`, `pillar_line.mp4`(한 줄 셋) | `demon_pillar` + `demon_pillar_front` | 뒤 겹 = 새 칸 필요(to_dev 요청), 앞 겹 = `summon_pillar_fx` | 굵은 용암 기둥은 캐릭터 뒤, 발밑 낮은 불과 파편만 앞 → 플레이어 상체가 늘 보임 |

확인할 것(설치 때 게임에서):
- `slam_fx`로 넣으면 몸을 가림(앞에 그려짐) → 꼭 `slam_fx_layers`의 `:floor`로.
- 돌진의 판정 앞끝은 발에서 37px인데 몸 그림의 도끼가 이미 54px까지 나감. 불 앞머리는 도끼 끝(54px)에 맞춤 → 판정보다 17px 앞.
- 뒤 겹을 넣는 칸이 생기기 전에는 기둥을 설치하지 말 것(`summon_pillar_fx`에 `demon_pillar`를 넣으면 플레이어를 가림).
- 기둥 예고(`boss_pillar_warning`, 바꾸지 않음)는 캐릭터·불보다 앞에 그려져 합성에서 지금과 같은 크기로 보임. 다만 한 줄 소환에서 옆 기둥이 먼저 솟으면 그 불빛과 겹쳐 지금보다 덜 또렷함.
- 1차의 `summon_impact_time` 0.34 등은 그대로. 경고 원(`boss_pillar_warning`)은 바꾸지 않음.

## 3차: 1페이즈(12/30)
2페이즈와 차이 나게: 색은 검붉게(지금 도끼 궤적·탄과 같은 계열), 하얀 심지는 한 장, 크기는 절반쯤, 돌 파편 위주. 지금 `dk5_*` 궤적은 그대로 두고 닿는 순간만 더함.
`dk5_*`는 다른 보스(`enemy_stats_boss.tres`)도 쓰므로 새 이름 `abyss1_*`로 만듦.
| 영상 | 이펙트 | 넣을 칸(1페이즈) |
|---|---|---|
| `p1_attack.mp4` | `abyss1_attack_se` | `attack_trail_animation` |
| `p1_sweep.mp4` | `abyss1_sweep_se` | `sweep_trail_animation` |
| `p1_leap.mp4` | `abyss1_leap_impact` | `jump_smash_impact_fx`(위치 그대로) |
| `p1_charge.mp4` | `abyss1_charge_drag`, `abyss1_charge_stop` | `charge_aura_fx`, `charge_stop_fx` |
| `p1_cast.mp4` | `abyss1_cast_se` | `ranged_body_fx`(탄은 지금 그대로) |
| `p1_summon.mp4` | `abyss1_summon_impact`, `abyss1_pillar` + `abyss1_pillar_front` | `summon_impact_fx`, 기둥은 2페이즈와 같은 두 칸 |

- 1페이즈 칸에 넣은 것은 `phase2_overrides`에 같은 칸이 없으면 2페이즈로 이어짐 → 1·2페이즈를 함께 설치할 것.
- 넘어짐 먼지·소환 손 불빛·돌진 준비는 지금 그대로.

## 4차: 2페이즈 내려치기의 지면파(12/31)
| 영상 | 이펙트 | 넣을 칸(`phase2_overrides`) | 모양 |
|---|---|---|---|
| `wave.mp4` | `demon_ground_fire` | `shockwave_fx` | 촛불 기둥과 붉은 원 → 바닥을 달리는 용암빛 불길, 뒤로 식은 불이 끌림 |

- **1페이즈 시안은 없음**: 지면파는 내려치기(`boss_slam`)와 급강하(`boss_dive`)만 내는데, 심연 1페이즈는 둘 다 안 씀(`slam_weight` 0, `dive_weight` 0). 스탯과 코드로 확인.
- 영상의 두 쪽은 모두 새 내려치기이고 지면파만 다름. "지금"은 `boss_shockwave`.
- 판정(중심에서 앞뒤 40px)에 맞춤: 밝은 그림 -10~12칸, 판정 ±13칸. 지금 그림은 가장 밝은 기둥이 판정보다 앞(24칸)에 있음. 판정 뒤는 식은 불.
- 반복이 아니라 80틱(420px/초로 560px) 한 번 재생 = 끝에서 잦아듦. **`shockwave_speed`나 `shockwave_distance`를 바꾸면 다시 구울 것.**
- 도구 `src/power4.py`, 확대 장 `sheet4.png`. 기본값 `boss_shockwave`와 다른 보스는 그대로.

## 판정 폭과 그림 폭
발에서 앞쪽으로 잰 그림 px(음수 = 뒤쪽). 게임 px은 2페이즈 x3, 1페이즈 x3.5. 판정은 스탯과 코드에서 계산. 그림은 밝은 세 색이 세로로 8칸 이상 이어진 곳(`src/widths.py`), 판정이 있는 때만 잼. 아래에서 "맞춤"이라 적은 것은 판정 밖을 식은 색·금·불씨만 남김.
| 공격 | 판정 | 밝은 그림 | |
|---|---|---|---|
| 2 도끼 | 8 ~ 62 | 8 ~ 63 | 맞춤 |
| 2 내려치기(뒤 겹 / 앞 겹) | 22 ~ 102 | 22 ~ 103 / 36 ~ 88 | 맞춤. 따로 나가는 지면파는 별도 판정 |
| 2 돌진 | -13 ~ 38 | -140 ~ 52 | 앞머리는 도끼 끝에 맞춤(총괄 확인), 뒤는 꼬리 불 |
| 2 기둥(중심 기준) | -23 ~ 23 | -24 ~ 24 | 맞춤 |
| 2 탄(중심 기준) | -3 ~ 3 | -21 ~ 13 | 판정이 그림보다 훨씬 작음, 아래 참고 |
| 1 공격 | 19 ~ 65 | 27 ~ 59 | 판정 안 |
| 1 휩쓸기 | 11 ~ 80 | 66 ~ 86 | 날 끝 불꽃이 6px 앞. 지금 궤적은 두께가 8칸보다 얇은 때가 많아 거의 안 잡힘 |
| 1 도약 | 1 ~ 47 | 1 ~ 48 | 맞춤 |
| 1 돌진 | -11 ~ 32 | 없음 | 밝은 큰 면 없음(뒤 꼬리만) |
| 1 기둥(중심 기준) | -20 ~ 20 | -11 ~ 11 | 판정 안 |

**탄 판정**: 심연 스탯에 `projectile_radius`가 없어 기본 상자(게임 16x16px)를 씀. 새 불덩이는 지름이 105px쯤이라 불에 닿아도 안 맞는 일이 생김(지금 탄도 상자보다 큼). 키울지는 난이도 문제라 총괄·개발이 정할 것. 키운다면 반지름 30px쯤부터 시험.

## 공격별 표(지금 → 바라는 것)
흔들림·멈춤·소리는 개발·아트 몫이고, 아래는 이펙트 쪽에서 바라는 정도.

| 페이즈 | 공격 | 지금 | 빈 곳 | 바라는 것 | 단계 |
|---|---|---|---|---|---|
| 2 | 각성 | 보라 폭발 | 용암 몸과 색이 다름 | 화면을 채우는 한 방 / 흔들림 가장 세게, 0.45초에 멈춤 0.12초, 낮은 폭발음 | 1차 |
| 2 | 소환 포효 | 없음 | 몸·바닥 둘 다 | 불벽 + 불 고리 / 0.34초에 흔들림 중간 | 1차 |
| 2 | 원거리 | 1페이즈의 작은 구슬 | 발사 순간 | 불덩이가 커져 터짐 / 발사에 흔들림 약하게 | 1차 |
| 2 | 돌진 멈춤 | 없음 | 전부 | 불물결 / 흔들림 중간 | 1차 |
| 2 | 넘어짐 | 없음 | 전부 | 금 + 낮은 불 / 흔들림 약하게, 돌 소리 | 1차 |
| 2 | 도끼 공격 | 궤적 + 용암 튐(`review_1230_enemy_fx2`) | 앞뒤 두 겹, 남는 금 | 하얀 심지, 큰 용암, 금 / 멈춤 0.08초 | 2차 |
| 2 | 내려치기 | 궤적 + 바닥 충격(같은 시안) | 넓게 퍼지는 금 | 두 겹 충격, 파편 / 흔들림 세게 | 2차 |
| 2 | 돌진 | 끌리는 불(같은 시안) | 앞머리 | 앞을 밀어내는 불 앞머리, 지나간 자리의 불 | 2차 |
| 2 | 소환 기둥 | 1페이즈와 같음 | 2페이즈 차이 | 더 굵은 용암 기둥, 판정 상자 140에 맞춤 | 2차 |
| 2 | 탄·명중 | 1페이즈와 같음 | 색·크기 | 불덩이 탄 + 큰 명중 | 2차 |
| 1 | 공격·휩쓸기·도약·돌진·소환·원거리 | `dk5_*` 한 벌 | 닿는 순간이 약함 | 심지와 파편만 한 단계 더(2페이즈보다 약하게) | 3차 |

만든 코드 `src/power.py`(1차, 이름을 주고 돌릴 것: 그냥 돌리면 2차의 `demon_cast`·`demon_charge_stop`을 옛 그림으로 덮음), `src/power2.py`(2차), `src/film.py`(영상). 전체 보기 `sheet.png`(1차, 원거리·돌진 멈춤은 옛 그림)·`sheet2.png`(2차)·`sheet3.png`(3차). 3차 그림 = `src/power3.py`.
## 게임 설치(QA 56, 2027-01-01)
화면 = `installed/`(1스테이지 맵에서 강제로 튼 것). 그림 세기는 시안 그대로, 게임에 맞추려고 바꾼 것만:
- 공격 궤적 넷(`demon_awake_axe_se`·`demon_awake_slam_se`·`abyss1_attack_se`·`abyss1_sweep_se`)은 몸과 중심이 맞게 투명 여백 추가, `demon_bolt`도 불덩이가 캔버스 가운데에 오게 여백. 길이 0인 장은 뺌.
- 겨눈 탄이 기울 때 도트가 깨지지 않게 `demon_bolt_d15`·`_d30`·`_d45`를 같은 코드로 새로 그림.
- `fire_track`은 헬 하운드도 써서 심연 것은 `demon_fire_track`.
다시 설치: `src/install_prep.py` → `fx_install.py` → `gen_vfx_frames.py` → import 2번(`install_stats.py`는 한 번만).
