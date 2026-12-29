# 개발 연결 초안 (설치 뒤 to_dev.md로 옮김)

자리는 모두 발 기준점, 1px = 화면 3px, 왼쪽은 flip_h. 새 9종은 `vfx_frames.tres`, `flashy/`는 이름마다 `art_preview/vfx/flashy/<이름>.tres`(20fps, 놓는 위치는 `catalog.json`의 offset).

| 자리 | 부를 것 | 빠르기 |
|---|---|---|
| 부활 | `flashy/respawn_beam` 한 번 | 그대로(2.3초) |
| 컨티뉴 | `flashy/resurrection` 한 번 | 1.6배(2.1초) |
| HP / MP 물약 | `potion_hp_back`+`_front` / `potion_mp_back`+`_front` 한 번, 몸을 따라감 | 1.0초 |
| 축복 시작 | `flashy/holy_pillar` 한 번, 자리에 고정 | 2배(1.3초) |
| 신속 시작 | `flashy/holy_pillar_haste` 한 번, 자리에 고정 | 2배(1.3초) |
| 축복 / 신속 지속 | `buff_power_back`+`_front` / `buff_haste_back`+`_front` 반복, 몸을 따라감 | 시작 26틱 뒤부터 |
| 보물상자 열기 | `flashy/collect_burst` 한 번, 상자 뚜껑 자리 | 그대로(1.15초) |
| 전설 무기 | `flashy/legend_drop` 한 번 → 끝나기 24틱 전부터 `flashy/loot_beam_legend` 반복 | 그대로 |
| 레어 무기 | `loot_beam_rare` 반복(지금 등급 빛 위에 더함) | 그대로 |

- `respawn_beam`과 `resurrection`에는 대기 자세의 몸 윤곽이 들어 있다. 통과한 GIF에서는 그동안 진짜 몸을 숨기고(그림자는 켬), `respawn_beam`은 시작 **87틱** 뒤(12/29 고침: 78틱이면 그림 속 몸이 9틱 더 남아, 바로 걸으면 둘로 보임), `resurrection`은 1.6배 빠르기로 102틱 뒤에 대기 자세로 다시 보인다. 1틱 = 1/60초.
- 몸 빛남 값(색·주기·세기)은 `README.md`의 표.
- MP 물약은 총괄 결정으로 MP를 쓸 때까지 게임에 나오지 않는다. 그림만 준비한다.
