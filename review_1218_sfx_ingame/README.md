# 12/18 효과음 게임 장면 (30fps, Godot --write-movie 소리 포함)

| 영상 | 들을 것 |
|---|---|
| bandit.mp4 | 보통 적 근접 휘두름 enemy_swing(새로 남) + 타격음, 끝에 저체력 low_hp |
| lich.mp4 | 리치 마법 예고 tell_magic → 해골탄 발사 magic_cast, 근접 지팡이, 플레이어 쓰러짐 player_death |
| dash1217.mp4 | 돌진 베기 지연 2타: 1타 dash_split_mark(칼 소리) → 0.27초 뒤 2타 dash_split_burst(폭발음) |
| status1206.mp4 | 상태이상 걸림·풀림(화상 status_burn_on/off, 빙결 status_freeze_on/off 깨짐, 둔화 status_slow_on) |
| dim1208.mp4 | 필살 배경 어둡게 super_dim(낮은 웅 소리) |
| lowhp1206.mp4 | 저체력 화면 진입 low_hp(심장 소리 1회) |
| sfx_reel_1218.mp4 | 새 소리 전체 자막 모음(56초) |

QA `sfx1218` 판정 true(D1~D13 이벤트마다 폴더 요청 확인). 장면 시작의 zone_clear는 검사 도구가 맵의 적을 지워 생기는 것(실제 플레이 아님).
