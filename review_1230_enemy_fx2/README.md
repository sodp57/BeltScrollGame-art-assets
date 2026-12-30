# 적 보완 이펙트 시안 (이펙트 12/30, 생성 0, BSG 미설치)

영상은 [지금 / 새것], 실제 속도 2번 → 4배 느리게. **합성 화면이고 게임에서는 아직 안 돌려 봄.** 한눈에 = `check.png`, 장별 = `sheet.png`.

| 영상 | 새 이펙트(`fx/`) | 연결할 스탯 | 무엇이 달라지나 |
|---|---|---|---|
| `abyss_attack.mp4` | `demon_awake_axe_se` | 이름 그대로(2페이즈) | 지금은 바닥 충격이 없음 → 닿는 0.70초에 용암 튐과 식는 금 |
| `abyss_slam.mp4` | `demon_axe_impact` | 2페이즈 `slam_fx` (`slam_impact_offset` 그대로) | 촛불 모양 불꽃 → 옆으로 갈라지는 용암 덩어리 |
| `abyss_charge.mp4` | `demon_charge_fire`, `fire_track` | 2페이즈 `charge_aura_fx`, `charge_dust_fx` | 앞쪽 초승달 → 날개에서 뒤로 끌리는 불길 + 발밑 불길 |
| `hound_charge.mp4` | `hound_charge_fire`, `fire_track` | `charge_aura_fx`, `charge_dust_fx` | 지금은 달리는 동안 몸에 붙는 불이 없음 → 등·꼬리·발에 붙어 뒤로 찢어지는 불길 |
| `commander_sweep.mp4` | `commander_sweep_se` | `alt_attack_trail_animation` | 지금은 궤적이 없음 → 뒤에서 앞으로 넓은 칼자국(0.60초), f1은 가는 자국, 칼이 사라지는 f5는 위로 되돌리는 자국 |
| `amalgam_spit.mp4` | `amalgam_spit_se` | `ranged_body_fx` | 입가에 고임 → 0.50초에 왈칵 → 턱에서 떨어짐 |

## 이미 충분하거나 안 만든 것
- **헬 하운드 도약**: `leap_chance` 0이라 게임에 안 나옴 → 안 만듦.
- 두 돌진의 웅크림 불씨(`*_charge_embers`)와 심연 궤적의 칼자국 그림은 지금 것을 그대로 씀.

## 같이 고칠 것 (아트)
- 아말감 탄이 이마 위에서 나옴: `projectile_origin` (40, -70) → **(38, -46)**(영상 새것에 반영). 탄 높이가 72px 낮아지니 맞는지 게임에서 확인.
- 심연 몸 그림의 검은 튐은 아직 남은 그림으로 합성함. 지운 그림이 오면 다시 봐야 함.

## 수치 (발에서 px, 앞이 +)
- 심연 공격: 판정 앞끝 186, 새 튐은 대부분 230 안, 작은 조각 252까지(지금 칼자국 앞끝 195).
- 지휘관: 판정 -25~205, 칼 그림이 이미 288까지. 칼자국도 288, 뒤쪽은 -60까지, 높이는 뻗은 칼날 바로 아래(총괄 검수로 고침).
- `hound_charge_fire`는 지금 `charge` f1~f4의 등·꼬리·발 윤곽에 두 장씩 맞춘 그림(달리기 장당 0.1초와 같은 박자). **새 몸이 오면 `src/fx2.py`의 `HB` 경로를 바꿔 다시 구울 것.**
- `fire_track`은 0.45초 만에 꺼지는 장식, 피해 없음.
- 아말감 침 앞끝: 물살 약 180, 떨어지는 방울 264.
- `demon_awake_axe_se`(13장)·`commander_sweep_se`(11장)는 일부러 몸과 장 수가 다름 → 제 시계로 돎. 몸 시간이 바뀌면 `src/fx2.py`의 시간을 고쳐 다시 구울 것.

다시 굽기: `src/fx2.py` → `src/sheet.py` → `src/film.py`. 설치: `fx_install.py fx/<이름>...` → gen → import 2번 → 스탯.
