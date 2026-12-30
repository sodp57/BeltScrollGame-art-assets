# 무료 효과음 후보 (openvfx.ai/assets, CC0 1.0) — 아트 12/30

- `list.json` = 자리 29개: `name`(한국어)·`when`·`folder`·`group`·`state`·`loop`·`needs_code`·`recommend`(후보 id)·`candidates[]`(`id`·`name`·`mp3`·`current`=지금 소리).
- `mp3/` = 휴대폰용(되풀이 소리는 이어 붙여 10초쯤), `ogg/` = 게임용 후보(되풀이는 한 바퀴).
- 음량: 평균 −17dB, 되풀이는 −23dB, 순간 크기·피크 한도에 걸린 것은 조금 작음. **지금 소리도 같은 기준으로 맞춘 사본**이라 게임에서 나는 크기와는 다름.
- 원본 70개는 `BeltScrollGame/audio_src/openassets/`(23MB, 미커밋). 모두 sha256·길이·wav 형식 확인.
- 추천은 이름·길이·음량·주파수로만 정함. 사람이 들어 보지는 않음. 게임에는 아직 안 넣음.

## 2차 (`list2.json`, 12/30) — "다 별로"였던 6자리에 5개씩 30개
- 형식은 `list.json`과 같음(+ `round`=2, `url`, 파일에서 잘라 쓴 것은 `clip`). 파일 이름 `<자리>__r2_1.mp3`…. 1차 후보와 지금 소리는 뺐음.
- 1차는 모두 합성음이라, 이번에는 opengameart.org의 CC0 녹음·소리 20여 개를 섞음. 라이선스는 자료 쪽마다 CC0 표시를 확인(`page`).
- 만드는 코드 `C:/temp/ov_build2.py`, 원본 `C:/temp/oga_dl/`·`C:/temp/ov_raw2/`(없어지면 `url`로 다시 받기). 추천은 숫자로만 정했고 들어 보지는 않음.
