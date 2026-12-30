# 무료 효과음 후보 (openvfx.ai/assets, CC0 1.0) — 아트 12/30

- `list.json` = 자리 29개: `name`(한국어)·`when`·`folder`·`group`·`state`·`loop`·`needs_code`·`recommend`(후보 id)·`candidates[]`(`id`·`name`·`mp3`·`current`=지금 소리).
- `mp3/` = 휴대폰용(되풀이 소리는 이어 붙여 10초쯤), `ogg/` = 게임용 후보(되풀이는 한 바퀴).
- 음량: 평균 −17dB, 되풀이는 −23dB, 순간 크기·피크 한도에 걸린 것은 조금 작음. **지금 소리도 같은 기준으로 맞춘 사본**이라 게임에서 나는 크기와는 다름.
- 원본 70개는 `BeltScrollGame/audio_src/openassets/`(23MB, 미커밋). 모두 sha256·길이·wav 형식 확인.
- 추천은 이름·길이·음량·주파수로만 정함. 사람이 들어 보지는 않음. 게임에는 아직 안 넣음.
