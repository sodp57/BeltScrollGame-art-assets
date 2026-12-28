# 21. 스테이지 5 다리 "바깥 배경" — 하늘 1장 · 구름 띠 2장 · 큰 오브젝트 2장 · 작은 오브젝트 2장

- 목적: 싸우는 동안에는 카메라가 거의 안 움직이므로 **배경이 스스로 움직이게** 한다. 걷는 길·난간·기둥·성은 지금 그림을 그대로 쓰고, 그 뒤만 새로 그린다.
- **새 대화 하나**에서 아래 순서대로 한 장씩 보내 주세요. 첨부 셋: `refs/stage5_bridge_ref.png`(지금 배경 = 화풍·색), `refs/stage5_bridge_window.png`(초록 부분이 새 그림이 보일 자리), `refs/stage5_sky_palette.png`(색 10개).
- 받은 그림은 `C:\GameDev\inbox\gemini\art\stage5_bridge_sky\` 에 아래 파일 이름으로 저장해 주세요.
- 배경을 초록(#00FF00)으로 하는 이유: 지금 다리 그림에 초록이 전혀 없어 오려 낼 때 색이 겹치지 않습니다. 보라·검정·회색 배경은 쓰면 안 됩니다.

| 순서 | 파일 이름 | 내용 |
|---|---|---|
| 1 | `01_sky.png` | 하늘만 |
| 2 | `02_clouds_far.png` | 먼 구름 띠 |
| 3 | `03_mist_near.png` | 가까운 안개 띠 |
| 4 | `04_islands.png` | 뜬 섬 3개 |
| 5 | `05_far_tower.png` | 먼 탑 |
| 6 | `06_rocks.png` | 돌 조각 12개 |
| 7 | `07_flyers.png` | 까마귀 6장 + 가고일 6장 |

---

### 첫 메시지 (규칙 + 그림 1)
```
I need separate background pieces for one map of a 2D pixel art beat 'em up. Each piece will be animated on its own in the game.
Attached: (1) the current finished background of this map - match its pixel art style, detail level and mood exactly;
(2) the same map with the sky area painted GREEN - the new art is only seen through that green window, behind the bridge, the arches and the castle;
(3) the color palette for the sky pieces.
Setting: the Void Tower, a black sorcerer's tower in a torn purple void sky. Do NOT redraw the bridge, the railing, the arches or the castle.

Rules for ALL images in this conversation:
- True pixel art with HARD EDGES: every pixel is a crisp square block, all blocks the same size, aligned to one grid. The game screen is only
  384x216 pixels, so use BIG blocks: in a 1920 px wide image one block is 5x5 px.
- Flat color clusters, no anti-aliasing, no blur, no soft gradients, no glow, no painterly strokes, no noise.
- DARK and LOW CONTRAST: this is far background behind bright characters. Nothing may be brighter than #7A5C80. No pure white, no highlights,
  no bright rim light.
- Colors: only from the attached palette plus the dark blue-greys of the stone in attachment 1. Never use green inside the art.
- NO characters, NO text, NO letters, NO UI, NO watermark, NO border, NO frame.

Image 1 - "Sky only" (ULTRA-WIDE 21:9, for example 2520x1080): an empty void sky with NO objects at all - no islands, no towers, no rocks,
no birds, no buildings, no ground, no separate clouds. Only broad horizontal bands of flat color with uneven, stepped pixel edges:
almost black violet (#13131F) at the top, getting slightly lighter downwards, the lightest dusty pink-violet band (#7A5C80) just below
the middle of the image, then a flat dim violet (#5F4C71) filling everything under it. Keep it calm and even: no focal point, no bright spot, no moon, no stars.
```

### 다음 메시지들 (같은 대화에서 하나씩)
```
Image 2 - "Far cloud band" (ULTRA-WIDE 21:9): same rules. ONE long horizontal band of thin, torn void clouds on a perfectly flat, solid pure
green #00FF00 background. The band fills only the middle third of the image height; everything above and below is plain green.
Colors #332745, #413352 and #4B395B only. The clouds are solid flat shapes with hard edges, NOT transparent, no green showing through as haze.
It must TILE seamlessly left to right: the left edge and the right edge continue into each other at the same height. No cloud is special or bigger
than the others, so the repeat is not noticed.
```
```
Image 3 - "Near mist band" (ULTRA-WIDE 21:9): same rules, same flat solid green #00FF00 background, also seamlessly tileable left to right.
ONE low, heavy bank of mist: a bumpy top edge made of large rounded pixel steps, and a completely FLAT, filled lower part that reaches the bottom
edge of the image. The mist covers only the lower 40% of the image; above it is plain green. Colors #574264 and #5F4C71 only, solid flat shapes, NOT transparent.
```
```
Image 4 - "Floating islands" (16:9, for example 1920x1080): same rules. THREE separate floating rock islands on a perfectly flat, solid pure green
#00FF00 background, side by side with WIDE green gaps between them. They never touch or overlap each other or the image border.
Style and colors of the floating rock in attachment 1: cracked flat stone top in dark violet, jagged dark blue-grey rock hanging below.
- Left: a large wide island, about 40% of the image width.
- Middle: a medium island, about 25% of the width, with a broken piece of a stone arch on top.
- Right: a small narrow island, about 12% of the width.
Seen straight from the side and very slightly from above. No shadow, no mist, no small loose rocks around them, no chains.
```
```
Image 5 - "Far tower" (3:4 portrait, for example 1440x1920): same rules. ONE huge distant gothic tower standing on its own floating rock island,
the same tower as in attachment 1, complete from the top spire to the hanging rocks under the island. On a perfectly flat, solid pure green
#00FF00 background with green space on all four sides. It is far away: only 4 or 5 dark, very close colors (#1B1B29, #262335, #332745, #413352), few details,
windows are dark. No mist, no clouds, no lights, nothing around it.
```
```
Image 6 - "Rock pieces" (16:9): same rules. A sheet of TWELVE separate small floating rock pieces on a perfectly flat, solid pure green #00FF00
background, in a clean grid of 4 columns and 3 rows, each centered in its cell with wide green space around it, no overlap, no grid lines.
Top row: 4 bigger rocks (about 60% of the cell). Middle row: 4 medium rocks (about 35%). Bottom row: 4 tiny chips (about 15%).
Every rock has a different angular shape, dark blue-grey stone, at most 4 colors each. No shadows, no dust.
```
```
Image 7 - "Flyers" (16:9): same rules. A sprite sheet of TWELVE separate drawings on a perfectly flat, solid pure green #00FF00 background,
6 columns and 2 rows, each centered in its cell with green space around it, no overlap, no grid lines, no numbers.
All drawings are tiny distant silhouettes in side view, flying to the RIGHT, with only 2 or 3 very dark colors (#13131F, #1B1B29, #262335).
Row 1: one crow, the same bird six times, one full wing beat in order: wings up, half down, level, fully down, half up, almost up.
Row 2: one winged stone gargoyle, the same creature six times, the same six steps of the wing beat, heavier and slower.
In each row the body keeps exactly the same size and the same height in the cell; only the wings change.
```

### 다시 생성이 필요한 경우
- 배경 초록에 무늬·그림자가 있으면: `Same image, but the background must be one single flat color, pure green #00FF00, with no shadow and no gradient.`
- 가장자리에 흐린 테두리가 있으면: `Same image, but with hard pixel edges: no blended or semi-transparent pixels between the object and the green.`
- 너무 밝거나 튀면: `Same image, but two steps darker and with lower contrast. Nothing brighter than #7A5C80.`
- 물체가 서로 닿으면: `Same image, but move the objects apart so that there is wide green space between all of them.`
- 구름 띠의 양 끝이 안 이어지면 그대로 보내 주세요. Claude가 이어 붙입니다. 날갯짓 장이 어긋나는 것도 몸 높이는 맞출 수 있습니다.

---

## 움직임 표 초안 (게임에 넣을 때)

단위는 **원본 px**(게임 화면 384x216, 실제 화면은 3배). 높이는 화면 맨 위가 0. 난간 윗면이 약 90, 뒷줄에 선 주인공의 머리가 약 60이라 **큰 움직임은 높이 0~55**에 둔다.
시차는 걷는 길이 1.0일 때의 빠르기. 값은 모두 해 보고 고칠 초안이다.

| 오브젝트 | 높이 | 움직임 | 빠르기·주기 | 시차 | 만드는 방법 |
|---|---|---|---|---|---|
| 하늘 | 전체 | 없음 | — | 0.75 | **개발**(시차) — 안 되면 고정 |
| 먼 탑 | 0~75 | 위아래 1px | 9초에 한 번 | 0.80 | **개발**(떠다니기) |
| 먼 구름 띠 | 10~45 | 왼쪽으로 흐름 | 초당 3px | 0.80 | BackgroundObjects `CLOUD` |
| 큰 섬 | 15~55 | 위아래 3px, 좌우 2px | 7초, 11초 | 0.88 | **개발**(떠다니기) |
| 중간 섬 | 5~35 | 위아래 4px | 5.5초(큰 섬과 어긋나게) | 0.85 | **개발**(떠다니기) |
| 작은 섬 | 0~25 | 위아래 5px | 4초 | 0.85 | **개발**(떠다니기) |
| 가까운 안개 띠 | 65~100 | 왼쪽으로 흐름 | 초당 6px | 0.92 | BackgroundObjects `CLOUD` |
| 돌 조각(큰·중간) | 10~70 | 위아래 2~3px | 3~5초, 조각마다 다르게 | 1.0 | `PROP` — 높이만 다른 그림을 이어서(지금 다리의 돌과 같은 방법) |
| 돌 조각(작은) | 0~60 | 한쪽으로 천천히 흐름 | 초당 4~8px | 0.90 | `CLOUD` |
| 까마귀 떼 | 5~45 | 가로지름, 1~4마리 | 초당 45px, 8~16초마다 | 1.0 | `FLYER` |
| 가고일 | 5~35 | 가로지름, 1마리 | 초당 28px, 25~40초마다 | 1.0 | `FLYER` |

**개발이 새로 만들 것**
1. 떠다니기: 위아래·좌우 폭과 주기, 시작 어긋남, 시차를 값으로 받는 오브젝트 종류. 원본 1px 단위로 맞춰 그리기(`CLOUD`에 있는 것과 같게).
2. 강타 반응: 보스가 바닥을 칠 때 섬이 4~6px 내려갔다가 약 0.8초 동안 흔들리며 돌아옴. 작은 섬일수록 크게.
3. 돌가루: 같은 순간 섬 밑에서 작은 돌이 떨어져 안개 뒤로 사라짐. 그림은 돌 조각 맨 아랫줄을 씀.
4. 하늘 시차(선택): 카메라가 움직일 때만 보이므로 1~3이 먼저.

**아트가 씬에서 할 것**: 지금 배경 한 장을 새 하늘(맨 뒤)과 걷는 길(오브젝트보다 앞)로 나눠 배치, 지금 다리에 놓인 돌과 이펙트 `s5_amb_bridge`를 새 오브젝트와 겹치지 않게 정리.
**확인이 필요한 것**: `CLOUD`는 한 장이 끝에서 반대편으로 넘어가는 방식이라, 띠를 빈틈 없이 이으려면 같은 띠 2~3장을 나란히 놓아야 한다. 코드를 읽고 판단한 것이고 게임에서는 아직 해 보지 않았다.
