# 불꽃 정령 P3 (12/18, 묶음 ⑥ 첫째)

- 점검: 전 애니 시트(idle·move·attack·ignite·charge_run·hurt·launched·wake_up·dead) + 구멍/밝기 숫자(p3_numbers). 구멍·밝기 이상 없음.
  idle f00 y148 줄 = 투명(α1) 발 기준점(설치 스크립트 의도) → 그대로.
- ranged_attack(= attack) 린트 불합격(예고 12F·발사 9F) → 박자 60fps [4,4,20,12,8,6,4]: f02 부푼 예고 20F, f03 발사 12F, 회복 18F.
  attack_windup 0.4→0.467, attack_recovery 0.4→0.5. 린트 박자 통과(머리·뻗기 = 원거리 해당 없음, 해골 마법사와 같은 판단).
- f02 외곽 밝은 점 1개 어둡게(edge_darken).
- 게임(enemy_check 30fps): f03 시작 다음 틱에 화염구 발사(ingame_fire_f24_28.png). PixelLab 0.
