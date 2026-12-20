# 흑주술사(BLACK WARLOCK, 스테이지 5 보스) 새로 만들기 — 12/20 (총괄 5차 ②)

**산적 3차 방식**: 같은 PixelLab 캐릭터 `7ad19ae5`(v3 160px, view side, 남동)에서 생성한 장만 씀. 붙이기·손 고정 없음. 생성 49(캐릭터 후보 2 = 10, 동작 10건 = 39).
게임 교체까지 끝(`art_preview/warlock_frames.tres` ← `enemy_v2/warlock_new/`, 옛 tres = `_wip/warlock_old/warlock_frames_old.tres`, 옛 그림 `enemy_v2/warlock/` 그대로).

## 파일
- `old_vs_new_idle.png` — 옛(왼쪽, 거의 정면) / 새(오른쪽, 몸을 오른쪽으로 돌린 3/4).
- `hero_vs_warlock.png` — 주인공 나란히(게임과 같은 배율, 적은 좌우 반전): 옛 대기 / 새 대기 / 새 타격 f03.
- `tell_vs_hit.png` — 예고 f01(반투명) 위에 타격 f03, 청록 선 = 예고 손 x196, 빨강 선 = 타격 손끝 x232.
- `warlock_new_<애니>_sheet.png`·`.gif` (옛 것은 `warlock_old_*`) — 11개 애니, 실제 박자.
- `ingame_melee.mp4`(+`_slow3x`) — 진짜 씬 `enemy_warlock.tscn` 근접만(원거리·소환 끔), 30fps.
- `ingame_all.mp4`(+`_slow3x`) — 기본 패턴 전부(원거리 시전·피격·넘어짐·일어남), 주인공 공격 켬.

## 숫자
| 항목 | 옛 | 새 |
|---|---|---|
| 서 있는 키 / 폭(sprite px) | 144 / 116 | 149 / 124 (+3.5% / +7%, ±10% 안) |
| 방향 | 거의 정면 | 오른쪽 3/4(두건·팔이 주인공 쪽) |
| 예고 손 → 타격 손끝 x | — | 196 → 232 (+36) |
| 타격 때 머리 x(예고 대비) | — | 156 → 158~165 (앞으로) |
| 대기 몸 앞끝(게임 px, spacingtable) | 258 | 198 → 서 있을 때 겹침 199 → 114 |
| 린트 action(60fps) | 24/0/12/18, reach 0.55 | 예고 27F·전환 3F·타격 10F·회복 30F 통과, **머리 낮춤 0.09·reach 0.57 미달 = 판단 요청** |

- 타격 판정 = attack f03 같은 틱(enemy_check f=147, windup 0.6 s = 36F).
- 간격: 새 몸으로 다시 잼 — 규칙(멈춤 = 몸 앞끝+30, 판정 앞끝 175+30 이내) → 205 = 지금 값. **스탯 바꾼 것 없음**(range 170·hold 0.85·min 205·lunge 45 그대로).
- v3가 몸을 가운데 둔 채 뒷발만 빼서 타격 장 머리가 10px 뒤로 감 → 장 전체를 앞으로(내딛음 +6, 타격 +12, 회복 +8·+4). min 205 > range 170이라 게임 lunge 전진이 0이므로 그림 안 이동이 유일한 전진.

## 동작 출처(같은 캐릭터)
idle = breathing-idle(f0 f1 f2 f1 왕복, f3은 망토가 너무 날림) · move = walking-8-frames(보폭 0.7) · attack = v3 손바닥 밀기 push_b ·
ranged = v3 첫 시도(피격으로는 실패했지만 구슬이 부풀어 앞으로 터짐 = 시전) · summon = v3 두 팔 벌림 · hurt = v3 hurt_b(머리 오른쪽 유지) ·
launched/knockdown/wake_up/dead = v3 뒤로 넘어져 등으로 눕기 · teleport·dead 끝 = 자기 픽셀 보라 디더.
기각: push_a(손이 거의 안 나감), fireball 템플릿(정면으로 돌고 불꽃 주황), taking-punch 템플릿(정면·구슬 사라짐).

## 남은 확인
- 투사체 시작점 `projectile_origin (70,-126)` = 옛 구슬 자리. 새 구슬(원거리 유지 장) = (62,-120) — 8px 차이라 그대로 둠, 맞추려면 (62,-120) 제안.
- 대기 망토 펄럭임(f2)이 거슬리면 f0 f1만으로 줄일 수 있음.
