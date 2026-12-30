# 용암에 빠지는 소리 · 구해 주는 보호막 소리 후보 (아트 12/30)

새로 생성한 소리 없음. 이미 받아 둔 CC0 소리(plinkfx 0.3.0)와 게임에 있는 `steam_burst`·`spell_holy_cast`를 겹치고 잘랐다. 게임에는 아직 안 넣음.

| 파일 | 쓰는 때 | 재료 |
|---|---|---|
| `lava_splash_1~3.ogg` | 용암에 푹 빠짐 | plinkfx `nature/dive-splash-1·2·3` + 게임의 `steam_burst` a·b·a (-13dB, 0.07초 뒤) |
| `lava_rescue_1·2.ogg` | 보호막이 감싸 떠오름 | plinkfx `powerup/shield-on-1·3` + 게임의 `spell_holy_cast` (0.12초 뒤) |
| `lava_rescue_end_1.ogg` | 발판에서 보호막이 풀림 | plinkfx `magic/dispel-1` |
| `preview_sequence.ogg` | 이어 듣기용(게임에 안 넣음) | 풍덩 → 0.7초 보호막 → 2.3초 풀림. 간격은 임시 |

- 파일 이름의 `lava_rescue`·`lava_rescue_end`는 폴더 이름 제안. `lava_splash`는 지금 코드가 부르는 이름.
- 길이·음량·주파수로만 고름. 사람이 들어 보지는 않음.
