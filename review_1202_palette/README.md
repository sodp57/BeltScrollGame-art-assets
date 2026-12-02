# 색 규칙 적용 (12/02, 검수 위임 → 숫자 판정)

규칙: 몸 색 ≤20, 팔레트 = 대기 자세에서 k-평균(Lab, 외곽선 색 고정, ΔE<5 중복 제거) → 모든 프레임을 그 팔레트로.
예외: 팔레트에서 ΔE>20인 색(빛·마법 효과)은 그대로, 픽셀 10% 넘게 ΔE>10인 애니(유령 출현·소멸)는 원본 유지.
판정: 바뀐 픽셀 색 차 평균 ΔE ≤3 이고 95% ≤8 → 적용. 기준 밖은 원본 그대로(재작업 목록).

```
PASS hero            36/ 106 mean  2.05 p95  6.72 fx   2 kept []
PASS lich            24/ 135 mean  0.79 p95  3.79 fx  52 kept []
PASS skel_mage       20/  86 mean  0.22 p95  0.00 fx  28 kept []
PASS grimoire        43/  56 mean  1.52 p95  7.06 fx   1 kept []
PASS amalgam         28/  28 mean  0.62 p95  3.89 fx   0 kept []
FAIL archer          47/  47 mean  3.33 p95 10.35 fx   2 kept []
PASS assassin        40/  49 mean  1.98 p95  6.45 fx   3 kept []
FAIL bandit          50/  51 mean  2.90 p95  8.17 fx   3 kept []
PASS bomb_goblin     79/  81 mean  2.18 p95  5.13 fx   0 kept []
FAIL boss            43/ 215 mean  2.95 p95  8.78 fx   6 kept []
PASS brute           36/  36 mean  1.32 p95  5.14 fx   0 kept []
PASS commander       26/ 305 mean  1.07 p95  5.26 fx  41 kept []
PASS dullahan        20/  73 mean  0.15 p95  0.00 fx   1 kept []
PASS gargoyle        45/  46 mean  1.43 p95  3.61 fx   0 kept []
PASS ghoul           25/  27 mean  0.46 p95  4.40 fx   0 kept []
PASS goblin          37/  96 mean  1.29 p95  4.69 fx   9 kept ['spawn']
FAIL goliath         93/  96 mean  3.34 p95  7.67 fx   7 kept []
FAIL mask_enforcer   83/  83 mean  3.08 p95  6.79 fx   2 kept []
PASS merc            27/  27 mean  0.66 p95  3.52 fx   1 kept []
PASS minotaur        36/  65 mean  1.15 p95  6.11 fx   3 kept []
PASS orc             35/  42 mean  1.46 p95  5.62 fx   2 kept []
FAIL queen           57/  72 mean  3.01 p95 10.19 fx  13 kept []
FAIL rust_golem      72/  76 mean  3.54 p95  7.88 fx   6 kept []
PASS skeleton        20/  29 mean  0.04 p95  0.00 fx   3 kept []
FAIL sorcerer        39/ 140 mean  2.48 p95  9.08 fx  33 kept ['dead']
PASS troll           46/  55 mean  1.83 p95  5.72 fx   5 kept []
PASS wolf            20/  40 mean  0.00 p95  0.00 fx  13 kept []
PASS wraith          27/  27 mean  0.57 p95  2.99 fx   0 kept []
```

- <캐릭터>_compare.png: 애니마다 첫 프레임, 위 = 전 / 아래 = 후. hero_before_after_zoom.png: 게임 캡처 전후. lich_glow_kept.png: 효과 색 보존 확인.
- lint_after.md: 적용 뒤 린트(팔레트 밖 색 통과율 73% → 88%).
