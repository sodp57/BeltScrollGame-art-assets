# 20. 스테이지 6 "마계의 문" 그림 — 배경 6장

- 설계: 가로로 밀고 나가며 **땅(용암·붕괴)이 위협하는** 마지막 스테이지(게임 저장소 `art/story/stage6_design.md`).
- **새 대화 하나**에서 아래 순서대로 한 장씩 보내 주세요. 첨부: `refs/stage_bg_layout_guide.png`, `refs/stage1_maps_ref.png`.
- 받은 그림은 `C:\GameDev\inbox\gemini\art\stage6\` 에 번호_이름으로 저장해 주세요(예: `02_lava_field.png`).
- 적·보스는 Claude가 PixelLab으로 만듭니다. 용암 파도·분출·불기둥·낙석은 게임에서 이펙트로 덧그리니 그림에는 그리지 않습니다.

---

### 첫 메시지 (규칙 + 배경 1)
```
I need background art for a 2D pixel art beat 'em up. Attached: (1) a layout guide, (2) four finished backgrounds from stage 1.
Match the stage 1 pixel art style, detail level and color approach exactly, and follow the layout guide in every image.
The setting is the final stage of a medieval fantasy world: the Gate of the Demon Realm. The sky over the ruined kingdom is torn open,
a dark red sky with a huge jagged rift; below it, black obsidian rock, cooled lava crust and channels of molten lava.
Hellish and ominous, but the walkable floor must stay readable.

Rules for ALL backgrounds in this conversation:
- True pixel art with HARD EDGES: every pixel is a crisp square block (the same block size as the stage 1 references),
  flat color clusters, no anti-aliasing, no blur, no soft gradients, no painterly strokes, no photographic texture, no noise.
- The aspect ratio is given per image. Walkable ground is seen from a slight high angle, fairly plain and EVENLY LIT
  (dark grey-brown basalt slabs or cooled lava crust, MEDIUM brightness - clearly lighter than the black rock around it)
  so characters and their shadows stay readable.
- Exits stand on the ground line at the back edge unless the image says otherwise.
- This is a STATIC PLATE: animated things are added later in the game, so draw them in their calm state:
  molten lava is drawn as FLAT orange-red areas with a few darker crust lines, NO glow halo, NO sparks, NO embers, NO smoke, NO fire, NO fog,
  NO lightning. Torches and braziers unlit.
- NO objects on the walkable ground (no rubble, rocks, bones, weapons) - those are added separately.
- NO characters, NO creatures, NO text, NO letters, NO UI, NO watermark, NO border.
- Limited palette (about 40 colors per image). Main colors for the whole stage: lava orange, obsidian black, dark blood-red sky,
  with a little dark violet only inside the rift.

Background 1 - "Broken Bridge" (ULTRA-WIDE 21:9, for example 2520x1080): a long, cracked stone bridge over a lava chasm leading toward the rift.
The bridge deck is the walkable floor across the FULL width. NO railing on the front side: the bottom edge of the deck is a clean straight
stone edge, and below it is the lava chasm far down (things can fall off). The back edge has a low broken parapet with gaps.
Near the LEFT third, one deck plank area looks visibly cracked and patched with dark wood (a hidden way down - keep it subtle).
Behind: the red sky with the jagged rift in the far distance, ruined towers of the kingdom on the horizon. Exit on the far RIGHT end of the bridge.
```

### 다음 메시지들 (같은 대화에서 하나씩)
```
Background 2 - "Lava Field" (ULTRA-WIDE 21:9): same rules. A wide plain of cooled black lava crust. The walkable floor is crust slabs across the full width.
Two narrow straight channels of molten lava cross the floor from back to front (at about 35% and 70% of the width), drawn flat, with a thin dark rim -
they are part of the floor art, characters walk over them. A few dark round vent holes on the floor (about 4, scattered, drawn as black rings, no glow).
Behind: jagged obsidian spires, the red sky. On the back edge near the middle, a narrow side path going between two rock spires (a side exit),
and the main exit on the far RIGHT.
```
```
Background 3 - "Hound's Den" (16:9, for example 1920x1080): same rules. A closed volcanic cave arena, side path. Floor of dark basalt slabs.
Two dark vent holes on the floor (left third and right third). Walls of black rock with orange lava cracks (flat, no glow), gnawed bones
only on the WALLS' ledges (not on the floor). Exit back to the main path on the RIGHT.
```
```
Background 4 - "Hidden Path Under the Bridge" (16:9): same rules. A narrow ledge under the stone bridge: the bridge underside and its huge pillars
above, chains hanging, the lava chasm far below in the background. The floor is a solid stone ledge. One small alcove on the back wall
(a treasure nook, empty). Exit (a ladder-like rock path upward) on the LEFT.
```
```
Background 5 - "Collapsing Hall" (ULTRA-WIDE 21:9, wider is better, for example 3200x1080): same rules. A long hall of a demonic fortress,
black stone and rusted iron, red sky through broken high windows. Walkable floor is cracked dark stone slabs, full width.
The walls are already cracked but STANDING (the collapse is animated in game). Repeating pillars at an even rhythm so the image can be
tiled side by side. Exit on the far RIGHT: a massive dark doorway.
```
```
Background 6 - "Throne of the Abyss" (4:3, for example 1440x1080): same rules. The final boss arena. A round floor of dark obsidian slabs
in front of a huge black throne on a raised dais at the back. Behind the throne: the rift itself, an enormous tear in the red sky with
dark violet inside (flat colors, no glow, no stars). Thin lava lines in the floor seams (flat). Symmetric, open, no exits visible.
```

### 다시 생성이 필요한 경우
- 바닥에 돌·뼈·무기가 있으면: `Same image, but remove every object from the walkable floor.`
- 용암이 빛나거나 불꽃·연기가 있으면: `Same image, but draw the lava as flat orange areas with no glow, no sparks, no smoke.`
- 바닥이 너무 어두우면: `Same image, but make the walkable floor two steps brighter and evenly lit.`
