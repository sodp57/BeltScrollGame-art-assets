# 검객 남은 안광 (12/29, 몸 = review_1228_secret_boss/v4, 새 그림 3종은 총괄 통과, 게임 미설치)

합성 그림이다. 자리는 `../install/eye_offsets.json`의 가까운 눈, 틱 = 동작 시작부터(60fps).

| 언제 | 이펙트 | 시작 틱 | 자리 |
|---|---|---|---|
| 피격·날아감·넘어짐·일어남 | `sboss_eye`(2페이즈 `sboss_eye_p2`) 반복, 새 그림 없음 | 늘 | 장마다 눈 |
| 무너짐 | **`sboss_eye_out`** 1회(22틱). 평소 안광은 0틱에 숨김 | 0 | f00의 눈 자리에 고정, 머리를 따라가지 않음 |
| 되살아남 | **`sboss_eye_light`** 1회(25틱) → `sboss_eye` 반복 | 4 | 장마다 눈 |
| | **`sboss_eye_flare`** 1회(18틱) → `sboss_eye_p2` 반복 | 51 | 장마다 눈. 투구가 씌워지는 54틱에 크게 터짐 |

발도 번쩍(`sboss_eye_flash_a`)은 회피 신호라 되살아남에 쓰지 않았다.
볼 것: `collapse_revive.gif`(1페이즈 → 2페이즈), `collapse_revive_slow3x.gif`, `hurt_down.gif`, `hurt_down_p2.gif`, `*_sheet.png`.
날아가는 높이(26px)는 보기용 값이다. 확인하지 않은 것: 왼쪽 보기, 게임 화면.
다시 그리기: `eye_react_fx.py <출력>` → `react_scene.py <출력> <장면 폴더> A|B|C`.
