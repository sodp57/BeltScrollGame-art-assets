# 12/06 엘리트 기사 방패 없애기 (사용자 지시)

- 방법(P1 같은 생성분): PixelLab `edit_image`(텍스트 편집, 4장 묶음 4번 = 40생성)로 원본 생성분에서 방패만 지움 — 기준 회전(_ref, 대기·피격·무너짐이 여기서 나옴)·걷기 6장·내려찍기 f1~f6·f8~f10.
  빈 손 = 허리 옆 쥔 주먹. 편집이 장마다 3~20px 밀려서 원본과 투구 위치를 맞춰 되돌림 → 칼·발 위치 원본과 같음(타격 f05~f07 bbox 동일).
- 다시 설치 `install_elite_knight.py` → palette_fix 20색(ΔE 평균 1.79·p95 3.98). 원본 `enemy_v2/_wip/eknight_noshield/orig_raw`·`orig_game`.
- **가드**: guard_chance 0.45 → **0**. 가드 장은 방패를 앞으로 돌려 막는 그림이라 방패 없이는 빈 팔을 든 어색한 자세가 되고, 칼로 막는 자세는 새 동작 생성이 필요 —
  정예 해골 기사는 내려찍기·되살아남(revive 1)이 정체성이라 가드를 뺌. guard 애니 칸은 대기 자세로 채움(안 쓰임). 난이도 차이는 개발 봇 비교 요청.
- 궤적(eknight_slam_se)·데칼(attack_decal (60,0)) 위치 바뀜 없음 → 이펙트 다시 굽기 불필요.
- 파일: `eknight_<애니>_sheet.png`/`.gif`(지금), `before/`(방패 있던 때), `before_after.png`(대기·걷기·공격·가드 전후 3배), `ingame_eknight.png`(enemy_check, 오류 0).
