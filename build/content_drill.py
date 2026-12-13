# -*- coding: utf-8 -*-
"""부마다 '프롬프트 연습 과제' 3개. 과제마다 그림 2장(a·b)의 명세(DRILL_SPEC)도 여기서 정한다."""
BUST = "Layout: one bust portrait (head and shoulders), facing three-quarter toward the viewer."
UPPER = "Layout: one upper-body portrait (head to waist), three-quarter view, hands visible."
STAGE = " (stage acting in a theater villain costume — a dark cape over her outfit — on a lit stage; theatrical, not real menace)"
DRILL_SPEC = []
DRILL = {}
REF = {"haru": "refs/haru_anime_base.png, refs/haru_sheet.png", "sia": "refs/sia_anime_base.png, refs/sia_sheet.png", "moa": "refs/moa_anime_base.png, refs/moa_sheet.png", "doctor": "refs/doctor_sheet.png"}
NAME = {"haru": "하루", "sia": "시아", "moa": "모아", "doctor": "박사"}

def D(no, i, who, title, goal, why, a, b, check, expect, trouble, more, lay=BUST, ratio="2:3"):
    """a, b = (단계 이름, 그림 설명, 표정 영어)"""
    ka, kb = f"d{no}_{i}a", f"d{no}_{i}b"
    DRILL_SPEC.append((ka, no, f"{no}부 연습 {i} a", a[1], ratio, lay, [(who, a[2])], "anime", None))
    DRILL_SPEC.append((kb, no, f"{no}부 연습 {i} b", b[1], ratio, lay, [(who, b[2])], "anime", None))
    steps = [f"새 대화에 {NAME[who]} 참고 그림을 첨부합니다.", "a 프롬프트로 첫 장을 만듭니다.", "새 대화에서 같은 참고 그림을 첨부하고 b 프롬프트로 둘째 장을 만듭니다.", "두 장을 나란히 놓고 확인표로 점검합니다."]
    DRILL.setdefault(no, []).append(dict(id=f"drill{i}", title=title, goal=goal, why=why, attach=REF[who], steps=steps,
        prompts=[(a[0], ka), (b[0], kb)], check=check, expect=expect, trouble=trouble, more=more))

# ---------------- 1부 연애
D(1, 1, "haru", "부끄러움의 까닭 바꾸기", "같은 홍조에 시선만 바꿔, 좋아하는 사람 앞의 부끄러움과 실수한 부끄러움을 만듭니다.",
  "1단계에서 '크기는 홍조, 까닭은 시선'을 배웠습니다. 시선 한 줄의 힘을 손으로 확인합니다.",
  ("a — 상대를 힐끔", "하루 — 홍조에 상대를 힐끔 올려다보는 얼굴", "blushing with short diagonal lines, glancing up at someone shyly, small closed smile"),
  ("b — 바닥을 봄", "하루 — 같은 홍조에 바닥을 내려다보는 얼굴", "the same blush, but eyes looking down at the floor, lips pressed, one sweat drop"),
  [("두 장의 홍조 양이 비슷한가", "#s1"), ("a는 설렘 섞인 부끄러움, b는 실수한 부끄러움으로 읽히나", "#s1"), ("번 두 개와 남색 줄", None)],
  "a는 좋아하는 사람 앞, b는 실수를 지적받은 뒤의 부끄러움입니다. 바뀐 것은 시선 하나입니다.",
  [("b에서 울 것 같은 얼굴이 된다", "'no tears, NOT sad'를 덧붙입니다."), ("a에서 시선이 정면이다", "'NOT looking at the viewer, glancing up and to the side'로 적습니다.")],
  "시선을 옆으로 피하는 c(들킨 마음)도 만들어 세 장을 비교해 보세요.")
D(1, 2, "haru", "부끄러움 다음의 세 갈래", "홍조 층은 같게 두고 바탕만 웃음·토라짐으로 바꿉니다.", "2단계 '바탕 표정 + 홍조 층'을 문장으로 옮기는 연습입니다.",
  ("a — 바탕: 웃음", "하루 — 홍조에 쑥스럽게 웃는 얼굴", "shy smile — base: eyes softly curved, mouth corners up; layer: blush with diagonal lines, one sweat drop"),
  ("b — 바탕: 토라짐", "하루 — 같은 홍조에 입을 삐죽 내밀고 토라진 얼굴", "sulking — base: lips pushed out, one cheek puffed, sidelong glance; layer: the same blush with diagonal lines"),
  [("두 장의 홍조가 같은가", "#s2"), ("바탕이 웃음과 토라짐으로 갈렸나", "#s2"), ("같은 하루로 보이나", None)],
  "a는 칭찬에 쑥스러워 웃고, b는 놀림에 부끄러워 토라진 얼굴입니다.",
  [("b가 화난 얼굴로 넘어간다", "'not angry, mild sulk'를 적습니다."), ("홍조가 장마다 다르다", "홍조 줄을 두 장에 똑같이 복사해 넣습니다.")],
  "바탕을 '화남'으로 바꾼 c를 만들어 1부 실습 2와 비교해 보세요.")
D(1, 3, "haru", "질투의 갈래", "가는 눈과 옆 시선은 같게 두고, 입만 바꿔 노려봄과 부러움을 만듭니다.", "4단계 '공통은 가는 눈과 시선, 갈래는 입'을 확인합니다.",
  ("a — 노려봄", "하루 — 미간을 모으고 가는 눈으로 옆을 노려보는 질투", "quiet jealousy: eyes narrowed, glancing sideways at someone off-frame, slight furrow, lips pressed, faint shadow under the eyes"),
  ("b — 부러움", "하루 — 가는 눈으로 옆을 보며 입은 웃는 부러움", "envious: eyes narrowed and NOT smiling, glancing sideways at someone off-frame, but the mouth smiling slightly"),
  [("두 장 모두 시선이 옆(상대)인가", "#s4"), ("a는 입을 다물고 b는 입만 웃나", "#s4"), ("크게 화내지 않나", None)],
  "a는 경쟁자를 향한 질투, b는 칭찬받는 동료를 보는 부러움입니다.",
  [("소리치는 얼굴이 나온다", "'NOT shouting, no open mouth'를 적습니다."), ("b의 눈까지 웃는다", "'eyes NOT smiling, lower lids not raised'를 적습니다.")],
  "볼을 부풀린 '불만' 갈래도 만들어 보세요.")
# ---------------- 2부 음식
D(2, 1, "moa", "음미하는 시선", "같은 '먹는 중' 얼굴에서 시선만 음식과 허공으로 바꿉니다.", "1단계 '시선이 음식에서 벗어나면 음미'를 확인합니다.",
  ("a — 음식을 봄", "모아 — 볼이 부풀게 씹으며 그릇을 내려다보는 얼굴", "mid-bite, cheeks puffed while chewing, eyes looking down at the bowl, eager"),
  ("b — 허공을 봄", "모아 — 볼이 부풀게 씹으며 눈을 반쯤 감고 허공을 보는 얼굴", "mid-bite, cheeks puffed while chewing, eyes half-closed and gazing into the air, brows relaxed, savoring"),
  [("두 장 모두 볼이 부풀었나", "#s1"), ("a는 허겁지겁, b는 음미로 읽히나", "#s1"), ("모아의 리본이 왼쪽 귀 위에 있나", None)],
  "a는 배고파 허겁지겁, b는 맛을 천천히 음미하는 얼굴입니다.",
  [("볼이 안 부푼다", "'mouth full, cheeks visibly puffed out'으로 크게 적습니다."), ("b가 졸린 얼굴이 된다", "'savoring, faint smile'을 덧붙입니다.")],
  "볼에 손을 댄 '볼이 떨어질 만큼 맛있음'도 만들어 보세요.", lay=UPPER)
D(2, 2, "moa", "맛없음의 단계", "참고 삼키는 단계와 뱉는 단계를 만듭니다.", "2단계 '얼마나 참을 수 있나가 단계'를 확인합니다.",
  ("a — 참고 삼킴", "모아 — 볼을 부풀린 채 창백하게 참는 얼굴", "forcing herself to swallow something awful: cheeks puffed, brows slanted, pale blue vertical lines under the eyes, one sweat drop, lips pressed"),
  ("b — 혀를 내밀고 뱉음", "모아 — 혀를 내밀고 한쪽 눈을 찡그린 얼굴", "can't stand the taste: tongue sticking out, one eye squeezed, brows knitted, sweat drop (comedic, not gross)"),
  [("a가 참는 중으로 읽히나", "#s2"), ("b가 지저분하지 않고 개그 수준인가", None), ("두 장의 고정값이 같은가", None)],
  "a는 예의상 참는 맛없음, b는 못 참는 맛없음입니다.",
  [("b에 토하는 묘사가 나온다", "'comedic, no vomit, nothing coming out'을 적습니다."), ("a가 화난 얼굴 같다", "'brows slanted worriedly, NOT angry'를 적습니다.")],
  "손으로 입을 막는 가운데 단계도 만들어 세 장을 이어 보세요.")
D(2, 3, "moa", "배고픔이 빌려 오는 얼굴", "곤란한 배고픔과 기운 없는 배고픔을 만듭니다.", "4단계 '배고픔은 다른 감정을 빌린다'를 확인합니다.",
  ("a — 곤란함", "모아 — 八자 눈썹에 눈을 감고 침이 맺힌 배고픔, 생각 구름에 주먹밥", "hungry: worried slanted brows, eyes closed, a little drool at the corner of the mouth, a thought bubble with a rice ball"),
  ("b — 기운 없음", "모아 — 반쯤 감은 눈에 그늘이 지고 어깨가 처진 배고픔", "too hungry to move: drooping half-open eyes, shadows under the eyes, slack mouth, slumped shoulders, small zigzag lines near the stomach"),
  [("a에 생각 구름이 있나", "#s4"), ("b가 피곤과 비슷하게 읽히나", "#s4"), ("성인 비율이 지켜지나", "10_failure_lab.html#drift")],
  "a는 '배고파…', b는 '움직일 힘도 없어' 단계입니다.",
  [("침이 과하다", "'only a tiny drop of drool'로 줄입니다."), ("b가 아파 보인다", "생각 구름이나 배 기호로 '배고파서'를 알립니다.")],
  "화가 나는 '폭주' 단계도 개그 장면으로 만들어 보세요.", lay=UPPER)
# ---------------- 3부 휴식
D(3, 1, "sia", "피곤의 갈래", "숨참과 마음고생을 만듭니다.", "2단계 '몸의 피곤과 마음의 피곤은 부품이 다르다'를 확인합니다.",
  ("a — 숨참", "시아 — 입을 벌리고 턱을 들어 숨을 몰아쉬며 땀을 흘리는 얼굴", "out of breath after running: mouth open, chin lifted, eyes squeezed, sweat drops, small breath puffs, NO dark circles"),
  ("b — 마음고생", "시아 — 미간을 모으고 그늘진 얼굴로 긴 한숨", "mentally worn out: brows knitted, eyes closed, a long sigh puff, a soft gray shadow over the face"),
  [("a에 다크서클이 없나", "#s2"), ("b에 그늘과 한숨이 있나", "#s2"), ("시아의 흑발과 은 귀걸이", None)],
  "a는 달리고 난 뒤, b는 걱정이 쌓인 피곤입니다.",
  [("a가 더위처럼 보인다", "'after running' 장면과 숨 기호를 넣습니다."), ("b가 우는 얼굴이 된다", "'no tears'를 적습니다.")],
  "넋이 나간 '탈력'도 만들어 보세요.")
D(3, 2, "sia", "좋은 꿈과 나쁜 꿈", "같은 잠든 얼굴에 꿈만 바꿉니다.", "3단계 '꿈은 잠든 얼굴 위에 얹는다'를 확인합니다.",
  ("a — 좋은 꿈", "시아 — 잠든 채 입가가 풀리고 볼이 붉은 얼굴", "asleep, closed eyelids curving downward, flat relaxed brows, mouth corners softly lifted, light blush, a tiny bit of drool"),
  ("b — 나쁜 꿈", "시아 — 잠든 채 미간을 찌푸리고 이를 악문 얼굴", "asleep, closed eyelids, brows knitted in a frown, teeth clenched, one sweat drop"),
  [("두 장 모두 눈이 감겨 있나(아래로 둥근 눈)", "#s3"), ("꿈의 표정만 달라졌나", "#s3"), ("머리·옷이 같은가", None)],
  "a는 행복한 꿈, b는 악몽에 시달리는 잠입니다.",
  [("a가 깨어서 웃는 얼굴이 된다", "'eyes fully closed, asleep'을 맨 앞에 적습니다."), ("b가 아파 보인다", "Z 기호나 베개를 더해 잠을 분명히 합니다.")],
  "앉아서 꾸벅 조는 얼굴도 만들어 보세요.")
D(3, 3, "sia", "개운한 아침과 멍한 아침", "잠 깬 얼굴을 개운함과 멍함으로 만듭니다.", "4단계 '잠 깬 얼굴은 눈썹과 눈이 멀다, 개운하면 웃음'을 확인합니다.",
  ("a — 멍함", "시아 — 눈썹은 올라갔지만 눈은 반만 뜬 멍한 얼굴, 부스스한 머리", "just woke up, dazed: eyebrows raised but eyelids half open, lips loosely parted, messy bed hair, small round symbols, NO dark circles"),
  ("b — 개운함", "시아 — 기지개를 켜며 한쪽 눈을 감고 웃는 얼굴", "woke up refreshed: stretching one arm up, one eye closed, bright smile, slightly messy hair"),
  [("a에 다크서클이 없나", "#s4"), ("b가 상쾌함에 가깝게 읽히나", "04_positive1.html#s3"), ("잠옷이 단정한가", None)],
  "a는 아직 덜 깬 아침, b는 푹 자고 일어난 아침입니다.",
  [("a가 피곤해 보인다", "'NO dark circles, eyebrows raised'를 적습니다."), ("b가 너무 과하게 웃는다", "'calm refreshed smile'로 줄입니다.")],
  "하품하는 얼굴도 만들어 턱이 내려가는지 보세요(8부 4단계).", lay=UPPER)
# ---------------- 4부 긍정 ①
D(4, 1, "moa", "진지함과 결의", "곧은 시선은 같게, 미간에 힘을 더한 결의를 만듭니다.", "1단계의 '결의는 미간에 힘'을 확인합니다.",
  ("a — 진지함", "모아 — 정면을 보며 입을 꽉 다문 진지한 얼굴", "serious: looking straight at the viewer, eyebrow tails slightly raised, lips firmly closed"),
  ("b — 결의", "모아 — 같은 얼굴에 미간에 힘을 주고 주먹을 쥔 결의", "determined: the same straight gaze, slight furrow between the brows, lips pressed, hands clenched into fists near the chest"),
  [("두 장 모두 시선이 정면인가", "#s1"), ("b가 화남으로 넘어가지 않았나", "#s1"), ("리본과 머리띠", None)],
  "a는 발표 직전의 진지함, b는 '해내고 말겠다'는 결의입니다.",
  [("b가 화나 보인다", "'determined, not angry'를 적고 미간을 'slight'로 줄입니다."), ("시선이 비껴간다", "'looking straight at the viewer'를 맨 앞에 둡니다.")],
  "옆모습으로 등을 편 진지함도 만들어 보세요.", lay=UPPER)
D(4, 2, "moa", "상쾌함의 바람", "같은 웃음에 바람을 넣은 것과 뺀 것을 비교합니다.", "3단계 '상쾌함 = 웃음 + 바람'을 확인합니다.",
  ("a — 바람 없음", "모아 — 밝게 웃는 얼굴, 머리카락은 가만히", "bright open smile, hair perfectly still, no sparkles"),
  ("b — 바람", "모아 — 같은 웃음에 머리카락이 한 방향으로 날리고 고개를 든 얼굴", "the same bright smile, hair and ribbon blowing in one direction in a light breeze, chin lifted, small sparkles"),
  [("두 장의 웃음이 같은가", "#s3"), ("b가 더 상쾌해 보이나", "#s3"), ("머리카락이 한 방향으로 날리나", None)],
  "a는 그냥 기쁜 얼굴, b는 '끝났다!' 하는 상쾌한 얼굴입니다.",
  [("머리가 사방으로 날린다", "'blowing in ONE direction, to the left'로 방향을 정합니다."), ("반짝임이 너무 크다", "'small, few sparkles'로 줄입니다.")],
  "눈을 지그시 감은 상쾌함도 만들어 보세요.")
D(4, 3, "moa", "어때? 한쪽 눈썹", "우쭐한 얼굴에 한쪽 눈썹만 올린 '어때?'를 만듭니다.", "4단계의 '한쪽만 올리면 묻는 멋 부림'을 확인합니다.",
  ("a — 양쪽 우쭐", "모아 — 부품을 모두 올린 자신만만한 얼굴", "proud and confident: brow tails, cheeks and mouth corners lifted symmetrically, chin slightly raised, looking straight at the viewer"),
  ("b — 한쪽 눈썹", "모아 — 한쪽 눈썹과 입꼬리만 올려 '어때?' 하는 얼굴", "the same confidence but ONLY ONE eyebrow raised and one mouth corner lifted, as if asking 'how about that?', still looking straight at the viewer"),
  [("두 장 모두 시선이 정면인가", "#s4"), ("b가 비웃음으로 넘어가지 않았나", "07_negative2.html#s3"), ("고정값", None)],
  "a는 자신만만함, b는 장난스럽게 묻는 멋 부림입니다.",
  [("b가 꿍꿍이처럼 보인다", "'bright face, no shadow, eyes open'을 적습니다."), ("a가 그냥 웃음이다", "'chin raised, sparkles'를 더합니다.")],
  "같은 b에 시선만 내려다보게 하면 무엇이 되는지 확인해 보세요.")
# ---------------- 5부 긍정 ②
D(5, 1, "haru", "존경의 감동", "반짝임 쪽(비율 1)의 감동과 감명 쪽(비율 0)의 감동을 만듭니다.", "1단계 '섞는 비율'의 양끝을 확인합니다.",
  ("a — 존경", "하루 — 눈이 크게 반짝이고 몸이 앞으로 쏠린 감동", "moved with admiration: eyes wide with many sparkling highlights, mouth open in awe, leaning forward, hands in fists near the chest, no tears"),
  ("b — 감명", "하루 — 눈물이 흐르고 볼이 붉으며 입술이 떨리는 감동", "deeply touched: tears streaming, warm blush, lips trembling, inner brows raised, a faint smile"),
  [("a에 눈물이 없나", "#s1"), ("b가 슬픔으로 넘어가지 않았나(옅은 웃음)", "#s1"), ("번 두 개와 남색 줄", None)],
  "a는 '와, 멋지다!', b는 '고마워요…'입니다.",
  [("a가 설렘처럼 보인다", "'awe, admiration'과 몸의 쏠림을 적습니다."), ("b가 슬프다", "'a faint smile, grateful'을 적습니다.")],
  "비율 0.5(반짝이며 우는 감동)도 만들어 세 장을 비교하세요.", lay=UPPER)
D(5, 2, "haru", "몸의 편안함과 마음의 편안함", "온천의 편안함과 칭찬의 편안함을 만듭니다.", "3단계 두 갈래를 확인합니다.",
  ("a — 몸(온천)", "하루 — 온천에서 수건을 머리에 얹고 눈을 반쯤 감은 얼굴(어깨 위만)", "soaking in a hot spring, submerged up to the shoulders, bare shoulders above the water (no clothes visible), water surface and steam cover everything below the shoulders, a folded towel on the head: eyes half-closed, brows drooping, soft blush, loose gentle smile, steam"),
  ("b — 마음(칭찬)", "하루 — 칭찬을 받고 눈썹이 녹아내리듯 처진 얼굴", "melting with happiness after being praised: brows and eye corners drooping, eyes half-closed, soft blush, gentle smile, small flower symbols"),
  [("두 장 모두 웃음과 잠 사이인가", "#s3"), ("a가 단정한가(어깨 위만)", None), ("b에 꽃 기호가 있나", "#s3")],
  "a는 몸이 풀린 편안함, b는 마음이 풀린 편안함입니다.",
  [("a가 노출이 많다", "'only head and shoulders, modest'를 적고 김을 짙게 합니다."), ("b가 잠든 얼굴이 된다", "'eyes half-open'을 적습니다.")],
  "마사지를 받는 편안함도 일상 장면으로 만들어 보세요.")
D(5, 3, "haru", "눈치 보는 부탁", "가벼운 부탁과 무거운 부탁 사이, 한쪽 눈을 뜨고 눈치를 보는 부탁을 만듭니다.", "4단계 '무게 손잡이'의 가운데를 확인합니다.",
  ("a — 가벼운 부탁", "하루 — 윙크하며 웃고 한 손을 세운 부탁", "light request: smiling, one eye winking, eyebrows a little apologetic, one hand raised"),
  ("b — 눈치 보는 부탁", "하루 — 八자 눈썹에 한쪽 눈만 뜨고 두 손을 모아 상대의 기분을 살피는 부탁", "cautious request: worried slanted brows, one eye squeezed shut and the other peeking at the person, hands pressed together, one sweat drop, nervous smile"),
  [("a는 가볍게, b는 조심스럽게 읽히나", "#s4"), ("b의 한쪽 눈이 상대를 보나", "#s4"), ("같은 하루인가", None)],
  "a는 '또 줘~', b는 '…혹시 한 번만 더?'입니다.",
  [("b가 우는 얼굴이 된다", "'no tears, nervous smile'을 적습니다."), ("두 눈을 다 감는다", "'ONE eye open, peeking'을 적습니다.")],
  "무거운 부탁(무게 1)도 만들어 세 장을 이어 보세요.", lay=UPPER)
# ---------------- 6부 부정 ①
D(6, 1, "doctor", "어이없음의 갈래", "할 말을 잃은 어이없음과 짜증 섞인 어이없음을 만듭니다.", "1단계의 '섞인 감정이 갈래를 정한다'를 확인합니다.",
  ("a — 할 말을 잃음", "박사 — 눈과 입이 크게 벌어져 굳은 얼굴, 땀 한 방울", "speechless: eyes wide, mouth hanging open, frozen, one sweat drop"),
  ("b — 짜증 섞임", "박사 — 미간을 찌푸리고 반쯤 감은 눈으로 한숨", "exasperated and irritated: brows knitted, half-lidded eyes, lopsided mouth, a sigh puff"),
  [("a가 놀람 쪽, b가 화 쪽으로 기울었나", "#s1"), ("두 장 모두 한숨이나 땀이 있나", "#s1"), ("안경과 흰 머리 줄", None)],
  "a는 '…', b는 '하아, 또냐'입니다.",
  [("a가 기뻐 보인다", "'frozen, not smiling'을 적습니다."), ("b가 크게 화낸다", "'NOT shouting'을 적습니다.")],
  "곤란함 바탕의 기본 어이없음도 만들어 보세요.")
D(6, 2, "doctor", "약한 참기와 강한 참기", "세기 0.2와 1의 참기를 만듭니다.", "2단계 '세기 손잡이'의 양끝을 확인합니다.",
  ("a — 약한 참기", "박사 — 눈을 가늘게 하고 입에 살짝 힘을 준 얼굴", "mildly holding back: eyes slightly narrowed, slight furrow, lips pressed a little"),
  ("b — 강한 참기", "박사 — 눈을 질끈 감고 이를 악물며 핏줄 기호와 땀", "holding back with all his strength: eyes squeezed shut, brows knitted tightly, teeth clenched, a vein symbol at the temple, sweat"),
  [("a가 '조금 거슬림'으로 읽히나", "#s2"), ("b가 소리치지 않나", "#s2"), ("두 장이 같은 사람인가", None)],
  "a는 예의상 참는 얼굴, b는 폭발 직전입니다.",
  [("a가 무표정이다", "'slight furrow, lips pressed'를 분명히 적습니다."), ("b의 입이 크게 열린다", "'mouth NOT open'을 적습니다.")],
  "세기 0.5도 만들어 세 장을 손잡이처럼 이어 보세요.")
D(6, 3, "doctor", "아픈 순간과 4초 뒤", "같은 아픔의 순간과 이어지는 아픔을 만듭니다.", "3단계 '시간이 지나며 참기로'를 확인합니다.",
  ("a — 순간", "박사 — 손가락을 찧은 순간 한쪽 눈을 감고 입을 일그러뜨린 얼굴, 깜짝 선", "the instant of a sharp pain after bumping a finger: one eye squeezed shut, mouth twisted wide, jolt lines, shoulders jumping (no injury shown)"),
  ("b — 4초 뒤", "박사 — 이를 악물고 창백해진 채 손을 감싸 쥔 얼굴", "a few seconds later: brows slanted, teeth clenched, face pale with faint blue lines, holding his hand, sweat (no injury shown)"),
  [("a가 b보다 크게 일그러졌나", "#s3"), ("b가 참기에 가까운가", "#s3"), ("다친 모습·피가 없나", None)],
  "a는 '앗!', b는 '끄응…'입니다.",
  [("피나 상처가 나온다", "'no injury, no blood'를 적습니다."), ("a가 놀람처럼 보인다", "'teeth clenched in pain'을 더합니다.")],
  "뜨거운 컵을 만진 '앗 뜨거' 순간도 만들어 보세요.", lay=UPPER)
# ---------------- 7부 부정 ②
D(7, 1, "sia", "광기의 세기", "엇갈림을 작게 한 섬뜩함과 크게 한 섬뜩함을 만듭니다.", "1단계 '엇갈림이 클수록 섬뜩'을 확인합니다(무대 연기).",
  ("a — 약한 엇갈림", "시아(무대 악역) — 평온한 눈에 하이라이트가 없고 입이 웃는 얼굴", "calm eyes with NO highlights, a gentle smile, faint shadow" + STAGE),
  ("b — 큰 엇갈림", "시아(무대 악역) — 크게 뜬 눈에 작은 동공, 그늘, 입만 크게 웃는 얼굴", "eyes too wide with tiny pupils and no highlights, uneven eyes, shadow across the upper face, mouth grinning widely" + STAGE),
  [("b가 a보다 섬뜩한가", "#s1"), ("두 장 모두 무대 위(망토·조명)인가", None), ("시아의 흑발", None)],
  "a는 '조용한 섬뜩함', b는 '보통이 아닌' 악역 연기입니다.",
  [("너무 무섭거나 잔인하다", "'theatrical, no blood, no weapon'을 적습니다."), ("a가 그냥 미소다", "'no highlights, faint shadow'를 분명히 적습니다.")],
  "분노의 눈에 웃는 입을 붙인 c도 만들어 보세요.")
D(7, 2, "sia", "비웃음의 갈래", "내려다보는 비웃음과 차가운 웃음을 만듭니다.", "3단계 갈래를 확인합니다(무대 연기).",
  ("a — 내려다보는 비웃음", "시아(무대 악역) — 턱을 들고 내려다보며 미간을 찌푸리고 웃는 얼굴", "looking DOWN with the irises touching the lower lids, chin raised, brows slightly knitted, one mouth corner raised" + STAGE),
  ("b — 냉소", "시아(무대 악역) — 입만 웃고 눈은 차가운 얼굴", "cold smile: only the mouth smiling slightly, eyes cold with no highlights, eyebrows slightly raised" + STAGE),
  [("a의 시선이 내려다보나", "#s3"), ("b의 눈이 웃지 않나", "#s3"), ("무대 연기로 보이나", None)],
  "a는 위에서 깔보는 웃음, b는 차갑게 끊어 내는 웃음입니다.",
  [("a가 우쭐함으로 보인다", "시선을 'looking DOWN'으로 분명히 적습니다."), ("b가 다정한 미소다", "'eyes cold, no highlights'를 적습니다.")],
  "고개를 젖힌 고소한 웃음도 만들어 보세요.")
D(7, 3, "sia", "무거운 얼버무림", "억지웃음에 八자 눈썹과 식은땀의 얼버무림을 만듭니다.", "4단계 '무거울수록 눈썹이 처지고 땀'을 확인합니다.",
  ("a — 가벼운 얼버무림", "시아 — 웃어넘기며 시선을 위로 돌린 얼굴, 땀 하나", "laughing it off: smile, looking up and away, ONLY one sweat drop"),
  ("b — 무거운 얼버무림", "시아 — 눈은 웃는데 눈썹이 八자로 처지고 식은땀이 흐르는 얼굴", "hiding something serious: forced closed-eye smile, but eyebrows drooping in a worried slant, two cold sweat drops"),
  [("두 장 모두 숨기는 기색이 있나", "#s4"), ("b의 눈썹과 입이 엇갈리나", "#s1"), ("아이템이 둘을 넘지 않나", "08_items.html#s3")],
  "a는 '아하하~', b는 '(큰일났다…)'입니다.",
  [("b가 그냥 웃음이다", "'eyebrows drooping in a worried slant'를 앞에 둡니다."), ("땀이 너무 많다", "'two sweat drops only'로 적습니다.")],
  "손을 내저으며 '아니야'를 하는 얼버무림도 만들어 보세요.", lay=UPPER)
# ---------------- 8부 표정 아이템
D(8, 1, "moa", "바탕을 바꾸면 같은 땀이 달라진다", "기쁨 + 땀과 분노 + 땀을 만듭니다.", "2단계 '아이템의 뜻은 바탕이 정한다'를 확인합니다.",
  ("a — 기쁨 + 땀", "모아 — 웃는 얼굴에 땀 한 방울(웃지만 속으로 어라?)", "smiling happily, plus ONLY one sweat drop at the temple"),
  ("b — 분노 + 땀", "모아 — 화난 얼굴에 땀 한 방울(어쩌지 초조함)", "angry with brows down, plus ONLY one sweat drop at the temple"),
  [("두 장의 땀이 같은가", "#s2"), ("a는 '어라?', b는 '어쩌지'로 읽히나", "#s2"), ("아이템이 하나뿐인가", "#s3")],
  "같은 땀이 바탕에 따라 정반대의 속마음이 됩니다.",
  [("땀이 여러 개 붙는다", "'ONLY one sweat drop, no other symbols'를 적습니다."), ("바탕이 흔들린다", "기준 그림을 첨부하고 얼굴만 부분 수정합니다.")],
  "슬픔 + 땀(겁먹음)도 만들어 보세요.")
D(8, 2, "haru", "그늘과 창백", "같은 무표정에 그늘과 창백을 얹어 비교합니다.", "1단계의 두 어두운 아이템을 가릅니다.",
  ("a — 그늘", "하루 — 무표정에 얼굴 위쪽 그늘만(속으로 화남)", "neutral face exactly, add ONLY a gray shadow over the upper half of the face"),
  ("b — 창백", "하루 — 무표정에 파란 세로줄만(큰일났다 불안)", "neutral face exactly, add ONLY faint blue vertical lines from the forehead down to the eyes"),
  [("두 장의 얼굴 부품이 같은가", "#s1"), ("a는 화, b는 불안으로 읽히나", "#s1"), ("번 두 개와 남색 줄", None)],
  "a는 조용히 화난 얼굴, b는 '큰일났다' 싶은 얼굴입니다.",
  [("그늘이 얼굴 전체를 덮는다", "'upper half only'를 적습니다."), ("창백한 줄이 안 나온다", "'manga-style vertical blue lines (aozame)'를 적습니다.")],
  "기쁨 바탕에 그늘을 얹으면 무엇이 되는지도 만들어 보세요.")
D(8, 3, "sia", "대처 2 — 입이 윤곽 밖으로", "큰 외침을 윤곽 밖으로 나오는 입으로 그립니다.", "4단계 대처 2를 확인합니다.",
  ("a — 대처 1", "시아 — 크게 외치지만 윤곽과 입선을 함께 써 얼굴이 길어지지 않은 얼굴", "shouting with the mouth wide open while keeping her usual face shape; the open mouth shares the jawline"),
  ("b — 대처 2", "시아 — 입이 얼굴 윤곽 밖으로 삐져나온 만화식 외침", "comedic manga-style shout: the open mouth bursting outside the face outline, face shape unchanged"),
  [("두 장 모두 얼굴 길이가 평소와 같은가", "#s4"), ("b가 더 코믹한가", "#s4"), ("시아가 차분한 성격과 너무 어긋나지 않나", "09_character_ai.html#s1")],
  "a는 진지한 외침, b는 개그 장면의 외침입니다.",
  [("b가 괴상하다", "'cute comedic manga style'을 적습니다."), ("얼굴이 길어진다", "기준 시트를 첨부하고 'same jaw length'를 적습니다.")],
  "부품이 작은 그림체(사실적)로 같은 외침을 만들어 비교해 보세요.")
# ---------------- 9부 성격과 AI 문장
D(9, 1, "doctor", "엄격한 사람의 웃음", "박사의 성격대로 입꼬리만 올린 웃음과 반전의 큰 웃음을 만듭니다.", "1단계 '반전은 까닭이 있을 때만'을 확인합니다.",
  ("a — 성격대로", "박사 — 표정은 엄격한데 입꼬리만 살짝 올린 웃음", "stern man's restrained smile: steady eyes, brows level, only the mouth corners lifted slightly"),
  ("b — 반전", "박사 — 고개를 젖히고 크게 웃는 얼굴", "rare burst of laughter: head thrown back, eyes closed in crescents, mouth wide open"),
  [("a가 박사답게 읽히나", "#s1"), ("b가 '이런 면도?' 하는 반전으로 읽히나", "#s1"), ("안경과 흰 머리 줄", None)],
  "a는 평소의 박사, b는 아주 드문 박사입니다.",
  [("a가 무표정이다", "'mouth corners lifted slightly but clearly'를 적습니다."), ("b의 안경이 사라진다", "'teal rectangular glasses stay on'을 적습니다.")],
  "모아의 다정한 웃음과 하루의 큰 웃음도 만들어 네 사람을 나란히 놓아 보세요.")
D(9, 2, "moa", "다섯 줄로 맛있음", "다섯 줄 문장으로 '맛있는 첫입'을 만들고, 시선 줄만 뺀 것과 비교합니다.", "2단계 '빠진 줄은 AI가 마음대로'를 확인합니다.",
  ("a — 다섯 줄", "모아 — 다섯 줄 문장으로 만든 맛있는 첫입", "Scene: first bite of a cream bun. Expression: eyes closed in bliss, brows relaxed and lowered, cheeks puffed while chewing. Gaze: drifting away from the food. Symbols: ONLY a soft blush. Gesture: holding the bun, a crumb at the corner of the mouth"),
  ("b — 시선 줄 빼기", "모아 — 시선 줄을 뺀 같은 문장", "Scene: first bite of a cream bun. Expression: eyes closed in bliss, brows relaxed and lowered, cheeks puffed while chewing. Symbols: ONLY a soft blush. Gesture: holding the bun, a crumb at the corner of the mouth"),
  [("a가 문장을 모두 따랐나", "#s2"), ("b에서 시선(얼굴 방향)이 달라졌나", "#s2"), ("아이템이 홍조뿐인가", "#s3")],
  "a와 b는 시선 한 줄만 다릅니다. 눈을 감았어도 얼굴 방향이 바뀌는지 보세요.",
  [("두 장이 똑같다", "AI가 시선을 우연히 맞췄을 수 있습니다. 결과는 매번 다르니 두세 번 만들어 보세요."), ("홍조 말고 다른 아이템이 붙는다", "'no other symbols'를 덧붙입니다.")],
  "몸짓 줄을 뺀 c도 만들어 보세요.", lay=UPPER)
D(9, 3, "haru", "장면 시트 한 장 더", "기준 무표정을 확정한 뒤, 같은 기준으로 '피곤' 한 장을 부분 수정으로 만듭니다.", "4단계 '한 장씩 부분 수정'을 확인합니다.",
  ("a — 기준 무표정", "하루 — 기준 무표정, 흰 배경", "neutral reference face: brows level, eyes normally open, lips closed; plain white background; this is the base for an expression sheet"),
  ("b — 기준 + 피곤", "하루 — 같은 구도에서 얼굴만 피곤으로 바꾼 장", "same framing and size as the attached base image; change ONLY the face to: tired — drooping brows, half-open eyes, dark circles, lips slightly parted; hair buns, streak, clothes unchanged"),
  [("a와 b의 구도와 크기가 같은가", "#s4"), ("b의 번 두 개와 남색 줄이 그대로인가", "#s4"), ("b가 피곤으로 읽히나", "03_rest.html#s1")],
  "b는 a를 첨부해 얼굴만 고친 장입니다. 시트의 다른 장도 같은 방법으로 만듭니다.",
  [("b의 구도가 달라진다", "a를 첨부하고 얼굴 영역만 칠하는 부분 수정 기능을 씁니다."), ("b의 머리가 바뀐다", "'hair unchanged'를 적고 머리를 칠하지 않습니다.")],
  "같은 방법으로 장면 시트 12장을 모두 채워 보세요(실전 연습장 부록).")
