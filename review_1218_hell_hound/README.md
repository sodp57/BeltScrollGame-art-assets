# 헬 하운드 P3 (12/18, 묶음 ⑥ 둘째)

- 점검: 전 애니 시트(idle·move·attack·charge·ranged_attack·summon·hurt·wake_up·dead) + 구멍/밝기 숫자. 구멍 = 다리 사이 틈(대기와 같은 수준), 사망 체크무늬 소멸·울부짖기·불 뿜기는 의도대로.
- attack(물기) 린트 불합격(예고 7F·회복 11F·머리 0.10) → T1(action_t1.py 크기 1): 60fps [4,4,4,22,3,7,5,9,9] = 뒷몸 들고 입 벌린 f03 예고 22F, f04 전환 3F, f05 물기 판정 12F, 회복 18F.
  attack_windup 0.43→0.617, recovery 0.4→0.5. 궤적 hound_bite_se timing 같이 맞춤(vfx_frames 그 애니만 바뀜).
  머리 숙임 0.10(기준 0.15) = 판단: 물기 장이 길게 늘어난 뛰어들기(E6 stretch)라 다리 압축은 하지 않음.
- hurt = 대기 복사(밀림만) → 발 기준 뒤로 젖히는 shear k 0.05/0.11/0.06 (hell_hound_hurt_sheet.png).
- 게임(enemy_check 30fps): 물기 판정 = f05 시작과 같은 틱(f=27·63), ingame_bite.png. PixelLab 0.
