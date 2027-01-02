# 네 언어 게임 글 시안 (2027-01-02)

옛날 아케이드 게임처럼 짧게 다시 쓴 글입니다. 게임에는 아직 넣지 않았습니다.
한 번에 최대 2줄, 한 줄은 한국어·일본어·중국어 12자, 영어 24자 안입니다(띄어쓰기 포함).

## 먼저 봐 주세요

1. **줄거리**: 칼데란은 하룻밤에 불탔다 → 마계의 데몬 나이트가 쳐들어왔다 → 문을 열어 준 것은 궁정 마법사(흑주술사) → 세드릭이 쫓는다 → 흑주술사를 베지만 문이 열리고 심연까지 따라온다 → 심연을 물리치고 아침이 온다. 선대 기사단장은 안식을 얻고 세드릭을 지켜 준다.
2. **오프닝 4번 그림에는 기사가 셋**인데 고를 수 있는 것은 세드릭뿐입니다. 그래서 "살아남은 기사 셋. / 세드릭이 앞장선다."로 썼습니다. 그림과 맞고, 나중에 다른 기사를 더해도 그대로 쓸 수 있습니다. 다른 안은 "모두 쓰러지고 / 세드릭만 남았다."인데 그림과 어긋납니다.
3. **새로 넣은 대사**: 이름 없는 검객, 리치, 흑주술사(5스테이지), 심연의 데몬 나이트는 지금 대사가 없어 새로 썼습니다. 지옥 사냥개는 짐승이라 이름만 있습니다.
4. **무기 이름에 아서왕 전설이 남아 있습니다**: 엑스칼리버, 칼리번, 클라렌트, 카른웨난, 펜드래곤의 분노, 아발론의 쌍월, 원탁의 검. 이 시안에서는 그대로 두었습니다.
5. 일본어와 중국어는 원어민이 확인한 글이 아닙니다.

그림 속 글자: 오프닝 그림 6장에는 글자가 없습니다. 타이틀 화면 글은 아직 임시 이름 "BELT SCROLL DEMO"입니다.

파일: `game_text_ko.json` · `game_text_en.json` · `game_text_ja.json` · `game_text_zh_cn.json`(키 구조 같음), `weapon_names.json`.


## 1. 오프닝

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| title_world | 발레리아 왕국 | **칼데란 왕국** |
| opening 1 | 평화로웠던 발레리아.<br>하루아침에 잿더미가 되었다. | **칼데란이 불탔다.<br>단 하룻밤에.** |
| opening 2 | 우리의 자랑스러운 방패,<br>그가 악마에게 영혼을 팔았다. | **마계에서 온 기사.<br>자비는 없었다.** |
| opening 3 | 왕성은 마물의 소굴,<br>'밤의 성'으로 전락했다. | **배신한 마법사가<br>왕성을 넘겼다.** |
| opening 4 | 살아남은 세 명의 기사.<br>복수의 칼날을 벼린다. | **살아남은 기사 셋.<br>세드릭이 앞장선다.** |
| opening 5 | 배신자의 심장에<br>검을 꽂을 때가 왔다. | **목표는 하나.<br>데몬 나이트!** |
| opening 6 | 피로 맺은 맹세.<br>진격하라, 기사들이여! | **검이여, 빛나라!<br>왕국을 되찾아라!** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| title_world | KINGDOM OF CALDERAN | カルデラン王国 | 卡尔德兰王国 |
| opening 1 | CALDERAN BURNED.<br>IN A SINGLE NIGHT. | カルデランは燃えた。<br>たった一夜で。 | 卡尔德兰燃烧了。<br>仅仅一夜之间。 |
| opening 2 | A KNIGHT FROM HELL.<br>HE SHOWED NO MERCY. | 魔界から来た騎士。<br>慈悲はなかった。 | 来自魔界的骑士。<br>毫无慈悲。 |
| opening 3 | THE COURT MAGE<br>SOLD THE CASTLE. | 裏切りの魔術師が<br>城を売り渡した。 | 叛变的宫廷法师<br>出卖了王城。 |
| opening 4 | THREE KNIGHTS LIVED.<br>CEDRIC LEADS THE WAY. | 生き残りし三騎士。<br>先陣はセドリック。 | 幸存的三名骑士。<br>塞德里克打头阵。 |
| opening 5 | ONLY ONE TARGET.<br>THE DEMON KNIGHT! | 狙うはただ一人。<br>デーモンナイト！ | 目标只有一个。<br>恶魔骑士！ |
| opening 6 | SHINE, MY BLADE!<br>TAKE BACK THE KINGDOM! | 剣よ、輝け！<br>王国を取り戻せ！ | 剑啊，闪耀吧！<br>夺回王国！ |

## 2. 보스 대사 (이름 · 등장 · 2페이즈 · 처치)

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| 환영 흑주술사 · 이름 | 환영 흑주술사 | **환영 흑주술사** |
| 환영 흑주술사 · 등장 | 어리석은 불나방들이...<br>이곳이 너희의 무덤이다! | **제물이 또 왔군.** |
| 환영 흑주술사 · 소환 | 깨어나라, 돌의 악마여! | **깨어나라, 석상아!** |
| 환영 흑주술사 · 처치 | 크크... 이건 환영일 뿐.<br>탑에서 기다리마... | **이건 환영일 뿐.<br>탑에서 기다리마.** |
| 데몬 나이트 · 이름 | 데몬 나이트 | **데몬 나이트** |
| 데몬 나이트 · 등장 | 옛 동료들이 왔는가.<br>내 도끼에 피를 바쳐라! | **인간은 필요 없다.** |
| 데몬 나이트 · 2페이즈 | 진정한 공포를 보여주마! | **공포를 보여 주마!** |
| 데몬 나이트 · 처치 | 건방진 벌레 놈들...<br>피의 숲에서 짓밟아주마! | **제법이군, 벌레.<br>숲에서 죽여 주마.** |
| 데몬 나이트 · 마지막(안 씀) | 이럴 수가... 내가...<br>왕국은 이미 끝났다... | **문은... 열린다.** |
| 블러드 오크 · 이름 | 블러드 오크 | **블러드 오크** |
| 블러드 오크 · 등장 | 고기... 신선한 고기!<br>뼈까지 씹어먹어주마! | **신선한 고기다!** |
| 블러드 오크 · 처치 | 으아아악...!<br>피가... 모자라... | **배가... 고프다...** |
| 아라크니드 퀸 · 이름 | 아라크니드 퀸 | **아라크니드 퀸** |
| 아라크니드 퀸 · 등장 | 나의 둥지에 온 것을<br>환영한다, 기사들이여. | **내 둥지에 잘 왔다.** |
| 아라크니드 퀸 · 2페이즈 | 감히 내 다리를...! | **감히 내 다리를!** |
| 아라크니드 퀸 · 처치 | 여왕이 무너지다니...<br>그분은 멈추지 않아... | **내 새끼들아...** |
| 가스통 트롤 광부 · 이름 | 가스통 트롤 광부 | **가스통 트롤 광부** |
| 가스통 트롤 광부 · 등장 | 숨 막히는 곳에 온 걸...<br>환영한다, 벌레들아! | **숨 막혀 죽어라!** |
| 가스통 트롤 광부 · 처치 | 가스통이... 샌다...<br>크억... 숨이... | **가스가... 샌다...** |
| 골리앗 브루트 · 이름 | 골리앗 브루트 | **골리앗 브루트** |
| 골리앗 브루트 · 등장 | 광산을 넘보는 놈들인가.<br>전부 갈아 버려 주마! | **갈아 버려 주마!** |
| 골리앗 브루트 · 2페이즈 | 드릴이 달아오른다! | **드릴이 불탄다!** |
| 골리앗 브루트 · 처치 | 내 광산이... 무너진다...<br>탑의 주인이 가만두지 않아... | **내 광산이...** |
| 융합 구울 · 이름 | 융합 구울 | **융합 구울** |
| 융합 구울 · 등장 | 우린... 가라앉는다...<br>물속은... 너무 춥다... | **물속은... 춥다...** |
| 융합 구울 · 처치 | 드디어... 숨을...<br>따뜻한... 빛이... | **이제... 따뜻해...** |
| 선대 기사단장 · 이름 | 선대 기사단장 | **선대 기사단장** |
| 선대 기사단장 · 등장 | 내 검은... 녹슬지 않았다.<br>배신자를 처단하라! | **문은 내가 지킨다.** |
| 선대 기사단장 · 2페이즈 | 기사단이여, 진격하라! | **기사단, 돌격!** |
| 선대 기사단장 · 처치 | 마침내... 저주가...<br>부디... 탑을... | **저주가 풀렸다.<br>내 힘을 가져가라.** |
| 이름 없는 검객 · 이름 | (새로 넣음) | **이름 없는 검객** |
| 이름 없는 검객 · 등장 | (새로 넣음) | **검을 뽑아라.** |
| 이름 없는 검객 · 2페이즈 | (새로 넣음) | **이제 진심이다.** |
| 이름 없는 검객 · 처치 | (새로 넣음) | **좋은... 승부였다.** |
| 리치 · 이름 | (새로 넣음) | **리치** |
| 리치 · 등장 | (새로 넣음) | **산 자는 나가라.** |
| 리치 · 처치 | (새로 넣음) | **이제... 잠든다...** |
| 흑주술사 · 이름 | (새로 넣음) | **흑주술사** |
| 흑주술사 · 등장 | (새로 넣음) | **왕국? 내가 팔았다.** |
| 흑주술사 · 2페이즈 | (새로 넣음) | **마계는 심연에 먹혔다.** |
| 흑주술사 · 처치 | (새로 넣음) | **문은 열렸다.<br>심연도 따라온다...** |
| 지옥 사냥개 · 이름 | (새로 넣음) | **지옥 사냥개** |
| 심연의 데몬 나이트 · 이름 | (새로 넣음) | **심연의 데몬 나이트** |
| 심연의 데몬 나이트 · 등장 | (새로 넣음) | **이 땅은 내 것이다.** |
| 심연의 데몬 나이트 · 2페이즈 | (새로 넣음) | **모조리 삼켜 주마!** |
| 심연의 데몬 나이트 · 처치 | (새로 넣음) | **벌레 따위에게...** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| 환영 흑주술사 · 이름 | PHANTOM WARLOCK | 幻影の黒魔術師 | 幻影黑术士 |
| 환영 흑주술사 · 등장 | ANOTHER SACRIFICE. | また生贄が来たか。 | 又来了个祭品。 |
| 환영 흑주술사 · 소환 | AWAKEN, STONE FIEND! | 目覚めよ、石像！ | 醒来吧，石像！ |
| 환영 흑주술사 · 처치 | MERELY A PHANTOM.<br>MEET ME IN THE TOWER. | これは幻にすぎん。<br>塔で待っておるぞ。 | 这不过是幻影。<br>我在塔中等你。 |
| 데몬 나이트 · 이름 | DEMON KNIGHT | デーモンナイト | 恶魔骑士 |
| 데몬 나이트 · 등장 | I NEED NO HUMANS. | 人間など要らぬ。 | 人类毫无用处。 |
| 데몬 나이트 · 2페이즈 | NOW KNOW TRUE FEAR! | 恐怖を見せてやる！ | 见识真正的恐惧吧！ |
| 데몬 나이트 · 처치 | NOT BAD, INSECT.<br>DIE IN THE FOREST. | やるな、虫けら。<br>森で殺してやる。 | 不错嘛，虫子。<br>森林就是你的坟墓。 |
| 데몬 나이트 · 마지막(안 씀) | THE GATE... WILL OPEN. | 門は…開く。 | 大门…终将开启。 |
| 블러드 오크 · 이름 | BLOOD ORC | ブラッドオーク | 鲜血兽人 |
| 블러드 오크 · 등장 | FRESH MEAT! | 新鮮な肉だ！ | 新鲜的肉！ |
| 블러드 오크 · 처치 | STILL... HUNGRY... | 腹が…減った… | 肚子…好饿… |
| 아라크니드 퀸 · 이름 | ARACHNID QUEEN | アラクニドクイーン | 蛛后 |
| 아라크니드 퀸 · 등장 | WELCOME TO MY NEST. | 我が巣へようこそ。 | 欢迎来到我的巢穴。 |
| 아라크니드 퀸 · 2페이즈 | HOW DARE YOU! MY LEGS! | よくも私の脚を！ | 竟敢伤我的腿！ |
| 아라크니드 퀸 · 처치 | MY CHILDREN... | 我が子らよ… | 我的孩子们… |
| 가스통 트롤 광부 · 이름 | TROLL MINER | ガストロール鉱夫 | 毒气巨魔矿工 |
| 가스통 트롤 광부 · 등장 | CHOKE AND DIE! | 窒息して死ね！ | 窒息而死吧！ |
| 가스통 트롤 광부 · 처치 | GAS... LEAKING... | ガスが…漏れる… | 毒气…漏了… |
| 골리앗 브루트 · 이름 | GOLIATH BRUTE | ゴリアテ・ブルート | 歌利亚蛮兵 |
| 골리앗 브루트 · 등장 | I'LL GRIND YOU DOWN! | すり潰してやる！ | 把你碾成粉末！ |
| 골리앗 브루트 · 2페이즈 | MY DRILL IS BURNING! | ドリルが燃えるぜ！ | 钻头燃烧起来了！ |
| 골리앗 브루트 · 처치 | MY MINE... | 俺の鉱山が… | 我的矿山… |
| 융합 구울 · 이름 | AMALGAM GHOUL | 融合グール | 融合食尸鬼 |
| 융합 구울 · 등장 | THE WATER... SO COLD... | 水の中は…寒い… | 水里…好冷… |
| 융합 구울 · 처치 | AT LAST... WARMTH... | やっと…暖かい… | 终于…暖和了… |
| 선대 기사단장 · 이름 | PHANTOM COMMANDER | 先代騎士団長 | 前代骑士团长 |
| 선대 기사단장 · 등장 | I GUARD THE GATE. | 門は私が守る。 | 大门由我守护。 |
| 선대 기사단장 · 2페이즈 | KNIGHTS, CHARGE! | 騎士団、突撃！ | 骑士团，冲锋！ |
| 선대 기사단장 · 처치 | THE CURSE IS BROKEN.<br>TAKE MY STRENGTH. | 呪いは解けた。<br>我が力を授けよう。 | 诅咒解除了。<br>收下我的力量吧。 |
| 이름 없는 검객 · 이름 | NAMELESS RONIN | 名もなき剣客 | 无名剑客 |
| 이름 없는 검객 · 등장 | DRAW YOUR SWORD. | 剣を抜け。 | 拔剑吧。 |
| 이름 없는 검객 · 2페이즈 | NOW I FIGHT FOR REAL. | ここからは本気だ。 | 现在我要认真了。 |
| 이름 없는 검객 · 처치 | A FINE... DUEL. | 良い…勝負だった。 | 真是…一场好决斗。 |
| 리치 · 이름 | LICH | リッチ | 巫妖 |
| 리치 · 등장 | BEGONE, LIVING ONE. | 生者は去れ。 | 活人，滚出去。 |
| 리치 · 처치 | NOW... I SLEEP... | やっと…眠れる… | 终于…能长眠了… |
| 흑주술사 · 이름 | BLACK WARLOCK | 黒魔術師 | 黑术士 |
| 흑주술사 · 등장 | THE KINGDOM? I SOLD IT. | 王国？私が売った。 | 王国？我卖掉了。 |
| 흑주술사 · 2페이즈 | THE ABYSS DEVOURED HELL. | 魔界は深淵に喰われた | 魔界已被深渊吞噬。 |
| 흑주술사 · 처치 | THE GATE IS OPEN.<br>THE ABYSS FOLLOWS... | 門は開いた。<br>深淵も来るぞ… | 门已打开。<br>深渊也将随之而来… |
| 지옥 사냥개 · 이름 | HELL HOUND | ヘルハウンド | 地狱犬 |
| 심연의 데몬 나이트 · 이름 | ABYSS DEMON KNIGHT | 深淵の魔騎士 | 深渊恶魔骑士 |
| 심연의 데몬 나이트 · 등장 | THIS LAND IS MINE. | この地は我がものだ。 | 这片土地归我了。 |
| 심연의 데몬 나이트 · 2페이즈 | I'LL DEVOUR YOU ALL! | 全て呑み込んでやる！ | 把一切都吞噬！ |
| 심연의 데몬 나이트 · 처치 | BEATEN BY AN INSECT... | 虫けらごときに… | 竟败给…一只虫子… |

## 3. 스테이지 시작 · 클리어

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| stage1 시작 | 피로 맺은 맹세.<br>진격하라, 기사들이여! | **여기는 밤의 성.<br>왕좌를 되찾아라!** |
| stage2 시작 | 적의 흔적을 쫓아<br>피의 숲에 진입했다. | **놈을 쫓아<br>피의 숲으로!** |
| stage3 시작 | 매캐한 유황 냄새가 진동한다.<br>마석 공급줄을 여기서 끊어라. | **마석 광산이다.<br>보급을 끊어라!** |
| stage4 시작 | 이곳은 옛 기사단의 지하 납골당.<br>억울한 망자들이 떠돌고 있다. | **옛 기사의 납골당.<br>망자가 깨어났다.** |
| stage5 시작 | 사악한 기운이 솟는<br>공허의 탑에 올랐다. | **공허의 탑이다.<br>배신자를 찾아라!** |
| stage6 시작 | 문 너머는 지옥이다.<br>마지막 성전을 시작하라! | **문 너머는 마계.<br>이제 끝을 내라!** |
| stage1_main 클리어 | 배신자를 몰아냈다.<br>하지만 끝이 아니다.<br>더 깊은 어둠을 향해 진격하라. | **놈이 숲으로 달아났다.<br>뒤를 쫓아라!** |
| stage1_side 클리어 | 주술사의 숨통을 끊었다.<br>보물고의 봉인이 풀렸다.<br>숨겨진 힘을 얻어 진격하라! | **환영을 물리쳤다.<br>보물고가 열렸다!** |
| stage2 클리어 | 마수를 쓰러뜨렸다.<br>적들의 보급로가<br>광산에 있음을 알아냈다. | **거미 여왕을 베었다.<br>다음은 마석 광산.** |
| stage3 클리어 | 광산을 무너뜨렸다.<br>마석은 흑주술사에게 흘러갔다.<br>무너진 바닥 아래 묘소가 있었다. | **광산이 무너졌다.<br>아래는 납골당이다.** |
| stage4 클리어 | 기사들의 원혼은 안식을 찾았다.<br>모든 저주의 근원은 탑 꼭대기에 있다.<br>다음은 놈이 있는 공허의 탑이다. | **단장의 영혼이<br>너를 지켜 준다.** |
| stage5 클리어 | 주술사의 숨통을 끊었다.<br>하지만 마계의 문은<br>이미 열리고 말았다. | **배신자를 베었다.<br>그러나 문이 열렸다.** |
| stage6 클리어 | 마왕의 힘이 흩어졌다.<br>왕국에 아침이 온다. | **심연이 흩어졌다.<br>왕국에 아침이 온다.** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| stage1 시작 | THE CASTLE OF NIGHT.<br>RECLAIM THE THRONE! | ここは夜の城。<br>玉座を取り戻せ！ | 这里是夜之城。<br>夺回王座！ |
| stage2 시작 | AFTER HIM! INTO<br>THE BLOOD FOREST! | 奴を追って<br>血の森へ！ | 追击敌人，<br>进入鲜血森林！ |
| stage3 시작 | THE MAGIC STONE MINE.<br>CUT THEIR SUPPLY! | 魔石の鉱山だ。<br>補給を断て！ | 这里是魔石矿山。<br>切断补给！ |
| stage4 시작 | CRYPT OF OLD KNIGHTS.<br>THE DEAD HAVE RISEN. | 古き騎士の納骨堂。<br>死者が目覚めた。 | 古代骑士的墓穴。<br>亡者苏醒了。 |
| stage5 시작 | THE TOWER OF VOID.<br>FIND THE TRAITOR! | 虚無の塔だ。<br>裏切り者を探せ！ | 这里是虚空之塔。<br>找出叛徒！ |
| stage6 시작 | HELL LIES BEYOND.<br>END THIS NOW! | 門の先は魔界。<br>決着をつけろ！ | 门后便是魔界。<br>做个了断吧！ |
| stage1_main 클리어 | HE FLED TO THE FOREST.<br>AFTER HIM! | 奴は森へ逃げた。<br>後を追え！ | 他逃进了森林。<br>追上去！ |
| stage1_side 클리어 | THE PHANTOM IS GONE.<br>THE VAULT IS OPEN! | 幻影を退けた。<br>宝物庫が開いた！ | 击退了幻影。<br>宝库打开了！ |
| stage2 클리어 | THE QUEEN IS SLAIN.<br>NEXT, THE MINE. | 蜘蛛の女王を斬った。<br>次は魔石の鉱山。 | 斩杀了蛛后。<br>下一站，魔石矿山。 |
| stage3 클리어 | THE MINE HAS FALLEN.<br>A CRYPT LIES BELOW. | 鉱山は崩れた。<br>下には納骨堂が。 | 矿山坍塌了。<br>下面是一座墓穴。 |
| stage4 클리어 | THE COMMANDER'S SOUL<br>WILL PROTECT YOU. | 団長の魂が<br>お前を守る。 | 团长的灵魂<br>将守护你。 |
| stage5 클리어 | THE TRAITOR IS DEAD.<br>BUT THE GATE IS OPEN. | 裏切り者を斬った。<br>だが門は開いた。 | 斩杀了叛徒。<br>但大门已经打开。 |
| stage6 클리어 | THE ABYSS FADES.<br>DAWN IS COMING. | 深淵は散った。<br>王国に朝が来る。 | 深渊消散了。<br>王国迎来清晨。 |

## 4. 길 안내 자막

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| vault_open | 굳게 닫혔던 보물고의<br>거대한 문이 열렸다. | **보물고의 문이<br>열렸다!** |
| secret_passage | 비밀 통로를 지났다.<br>왕좌의 방이 나타났다! | **비밀 통로의 끝.<br>왕좌의 방이다!** |
| stage2_branch | 어느 길로 갈 것인가? | **어느 길로 갈까?** |
| stage2_secret | 숨겨진 지하 창고를<br>마침내 발견했다. | **숨겨진 창고다!** |
| stage3_branch | 위험한 가스실, 무언가 숨겨져 있다. | **가스실에 뭔가 있다.** |
| stage3_secret | 광산 소장의 비밀 금고다.<br>쓸 만한 걸 챙겨 가자. | **소장의 금고다!** |
| stage3_collapse | 이 폭발이면 광산도 끝이다.<br>어서 빠져나가야 해! | **광산이 무너진다!<br>어서 나가라!** |
| stage4_branch | 금 간 벽 너머에 무언가 있다. | **금 간 벽이 있다.** |
| stage4_secret | 저주가 닿지 않은 성스러운 제단이군.<br>선대의 유품을 빌려 가도록 하지. | **저주 없는 제단이다.<br>유품을 빌려 가자.** |
| stage4_seal | 단장님, 이제 편히 잠드소서.<br>탑으로 가는 봉인이 마침내 풀렸다. | **단장님, 편히 쉬소서.<br>탑의 봉인이 풀렸다.** |
| stage5_branch | 책장 너머에서 마력이 새어 나온다. | **책장 뒤에 길이 있다.** |
| stage5_secret | 금서를 지키던 성자의 축복이다.<br>빛이 함께하길. | **성자의 축복이다.** |
| stage5_void | 탑이 무너진다!<br>꼭대기까지 올라가라! | **탑이 무너진다!<br>위로 올라가라!** |
| stage6_branch | 용암 너머에서 짐승의 숨소리가 들린다. | **짐승의 숨소리다...** |
| stage6_secret | 바람을 품은 장화다.<br>몸이 가벼워진다. | **바람의 장화다!<br>몸이 가벼워진다.** |
| stage6_collapse | 회랑이 무너진다!<br>멈추지 마라! | **길이 무너진다!<br>멈추지 마라!** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| vault_open | THE VAULT DOOR<br>IS OPEN! | 宝物庫の扉が<br>開いた！ | 宝库的大门<br>打开了！ |
| secret_passage | THE PASSAGE ENDS.<br>THE THRONE ROOM! | 隠し通路の先は<br>玉座の間だ！ | 密道的尽头，<br>正是王座之间！ |
| stage2_branch | WHICH WAY? | どちらへ行く？ | 走哪条路？ |
| stage2_secret | A HIDDEN CELLAR! | 隠し倉庫だ！ | 隐藏的仓库！ |
| stage3_branch | SOMETHING'S IN THE GAS. | ガス室に何かある。 | 毒气室里有东西。 |
| stage3_secret | THE OVERSEER'S VAULT! | 所長の金庫だ！ | 矿长的金库！ |
| stage3_collapse | THE MINE IS FALLING!<br>GET OUT NOW! | 鉱山が崩れる！<br>早く脱出しろ！ | 矿山要塌了！<br>快逃出去！ |
| stage4_branch | THERE'S A CRACKED WALL. | ひび割れた壁がある。 | 有一面开裂的墙。 |
| stage4_secret | AN UNCURSED ALTAR.<br>BORROW THE RELICS. | 呪いなき祭壇だ。<br>遺品を借りよう。 | 未被诅咒的祭坛。<br>借用遗物吧。 |
| stage4_seal | REST WELL, COMMANDER.<br>THE TOWER IS UNSEALED. | 団長、安らかに。<br>塔の封印が解けた。 | 团长，请安息。<br>高塔的封印解除了。 |
| stage5_branch | A PATH BEHIND THE BOOKS. | 本棚の裏に道がある。 | 书架后面有路。 |
| stage5_secret | A SAINT'S BLESSING. | 聖者の祝福だ。 | 圣者的祝福。 |
| stage5_void | THE TOWER IS FALLING!<br>CLIMB TO THE TOP! | 塔が崩れる！<br>上へ登れ！ | 高塔要塌了！<br>往上爬！ |
| stage6_branch | A BEAST IS BREATHING... | 獣の息づかいだ… | 有野兽的喘息声… |
| stage6_secret | THE BOOTS OF WIND!<br>YOU FEEL LIGHTER. | 風のブーツだ！<br>体が軽くなる。 | 疾风之靴！<br>身体变轻了。 |
| stage6_collapse | THE PATH IS FALLING!<br>DON'T STOP! | 道が崩れる！<br>止まるな！ | 道路要塌了！<br>别停下！ |

## 5. 엔딩 · 게임 오버

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| ending 1 | 잿더미 위로<br>첫 햇살이 내렸다. | **문이 닫혔다.<br>아침이 왔다.** |
| ending 2 | 피의 맹세는<br>마침내 지켜졌다. | **심연은 사라지고<br>맹세는 지켜졌다.** |
| ending 3 | 발레리아는<br>다시 일어설 것이다. | **칼데란은<br>다시 일어선다.** |
| the_end | THE END | **THE END** |
| game_over | 여기서 무너질 텐가... | **여기서 끝인가...** |
| continue | 다시 일어서라! | **다시 일어서라!** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| ending 1 | THE GATE IS SHUT.<br>MORNING HAS COME. | 門は閉じた。<br>朝が来た。 | 大门关闭了。<br>清晨来临。 |
| ending 2 | THE ABYSS IS GONE.<br>THE OATH IS KEPT. | 深淵は消えた。<br>誓いは果たされた。 | 深渊消散，<br>誓言已兑现。 |
| ending 3 | CALDERAN<br>WILL RISE AGAIN. | カルデランは<br>再び立ち上がる。 | 卡尔德兰<br>将再次崛起。 |
| the_end | THE END | THE END | THE END |
| game_over | IS THIS THE END...? | ここまでか… | 到此为止了吗… |
| continue | RISE AGAIN! | 立ち上がれ！ | 再次站起来！ |

## 6. 주인공

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| 세드릭 · 이름 | 아서 | **세드릭** |
| 세드릭 · 소개 | 균형 잡힌 검술의 천재 기사 | **칼데란의 선봉 기사** |
| 세드릭 · 기폭파 | 빛이여, 솟구쳐라! | **빛이여, 솟아라!** |
| 가웨인 · 이름 | 가웨인 | **가웨인** |
| 가웨인 · 소개 | 압도적인 파괴력의 거전사 | **힘센 거구의 전사** |
| 가웨인 · 기폭파 | 전부 부숴주마! | **전부 부숴 주마!** |
| 랜슬롯 · 이름 | 랜슬롯 | **랜슬롯** |
| 랜슬롯 · 소개 | 빠르고 치명적인 암살 기사 | **빠르고 날카로운 기사** |
| 랜슬롯 · 기폭파 | 바람을 가른다! | **바람을 가른다!** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| 세드릭 · 이름 | CEDRIC | セドリック | 塞德里克 |
| 세드릭 · 소개 | VANGUARD OF CALDERAN | 王国の先陣を切る騎士 | 卡尔德兰先锋骑士 |
| 세드릭 · 기폭파 | RISE, LIGHT! | 光よ、昇れ！ | 光啊，升起吧！ |
| 가웨인 · 이름 | GAWAIN | ガウェイン | 高文 |
| 가웨인 · 소개 | A GIANT OF RAW POWER | 剛力の巨漢戦士 | 力大无穷的巨汉 |
| 가웨인 · 기폭파 | I'LL CRUSH YOU ALL! | 全て砕いてやる！ | 全部粉碎！ |
| 랜슬롯 · 이름 | LANCELOT | ランスロット | 兰斯洛特 |
| 랜슬롯 · 소개 | A SWIFT, DEADLY KNIGHT | 素早く鋭い騎士 | 迅捷致命的骑士 |
| 랜슬롯 · 기폭파 | I CUT THE WIND! | 風を断つ！ | 斩断疾风！ |

## 7. 아이템 (이름 / 설명)

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| Small Potion | 하급 생명수<br>체력을 조금 회복한다. | **하급 생명수<br>체력 조금 회복** |
| Super Potion | 상급 생명수<br>체력을 크게 회복한다. | **상급 생명수<br>체력 크게 회복** |
| Mana Potion | 마나의 물약<br>마나를 회복한다. | **마나의 물약<br>마나 회복** |
| Blessing | 신성한 축복<br>잠시 공격이 강해진다. | **신성한 축복<br>잠시 공격력 상승** |
| Haste | 바람의 영약<br>잠시 이동이 빨라진다. | **바람의 영약<br>잠시 속도 상승** |
| Chicken Leg | 고기구이<br>체력을 회복하는 식량. | **고기구이<br>체력 회복** |
| Boots of Speed | 가죽 장화<br>이동 속도가 빨라진다. | **가죽 장화<br>이동 속도 상승** |
| Boots of Wind | 바람의 장화<br>바람을 품어 몸이 가벼워진다. | **바람의 장화<br>속도 크게 상승** |
| Chain Mail | 사슬 갑옷<br>방어력이 상승한다. | **사슬 갑옷<br>방어력 상승** |
| Plate Armor | 판금 갑옷<br>방어력이 크게 오른다. | **판금 갑옷<br>방어 상승, 조금 느림** |
| Leather Cap | 가죽 모자<br>방어력이 조금 오른다. | **가죽 모자<br>방어력 조금 상승** |
| Iron Helm | 강철 투구<br>방어력이 상승한다. | **강철 투구<br>방어력 상승** |
| Wooden Shield | 나무 방패<br>적의 공격을 막아낸다. | **나무 방패<br>방어력 상승** |
| Tower Shield | 타워 실드<br>공격을 견고하게 막는다. | **타워 실드<br>방어 상승, 조금 느림** |
| Ring of Strength | 힘의 반지<br>공격력이 상승한다. | **힘의 반지<br>공격력 상승** |
| Ring of Vitality | 생명의 반지<br>최대 체력이 늘어난다. | **생명의 반지<br>최대 체력 상승** |
| Silver Oath Ring | (새로 넣음) | **은빛 맹세 반지<br>망자·유령에 강함** |
| Dagger | 투척 단검<br>멀리 있는 적을 맞춘다. | **투척 단검<br>멀리 던진다** |
| Hammer | 투척 망치<br>적을 기절시키는 망치. | **투척 망치<br>적을 기절시킨다** |
| Small Oil | 화염병<br>던지면 불길이 일어난다. | **화염병<br>던지면 불이 난다** |
| Large Oil | 지옥 화염병<br>거대한 불길을 일으킨다. | **지옥 화염병<br>큰 불길이 인다** |
| Sword | 브로드소드<br>바닥에 떨어진 낡은 검. | **브로드소드<br>낡은 검** |
| Gem | 붉은 보석<br>높은 점수를 얻는다. | **붉은 보석<br>높은 점수** |
| Gold | 금화<br>점수를 얻는다. | **금화<br>점수** |
| Key | 철 열쇠<br>잠긴 상자를 열 수 있다. | **철 열쇠<br>잠긴 상자를 연다** |
| Ancient Ring | 고대 수호자의 반지<br>모든 능력치가 상승한다. | **고대 수호자의 반지<br>모든 능력 상승** |
| Leather Gloves | 가죽 장갑<br>공격력이 조금 오른다. | **가죽 장갑<br>공격력 조금 상승** |
| Bronze Bracer | 청동 팔찌<br>방어력이 조금 오른다. | **청동 팔찌<br>방어력 조금 상승** |
| Ruby Pendant | 루비 목걸이<br>최대 체력이 조금 늘어난다. | **루비 목걸이<br>최대 체력 조금 상승** |
| Feather Charm | 깃털 부적<br>발걸음이 조금 가벼워진다. | **깃털 부적<br>속도 조금 상승** |
| Silver Circlet | 은 머리띠<br>최대 체력이 조금 늘어난다. | **은 머리띠<br>최대 체력 조금 상승** |
| Padded Vest | 누빔 조끼<br>방어력이 조금 오른다. | **누빔 조끼<br>방어력 조금 상승** |
| Buckler | 버클러<br>작고 가벼운 방패. 방어력이 조금 오른다. | **버클러<br>방어력 조금 상승** |
| Holy Relic | 성광의 성유물<br>화면의 모든 적을 빛으로 태운다. | **성광의 성유물<br>빛으로 모두 태운다** |
| Thunder Rod | 뇌전의 지팡이<br>적마다 벼락 기둥을 내리꽂는다. | **뇌전의 지팡이<br>적마다 벼락이 친다** |
| Meteor Orb | 운석의 보주<br>하늘에서 운석을 떨어뜨린다. | **운석의 보주<br>운석을 떨어뜨린다** |
| Frost Horn | 서리의 뿔피리<br>얼음 파도로 적을 느리게 한다. | **서리의 뿔피리<br>얼음으로 늦춘다** |
| Inferno Scroll | 업화의 두루마리<br>화염 고리로 적을 불태운다. | **업화의 두루마리<br>불 고리로 태운다** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| Small Potion | MINOR POTION<br>RESTORES SOME HP | 下級生命水<br>体力を少し回復 | 初级生命水<br>恢复少量体力 |
| Super Potion | MAJOR POTION<br>RESTORES MUCH HP | 上級生命水<br>体力を大きく回復 | 高级生命水<br>恢复大量体力 |
| Mana Potion | MANA POTION<br>RESTORES MP | マナの薬<br>マナを回復 | 魔力药水<br>恢复魔力 |
| Blessing | DIVINE BLESSING<br>ATTACK UP FOR A WHILE | 神聖な祝福<br>しばらく攻撃力上昇 | 神圣祝福<br>短时间提升攻击 |
| Haste | WIND ELIXIR<br>SPEED UP FOR A WHILE | 風の霊薬<br>しばらく速度上昇 | 疾风灵药<br>短时间提升速度 |
| Chicken Leg | ROAST MEAT<br>RESTORES HP | 焼き肉<br>体力を回復 | 烤肉<br>恢复体力 |
| Boots of Speed | LEATHER BOOTS<br>SPEED UP | 革のブーツ<br>移動速度上昇 | 皮靴<br>提升移动速度 |
| Boots of Wind | BOOTS OF WIND<br>SPEED UP (BIG) | 風のブーツ<br>速度が大きく上昇 | 疾风之靴<br>大幅提升速度 |
| Chain Mail | CHAIN MAIL<br>DEFENSE UP | 鎖かたびら<br>防御力上昇 | 锁子甲<br>提升防御 |
| Plate Armor | PLATE ARMOR<br>DEFENSE UP, BUT SLOWER | 板金鎧<br>防御上昇、少し遅い | 板甲<br>提升防御，略减速 |
| Leather Cap | LEATHER CAP<br>DEFENSE UP (SMALL) | 革の帽子<br>防御力が少し上昇 | 皮帽<br>略微提升防御 |
| Iron Helm | IRON HELM<br>DEFENSE UP | 鋼の兜<br>防御力上昇 | 钢铁头盔<br>提升防御 |
| Wooden Shield | WOODEN SHIELD<br>DEFENSE UP | 木の盾<br>防御力上昇 | 木盾<br>提升防御 |
| Tower Shield | TOWER SHIELD<br>DEFENSE UP, BUT SLOWER | タワーシールド<br>防御上昇、少し遅い | 塔盾<br>提升防御，略减速 |
| Ring of Strength | RING OF POWER<br>ATTACK UP | 力の指輪<br>攻撃力上昇 | 力量之戒<br>提升攻击 |
| Ring of Vitality | RING OF LIFE<br>MAX HP UP | 生命の指輪<br>最大体力上昇 | 生命之戒<br>提升最大体力 |
| Silver Oath Ring | SILVER OATH RING<br>STRONG VS THE UNDEAD | 銀の誓いの指輪<br>死者と亡霊に強い | 银誓之戒<br>克制亡者与幽灵 |
| Dagger | THROWING DAGGER<br>THROWN FROM AFAR | 投げ短剣<br>遠くへ投げる | 投掷短剑<br>可远距离投掷 |
| Hammer | THROWING HAMMER<br>STUNS ENEMIES | 投げ槌<br>敵を気絶させる | 投掷锤<br>使敌人眩晕 |
| Small Oil | FIRE FLASK<br>BURSTS INTO FLAMES | 火炎瓶<br>投げると燃え上がる | 火焰瓶<br>投掷后起火 |
| Large Oil | HELLFIRE FLASK<br>A HUGE BLAZE | 地獄の火炎瓶<br>大きな炎が上がる | 地狱火焰瓶<br>燃起熊熊大火 |
| Sword | BROADSWORD<br>AN OLD SWORD | ブロードソード<br>古びた剣 | 阔剑<br>一把旧剑 |
| Gem | RUBY GEM<br>BIG SCORE | 紅い宝石<br>高得点 | 红宝石<br>获得高分 |
| Gold | GOLD COIN<br>SCORE | 金貨<br>得点 | 金币<br>获得分数 |
| Key | IRON KEY<br>OPENS LOCKED CHESTS | 鉄の鍵<br>鍵付きの箱を開ける | 铁钥匙<br>打开上锁的箱子 |
| Ancient Ring | ANCIENT RING<br>ALL STATS UP | 古代守護者の指輪<br>全能力上昇 | 古代守护者之戒<br>提升所有能力 |
| Leather Gloves | LEATHER GLOVES<br>ATTACK UP (SMALL) | 革の手袋<br>攻撃力が少し上昇 | 皮手套<br>略微提升攻击 |
| Bronze Bracer | BRONZE BRACER<br>DEFENSE UP (SMALL) | 青銅の腕輪<br>防御力が少し上昇 | 青铜护腕<br>略微提升防御 |
| Ruby Pendant | RUBY PENDANT<br>MAX HP UP (SMALL) | ルビーの首飾り<br>最大体力が少し上昇 | 红宝石项链<br>略微提升最大体力 |
| Feather Charm | FEATHER CHARM<br>SPEED UP (SMALL) | 羽のお守り<br>速度が少し上昇 | 羽毛护符<br>略微提升速度 |
| Silver Circlet | SILVER CIRCLET<br>MAX HP UP (SMALL) | 銀の髪飾り<br>最大体力が少し上昇 | 银头环<br>略微提升最大体力 |
| Padded Vest | PADDED VEST<br>DEFENSE UP (SMALL) | 綿入りの胴着<br>防御力が少し上昇 | 棉甲背心<br>略微提升防御 |
| Buckler | BUCKLER<br>DEFENSE UP (SMALL) | バックラー<br>防御力が少し上昇 | 小圆盾<br>略微提升防御 |
| Holy Relic | HOLY RELIC<br>LIGHT BURNS ALL FOES | 聖光の聖遺物<br>光で全ての敵を焼く | 圣光遗物<br>以圣光灼烧全体 |
| Thunder Rod | THUNDER ROD<br>BOLTS STRIKE EACH FOE | 雷電の杖<br>敵ごとに雷が落ちる | 雷电之杖<br>雷击每个敌人 |
| Meteor Orb | METEOR ORB<br>CALLS DOWN METEORS | 隕石の宝珠<br>隕石を落とす | 陨石宝珠<br>召唤陨石坠落 |
| Frost Horn | FROST HORN<br>ICE SLOWS ENEMIES | 霜の角笛<br>氷で敵を遅くする | 寒霜号角<br>冰霜减缓敌人 |
| Inferno Scroll | INFERNO SCROLL<br>A RING OF FIRE | 業火の巻物<br>炎の輪で敵を焼く | 业火卷轴<br>火环灼烧敌人 |

## 8. 적 이름

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| bandit | 붉은 산적 | **붉은 산적** |
| archer | 붉은 궁수 | **붉은 궁수** |
| assassin | 검은 암살자 | **검은 암살자** |
| brute | 대머리 거한 | **대머리 거한** |
| gargoyle | 돌 가고일 | **돌 가고일** |
| forest_wolf | 숲 늑대 | **숲 늑대** |
| poison_goblin | 맹독 고블린 | **맹독 고블린** |
| heavy_merc | 중무장 용병 | **중무장 용병** |
| bomb_goblin | 폭탄 고블린 | **폭탄 고블린** |
| mask_enforcer | 방독면 집행관 | **방독면 집행관** |
| rust_golem | 녹슨 철골렘 | **녹슨 철골렘** |
| skeleton | 해골 병사 | **해골 병사** |
| wraith | 원한 맺힌 유령 | **원한 맺힌 유령** |
| ghoul | 오수 구울 | **오수 구울** |
| minotaur | 미노타우르스 도끼병 | **미노타우르스 도끼병** |
| dullahan | 듀라한 창병 | **듀라한 창병** |
| skel_mage | 해골 법사 | **해골 법사** |
| grimoire | 날아다니는 마법서 | **날아다니는 마법서** |
| elite_knight | (새로 넣음) | **정예 기사** |
| fire_spirit | (새로 넣음) | **불의 정령** |
| spiderling | (새로 넣음) | **새끼 거미** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| bandit | RED BANDIT | 赤い山賊 | 红衣山贼 |
| archer | RED ARCHER | 赤い弓兵 | 红衣弓手 |
| assassin | BLACK ASSASSIN | 黒い暗殺者 | 黑衣刺客 |
| brute | BALD BRUTE | 禿頭の巨漢 | 秃头巨汉 |
| gargoyle | STONE GARGOYLE | 石のガーゴイル | 石像鬼 |
| forest_wolf | FOREST WOLF | 森の狼 | 森林狼 |
| poison_goblin | POISON GOBLIN | 猛毒ゴブリン | 剧毒哥布林 |
| heavy_merc | HEAVY MERC | 重装傭兵 | 重装佣兵 |
| bomb_goblin | BOMB GOBLIN | 爆弾ゴブリン | 炸弹哥布林 |
| mask_enforcer | MASK ENFORCER | 防毒面の執行官 | 防毒面具执行官 |
| rust_golem | RUST GOLEM | 錆びた鉄ゴーレム | 锈铁魔像 |
| skeleton | SKELETON SOLDIER | 骸骨兵 | 骷髅士兵 |
| wraith | VENGEFUL WRAITH | 怨みの亡霊 | 怨灵 |
| ghoul | SLUDGE GHOUL | 汚水グール | 污水食尸鬼 |
| minotaur | MINOTAUR AXEMAN | ミノタウロス斧兵 | 牛头人斧兵 |
| dullahan | DULLAHAN LANCER | デュラハン槍兵 | 无头骑士枪兵 |
| skel_mage | SKELETON MAGE | 骸骨魔術師 | 骷髅法师 |
| grimoire | FLYING GRIMOIRE | 空飛ぶ魔導書 | 飞天魔导书 |
| elite_knight | ELITE KNIGHT | 精鋭騎士 | 精英骑士 |
| fire_spirit | FIRE SPIRIT | 炎の精霊 | 火焰精灵 |
| spiderling | SPIDERLING | 子グモ | 小蜘蛛 |

## 9. 크레딧 제목

**한국어**

| 자리 | 지금 | 새 글 |
|---|---|---|
| 0.title | 발레리아 왕국 | **칼데란 왕국** |
| 1.title | 만든 사람 | **만든 사람** |
| 2.title | 도트 그림 | **도트 그림** |
| 3.title | 배경·이야기 초안 | **배경·이야기 초안** |
| 4.title | 이펙트 도구 | **이펙트 도구** |
| 5.title | 효과음 (CC0) | **효과음 (CC0)** |
| 6.title | 글꼴 | **글꼴** |
| 7.title | 엔진 | **엔진** |
| 8.title | 개발 도우미 | **개발 도우미** |
| 9.lines | 플레이해 주셔서 감사합니다. | **플레이 감사합니다!** |

**영어 · 일본어 · 중국어**

| 자리 | English | 日本語 | 简体中文 |
|---|---|---|---|
| 0.title | KINGDOM OF CALDERAN | カルデラン王国 | 卡尔德兰王国 |
| 1.title | CREATED BY | 制作 | 制作 |
| 2.title | PIXEL ART | ドット絵 | 像素美术 |
| 3.title | BACKGROUND/STORY DRAFT | 背景・物語の草案 | 背景与剧情草案 |
| 4.title | EFFECT TOOLS | エフェクトツール | 特效工具 |
| 5.title | SOUND EFFECTS (CC0) | 効果音 (CC0) | 音效 (CC0) |
| 6.title | FONTS | フォント | 字体 |
| 7.title | ENGINE | エンジン | 引擎 |
| 8.title | DEV ASSISTANT | 開発アシスタント | 开发助手 |
| 9.lines | THANKS FOR PLAYING! | 遊んでくれて感謝！ | 感谢游玩！ |

## 10. 무기 이름 48개 (한국어·영어는 지금 그대로)

| 한국어 | English | 日本語 | 简体中文 |
|---|---|---|---|
| 용비늘 도끼 | Dragonscale Axe | 竜鱗の斧 | 龙鳞斧 |
| 황금 나비도끼 | Golden Butterfly Axe | 黄金の蝶斧 | 黄金蝶斧 |
| 피의 맹세 도끼 | Bloodoath Axe | 血の誓いの斧 | 血誓之斧 |
| 푸른 강철 라브리스 | Bluesteel Labrys | 青鋼のラブリュス | 蓝钢双刃斧 |
| 서리 쌍날도끼 | Frostcleaver | 霜の双刃斧 | 寒霜双刃斧 |
| 폭풍 양날도끼 | Stormcleaver | 嵐の両刃斧 | 风暴双刃斧 |
| 강철 양날도끼 | Steel Double Axe | 鋼の両刃斧 | 钢制双刃斧 |
| 띠쇠 양날도끼 | Banded Double Axe | 鉄帯の両刃斧 | 铁箍双刃斧 |
| 초승달 양날도끼 | Crescent Double Axe | 三日月の両刃斧 | 新月双刃斧 |
| 성문 파괴자 | Gatebreaker | 城門砕き | 破门者 |
| 나무꾼의 양날도끼 | Woodsman's Double Axe | 木こりの両刃斧 | 樵夫双刃斧 |
| 무쇠 양날도끼 | Iron Double Axe | 鉄の両刃斧 | 铁制双刃斧 |
| 광부의 양날도끼 | Miner's Double Axe | 鉱夫の両刃斧 | 矿工双刃斧 |
| 병사의 양날도끼 | Footman's Double Axe | 兵士の両刃斧 | 士兵双刃斧 |
| 펜드래곤의 분노 | Pendragon's Wrath | ペンドラゴンの怒り | 潘德拉贡之怒 |
| 아발론의 쌍월 | Twin Moons of Avalon | アヴァロンの双月 | 阿瓦隆双月 |
| 사자왕의 검 | Lionheart Blade | 獅子王の剣 | 狮心王之剑 |
| 황혼의 장검 | Twilight Longsword | 黄昏の長剣 | 黄昏长剑 |
| 원탁의 검 | Round Table Sword | 円卓の剣 | 圆桌之剑 |
| 푸른 강철 장검 | Bluesteel Longsword | 青鋼の長剣 | 蓝钢长剑 |
| 은빛 맹세검 | Silver Oath Blade | 銀の誓いの剣 | 银誓之剑 |
| 바람 가르는 검 | Galecutter | 風切りの剣 | 断风剑 |
| 강철 롱소드 | Steel Longsword | 鋼のロングソード | 钢制长剑 |
| 기사단 롱소드 | Order Longsword | 騎士団の長剣 | 骑士团长剑 |
| 넓은날 롱소드 | Broadblade Longsword | 幅広の長剣 | 宽刃长剑 |
| 성채 수호검 | Keep Warden's Sword | 城塞の守護剣 | 城塞守护剑 |
| 낡은 롱소드 | Worn Longsword | 古びた長剣 | 破旧长剑 |
| 무쇠 롱소드 | Iron Longsword | 鉄の長剣 | 铁制长剑 |
| 병사의 롱소드 | Footman's Longsword | 兵士の長剣 | 士兵长剑 |
| 순찰대 롱소드 | Patrol Longsword | 巡察隊の長剣 | 巡逻队长剑 |
| 칼리번 | Caliburn | カリバーン | 卡利本 |
| 엑스칼리버 | Excalibur | エクスカリバー | 王者之剑 |
| 독사의 송곳니 | Viper's Fang | 毒蛇の牙 | 毒蛇之牙 |
| 핏빛 맹세 | Crimson Vow | 紅の誓い | 猩红誓约 |
| 왕실 근위검 | Royal Guard Blade | 王室近衛の剣 | 王室近卫剑 |
| 서리 숏소드 | Frostbite | 霜の小剣 | 寒霜短剑 |
| 청동 잎날검 | Bronze Leafblade | 青銅の葉剣 | 青铜叶刃剑 |
| 은빛 송곳검 | Silver Stinger | 銀の突剣 | 银刺剑 |
| 강철 숏소드 | Steel Shortsword | 鋼の小剣 | 钢制短剑 |
| 글라디우스 | Gladius | グラディウス | 罗马短剑 |
| 경비병 숏소드 | Watchman's Shortsword | 警備兵の小剣 | 卫兵短剑 |
| 가시날 숏소드 | Barbed Shortsword | 棘刃の小剣 | 棘刃短剑 |
| 녹슨 숏소드 | Rusty Shortsword | 錆びた小剣 | 生锈短剑 |
| 무쇠 숏소드 | Iron Shortsword | 鉄の小剣 | 铁制短剑 |
| 종자의 숏소드 | Squire's Shortsword | 従者の小剣 | 侍从短剑 |
| 사냥꾼의 숏소드 | Hunter's Shortsword | 狩人の小剣 | 猎人短剑 |
| 카른웨난 | Carnwennan | カルンウェナン | 卡恩温南 |
| 클라렌트 | Clarent | クラレント | 克拉伦特 |
