# 해골 병사 사망을 조각으로 (01/01, 생성 0, 시안)
지금 `dead`(7장)는 몸이 통째로 쓰러짐 → 무너짐과 같은 부품·같은 더미로 흩어지게 바꿈. `collapse`·`revive`는 지금 게임 그대로.
- `dead` 14장 1.39초: 맞고 뒤로 젖혀진 두 장 → 흩어짐. `dead_down` 13장 1.33초: 누운 채 죽을 때(개발 훅 필요, 정예 기사·해골 법사와 같은 것).
- 끝 더미는 둘 다 `collapse` 마지막 장과 픽셀까지 같음. 그림 `frames/`, 시간 `frames/timing.json`.
- 볼 것: `dead_compare.gif`(지금 / 새것 / 무너짐), `dead_down.gif`, `dead_4x.png`, `dead_down_4x.png`. 게임 화면에서는 아직 안 봄.
