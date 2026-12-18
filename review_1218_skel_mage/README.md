# 12/18 해골 마법사(skel_mage) attack(원거리 시전) — action_rules T1·T3·P3 (묶음 ⑤ 마지막)

- **게임 버그 고침**: 씬 anim_overrides에 RangedAttack이 빠져 있어서, 게임에서 시전할 때 attack이 아니라 **idle 그림**이 나오고 있었음 → `"RangedAttack": "attack"` 추가(enemy_skel_mage.tscn). 다른 원거리 적은 이상 없음(전수 확인)
- 린트 전: 예고 9F·타격 9F (박자 불합격) → 후: 예고 20F·전환 3F·타격 12F·회복 20F 통과
  (머리·뻗기·몸 = 원거리라 해당 없음, 궁수·폭탄 고블린과 같은 기준)
- 박자 60fps [4,4,4,20,3,12,6,8,6]: f03 지팡이 겨눈 채 웅크린 예고 20F → f04 충전 3F → f05 발사(일어섬) 12F → 회복
- f03·f04 다리 줄 8개 빼서 웅크림(≈0.10H), f05는 그대로라 탄 나가는 자리(projectile_origin) 안 바뀜
- f04·f05 앞발에 박힌 노란 빛 점(3·4px) → f06 픽셀로
- 스탯 windup 0.6→0.583·recovery 0.45→0.533. 게임 30fps: 발사 소리 = f05 틱
- 파일: 시트·GIF·before_after_x3(위 전, 아래 후, 발 선 맞춤). PixelLab 0
