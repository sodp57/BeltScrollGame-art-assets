# 각성 데몬(boss_abyss) P3 (12/18, 묶음 ⑥ 끝)

**페이즈 1(boss_tall = 1스테이지 데몬 나이트 + 위 40px)**
- boss_tall 그림이 12/06~07 데몬 나이트 수정(slam 투구·사이 장, charge 외곽) 전 것이었음 → boss/에서 다시 패딩(87장, before_after 3행 = slam f02).
- 박자도 T1 전(12fps) 그대로였음 → 데몬 나이트와 같은 60fps [5,5,36,3,16,8,8,8], windup 0.3→0.817·recovery 0.32→0.667, 궤적 boss_axe_se_tall 박자 맞춤.
**페이즈 2(demon_awake)**
- attack·slam 타격 장(f04 / slam f03)에 박힌 어두운 궤적 호 지움(궤적은 demon_awake_axe_se·slam_se 이펙트), 회복 장 먼지 점·세로줄 지움(before_after 1·2행).
- attack 박자 12fps 0.30초 → 60fps [4,4,4,30,16,8,6,6,4] = 도끼 머리 위 예고 30F, 내려찍기 16F, 회복 24F. phase2_overrides에 windup 0.7·recovery 0.667. 궤적 박자 맞춤.
- 린트 전 항목 통과(머리 숙임은 날개 때문에 −0.09로 잘못 재짐 → 투구 꼭대기 88→110px 직접 재서 0.19, action_head.json).
- hurt = 대기 복사 → 뒤로 젖히는 shear 0.05/0.11/0.06.
- 게임(enemy_check 30fps): 페이즈 1·2 모두 타격 장 시작 다음 틱에 판정. PixelLab 0.
