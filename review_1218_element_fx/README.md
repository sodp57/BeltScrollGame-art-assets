# 무기 속성 발동 그림 (12/18, 이펙트)
색은 무기 궤적(weapon_trail.py RAMPS)과 같음. 원본 px, 게임 3배, 하드엣지, 마지막 장 비움.
- weapon_proc_holy 48x72, 기준점 (24,48): 위에서 꽂히는 금빛 기둥 → 십자 폭발·고리 → 떠오르는 반짝. 약 0.45초
- weapon_proc_blood 56x56, (28,32): 검붉은 보라 파열·튀는 방울 + 위로 빨려 오르는 방울(흡혈). 약 0.45초
- weapon_proc_lightning_chain 48x104, (24,84): 위에서 내리꽂는 지그재그 번개(2장마다 모양 바뀜) + 섬광·고리. 약 0.4초
- sheet_x4.png 전 프레임 4배 · *.gif · godot_spawn_capture.png = ImpactFx.spawn 실제 재생(위치는 시험용)
