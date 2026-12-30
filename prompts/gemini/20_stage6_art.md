# 20. 스테이지 6 "마계의 문" 그림 — 배경 6장 · 용암 발판 4장 · 하늘 2장 · 소품 1장

- 설계: 가로로 밀고 나가며 **땅(용암·붕괴)이 위협하는** 마지막 스테이지(게임 저장소 `art/story/stage6_design.md`).
- **새 대화 하나**에서 아래 순서대로 한 장씩 보내 주세요. 첨부 넷: `refs/stage1_maps_ref.png`(화풍), `refs/stage_bg_layout_guide.png`(방 배치), `refs/stage6_wide_guide.png`(넓은 맵 배치), `refs/stage6_platform_guide.png`(발판 모양).
- 받은 그림은 `C:\GameDev\inbox\gemini\art\stage6\` 에 아래 파일 이름으로 저장해 주세요.
- **반드시 "원본 크기로 다운로드"로 받아 주세요.** 화면에 보이는 그림을 그대로 저장하면 작은 판이 저장됩니다(5스테이지 때 폭 1493으로 받은 적이 있습니다).
- 하늘 자리를 초록(#00FF00)으로 받는 이유: 하늘과 구름을 따로 움직이고, 찢어진 하늘은 이미 있는 움직이는 이펙트를 넣기 위해서입니다.
- 용암 맵은 점프로 건너는 맵이 될 예정이라 배경 판과 발판을 따로 받습니다. 발판 자리는 게임에서 정하므로 나중에 바꿀 수 있습니다.
- 용암 빛·불씨·연기·파도·분출·낙석은 게임 이펙트로 덧그리니 그림에 없어야 합니다. 적·보스도 이 문서에서 만들지 않습니다.

| 순서 | 파일 이름 | 내용 |
|---|---|---|
| 1 | `01_bridge.png` | 부서진 다리 |
| 2 | `02_lava_back.png` | 용암 맵 배경 판(발판 없음) |
| 3 | `03_platforms_big.png` | 큰 발판 2개 |
| 4 | `04_platforms_mid.png` | 중간 발판 4개 |
| 5 | `05_stones_sink.png` | 가라앉는 돌 6개 |
| 6 | `06_rocks_drift.png` | 떠내려가는 바위 2개 |
| 7 | `07_den.png` | 샛길 헬 하운드 굴 |
| 8 | `08_under.png` | 다리 밑 숨겨진 길 |
| 9 | `09_corridor.png` | 무너지는 회랑 |
| 10 | `10_throne.png` | 심연의 옥좌 |
| 11 | `11_sky.png` | 붉은 하늘(네 맵이 같이 씀) |
| 12 | `12_clouds.png` | 구름 띠(네 맵이 같이 씀) |
| 13 | `13_props.png` | 소품 4개(바위 문 · 분출 구멍 · 판자 · 부서진 구멍) |

받을 크기(화면 1.2배에도 바깥이 안 보이는 최소, 더 큰 것은 괜찮습니다):

| 그림 | 비율 | 최소 크기 |
|---|---|---|
| 1 · 2 · 9 · 11 · 12 (넓은 맵, 하늘) | 21:9 | 2304x978 |
| 7 · 8 (방) | 16:9 | 1382x778 |
| 10 (보스방) | 4:3 | 1382x1037 |
| 3 · 4 · 5 · 6 · 13 (조각) | 16:9 | 1920x1080 권장 |

---

### 첫 메시지 (규칙 + 그림 1)
```
I need background art for the final stage of a 2D pixel art beat 'em up. The background plates and the loose pieces are drawn as separate
images, because the pieces will move on their own in the game.
Attached: (1) four finished backgrounds from stage 1 - match their pixel art style and detail level;
(2) the layout guide for ROOM images; (3) the layout guide for ULTRA-WIDE images; (4) the shape guide for the platform pieces.
The guides show positions and shapes only: never copy their labels, lines, flat colors or old scenery.
The floor tint in the room guide only marks the walkable area; it is not the cut-out green described below.
Setting: the Gate of the Demon Realm, at the end of a ruined medieval kingdom. Black obsidian rock, cooled lava crust, rivers of molten lava,
a dark blood-red sky. Hellish and ominous, but the walkable floor must stay readable.

Rules for ALL images in this conversation:
- True pixel art with HARD EDGES: every pixel is a crisp square block, all blocks the same size, aligned to one grid. Flat color clusters,
  no anti-aliasing, no blur, no soft gradients, no painterly strokes, no photographic texture, no noise.
- Block size: ULTRA-WIDE images are about 768 blocks across, ROOM images about 460 blocks across, piece sheets about 384 blocks across.
- Walkable ground is seen from a slight high angle, fairly plain and EVENLY LIT: dark grey-brown basalt of MEDIUM brightness,
  clearly lighter than the black rock around it, so characters and their shadows stay readable.
- NO objects on the walkable ground: no rubble, rocks, bones, weapons or holes.
- Everything is in its calm state: molten lava is FLAT orange-red with a few darker crust lines. NO glow, NO light halo, NO orange light on
  nearby rock, NO sparks, NO embers, NO smoke, NO fire, NO fog, NO waves, NO lightning. Torches and braziers are unlit.
- GREEN means "cut out later": where a prompt asks for green, paint one single flat pure green #00FF00 with no shading and no texture, with a
  hard pixel edge against the art. Never use green, green tints or green reflections inside the art itself.
- NO characters, NO creatures, NO text, NO letters, NO numbers, NO UI, NO watermark, NO border.
- Limited palette, about 40 colors per image: lava orange, obsidian black, grey-brown basalt, dark blood red.

Image 1 - "Broken Bridge" (ULTRA-WIDE 21:9, at least 2520x1080, follow the ULTRA-WIDE guide): a long, cracked stone bridge over a lava chasm.
The bridge deck is the walkable floor across the FULL width, a straight horizontal band. NO railing on the front side: the front edge of the
deck is a clean straight stone edge, and below it is the dark chasm with a little flat lava far down (things can fall off).
The back edge has a low broken parapet with gaps. Behind it, a few ruined towers of the kingdom on the horizon, dark and small.
At the far RIGHT end, a massive broken stone gateway stands on the back edge of the deck (the exit, dark inside).
The ENTIRE sky, also inside the gaps of the parapet and between the towers, is flat pure green #00FF00.
```

### 다음 메시지들 (같은 대화에서 하나씩)
```
Image 2 - "Lava river, empty plate" (ULTRA-WIDE 21:9, at least 2520x1080): same rules. This map is crossed by jumping, and the platforms are
separate images, so this plate has NO walkable floor at all: no platforms, no stepping stones, no islands, no bridge, no path.
- Top 45% of the image: the sky, entirely flat pure green #00FF00.
- From 45% to 70%: far black obsidian spires and a low rocky far shore across the full width, irregular, no doorway, no cave, no focal point.
- From 70% down to the bottom edge: ONE wide river of molten lava, seen from a slight high angle, filling the FULL width and everything down to
  the bottom edge. Flat orange-red with thin, mostly horizontal darker crust lines, larger towards the bottom. Even everywhere, so that a
  platform can be placed at any spot. The shore line at 70% is straight and horizontal.
```
```
Image 3 - "Large platforms" (16:9, for example 1920x1080, follow the platform guide): same rules. TWO separate large platforms of cooled basalt
on a perfectly flat, solid pure green #00FF00 background, one above the other, with wide green space around each. They never touch each other
or the image border. No lava is drawn around them.
Each platform: about 55% of the image width and about 35% of the image height. A wide, flat, plain walkable TOP seen from a slight high angle takes
the upper two thirds of its height; below it is a vertical dark rock FRONT FACE, the lower third. The top is one level surface, with straight
horizontal back and front edges and slightly broken left and right ends. The bottom edge of the front face is a straight horizontal line,
because it stands in lava. Both platforms have the same height and the same top depth, but different cracks and ends.
```
```
Image 4 - "Medium platforms" (16:9): same rules, same flat green background, same rock, same viewing angle and same construction as the large
platforms (plain level top, dark vertical front face, straight bottom edge). FOUR separate medium platforms, 2 columns and 2 rows, each centered
in its cell with wide green space around it. Each is about 28% of the image width and about 30% of the image height. All four have the same height
and the same top depth, but different cracks and ends. No lava, no shadow.
```
```
Image 5 - "Sinking stones" (16:9): same rules, same flat green background, same viewing angle. SIX separate small stepping stones, 3 columns and
2 rows, each centered in its cell with wide green space around it. Each is about 14% of the image width: just enough for one person to stand on.
Flat plain top, thin front face, straight bottom edge. They must look clearly different from the solid platforms, because they sink when
somebody stands on them: rounder outline, thinner, a slightly redder brown, with two or three thin flat dark-orange cracks in the top (no glow).
No lava, no shadow.
```
```
Image 6 - "Drifting rocks" (16:9): same rules, same flat green background, same viewing angle. TWO separate long rocks that drift down the lava
river like rafts, side by side with wide green space between them. Each is about 38% of the image width and about 30% of the image height, wide
enough for a fight. Flat plain level top, low front face, straight bottom edge, and both ends taper like a blunt boat, so they read as floating
and not as solid ground. Different cracks on each. No lava, no shadow, no chains, no wood.
```
```
Image 7 - "Hound's Den" (ROOM 16:9, at least 1920x1080, follow the ROOM guide: floor in the bottom 38%): same rules. A closed volcanic cave arena
with no sky and no green anywhere. Floor of dark basalt slabs across the full width, completely plain, no holes. Walls of black rock with a few
thin flat orange lava cracks (no glow), gnawed bones only on high wall ledges. On the back ground line at the far RIGHT, a dark cave opening (the exit).
```
```
Image 8 - "Hidden Path Under the Bridge" (ROOM 16:9, at least 1920x1080, follow the ROOM guide): same rules. A solid stone ledge under the great
bridge from image 1: the dark underside of the bridge along the top, huge stone pillars, hanging chains, and between the pillars a far black
chasm wall with a little flat lava deep below. No sky and no green anywhere. The ledge is the walkable floor across the full width, plain.
One small empty alcove in the back wall, a little right of the middle. On the back ground line at the far RIGHT, a dark rock passage (the exit).
```
```
Image 9 - "Collapsing Hall" (ULTRA-WIDE 21:9, at least 2520x1080, follow the ULTRA-WIDE guide): same rules. A long hall of a demonic fortress,
black stone and rusted iron. Walkable floor of dark cracked stone slabs across the full width, a straight horizontal band. The walls are cracked but
still STANDING, nothing has fallen (the collapse is animated in the game). Heavy pillars at an even rhythm, and between them tall broken windows.
Everything seen through the windows is flat pure green #00FF00, with no glass. At the far RIGHT, on the back ground line, a massive dark doorway (the exit).
```
```
Image 10 - "Throne of the Abyss" (4:3, at least 1440x1080): same rules. The final boss arena: a wide open floor of dark obsidian and basalt slabs
in the bottom 38% of the image, across the full width, completely plain except for thin flat dark-orange lines in a few seams.
Behind it, in the middle, a huge black throne on a raised dais with a few steps, and broken black pillars on both sides. Symmetric, no exits.
Everything behind the throne and the pillars, all the way to the top, is flat pure green #00FF00 (the torn sky is added in the game):
leave a wide open green area above the throne.
```
```
Image 11 - "Sky only" (ULTRA-WIDE 21:9, at least 2520x1080): same rules, but NO green in this image. An empty dark blood-red sky that fills the
whole image: no rift, no ground, no buildings, no rocks, no sun, no moon, no stars, no separate clouds. Only broad horizontal bands of flat color with
uneven, stepped pixel edges: almost black red (#12060A) at the top, getting slowly lighter downwards to a dull brick red (#74261C) at the bottom.
Nothing brighter than #74261C. Calm and even, no focal point.
```
```
Image 12 - "Cloud band" (ULTRA-WIDE 21:9): same rules. ONE long horizontal band of thin, torn clouds on a perfectly flat, solid pure green #00FF00
background. The band fills only the middle third of the image height; everything above and below is plain green.
Only three dark colors: #2A0C10, #3E1216 and #561A1A. Solid flat shapes with hard edges, NOT transparent. It must TILE seamlessly left to right:
both side edges continue into each other at the same height. No cloud is special or bigger than the others.
```
```
Image 13 - "Loose pieces" (16:9): same rules. FOUR separate objects on a perfectly flat, solid pure green #00FF00 background, 2 columns and 2 rows,
each centered in its cell with wide green space around it, no overlap, no shadow.
- Top left: a natural gateway of black obsidian, two leaning rocks forming an arch, dark inside, seen straight from the front, straight bottom edge,
  about 40% of the image height.
- Top right: a volcanic vent in the floor, a low cracked ring of black rock around a dark hole, seen from the same slight high angle as the
  platforms, a flat oval about 14% of the image width. No lava, no glow.
- Bottom left: a patch of old dark wooden planks nailed over a crack in a stone floor, seen from the same high angle, about 14% of the image width.
- Bottom right: the same patch after it was smashed: the same outline and size, broken plank ends around a black hole.
```

### 다시 생성이 필요한 경우
- 초록에 무늬·그림자가 있으면: `Same image, but every green area must be one single flat color, pure green #00FF00, with no shadow and no gradient.`
- 초록 가장자리가 흐리거나 그림에 초록빛이 묻으면: `Same image, but with hard pixel edges against the green, and no green tint or green reflection on the art.`
- 바닥이나 발판 위에 돌·뼈·무기가 있으면: `Same image, but remove every object from the walkable surfaces.`
- 용암이 빛나거나 불꽃·연기가 있으면: `Same image, but draw the lava as flat orange-red areas with no glow, no light on the rock, no sparks, no smoke.`
- 바닥이 너무 어두우면: `Same image, but make the walkable surfaces two steps brighter and evenly lit.`
- 용암 배경 판에 발판이나 길이 있으면: `Same image, but remove all platforms, stones and paths. The lava river must be empty across the full width.`
- 발판끼리 닿거나 잘렸으면: `Same image, but move the pieces apart, complete, with wide green space around every piece.`
- 발판 윗면이 기울었으면: `Same image, but every top is one level surface with straight horizontal back and front edges.`
- 안내 그림의 글자나 선이 따라 나오면: `Same image, but remove all labels, text and guide lines.`
