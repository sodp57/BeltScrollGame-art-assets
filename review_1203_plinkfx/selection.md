# plinkfx 검토 (12/03, 아트&사운드)

- 받아서 실행: npm `plinkfx@0.3.0` CLI가 274개 × 변형 4 = 1096개 WAV를 정상 출력(사용자 보고된 갤러리 깨짐은 웹 페이지 쪽, CLI 무관).
- 1차 거름: 소리 정의(library/*.ts)의 파형으로 — 사각파·아르페지오 위주(칩튠)는 다크 판타지 화풍과 안 맞아 뺌. 노이즈·브라운·사인 기반만. 신성(holy)만 종소리 아르페지오 허용.
- 비교 기준: 지금 주문 5종은 시전 때 전부 같은 `magic_cast`(1.9kHz)를 쓰고 적중 전용 소리가 없음 → 주문마다 다른 소리 = 개선. 폭발류는 기존 explosion(550~660Hz)보다 묵직한 것만.
- 판정(사운드 바이블 v1, sfx_lib): 시작 ≤5ms · 피크 ≤ −1 dBTP · 크기 부족 ≤1.5dB · 길이 = 시전 cast_time+0.4초 / 적중 주문 duration 이내. explosion-1(fire_blast)은 크기 2.2dB 부족으로 탈락.
- 지금 바로 쓰이는 것 = spell_* 10칸(magic_spell.gd가 폴더 첫 파일을 자동으로 씀). fire_shoot·fire_blast·lava_warn·lava_sweep은 코드 칸이 없어 준비만(to_dev 12/03).
- 들어 볼 파일: audio/spell_*.ogg. 숫자로만 골랐으니 어색한 것은 말해 주면 변형·후보를 바꾼다.

| 칸 | 원본(plinkfx 이름-변형) | 길이 s | 크기 dB | 피크 dBTP | 밝기 Hz | 메모 |
|---|---|---|---|---|---|---|
| spell_frost_cast | magic/spell-cast-4 | 0.92 | -13.0 | -2.7 | 1690 |  |
| spell_frost_strike | magic/ice-4 | 0.71 | -10.0 | -1.7 | 6587 |  |
| spell_holy_cast | powerup/heal-3 | 1.14 | -13.0 | -6.4 | 1652 |  |
| spell_holy_strike | magic/dispel-3 | 0.76 | -10.0 | -2.2 | 6999 |  |
| spell_inferno_cast | world/ignite-1 | 0.55 | -13.0 | -3.8 | 2100 |  |
| spell_inferno_strike | magic/fireball-2 | 0.67 | -10.8 | -1.0 | 4945 | 목표보다 조금 작음(1.5dB 안) |
| spell_meteor_cast | magic/portal-4 | 1.17 | -13.0 | -1.8 | 557 |  |
| spell_meteor_strike | explosion/explosion-big-3 | 2.11 | -10.0 | -1.9 | 527 |  |
| spell_thunder_cast | magic/spell-cast-1 | 1.00 | -13.0 | -2.8 | 1704 |  |
| spell_thunder_strike | magic/lightning-3 | 1.53 | -11.1 | -1.0 | 1783 | 목표보다 조금 작음(1.5dB 안) |
| fire_shoot | magic/fireball-1 | 0.67 | -13.0 | -3.4 | 4964 |  |
| fire_shoot | magic/fireball-3 | 0.69 | -13.0 | -3.2 | 4959 |  |
| fire_blast | explosion/explosion-4 | 0.97 | -10.0 | -2.8 | 722 |  |
| lava_warn | world/fire-crackle-1 | 0.94 | -16.0 | -3.8 | 3732 |  |
| lava_warn | world/fire-crackle-2 | 0.94 | -16.0 | -1.9 | 3844 |  |
| lava_sweep | shoot/flamethrower-1 | 0.81 | -11.5 | -1.0 | 5055 | 목표보다 조금 작음(1.5dB 안) |
| lava_sweep | shoot/flamethrower-3 | 0.82 | -10.1 | -1.0 | 5219 | 목표보다 조금 작음(1.5dB 안) |
