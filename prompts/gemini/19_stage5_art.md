# 19. 스테이지 5 "공허의 탑" 그림 — 배경 10장

- 설계: 탑 밑에서 꼭대기까지 **계속 위로 오르는** 스테이지(게임 저장소 `art/story/stage5_design.md`).
- **새 대화 하나**에서 아래 순서대로 한 장씩 보내 주세요. 첨부: `refs/stage_bg_layout_guide.png`, `refs/stage1_maps_ref.png`.
- 받은 그림은 `C:\GameDev\inbox\gemini\art\stage5\` 에 번호_이름으로 저장해 주세요(예: `02_spiral_stair.png`).
- 적·보스 그림은 Gemini가 아니라 PixelLab으로 Claude가 만듭니다(리치·해골 법사는 예전 시트 사용). 그래서 캐릭터 대화는 없습니다.
- 세로 그림(2·5번)은 **한 화면 폭**이라 카메라가 위아래로만 움직입니다. 걷는 단이 층층이 보이는 것이 핵심이라, 단이 잘 안 보이면 다시 생성해 주세요.

---

### 첫 메시지 (규칙 + 배경 1)
```
I need background art for a 2D pixel art beat 'em up. Attached: (1) a layout guide, (2) four finished backgrounds from stage 1.
Match the stage 1 pixel art style, detail level and color approach exactly, and follow the layout guide in every image.
The setting is a medieval fantasy world: the Void Tower, a black sorcerer's tower of dark stone and cold silver metal that rises
into a torn purple-black void sky full of slowly floating broken rocks. Dark and ominous, but the walkable floor must stay bright and readable.

Rules for ALL backgrounds in this conversation:
- True pixel art with HARD EDGES: every pixel is a crisp square block (the same block size as the stage 1 references),
  flat color clusters, no anti-aliasing, no blur, no soft gradients, no painterly strokes, no photographic texture, no noise.
- The aspect ratio is given per image. Walkable ground is seen from a slight high angle, fairly plain and EVENLY LIT
  (pale silver-grey stone slabs) so characters and their shadows stay clearly readable even though walls and sky are dark.
- Exits stand on the ground line at the back edge unless the image says otherwise.
- This is a STATIC PLATE: animated things are added later in the game, so draw them in their "off" state:
  NO lit flames (braziers and candles unlit), NO glowing orbs or floating lights, NO lightning, NO fog or mist, NO particles,
  magic runes and crystals drawn DIM (dull dark violet, no halo). The void sky is dark and flat-coloured, no bright stars.
- NO objects on the walkable ground (no rubble, books, barrels, crates) - those are added separately.
- NO characters, NO creatures, NO text, NO letters, NO UI, NO watermark, NO border.
- Limited palette (about 40 colors per image). Main colors for the whole stage: violet, pitch black, cold silver-grey.

Background 1 - "Tower Bridge" (ULTRA-WIDE 21:9, for example 2520x1080): a long stone bridge leading to the huge gate of the Void Tower.
The bridge deck is the walkable floor across the FULL width (pale silver-grey slabs). The bridge has NO railing on the front side:
the bottom edge of the deck is a clean straight stone edge, and below it is only the dark void with floating rocks (things can fall off).
At the back edge of the deck, a low broken stone parapet with gaps. Behind: the void sky, floating rock islands, and on the far RIGHT the
base of the tower with a tall pointed open gateway (the exit, dark inside, on the ground line). A few dark gargoyle statues on the parapet.
```

### 다음 메시지들 (같은 대화에서 하나씩)
```
Background 2 - "Spiral Stair" (TALL PORTRAIT 3:4, for example 1920x2560): same rules. The inside of the round tower, one screen wide,
seen from the same slight high angle. This map has FOUR WALKABLE LEVELS stacked from bottom to top, like a zig-zag staircase:
- LEVEL 0 (bottom): a stone floor across the FULL width along the bottom of the image.
- LEVEL 1: a flat stone landing from the LEFT edge to about 65% of the width, higher up.
- LEVEL 2: a flat stone landing from about 35% of the width to the RIGHT edge, higher again.
- LEVEL 3 (top): a flat stone landing from the LEFT edge to about 65% of the width, near the top, with a pointed doorway in the back wall (the exit).
Each landing has a plain walkable top (about 1/16 of the image height deep) and a FRONT FACE: a clear vertical wall of dark stone blocks,
about as tall as one person (about 1/10 of the image height), straight and horizontal, so it reads as a step people jump up onto.
The open end of each landing (the side away from the wall) has NO railing: a clean stone edge dropping into the dark tower well.
Back wall: curved dark stone with tall narrow windows showing the purple void, unlit iron braziers, dim violet rune bands.
Keep every walkable top plain. Mood: violet, black, silver.
```
```
Background 3 - "Arcane Library" (ULTRA-WIDE 21:9, for example 2520x1080): same rules. A grand library hall inside the tower.
This map has TWO WALKABLE LEVELS:
- LOWER FLOOR: pale silver-grey stone along the bottom of the image across the FULL width.
- GALLERY: behind it (higher in the image), from about 25% to 80% of the width, a raised wooden-and-stone gallery walkway with a plain
  walkable top (about 1/8 of the image height deep). Its FRONT FACE is a vertical wall of carved dark wood and stone, about as tall as one
  person (about 1/6 of the image height), straight and horizontal. No railing on its front edge.
- Back wall: towering bookshelves to the ceiling, ladders, chained tomes, a big dark round window to the void, unlit chandeliers.
- On the far LEFT part of the back wall, one tall bookshelf stands a little forward from the others (it will become a secret door; draw it closed).
- Exit: at the far RIGHT end, a big arched doorway on the back ground line.
Mood: dark violet wood, black, silver, with old gold book spines.
```
```
Background 3b - "Arcane Library, secret shelf open": exactly the same image as Background 3, same size and composition, but the forward
bookshelf on the far left has swung open like a door, revealing a dark stone passage behind it (the exit). Everything else identical.
```
```
Background 4 - "Forbidden Vault" (16:9, for example 1920x1080): same rules. A sealed round chamber where forbidden books are kept.
The floor is a wide circle of pale silver stone with a large DIM engraved magic circle (dull violet lines, no glow) filling the lower 60% -
a boss fight room. Back wall: iron cages holding chained black books, a tall reading lectern, cold candles. Exit on the back ground line,
center: a heavy iron door. Mood: violet, black, rusty iron.
```
```
Background 5 - "Hidden Study" (16:9, for example 1920x1080): same rules. A small quiet study that the curse never reached:
warm wooden floor (plain, evenly lit), a desk with an open holy book, a small white statue of a praying saint, a window with
a gentle pale light (drawn as lighter flat colours, no glow). Exit on the back ground line at the LEFT (a narrow stone passage).
Mood: warm brown, white, soft gold - a calm contrast to the rest of the tower.
```
```
Background 6 - "Tower Shaft Wall": a SEAMLESS VERTICAL LOOP, 16:9 width but TWO screens tall (for example 1920x2160), same style and
static-plate rules. The inside wall of the tower seen while riding a floating stone disc UP through the middle of it, and the image
will be repeated top-to-bottom, so the TOP EDGE AND BOTTOM EDGE MUST MATCH and nothing may be cut in half at those edges.
- Dark stone wall with vertical silver ribs running the full height, dim violet rune bands, iron chains hanging straight down.
- Several big open ARCHED WINDOWS in the left and right parts of the wall showing the purple void sky (enemies will fly in through them).
- No floor, no ground, no platform: only wall from top to bottom. Slightly darker toward the left and right edges.
```
```
Background 7 - "Floating Disc" (16:9, for example 1920x1080), same style. A big round flat floating stone disc carved with a dim
rune circle, seen from the same slight high angle as the floors of this stage. The disc's walkable top fills the bottom 55% of the image
from the left edge to the right edge, plain and evenly lit (pale silver stone). Its front rim is a thick stone edge with dim violet runes.
Everything above and behind the disc is a FLAT SOLID MAGENTA (#FF00FF) background with no shading, so it can be cut out. No objects on the disc.
```
```
Background 8 - "Crumbling Spire" (TALL PORTRAIT 3:4, for example 1920x2560): same rules. The upper spire of the tower, one screen wide,
partly broken open to the void: the back wall has big cracks and missing chunks through which the purple sky shows.
This map has FIVE WALKABLE LEVELS, smaller than in the Spiral Stair, stacked from bottom to top:
- LEVEL 0: a floor across the FULL width at the bottom.
- LEVELS 1 to 4: flat broken stone landings that alternate LEFT (from the left edge to about 60% of the width) and RIGHT
  (from about 40% to the right edge), each one higher than the last, the top one (LEVEL 4) on the RIGHT with a dark archway (the exit).
Each landing: plain walkable top (about 1/18 of the image height deep), FRONT FACE about as tall as one person (about 1/11 of the
image height), straight and horizontal; open ends are broken stone edges with no railing. A few loose stones hang from the
cracked ceiling high above (they will fall later). Mood: violet, black, silver, with more open sky than the Spiral Stair.
```
```
Background 9 - "Void Altar" (4:3, for example 1920x1440): same rules. The open-air summit of the tower: a wide round platform
of pale silver stone with a big DIM engraved ritual circle (violet lines, no glow) filling the lower 65% of the image - the final boss arena.
The front edge of the platform is a clean stone rim with NO railing (the void below). At the back center, a tall black obelisk altar
with dim violet crystals and broken iron chains. Behind and above: the huge torn void sky, a dark swirling rift in the sky
(drawn as flat dark violet and black shapes, no glow), floating broken rocks. Mood: violet, pitch black, silver.
```

---

## Claude가 받은 뒤 하는 일
- 격자 재기 → 게임 배율(384x216 기준 3배) → 층 좌표·바닥 측정 → `make_stage5.py`로 씬 생성 → 게임 캡처.
- 움직이는 것(공허 물결·번개 줄·창문 공허 소용돌이·룬 맥동·촛불·낙하물)은 이펙트 세션이, 적·보스는 PixelLab으로 Claude가.
