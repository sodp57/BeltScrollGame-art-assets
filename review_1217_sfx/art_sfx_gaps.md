# 효과음 빠진 곳 (12/18, to_art 12/17 사용자 "적절하게 다 입혀") — 고치면 이 표를 고쳐 쓴다

재생 창구 = `SoundManager.play_folder("<폴더>")` → `audio/sfx/<폴더>/`의 wav/ogg 중 무작위(없으면 무음/기본음). 폴더 이름은 아래 그대로.
담당: **아트** = 파일·스탯만, **개발** = 재생 칸 필요(to_dev 12/18). 소리 = 0원(Kenney·OGA CC0·plinkfx·합성), 새 출처는 audio/CREDITS.md.
음량 기준 = 평균 −17dB 근처(sound_manager FILE_VOLUME_DB 주석), 작은 알림류는 −22dB.

## 이미 됨 (확인만)
- 타격 등급×재질 hit_* · land · dash · plinkfx 4폴더(lava_warn·lava_sweep 장치 칸, fire_shoot·fire_blast 스탯 칸) — 씬·스탯에 연결 확인.
- 지연 2타: 1타·2타 모두 apply_hit → hit_heavy가 남. 차이를 주는 건 D6.

## 아트만으로 (스탯 projectile_sfx_folder) — 지금 잘못된 기본음
| 적 | 지금 | 바꿀 폴더 | 상태 |
|---|---|---|---|
| 구울·아말감(오물 침) | 화살음 / 마법음 | spit_sludge(새로 만듦) | |
| 마도서·해골 마법사(마법탄) | 화살음 | magic_cast | |
| 블러드 오크(돌 던지기) | 마법음 | heavy_swing | |

## 개발 칸 필요 (아트가 파일을 먼저 넣어 둠 — 칸이 생기면 바로 남)
| # | 자리 | 시점 | 폴더 | 상태 |
|---|---|---|---|---|
| D1 | 보통·작은 적 근접 휘두름(지금 큰 적·보스만) | 판정 생성 | 스탯 attack_sfx_folder, 비면 enemy_swing | 파일 |
| D2 | 마법·보스 공격 예고 | windup 시작 | 스탯 tell_sfx_folder(비면 무음) | 파일 |
| D3 | 상태이상 종류별 걸림/풀림 | apply 새로 / 끝남 | status_<poison·burn·stun·slow·freeze>_on·_off, 없으면 STATUS_EFFECT | 파일 |
| D4 | 저체력 화면 진입 | 처음 켜질 때 1회 | low_hp | 파일 |
| D5 | 필살 배경 어둡게 | SuperDim.trigger | super_dim | 파일 |
| D6 | 돌진 베기 지연 2타 | 1타 mark 붙일 때 / 2타 burst | dash_split_mark / dash_split_burst(타격음에 겹침) | 파일 |
| D7 | 보스 사망 실루엣 멈춤 | 멈춤 시작 | boss_death_freeze | 파일 |
| D8 | 발소리(폴더는 있는데 부르는 곳 없음) | 걷기·달리기 발 닿는 장 | footstep | 있음 |
| D9 | 점프 도약 | 뜰 때 | jump | 파일 |
| D10 | 플레이어 쓰러짐 / 이어하기 초읽기 | dead 진입 / 숫자 바뀔 때 | player_death / ui_tick | 파일 |
| D11 | 메뉴 이동(지금 결정음 −6dB 재사용) | 위·아래 | ui_move(없으면 지금처럼) | 파일 |
| D12 | 장치: 바닥 무너짐·차오르는 위험·하강 승강기·매복·구역 끝(GO) | 각 시작 | floor_crumble·rising_rumble·descent_rumble·ambush·zone_clear | 파일 |
| D13 | (있으면 좋음) 이펙트 연동 — ImpactFx.spawn이 `fx_<애니 이름>` 폴더가 있으면 재생 | spawn | fx_* | - |

## 일부러 안 넣는 것
- 불티·바닥 자국(hit_embers·floor_decal): 타격음과 겹쳐 지저분해짐. 보스 강타 겹은 HEAVY_SWING+KNOCKDOWN_THUD로 충분.
- 이야기 글자 소리·점수 집계: 데모 뒤.
