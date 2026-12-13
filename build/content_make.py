# -*- coding: utf-8 -*-
"""부마다 '프롬프트로 직접 만들어 보기' 실습 3개(A·B). 그림 명세(MAKE_SPEC)도 여기서 정하고 make_requests.py가 프롬프트를 만든다."""

PENDING = "실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 이 자리에 적습니다."
BUST = "Layout: one bust portrait (head and shoulders), facing three-quarter toward the viewer."
UPPER = "Layout: one upper-body portrait (head to waist), three-quarter view, hands visible."
STAGE = " (stage acting in a theater villain costume — a dark cape over her outfit — on a lit stage; theatrical, not real menace)"
MAKE_SPEC = []
MAKE = {}

def T(no, i, who, title, goal, a_alt, a_ex, b_title, b_alt, b_ex, check, tip=None, lay=BUST, ratio="2:3", bg=None):
    ka, kb = f"m{no}_{i}a", f"m{no}_{i}b"
    MAKE_SPEC.append((ka, no, f"{no}부 직접 만들기 {i} A", a_alt, ratio, lay, [(who, a_ex)], "anime", bg))
    MAKE_SPEC.append((kb, no, f"{no}부 직접 만들기 {i} B", b_alt, ratio, lay, [(who, b_ex)], "anime", bg))
    MAKE.setdefault(no, []).append(dict(key=ka, b_key=kb, title=title, goal=goal, b_title=b_title, check=check, tip=tip, res=PENDING))

# ---------------- 1부 연애 (하루)
T(1, 1, "haru", "부끄러움의 크기와 까닭", "홍조·빗금·땀과 시선을 적은 A와, 'blushing' 낱말만 넣은 B를 비교합니다.",
  "하루 — 짙은 홍조와 빗금, 땀 한 방울, 시선을 아래로 피한 부끄러운 얼굴",
  "strongly embarrassed after a mistake: strong blush across both cheeks and the nose with short diagonal blush lines, one sweat drop at the temple, eyes looking down and away, small wavy closed mouth",
  "B — 원리 빼기: 낱말만", "하루 — 'blushing' 낱말만 넣어 만든 얼굴", "blushing",
  [("홍조가 볼과 코를 덮고 빗금이 있나", "#s1"), ("시선이 아래로 피했나", "#s1"), ("B는 볼만 빨간 무표정에 가깝나", None)])
T(1, 2, "haru", "부끄러워 화내기", "바탕(화남)과 홍조 층을 나눠 적은 A와, 홍조 층을 뺀 B를 비교합니다.",
  "하루 — 눈썹을 내리고 이를 악물었지만 볼이 빨갛고 땀이 난, 부끄러움을 감추려 화내는 얼굴",
  "angry to hide embarrassment — base: brows pulled down, teeth clenched; PLUS layer: strong blush with diagonal lines, one sweat drop, eyes not quite meeting the viewer",
  "B — 원리 빼기: 홍조 층 없이", "하루 — 같은 화난 바탕에 홍조와 땀이 없는 얼굴", "angry: brows pulled down, teeth clenched, no blush, no sweat, staring at the viewer",
  [("A가 '화났지만 부끄러운' 얼굴로 읽히나", "#s2"), ("B는 그냥 화난 얼굴인가", "#s2"), ("두 장의 번 두 개와 남색 줄이 같은가", None)])
T(1, 3, "haru", "설렘과 애틋함", "눈썹을 통째로 올리고 반짝이는 A(설렘)와, 같은 홍조에 八자 눈썹인 B(애틋함)를 비교합니다.",
  "하루 — 눈썹이 올라가고 눈이 반짝이며 입을 살짝 벌린 설렘",
  "heart-pounding anticipation: eyebrows raised evenly (NOT slanted), eyes wide with three sparkling highlights, lips slightly parted, soft blush, no tears",
  "B — 원리 바꾸기: 八자 눈썹", "하루 — 같은 홍조에 눈썹 머리만 올라가고 눈이 촉촉한 애틋함", "bittersweet longing: inner ends of the brows raised (slanted), eyes moist with large soft highlights, mouth corners slightly down, the same soft blush",
  [("A의 눈썹이 통째로 올라갔나", "#s3"), ("B의 눈썹이 八자인가", "#s3"), ("홍조는 두 장이 비슷한가", None)])
# ---------------- 2부 음식 (모아, 취함은 박사)
T(2, 1, "moa", "먹는 중의 맛있음", "볼을 부풀려 씹는 A와, 활짝 웃기만 하는 B를 비교합니다.",
  "모아 — 크림빵을 한입 물고 볼이 부풀게 씹으며 눈을 감고 눈썹이 처진 얼굴, 입가에 부스러기",
  "mid-bite of a cream bun: cheeks puffed while chewing, eyes closed in bliss, brows relaxed and lowered, gaze drifting away from the food, a small crumb at the corner of the mouth, soft blush",
  "B — 원리 빼기: 웃기만", "모아 — 크림빵을 들고 입을 벌려 활짝 웃는 얼굴", "holding a cream bun and smiling widely with an open mouth, nothing in her mouth",
  [("A의 볼이 부풀어 '먹는 중'인가", "#s1"), ("A의 시선이 음식에서 살짝 벗어났나", "#s1"), ("B는 맛있는지 기쁜지 헷갈리나", None)], lay=UPPER)
T(2, 2, "moa", "신맛은 가운데로", "얼굴이 가운데로 오그라드는 A와, 'sour' 낱말만 넣은 B를 비교합니다.",
  "모아 — 레몬을 깨물고 눈을 질끈, 미간을 모으고 입술을 오므린, 얼굴 전체가 가운데로 오그라든 신맛",
  "very sour taste after biting a lemon: the whole face scrunching toward the center — eyes squeezed shut, brows pulled together, lips pursed small, cheeks pulled in, a slight blush",
  "B — 원리 빼기: 낱말만", "모아 — 'sour taste' 낱말만 넣어 만든 얼굴", "sour taste",
  [("A의 부품이 얼굴 가운데로 모였나", "#s2"), ("A가 혐오와 구별되나", "#s2"), ("B는 그냥 싫어하는 얼굴인가", None)])
T(2, 3, "doctor", "취함과 부끄러움", "홍조에 초점이 풀린 눈을 더한 A(취함)와, 같은 홍조에 시선을 피한 B(부끄러움)를 비교합니다.",
  "박사 — 잔을 들고 얼굴이 붉고 눈의 초점이 풀린 채 느슨하게 웃는 취한 얼굴, 머리 옆 둥근 기호",
  "tipsy at a staff dinner (adult man): flushed face, unfocused eyes looking slightly in different directions with no highlights, uneven eyebrows, loose grin, small round bubble symbols near the head, holding a glass",
  "B — 원리 바꾸기: 시선 피하기", "박사 — 같은 홍조에 초점은 또렷하고 시선을 옆으로 피한 얼굴", "the same flushed face but eyes clearly focused, glancing away to the side, small awkward smile, holding a glass",
  [("A의 초점이 풀렸나(하이라이트 없음)", "#s3"), ("B가 부끄러움처럼 보이나", "../01_romance.html#s1".replace("../", "")), ("두 장 모두 안경과 흰 머리 줄이 있나", None)], lay=UPPER)
# ---------------- 3부 휴식 (시아)
T(3, 1, "sia", "피곤은 빼는 표정", "표정을 줄이고 다크서클을 넣은 A와, 'very tired' 낱말만 넣은 B를 비교합니다.",
  "시아 — 눈썹과 눈꼬리가 처지고 반쯤 뜬 눈에 다크서클, 입이 살짝 벌어진 지친 얼굴",
  "exhausted but calm: facial muscles relaxed, eyebrows and outer eye corners drooping, eyes half-open with small highlights, dark circles under the eyes, lips slightly parted, NOT frowning, NOT crying",
  "B — 원리 빼기: 낱말만", "시아 — 'very tired' 낱말만 넣어 만든 얼굴", "very tired",
  [("A가 찡그리지 않고 힘이 빠졌나", "#s1"), ("A에 눈 밑 그늘이 있나", "#s1"), ("B가 아프거나 슬퍼 보이나", None)])
T(3, 2, "sia", "잠든 눈의 곡선", "아래로 둥근 감은 눈과 평평한 눈썹의 A와, 위로 볼록한 감은 눈의 B를 비교합니다.",
  "시아 — 눈썹이 평평하고 감은 눈이 아래로 둥글며 입이 살짝 벌어진 잠든 얼굴, Z 기호",
  "asleep with the head resting on her arms at a desk: closed eyelids curving gently DOWNWARD, eyebrows flat and relaxed, far from the eyes, lips slightly parted, a small Z symbol",
  "B — 원리 바꾸기: 웃는 감은 눈", "시아 — 같은 자세에 감은 눈이 위로 볼록한(^) 얼굴", "the same pose, but the closed eyes curved UPWARD like smiling crescents (^ ^), mouth corners up",
  [("A의 감은 눈이 아래로 둥근가", "#s3"), ("A의 눈썹이 평평한가", "#s3"), ("B가 웃는 얼굴처럼 보이나", None)], lay=UPPER)
T(3, 3, "sia", "잠 깬 얼굴과 밤샘 피곤", "눈썹–눈이 멀고 머리가 부스스한 A와, 다크서클을 넣은 B를 비교합니다.",
  "시아 — 눈썹은 올라갔지만 눈은 반쯤 뜬 멍한 얼굴, 부스스한 머리, 머리 옆 둥근 기호",
  "just woke up: eyebrows raised trying to open the eyes but eyelids only half open, lips loosely parted, messy bed hair with a few strands sticking up, small round symbols near the head, NO dark circles, modest pajamas",
  "B — 원리 더하기: 다크서클", "시아 — 같은 얼굴에 짙은 다크서클을 더한 얼굴", "the same just-woke-up face but with heavy dark circles under the eyes and drooping brows",
  [("A의 눈썹과 눈 사이가 멀어졌나", "#s4"), ("A에 부스스한 머리가 있나", "#s4"), ("B가 '잠 깸'보다 '밤샘 피곤'으로 읽히나", None)])
# ---------------- 4부 긍정 ① (모아)
T(4, 1, "moa", "진지함과 화남", "곧은 시선과 다문 입의 A와, 눈썹을 세게 내린 B를 비교합니다.",
  "모아 — 정면을 똑바로 보며 입을 꽉 다물고 눈썹 꼬리를 살짝 올린 진지한 얼굴",
  "serious and earnest before a presentation: looking straight at the viewer, eyebrow tails slightly raised, lips firmly closed in a straight line, no smile, no furrow lines",
  "B — 원리 바꾸기: 눈썹을 세게", "모아 — 눈썹을 V자로 세게 내리고 미간에 주름을 넣은 얼굴", "eyebrows pulled down hard in a sharp V, deep furrow lines, lips pressed, looking straight ahead",
  [("A가 화나 보이지 않나", "#s1"), ("A의 시선이 곧게 정면인가", "#s1"), ("B가 화난 얼굴로 넘어갔나", None)])
T(4, 2, "moa", "장난기는 몸짓으로", "윙크·혀·손짓을 적은 A와, 'playful' 낱말만 넣은 B를 비교합니다.",
  "모아 — 윙크하며 혀를 살짝 내밀고 뒤통수를 긁는 장난기 어린 얼굴, 작은 별 기호",
  "playful teasing: one eye winking, tip of the tongue peeking out at the corner of the mouth, eyebrows raised, one hand scratching the back of her head, small star symbols",
  "B — 원리 빼기: 낱말만", "모아 — 'playful' 낱말만 넣어 만든 얼굴", "playful",
  [("A에 윙크와 혀가 있나", "#s2"), ("A의 손짓이 장난을 보태나", "#s2"), ("B는 그냥 웃는 얼굴인가", None)], lay=UPPER)
T(4, 3, "moa", "우쭐함과 비웃음", "시선이 정면인 A(우쭐함)와, 같은 부품에 시선만 내려다본 B(비웃음)를 비교합니다.",
  "모아 — 눈썹 꼬리·볼·입꼬리를 모두 올리고 턱을 살짝 들어 정면을 보는 밝은 우쭐함, 반짝임",
  "proud and confident (friendly): eyebrow tails, cheeks and mouth corners all lifted, chin slightly raised, looking straight at the viewer, bright light on the face, small sparkles, hand on hip",
  "B — 원리 바꾸기: 시선만 아래로", "모아 — 같은 얼굴에서 시선만 내려다보고 눈가에 그늘이 진 얼굴", "the same lifted features, but looking DOWN at the viewer with the irises touching the lower eyelids, brows slightly knitted, a band of shadow across the eyes",
  [("A가 얄밉지 않고 자신만만한가", "#s4"), ("B가 비웃음처럼 보이나", "../07_negative2.html#s3".replace("../", "")), ("두 장의 리본이 왼쪽 귀 위에 있나", None)], lay=UPPER)
# ---------------- 5부 긍정 ② (하루)
T(5, 1, "haru", "반짝이며 우는 감동", "반짝임과 눈물을 섞은 A와, 눈물만 적은 B를 비교합니다.",
  "하루 — 눈이 크게 반짝이고 눈물이 맺히며 볼이 붉고 입술이 떨리는 감동, 손을 가슴께에",
  "moved with admiration and gratitude: eyes wide with several sparkling highlights, tears welling but not sad, warm blush under the eyes, lips parted and trembling slightly, a faint smile, hands near the chest",
  "B — 원리 빼기: 눈물만", "하루 — 반짝임 없이 눈물만 흘리는 얼굴", "crying with tears streaming, no sparkle in the eyes, no smile",
  [("A가 슬픔이 아니라 감동으로 읽히나", "#s1"), ("A에 반짝임과 눈물이 함께 있나", "#s1"), ("B가 슬픈 얼굴로 읽히나", None)], lay=UPPER)
T(5, 2, "haru", "웃음과 잠 사이의 편안함", "반쯤 감은 눈과 풀린 입의 A와, 눈을 다 감은 B를 비교합니다.",
  "하루 — 온천 수건을 머리에 얹고 눈을 반쯤 감고 볼이 붉으며 입이 풀린 편안한 얼굴",
  "blissfully relaxed, soaking in a hot spring, submerged up to the shoulders, bare shoulders above the water (no clothes visible), water surface and steam cover everything below the shoulders, a folded towel on the head: eyebrows and eye corners drooping, eyes half-closed, soft blush, lips loosely parted in a gentle smile, small flower symbols, steam",
  "B — 원리 바꾸기: 눈을 다 감음", "하루 — 같은 장면에서 눈을 완전히 감은 얼굴", "the same hot spring scene but eyes fully closed and mouth closed, head tilted",
  [("A가 웃음과 잠 사이로 읽히나", "#s3"), ("B가 잠든 얼굴로 넘어갔나", "../03_rest.html#s3".replace("../", "")), ("어깨 위만 보이고 단정한가", None)])
T(5, 3, "haru", "가벼운 부탁과 무거운 부탁", "웃음 바탕의 A(가벼운 부탁)와, 진지함 바탕의 B(무거운 부탁)를 비교합니다.",
  "하루 — 윙크하며 웃고 한 손을 세운 가벼운 부탁",
  "light request to a friend: smiling with one eye winking, eyebrows lowered a little apologetically, one hand raised vertically in front of the face",
  "B — 원리 바꾸기: 무게를 무겁게", "하루 — 미간을 모으고 짙은 홍조와 땀 속에 두 손을 꼭 모은 무거운 부탁", "desperate plea: no smile, brows drawn together with a furrow, tense mouth, strong blush, sweat drops, eyes looking straight at the person, both hands clasped tightly",
  [("A가 가볍고 밝게 읽히나", "#s4"), ("B에서 웃음이 사라졌나", "#s4"), ("두 장 모두 같은 하루인가", None)], lay=UPPER)
# ---------------- 6부 부정 ① (박사)
T(6, 1, "doctor", "어이없음의 한숨", "반쯤 감은 눈과 한숨의 A와, 'exasperated' 낱말만 넣은 B를 비교합니다.",
  "박사 — 곤란한 눈썹에 반쯤 감은 눈, 비뚤어진 입, 한숨 기호와 땀 한 방울",
  "exasperated: troubled slanted brows, upper eyelids lowered into a half-lidded look, mouth slightly open and lopsided, a small sigh puff, one sweat drop, NOT shouting",
  "B — 원리 빼기: 낱말만", "박사 — 'exasperated' 낱말만 넣어 만든 얼굴", "exasperated",
  [("A에 반쯤 감은 눈과 한숨이 있나", "#s1"), ("A가 크게 화내지 않나", "#s1"), ("안경과 흰 머리 줄이 있나", None)])
T(6, 2, "doctor", "강한 참기", "힘이 가운데로 모인 A와, 'holding back anger' 낱말만 넣은 B를 비교합니다.",
  "박사 — 눈을 질끈 감고 이를 악물며 관자놀이에 핏줄 기호와 땀이 맺힌 강한 참기",
  "suppressing anger with all his strength: eyes squeezed shut, brows knitted tightly, teeth clenched behind barely parted lips, a throbbing vein symbol at the temple, sweat running, NOT shouting, mouth NOT open wide",
  "B — 원리 빼기: 낱말만", "박사 — 'holding back anger' 낱말만 넣어 만든 얼굴", "holding back anger",
  [("A의 힘이 얼굴 가운데로 모였나", "#s2"), ("A가 소리치지 않나", "#s2"), ("B는 화가 밖으로 나왔나", None)])
T(6, 3, "doctor", "추위에 맞는 아이템", "창백·떨림을 넣은 A와, 땀·홍조를 넣은 B를 비교합니다.",
  "박사 — 목도리를 두르고 이를 악물며 창백한 줄과 떨림 선, 입김이 보이는 추위",
  "freezing in winter: scarf, brows knitted, teeth clenched with a long wavy mouth, pale face with faint blue vertical lines, shivering lines, visible breath, NO sweat",
  "B — 원리 바꾸기: 땀과 홍조", "박사 — 같은 추위 장면에 땀이 흐르고 볼이 붉은 얼굴", "the same winter scene but heavy sweat running and flushed red cheeks",
  [("A에 땀이 없나", "#s4"), ("A가 '춥다'로 읽히나", "#s4"), ("B가 몸이 아파 보이나", None)], lay=UPPER)
# ---------------- 7부 부정 ② (시아, 무대 연기)
T(7, 1, "sia", "엇갈림이 만드는 섬뜩함", "눈과 입을 따로 적은 A와, 'insane laugh' 낱말만 넣은 B를 비교합니다.",
  "시아(무대 악역) — 하이라이트 없는 큰 눈, 얼굴 위쪽 그늘, 입만 크게 웃는 섬뜩한 연기",
  "eyes opened too wide with tiny pupils and NO highlights, slightly uneven eyes, shadow across the upper face, but the mouth smiling widely — the eyes and mouth do not match" + STAGE,
  "B — 원리 빼기: 낱말만", "시아(무대 악역) — 'insane laugh' 낱말만 넣어 만든 얼굴", "insane laugh" + STAGE,
  [("A의 눈과 입이 다른 감정을 말하나", "#s1"), ("A가 무대 연기로 보이나(망토·조명)", None), ("B가 그냥 크게 웃는 얼굴인가", None)])
T(7, 2, "sia", "꿍꿍이는 비대칭", "한쪽만 올린 입과 반쯤 감은 눈의 A와, 좌우 같은 웃음의 B를 비교합니다.",
  "시아(무대 악역) — 한쪽 입꼬리와 눈썹만 올리고 눈을 반쯤 감아 시선을 위로 굴리는 꿍꿍이, 손을 턱에",
  "scheming: ONE eyebrow and ONE mouth corner raised, eyes half-lidded, gaze rolled up and to the side, a band of shadow across the eyes, finger at the chin" + STAGE,
  "B — 원리 빼기: 좌우 같게", "시아(무대 악역) — 좌우가 같은 밝은 웃음", "a symmetrical bright smile, both mouth corners up evenly, eyes open, no shadow" + STAGE,
  [("A가 좌우 비대칭인가", "#s2"), ("A의 눈가에 그늘이 있나", "#s2"), ("B가 꿍꿍이 없이 밝기만 한가", None)], lay=UPPER)
T(7, 3, "sia", "얼버무림은 시선이 도망간다", "피하는 시선과 땀의 A와, 정면을 보는 B를 비교합니다.",
  "시아 — 천장을 보며 휘파람 부는 입에 윙크하고 땀 한 방울, 작은 음표",
  "covering it up lightly after eating the last cookie: looking up and away, one eye winking, lips pursed in a whistle, ONLY one sweat drop, a small musical note",
  "B — 원리 빼기: 정면", "시아 — 같은 얼굴이지만 정면을 보고 땀이 없는 얼굴", "the same whistling lips and wink, but looking straight at the viewer, no sweat",
  [("A의 시선이 위로 도망갔나", "#s4"), ("A에 땀이 하나뿐인가", "../08_items.html#s3".replace("../", "")), ("B가 장난기처럼 보이나", "../04_positive1.html#s2".replace("../", ""))])
# ---------------- 8부 표정 아이템 (모두)
T(8, 1, "haru", "아이템 하나로 속마음 바꾸기", "무표정에 그늘 하나만 얹은 A와, 같은 무표정에 홍조 하나만 얹은 B를 비교합니다.",
  "하루 — 무표정 그대로, 얼굴 위쪽에 그늘만 드리운 얼굴(속으로 화남)",
  "keep a NEUTRAL face exactly (brows level, mouth straight); add ONLY a gray shadow over the upper half of the face; nothing else changes",
  "B — 아이템 바꾸기: 홍조", "하루 — 같은 무표정에 홍조만 얹은 얼굴(기쁨을 감춤)", "keep the NEUTRAL face exactly; add ONLY a blush with short diagonal lines on the cheeks; nothing else changes",
  [("A와 B의 눈썹·눈·입이 같은가", "#s1"), ("A가 '속으로 화남'으로 읽히나", "#s1"), ("B가 '기쁨을 감춤'으로 읽히나", "#s1")])
T(8, 2, "moa", "아이템은 둘까지", "홍조와 땀 둘만 적은 A와, 아이템 다섯을 모두 적은 B를 비교합니다.",
  "모아 — 홍조와 땀 하나만 있는 부끄러운 당황",
  "flustered and embarrassed: brows slightly raised in the middle, eyes wide, wavy small mouth; ONLY two symbols: a blush and one sweat drop; no other symbols",
  "B — 원리 어기기: 다섯 개", "모아 — 홍조·땀·눈물·창백한 줄·깜짝 선을 모두 붙인 얼굴", "the same face covered with a blush, three sweat drops, tears, vertical blue lines and shock lines all at once",
  [("A에 아이템이 둘뿐인가", "#s3"), ("A가 '부끄러운 당황'으로 읽히나", "#s3"), ("B는 마음이 흐려졌나", None)])
T(8, 3, "moa", "큰 입에도 얼굴 지키기", "윤곽과 입선을 함께 쓴 A와, 현실대로 턱을 내린 B를 비교합니다.",
  "모아 — 크게 놀라 입을 벌렸지만 얼굴 윤곽과 턱 길이는 평소 그대로인 얼굴",
  "shocked with the mouth wide open, but keep her usual face shape and jaw length exactly as in the reference sheet; the open mouth shares the jawline instead of stretching the face",
  "B — 원리 빼기: 현실대로", "모아 — 입을 벌린 만큼 턱이 내려가 얼굴이 길어진 얼굴", "shocked with the mouth wide open and the jaw dropped realistically so the face becomes noticeably longer",
  [("A의 얼굴 길이가 평소와 같은가", "#s4"), ("B가 다른 사람처럼 보이나", "#s4"), ("두 장 모두 리본과 머리띠가 있나", None)])
# ---------------- 9부 성격과 AI 문장 (모두)
T(9, 1, "sia", "성격대로 웃기", "차분한 성격대로 작게 웃는 A와, 성격을 무시하고 크게 웃는 B를 비교합니다.",
  "시아 — 눈만 살짝 웃고 입이 작은 차분한 웃음",
  "calm, reserved personality laughing at a joke: only a faint smile in the eyes, lower lids slightly raised, mouth small and closed, head tilted a little",
  "B — 원리 어기기: 성격과 반대로", "시아 — 입을 크게 벌리고 소리 내 웃는 얼굴", "laughing loudly with the mouth wide open, eyes closed in big crescents, head thrown back",
  [("A가 시아답게 작게 웃나", "#s1"), ("B가 '다른 사람 같다'는 느낌을 주나", "#s1"), ("시아는 머리 장식이 없나", None)])
T(9, 2, "haru", "다섯 줄 문장", "장면·바탕·시선·아이템·몸짓 다섯 줄로 쓴 A와, 장면 낱말 하나로 쓴 B를 비교합니다.",
  "하루 — 칭찬받아 볼에 손을 대고 시선을 아래로 피하며 쑥스럽게 웃는 얼굴, 홍조와 땀 하나",
  "Scene: she was just praised by the Professor. Expression: brows slightly raised in the middle, eyes softly curved, small shy smile. Gaze: glancing down and away, head tilted a little. Symbols: ONLY a blush with short diagonal lines and one sweat drop. Gesture: one hand touching her cheek",
  "B — 원리 빼기: 낱말 하나", "하루 — 'embarrassed' 낱말 하나로 만든 얼굴", "embarrassed",
  [("A가 다섯 줄을 모두 따랐나", "#s2"), ("B의 아이템이 요청보다 많이 붙었나", "#s3"), ("두 장 모두 번 두 개와 남색 줄", None)], lay=UPPER)
T(9, 3, "doctor", "개수와 금지", "'ONLY a blush'를 적은 A와, 'blush'만 적은 B의 아이템 수를 비교합니다.",
  "박사 — 칭찬에 살짝 쑥스러운 엄격한 얼굴, 홍조만 있음",
  "stern man slightly embarrassed by praise: only the mouth corners lifted a little, glancing aside; ONLY a light blush, no sweat, no tears, no other symbols",
  "B — 원리 빼기: 개수 없이", "박사 — 'blush'만 적은 얼굴", "stern man slightly embarrassed by praise: only the mouth corners lifted a little, glancing aside, blush",
  [("A에 홍조만 있나", "#s3"), ("B에 땀·눈물 같은 아이템이 덧붙었나", "#s3"), ("박사가 엄격한 성격대로 크게 웃지 않나", "#s1")])
