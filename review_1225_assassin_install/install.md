# 암살자 새 몸 설치 표 (43차, 2026-12-25 게임에 넣음, 커밋 안 함)
- 그림 `enemy_v2/assassin_v5/` 85장, `assassin_frames.tres`(장 길이 = ms, 속도 1000). 캔버스 208x144, 발 가운데 (104,134), 배율 3. 서 있는 키 약 73px.
- 씬 `enemy_assassin.tscn`: offset (0,-68) → (0,-62), feet_row 148 → 134.
- 되돌리기 = `enemy_v2/_wip/assassin_v5/tres_before/` 세 파일(tres·씬·스탯). 옛 PNG `enemy_v2/assassin/`은 그대로.

| 애니 | 장 | 합 ms | 비고 |
|---|---|---|---|
| idle | 6 | 1040 | 반복 |
| move | 12 | 900 | 반복, 75ms씩 |
| attack | 11 | 767 | 타격 f06 시작 350 |
| dash_slash | 11 | 863 | 타격 f06 시작 433 |
| leap | 13 | 1050 | 웅크림 200(f00~02) / 공중 500(f03~07) / 착지·회복 350(f08~12) |
| hurt | 4 | 420 | |
| launched | 6 | 370 | 뜸 4 + 쓰러짐 f00·f01 |
| knockdown | 4 | 640 | 쓰러짐 f02~f05, **0번 장 = 등 닿음** |
| wake_up | 8 | 670 | |
| dead | 10 | 1010 | 뜸 + 쓰러짐 전체, **6번 장 = 등 닿음** |

## 바꾼 스탯
- attack_height_ratio 0.2 → 0.2209, air_height_scale 1.1045: 몸 높이 계산이 444 → 402px로 줄어 화면 판정 높이(88.8px)와 뜨는 높이를 그대로 두려는 값. 난이도 변화 아님.
- wake_up_duration 0.3 → 0.67(그림 길이), death_land_frame 6, 궤적 셋 = assassin2_stab_se / assassin2_dash_se / assassin2_leap_se.

## 판정 제안 (넣지 않음, 개발이 봇으로 정함)
- 단검 끝(화면 px, 발 가운데 기준): 찌르기 f06 +273, 돌진 베기 f06 +279, 도약 f08 +237.
- 찌르기: 앞끝 261(칼끝보다 12 안쪽) → melee_hitbox_offset 141, size (240, 40). 지금은 앞끝 150이라 단검보다 123px 짧음. attack_range 215부터.
- 돌진 베기: 지금 앞끝 280이 단검 끝과 맞음. 그대로.
- 도약은 찌르기와 같은 판정 상자를 쓰므로 위 값으로 바꾸면 앞끝이 261, 단검 끝(237)보다 24px 넘침.
