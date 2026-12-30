# QA 51 설치 준비 (아트 12/30, 생성 0, BSG 미설치)

## 14번 그림 (용암 맵 오른쪽 끝)
- `end.png` = 301x235칸, 41색, 자리 (1235, 83)칸(게임에서 3배). 초록 0, 조각 1개, Gemini 별 자국은 옆 바위로 메움. `end_on_map.png` = 지금 배치 위에 얹은 화면(3배, 게임 실행 화면 아님).
- 설치 때: `big_1`과 `gate.png`를 이것 하나로 바꿈(동굴 가운데 x 1373칸, 지금 샛길 문 1370칸이라 문은 그대로).
- `end.json` = 걷는 띠 새 값. 뒤쪽 선을 0~8칸 앞으로 당기고(지금 값이면 돌 부스러기 위에 섬), 앞쪽 선은 대부분 그대로(동굴 앞 2칸만 줄임).

## 효과음 (`sfx/<폴더>/`, 24개)
- 크기·길이 = `sfx.json`의 `new`. 같은 파일 `keep` = 지금 것을 쓰는 6자리와 뺄 파일. `CREDITS_add.md` = `audio/CREDITS.md`에 붙일 표.
- 크기는 가장 큰 순간을 지금 게임의 비슷한 소리에 맞춤. 숫자로만 확인, 들어 보지 않음.
- 되풀이 셋(`lava_ambience` 4.0초, `throne_ambience` 4.6초, `ruins_wind` 6.0초): 원본이 처음부터 이어지는 소리라 자르지 않음. 이음새에서 튀는 값 -45dB 이하. import에서 loop 켜기.

## 적 쓰러짐 나누기 (사용자)
- 사람 `enemy_death_human`: assassin, brute, commander, elite_knight, mask_enforcer, merc, ranged, ronin, warlock, boss_b, goliath
- 괴물 `enemy_death_monster`: amalgam, arachnid_queen, blood_orc, bomb_goblin, boss, boss_abyss, dullahan, fire_spirit, gargoyle, ghoul, goblin, grimoire, hell_hound, lich, minotaur, rust_golem, skel_mage, skeleton, spiderling, troll_miner, wolf, wolf_pack, wraith
- 이름이 애매한 것: 골리앗(거한족) = 사람, 흑주술사 `boss_b` = 사람, 데몬 나이트 `boss`·듀라한 = 괴물로 둠.

## 개발에 필요한 것
- 스탯에 쓰러지는 소리 폴더 칸(지금 `dead.gd`는 모두 `ENEMY_DEATH`). 비면 지금 소리.
- `howl.gd`의 `BOSS_ROAR` → 폴더 `howl`. 순간이동 → `teleport`. 나머지 새 자리는 `sfx.json` 폴더 이름.
- 새 보스 포효는 2.1초로 김(지금 0.6초). 돌진·부하 부르기·물결에서도 같은 소리를 부르므로 거기는 `BIG_GRUNT` 권함.
- `FILE_VOLUME_DB`의 `LEVEL_UP` -5 → 0(새 소리에 맞춤).
