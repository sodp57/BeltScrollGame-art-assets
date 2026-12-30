# 골리앗 85% 몸에 맞춘 이펙트 (12/30, 이펙트, QA 48)

사본에서만 준비했다. **BSG에는 설치하지 않았다.** PixelLab 생성 0.

- `compare_sheet.png` 합성: 줄마다 위 = 지금 몸 + 지금 이펙트, 아래 = 85% 몸 + 85% 이펙트 (drill_dust 칸의 몸은 드릴을 든 장이라 자리만 참고)
- `game.png` 사본 게임 캡처 21장(찌르기·돌진·강타·함성·급강하·지반 붕괴)
- `fx/` 설치할 13종, `src/` 도구

| 이펙트 | 바꾼 것 |
|---|---|
| `_thrust_se` `_drill_wind` `_drill_spin` `_drill_spin_end` | 줄인 드릴 자리·굵기에 다시 그림 |
| `_jet_ready` `_jet_flame` `_jet_blast` | 부츠 분사구 자리·불꽃 크기 85%. 연기 높이는 그대로(솟는 속도가 같음) |
| `_overheat` | 85% |
| `_roar_wave` | 고리 중심만 입 높이로(94 → 80). 바닥 원 = 기절 반경 그대로 |
| `_slam` `_drill_dust` | 드릴 접점(발 앞 35 → 30)과 몸 가리개. 강타 가시의 끝은 발 앞 100 = 판정 끝 그대로 |
| `_dive_land` `_quake_blast` | 드릴에서 터지는 자리와 몸 가리개만. 판정 고리 크기는 그대로 |

`_quake_blast`는 판정에 맞춘 이펙트지만, 옛 드릴 자리를 비워 둔 그림이라 그대로 두면 몸이 작아진 만큼 빈 곳이 보여서 같이 구웠다. 낙석·착지 돌·가시(`_spikes`)는 손대지 않았다.

확인한 것
- 도구에 몸 배율을 넣었고, 배율 1로 구우면 13종 모두 지금 게임의 그림과 픽셀까지 같다
- 줄인 프레임 112장은 모두 발 기준 0.85배 자리(어긋남 최대 0.75px)
- 사본 게임: 두 번째 import 오류 0, 여섯 동작 스크립트 오류 0. `_drill_spin_end`는 합성으로만 봄. 전체 QA는 돌리지 않음

설치 순서(아트가 85% 몸을 설치한 뒤)
1. `python src/install.py C:/GameDev/BeltScrollGame <이 폴더>/fx`
2. `art_preview/vfx/gen_vfx_frames.py` → import 2번
3. `enemy_stats_goliath.tres`의 `slam_impact_offset`을 `Vector2(30, 2)`로(지금 (35, 2))

정할 것: 드릴이 짧아져 판정이 그림보다 더 앞까지 나감 (월드 px, 발 기준)
| | 드릴 끝 지금 → 85% | 판정 끝(지금 값) | 여유를 지금처럼 두려면 |
|---|---|---|---|
| 찌르기 | 231 → 196 | 225 | `melee_hitbox_offset` 110, `melee_hitbox_size.x` 162 (끝 191) |
| 돌진 | 약 165 → 140 | 175 | `charge_hitbox_offset` 64, `charge_hitbox_size.x` 170 (끝 149) |
