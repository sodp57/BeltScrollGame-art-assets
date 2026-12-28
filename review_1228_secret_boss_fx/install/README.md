# 검객 이펙트 설치 준비 (BSG 미설치)

순서: 해골 병사 커밋 → 총괄 신호 → 아트 몸 설치 → 아래 명령 → 개발에 알림, `to_dev_draft.md`를 to_dev.md에 옮김.

```bash
export PYTHONUTF8=1; cd C:/GameDev/BeltScrollGame
python art_preview/vfx/tools/fx_install.py C:/GameDev/BeltScrollGame-art-assets/review_1228_secret_boss_fx/install/sboss_*
python art_preview/vfx/gen_vfx_frames.py      # 이어서 Godot --headless --import 두 번(두 번째 오류 0)
```

16개, 새 이름뿐이라 옛 이펙트를 덮지 않는다. 12/29에 더한 셋(`sboss_eye_out`·`_light`·`_flare`, `../react/README.md`)은 총괄 통과, import는 아직 안 해 봤다. 나머지 13개는 사본(C:/temp/bsg_gol)에서 설치해 두 번째 import 오류 0, 모든 장이 열리는 것을 확인했다.
그림은 통과한 것 그대로이고, 일섬 선만 한 번 나오는 앞 3장(`sboss_issen_line`)과 반복하는 뒤 4장(`sboss_issen_hold`)으로 나눴다.
다시 모으기: `make_install.py`. 자리 표: `eye_offsets.json`(몸 4차 tips.json에서 계산).
