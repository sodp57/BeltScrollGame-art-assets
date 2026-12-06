# 12/06 이펙트 개선 — 게임 안 캡처 (개발 QA fx1206·lowhp1206)

- `qa_fx1206_embers.png` 강·필살 적중 불티 (이펙트 숫자표 hit_embers.json: 강 5개, 필살 8개)
- `qa_fx1206_decal_full.png` / `_fading.png` / `decal_zoom.png` 바닥 자국 3.6초, 캐릭터 아래, 가장자리 디더로 사라짐
- `qa_fx1206_impact_frame.png` 필살 적중 임팩트 프레임 0.1초 (사선 2톤, HUD 안 덮음)
- `qa_lowhp1206_full.png` / `_low.png` / `_menu_off.png` 저체력 화면 (HP 35% 이하 붉은 틴트 + 가장자리 픽셀 디더, 일시정지 메뉴 LOW HP FX로 끔)

보스 강타 겹·데칼은 칸만 있고 아직 보스에 값이 안 들어감. 그림 A/B는 `review_1206_vfx_layers/`.
