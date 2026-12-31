# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편 — 페이지 빌드.
python3 build/build.py 로 index.html, 01~10 페이지, practice/index.html, practice/sheet.html 을 다시 만든다.
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6, P7
from content_c import P8, P9, P10
from content_make import MAKE
from content_drill import DRILL
from make_requests import PROMPTS, CONV_OF, ATTACH_OF
from img_notes import ALT, DRILL_RES, MAKE_RES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-12-12"
SITE = "https://adminmrobo.github.io/drawing_lab_13/"
EMO_SITE = "https://adminmrobo.github.io/drawing_lab_08/"
EXPR_SITE = "https://adminmrobo.github.io/drawing_lab_06/"
FACE_SITE = "https://adminmrobo.github.io/drawing_lab_10/"
FIRST_SITE = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
REPO = "https://github.com/adminmrobo/drawing_lab_13"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편"
E = html.escape
PARTS = [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10]

CH = {
 "doctor": ("박사", "해설 · 감독 + 모델(6부, 2부 취함). 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "모델(1부·5부) + 수식 상자 담당. 정수리 번 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "인턴1 · 모델(3부·7부 무대 악역). 흑발, 머리 장식 없음"),
 "moa": ("모아", "인턴2 · 모델(2부·4부). 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본"),
 "jupanbot": ("주판봇", "화가 A. 홍조 붓 하나, 웃음 견본 하나로 끝내려다 틀린다 — 흔한 실수 담당"),
 "fruitfly": ("초파리 연구원", "화가 B. '그다음에 무엇이 오나'를 묻는다. \"이걸 움직여 봐\""),
 "x1": ("X1", "평가단. 장면과 마음이 읽히는지 본다"),
 "x2": ("X2", "평가단. 원리를 본다"),
 "x3": ("X3", "평가단. 같은 사람으로 보이는지(자연스러움)를 본다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x", "x2": "x", "x3": "x"}

ABBR = [("장면 표정", "연애·음식·휴식처럼 상황이 정해진 표정. 1관(1~3부)에서 다룬다"),
        ("풍부한 표정", "진지함·장난기·감동·참기·꿍꿍이처럼 기본 감정 여섯보다 잘게 나눈 표정. 2관(4~7부)"),
        ("바탕 표정", "눈썹·눈·입이 만드는 기본 얼굴. 그 위에 아이템을 얹는다"),
        ("표정 아이템", "홍조·땀·그늘·창백·깜짝·눈물처럼 얼굴에 얹는 약속된 기호(만화의 만부). 3관 8부"),
        ("홍조와 빗금", "볼의 붉은 칠과 그 위의 짧은 사선. 부끄러움·설렘·취함·감동에 쓴다"),
        ("그늘", "얼굴 위쪽을 덮는 회색 그림자. 화난 기호 없이도 어두운 속마음을 보인다"),
        ("창백(파란 세로줄)", "이마에서 눈까지 내려오는 푸른 세로줄. '큰일났다'는 불안, 추위, 맛없음"),
        ("깜짝 선", "머리 옆의 뾰족한 짧은 선. 움찔한 반응"),
        ("초점 풀림", "눈동자 방향이 조금 어긋나고 하이라이트가 사라진 눈. 취함·탈력·광기"),
        ("八자 눈썹", "눈썹 머리(콧등 쪽)만 올라간 눈썹. 슬픔·애틋함·곤란함"),
        ("엇갈림", "눈과 입이 서로 다른 감정을 말하는 것. 광기·억지웃음·부러움의 열쇠"),
        ("캐릭터 무너짐", "입을 크게 벌려 턱을 내리다 얼굴이 길어져 다른 사람처럼 보이는 것"),
        ("다섯 줄 문장", "장면·바탕·시선·아이템·몸짓으로 쓰는 AI 요청문(9부). 진단표(10부)와 순서가 같다"),
        ("기준 시트", "캐릭터의 얼굴·머리·옷을 모은 기준 그림. 표정을 바꿔도 같은 사람이게 붙인다"),
        ("부분 수정(인페인팅)", "칠한 영역(얼굴)만 다시 그리고 나머지는 그대로 두는 AI 기능")]

K = [
 ("concept/blush-amount", "Concept", "부끄러움의 크기와 까닭", "Size and cause of embarrassment", "01_romance.html", "#s1", "부끄러움 점수 = 0.5 × 홍조 + 0.1 × 빗금 + 0.2 × 땀. 까닭은 시선"),
 ("method/base-plus-layer", "Method", "바탕 표정 + 홍조 층", "Base expression plus blush layer", "01_romance.html", "#s2", "부끄러움 다음 표정(웃음·화남·토라짐)을 바탕으로"),
 ("concept/doki-vs-longing", "Concept", "설렘과 애틋함", "Excitement versus longing", "01_romance.html", "#s3", "설렘 = 눈썹 ↑ + 반짝, 애틋함 = 八자 + 촉촉"),
 ("concept/jealousy-branches", "Concept", "질투의 갈래", "Branches of jealousy", "01_romance.html", "#s4", "가는 눈 + 상대를 향한 시선, 갈래는 입과 볼"),
 ("concept/mid-bite", "Concept", "먹는 중의 맛있음", "Delicious, mid-bite", "02_food.html", "#s1", "부푼 볼·감은 눈·처진 눈썹, 시선이 음식에서 벗어나면 음미"),
 ("method/taste-gather", "Method", "맛없음 단계와 맛의 방향", "Bad-taste stages and taste direction", "02_food.html", "#s2", "모인 거리 = 원래 × (1 − 0.3 × 신맛)"),
 ("method/drunk-score", "Method", "취기 점수", "Tipsiness score", "02_food.html", "#s3", "취기 = 홍조 + 초점 풀림 + 기호. 술버릇은 바탕"),
 ("concept/hunger-borrow", "Concept", "배고픔이 빌려 오는 얼굴", "Hunger borrows faces", "02_food.html", "#s4", "곤란 → 피곤 → 분노"),
 ("method/fatigue-shrink", "Method", "피곤은 빼는 표정", "Fatigue shrinks expression", "03_rest.html", "#s1", "피곤한 표정 = 원래 × (1 − 피로)"),
 ("concept/fatigue-kinds", "Concept", "피곤의 갈래", "Kinds of fatigue", "03_rest.html", "#s2", "숨참·마음고생·탈력·밤샘"),
 ("concept/sleeping-eyes", "Concept", "잠든 얼굴의 눈", "Sleeping eyes", "03_rest.html", "#s3", "평평한 눈썹 + 아래로 둥근 감은 눈, 꿈은 그 위에"),
 ("concept/wake-gap", "Concept", "잠 깬 얼굴", "Just-woke-up face", "03_rest.html", "#s4", "눈썹과 눈이 멀어짐 + 부스스한 머리, 다크서클 없음"),
 ("concept/serious", "Concept", "진지함", "Seriousness", "04_positive1.html", "#s1", "곧은 시선 + 다문 입, 웃음도 화도 빼기"),
 ("concept/playful", "Concept", "장난기", "Playfulness", "04_positive1.html", "#s2", "웃음 + 몸짓(윙크·혀), 바탕이 성격"),
 ("concept/refreshed", "Concept", "상쾌함", "Refreshed", "04_positive1.html", "#s3", "웃음 + 바람(머리카락·반짝·고개)"),
 ("method/smug-count", "Method", "우쭐 점수", "Smugness count", "04_positive1.html", "#s4", "위로 향한 부품 수 ÷ 5, 시선이 내려다보면 비웃음"),
 ("method/moved-mix", "Method", "감동의 섞기", "Mixing admiration and emotion", "05_positive2.html", "#s1", "섞은 값 = 비율 × 존경 + (1 − 비율) × 감명"),
 ("concept/moved-collapse", "Concept", "감동의 크기", "Size of being moved", "05_positive2.html", "#s2", "얼굴이 무너지는 정도, 눈물은 그 결과"),
 ("concept/comfy", "Concept", "편안함", "Comfort", "05_positive2.html", "#s3", "웃음과 잠 사이 — 반쯤 감은 눈·풀린 입·홍조"),
 ("method/request-weight", "Method", "부탁의 무게", "Weight of a request", "05_positive2.html", "#s4", "가벼움 = 웃음 + 미안함, 무거움 = 진지함 + 간절함"),
 ("concept/exasperation", "Concept", "어이없음", "Exasperation", "06_negative1.html", "#s1", "곤란함 + 반쯤 감은 눈 + 한숨"),
 ("method/endure-knob", "Method", "참기 세기 손잡이", "Endurance knob", "06_negative1.html", "#s2", "부품값 = 약 + 세기 × (강 − 약)"),
 ("method/pain-decay", "Method", "아픔의 시간", "Pain over time", "06_negative1.html", "#s3", "일그러짐 = 처음 × 0.5^(시간 ÷ 2초)"),
 ("concept/heat-cold", "Concept", "더위와 추위", "Heat and cold", "06_negative1.html", "#s4", "더위는 힘이 빠지고 추위는 힘이 들어간다"),
 ("method/mismatch", "Method", "엇갈림(광기)", "Eye–mouth mismatch", "07_negative2.html", "#s1", "엇갈림 = | 눈의 감정 − 입의 감정 |"),
 ("concept/scheme", "Concept", "꿍꿍이", "Scheming", "07_negative2.html", "#s2", "한쪽만 올림 + 반쯤 감은 눈 + 눈가 그늘"),
 ("concept/sneer", "Concept", "비웃음", "Sneer", "07_negative2.html", "#s3", "내려다보는 시선 + 찌푸림 + 웃는 입"),
 ("concept/cover-up", "Concept", "얼버무림", "Covering up", "07_negative2.html", "#s4", "웃음 + 도망가는 시선 + 땀"),
 ("concept/one-item", "Concept", "아이템 하나", "One expression symbol", "08_items.html", "#s1", "무표정 + 아이템 하나 = 속마음 여섯"),
 ("method/item-matrix", "Method", "바탕 × 아이템 조합", "Base × symbol matrix", "08_items.html", "#s2", "같은 아이템도 바탕이 뜻을 정한다"),
 ("method/item-clarity", "Method", "아이템 읽힘", "Symbol clarity", "08_items.html", "#s3", "읽힘 = 1 − 0.25 × (수 − 1) − 0.2 × 부딪힘"),
 ("method/jaw-collapse", "Method", "캐릭터 무너짐 막기", "Preventing off-model jaws", "08_items.html", "#s4", "턱 = 0.7 × 입 × 부품 크기, 대처 1·2"),
 ("concept/personality", "Concept", "성격과 표정", "Personality and expression", "09_character_ai.html", "#s1", "성격 한 줄이 표정의 크기와 부품을 정한다"),
 ("method/five-lines", "Method", "다섯 줄 문장", "Five-line prompt", "09_character_ai.html", "#s2", "장면 · 바탕 · 시선 · 아이템 · 몸짓 + 고정값·성인"),
 ("method/item-count", "Method", "아이템 개수 지정", "Symbol count in prompts", "09_character_ai.html", "#s3", "나온 수 ≈ 1 + 0.6 × 요청 수, ONLY n이면 그대로"),
 ("method/scene-sheet", "Method", "장면 시트 12장", "Twelve-scene sheet", "09_character_ai.html", "#s4", "모두 맞을 확률 = p^12, 한 장씩 부분 수정"),
 ("method/diagnosis-order", "Method", "진단 순서", "Diagnosis order", "10_failure_lab.html", "#s1", "① 바탕 → ② 시선 → ③ 아이템 → ④ 몸짓·소품 → ⑤ 고정값·나이"),
 ("application/failures", "Application", "장면 표정 실패 8종", "Eight scene-expression failures", "10_failure_lab.html", "#fails", "화난 부끄러움·비웃는 우쭐함·먹지 않는 맛있음 등"),
 ("open/age-drift", "OpenQuestion", "어려 보이는 쏠림", "Apparent age drift", "10_failure_lab.html", "#drift", "홍조·큰 눈·부푼 볼·하트·눈물이 겹치면 어려 보인다"),
 ("application/practice", "Application", "실전 연습장", "Practice simulator", "practice/index.html", "#assemble", "아이템 조립대·장면 감별대·장면 문장 공방·진단 데스크"),
 ("application/sheet", "Application", "빈 장면 시트 12장", "Blank 12-scene sheet", "practice/sheet.html", "#tpl", "기준과 장면 표정 열한 가지를 적는 인쇄용 시트"),
 ("analogy/emoticon", "Analogy", "이모티콘", "Emoticon", "08_items.html", "#s1", "문자 끝 이모티콘 하나로 뜻이 바뀌듯, 아이템 하나로 속마음이 바뀐다"),
 ("analogy/pizza", "Analogy", "피자 토핑 주문", "Pizza toppings", "09_character_ai.html", "#s3", "'치즈만, 다른 토핑 없이'처럼 개수와 금지를 적는다"),
 ("analogy/group-photo", "Analogy", "단체 사진", "Group photo", "09_character_ai.html", "#s4", "모두가 눈 뜬 단체 사진은 어렵다 — 한 장씩"),
 ("analogy/volume", "Analogy", "볼륨 손잡이", "Volume knob", "06_negative1.html", "#s2", "손잡이 하나로 약한 참기와 강한 참기를 오간다"),
]
KG = K
seq = [k[0] for k in K[:36]]
KG_EDGES = [(seq[i], "motivates", seq[i + 1]) for i in range(len(seq) - 1)] + [
 ("method/diagnosis-order", "usedIn", "application/failures"), ("method/item-clarity", "explains", "open/age-drift"), ("concept/blush-amount", "explains", "open/age-drift"),
 ("method/base-plus-layer", "explains", "method/item-matrix"), ("concept/sneer", "explains", "method/smug-count"), ("method/mismatch", "explains", "concept/cover-up"),
 ("method/five-lines", "explains", "method/diagnosis-order"), ("method/five-lines", "usedIn", "application/practice"), ("method/scene-sheet", "usedIn", "application/sheet"),
 ("concept/one-item", "explains", "concept/heat-cold"), ("method/drunk-score", "explains", "concept/blush-amount"), ("method/fatigue-shrink", "explains", "concept/hunger-borrow"),
 ("analogy/emoticon", "explains", "concept/one-item"), ("analogy/pizza", "explains", "method/item-count"), ("analogy/group-photo", "explains", "method/scene-sheet"), ("analogy/volume", "explains", "method/endure-knob")]
REFS = [
 dict(id="book_hyoujou_jiten", title="デジタルイラストの「表情」描き方事典 想いが伝わる感情表現53 — Part 2 「シーンを彩る表情」(p.89~134)·Part 3 「豊かな表情」(p.135~171)", author="NextCreator編集部 編", year=2017, note="SBクリエイティブ. 장면 표정 열한 가지, 표정 아이템(TECHNIQUE), 풍부한 표정 열네 가지와 칼럼(맛·온도·입 벌림·성격)의 원리만 참고. 그림·문장·구성은 옮기지 않음."),
 dict(id="ekman_1978_facs", title="Facial Action Coding System: A Technique for the Measurement of Facial Movement", author="Paul Ekman, Wallace V. Friesen", year=1978, note="Consulting Psychologists Press — 얼굴 근육의 움직임 단위와 세기"),
 dict(id="ekman_1992_basic", title="An argument for basic emotions", author="Paul Ekman", year=1992, note="Cognition and Emotion 6(3-4), 169-200 — 기본 감정과 섞인 감정"),
 dict(id="mccloud_1993", title="Understanding Comics: The Invisible Art", author="Scott McCloud", year=1993, note="Tundra Publishing — 만화의 기호와 약속(아이템이 읽히는 까닭)"),
 dict(id="faigin_1990_expression", title="The Artist's Complete Guide to Facial Expression", author="Gary Faigin", year=1990, note="Watson-Guptill — 화가를 위한 표정 해부, 섞인 표정과 거짓 웃음"),
 dict(id="thomas_1981_illusion", title="The Illusion of Life: Disney Animation", author="Frank Thomas, Ollie Johnston", year=1981, note="Abbeville Press — 과장·연기·캐릭터를 지키는 설정표"),
 dict(id="rombach_2022_ldm", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022. arXiv:2112.10752 — 글 지시로 그림을 만드는 확산 모델(부분 수정 포함)"),
 dict(id="lugmayr_2022_repaint", title="RePaint: Inpainting using Denoising Diffusion Probabilistic Models", author="Andreas Lugmayr et al.", year=2022, note="CVPR 2022. arXiv:2201.09865 — 칠한 영역(얼굴)만 다시 그리는 방식"),
 dict(id="ruiz_2023_dreambooth", title="DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation", author="Nataniel Ruiz et al.", year=2023, note="CVPR 2023. arXiv:2208.12242 — 여러 그림에서 같은 대상을 지키는 문제(캐릭터 일관성)"),
 dict(id="prev_08", title="구조 먼저 그리기 연구실 08 · 감정 세기 편", author="안상선", year=2026, note="앞 편. 기본 감정 여섯의 약·중·강. https://adminmrobo.github.io/drawing_lab_08/"),
 dict(id="prev_06", title="구조 먼저 그리기 연구실 06 · 표정 편", author="안상선", year=2026, note="표정 부품과 감정 섞기. https://adminmrobo.github.io/drawing_lab_06/"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초와 확산 모델 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("practice/index.html", "11부 실전 연습장"), ("practice/sheet.html", "빈 장면 시트 12장")]

def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>실험 얼굴의 눈썹 높이·눈 뜬 정도·입꼬리 같은 값(−1~1), 장면 표정의 견본 값, 부끄러움 점수의 무게(0.5·0.1·0.2), 신맛의 모이는 비율(0.3), 취기 점수와 구간, 피로 식, 우쭐 점수의 부품 다섯, 감동의 섞는 비율, 참기의 약·강 값, 아픔이 절반이 되는 시간(2초), 눈과 입의 감정 값과 광기 구간(1.5), 아이템 읽힘 식(0.25·0.2), 턱이 내려가는 몫(0.7)과 무너짐 경계(0.35), AI의 아이템 덧붙임 식(1 + 0.6 × 요청 수), 한 장 맞을 확률(0.8~0.99), 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 사람의 표정·작품·도구마다 다릅니다. '평가단이 읽은 표정'은 실험 얼굴의 값과 가장 가까운 견본 표정을 고른 결과이며, 감정을 판정하는 검사가 아닙니다.</p>
<p>등장인물은 모두 성인 연구원입니다(하루·시아·모아는 20대, 박사는 성인 남성). 캐릭터의 나이는 겉모습이 아니라 설정으로 정하며, 실험 얼굴과 그림 속 인물도 모두 성인입니다. 그림의 수위는 이 프로젝트의 공통 수위 기준(19세 성인물 미만)을 따릅니다. 술 장면은 성인의 회식으로만, 아픔 장면은 상처 없이, 7부의 악역 표정은 무대 연기로만 다룹니다. 다른 작품의 캐릭터를 닮은 그림은 만들지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def art(key, alt, ar="16/9", cap=None, pre="", cls=""):
    if key in ALT:
        if cap == alt:
            cap = ALT[key]
        alt = ALT[key]
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async">{cap_html}</figure>'
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
<!-- px-fix v1 --><style id="px-fix">img{{image-rendering:auto!important}}</style><script id="px-fix-js">(function(){{var R=window.ResizeObserver;function f(i){{var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}}var ro=R?new R(function(es){{es.forEach(function(e){{f(e.target)}})}}):null;function a(i){{if(i.__px)return;i.__px=1;i.addEventListener("load",function(){{f(i)}});if(ro)ro.observe(i);f(i)}}function all(r){{(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}}function go(){{all();if(window.MutationObserver)new MutationObserver(function(ms){{ms.forEach(function(m){{m.addedNodes.forEach(function(n){{if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)}})}})}}).observe(document.documentElement,{{childList:true,subtree:true}});window.addEventListener("resize",function(){{document.querySelectorAll("img").forEach(f)}})}}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()}})();</script><!-- /px-fix --></head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 장면·풍부한 표정 편</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 픽셀 얼굴 표정 카드 + 픽셀 캐릭터
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = []
    MOUTH = [(-1, 1), (0, 0), (1, -1), (1, 1), (-1, -1), (0, 1)]
    for i in range(6):
        fx, fy = 880 + (i % 3) * 210, 140 + (i // 3) * 270
        px.append(f'<rect x="{fx}" y="{fy}" width="180" height="200" fill="#ffffff" stroke="#1e2f6e" stroke-width="8"/>')
        px.append(f'<rect x="{fx+40}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/><rect x="{fx+120}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/>')
        b, m = MOUTH[i]
        px.append(f'<rect x="{fx+30}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/><rect x="{fx+110}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/>')
        px.append(f'<rect x="{fx+60}" y="{fy+140}" width="60" height="10" fill="#8a3442"/><rect x="{fx+50}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/><rect x="{fx+120}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/>')
        if i in (0, 3):
            px.append(f'<rect x="{fx+20}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/><rect x="{fx+130}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    dp = f'data-panel="gen" data-spec=\'{E(json.dumps(p["spec"], ensure_ascii=False)).replace("&#x27;", "&#39;")}\'' if p.get("spec") else f'data-panel="{p["key"]}"'
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" {dp}></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    img = art(s["img"][0], s["img"][1], s["img"][2], s["img"][1], cls="tall" if s["img"][2] == "2/3" else "") if s.get("img") else ""
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def judge(J):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}
<div class="judge"><h4>평가단 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}부 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""

def failcard(f):
    note = f'<p class="hint">{E(f["note"])}</p>' if f.get("note") else ""
    fixed = f'<div class="pair" style="margin-top:10px"><div>{art(f["key"], f["alt"], f["ar"], "실패 그림")}</div><div>{art(f["fix_key"], f["fix_alt"], f["ar"], "고친 그림 — 고치는 조각을 넣어 다시 만든 결과")}</div></div>'
    return f"""<div class="failcard" id="{f['key'].split('_')[0]}"><h3>{E(f['title'])}</h3>
<p><span class="chip">요청</span>{E(f['asked'])}</p>
{fixed}
<p><span class="chip">증상</span>{E(f['symptom'])}</p>
{quiz(f['q'], f['opts'], f['ans'], f['ok'], f['no'])}
<p><span class="chip">연결된 원리</span><a href="{f['link'][0]}">{E(f['link'][1])}</a></p>
<div class="promptbox"><b>고치는 프롬프트 조각</b><pre>{E(f['fix'])}</pre><button type="button" class="btn copy">복사하기</button></div>{note}</div>"""

# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_13")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "haru_sheet.png", "sia_sheet.png", "moa_sheet.png", "doctor_sheet.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""

def make_section(P):
    tasks = MAKE.get(P["no"])
    if not tasks:
        return ""
    refs = " · ".join(f'<a href="assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL)
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}부 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI(Qwen-Image·Genspark 등)로 직접 확인합니다. 실습은 세 가지입니다. <b>A</b>는 이 페이지 그림을 만드는 프롬프트(그림이 들어오면 그 그림을 만든 문장 그대로), <b>B</b>는 원리를 하나 빼거나 바꾼 비교용 문장입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 아래 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 <b>새 대화</b>에서 같은 참고 그림을 첨부하고 B 문장 전체를 넣어 만듭니다(05편에서 같은 대화에 한 줄만 이어 붙이면 엉뚱한 그림이 자주 나왔습니다). A 결과와 나란히 비교합니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}</p></div>"""
    for i, t in enumerate(tasks, 1):
        A = PROMPTS[t["key"]][4]
        att = ATTACH_OF[CONV_OF[t["key"]]]
        ar = "16/9" if "16:9" in A.split("\n")[0] else "2/3"
        alt = PROMPTS[t["key"]][3]
        B = PROMPTS[t["b_key"]][4]
        balt = PROMPTS[t["b_key"]][3]
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in t["check"])
        tip = f'<p class="hint">{E(t["tip"])}</p>' if t.get("tip") else ""
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(t['title'])}</h3><p>{E(t['goal'])}</p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 만드는 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A)}</pre><button type="button" class="btn copy">복사하기</button></div>
<div>{art(t['key'], alt, ar, "A 결과 — 이 프롬프트로 만든 그림")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: {E(att)} · 새 대화에서</p><pre>{E(B)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], balt, ar, "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{resbox(MAKE_RES.get(t['key']))}{tip}</div>"""
    if not any(t['key'] in MAKE_RES for t in tasks):
        out += resbox("실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 실습마다 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 적습니다.")
    return out + "</div></section>"

def drill_section(P):
    ds = DRILL.get(P["no"])
    if not ds:
        return ""
    out = f"""<section class="room" id="drill"><div class="wrap"><div class="roomno">{P['no']}부 · 연습 과제</div><h2>프롬프트 연습 과제</h2>
<div class="box"><p>이 부의 원리를 내 손으로 프롬프트에 옮겨 보는 과제 세 개입니다. 과제마다 <b>목표 → 순서 → 넣을 프롬프트 → 확인할 것 → 예상 결과 → 자주 생기는 문제</b> 순서로 적었습니다. 예상 결과 그림 자리에는 아래 프롬프트로 만든 그림이 들어가며(그림이 오기 전에는 '그림 준비 중' 자리), 요청과 다르게 나온 곳은 '실제 결과'에 그대로 적습니다. 결과는 매번 조금씩 다르니, 그림이 똑같지 않아도 '확인할 것'이 맞으면 성공입니다.</p></div>"""
    for i, d in enumerate(ds, 1):
        steps = "".join(f"<li>{E(x)}</li>" for x in d["steps"])
        prs = ""
        for lab, key in d["prompts"]:
            pr, alt = PROMPTS[key][4], PROMPTS[key][3]
            ar = "16/9" if "16:9" in pr.split("\n")[0] else "2/3"
            prs += f"""<div class="pair"><div class="promptbox"><b>{E(lab)}</b><pre>{E(pr)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(key, alt, ar, alt)}</div></div>"""
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in d["check"])
        tr = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in d["trouble"])
        out += f"""<div class="failcard" id="{d['id']}"><h3>연습 {i} · {E(d['title'])}</h3>
<p><span class="chip">목표</span>{E(d['goal'])}</p><p><span class="chip">왜 이 연습인가</span>{E(d['why'])}</p>
<p class="hint">첨부할 참고 그림: {E(d['attach'])} — 참고 그림은 위 <a href="#make">직접 만들어 보기</a>에서 내려받을 수 있습니다.</p>
<h4>순서</h4><ol>{steps}</ol>
<h4>넣을 프롬프트와 예상 결과</h4>{prs}
<h4>확인할 것</h4><ol>{chk}</ol>
<div class="easy"><b>예상 결과</b> — {E(d['expect'])}</div>{resbox(DRILL_RES.get(f"{P['no']}-{d['id']}"))}
<h4>자주 생기는 문제와 대처</h4><div class="tbl"><table><thead><tr><th>문제</th><th>이렇게 고칩니다</th></tr></thead><tbody>{tr}</tbody></table></div>
<p><span class="chip">더 해 보기</span>{E(d['more'])}</p></div>"""
    return out + "</div></section>"

FLOW = [
 (1, "연애", "홍조만 칠하면 네 마음이 같은 얼굴이 된다", "홍조의 양·다음 표정·눈썹과 하이라이트·질투의 갈래"),
 (2, "음식", "맛있음을 웃음으로만 그리면 먹는 장면인지 모른다", "먹는 중·맛없음 단계와 맛·취함·배고픔"),
 (3, "휴식", "쉬는 얼굴을 찡그림으로 그리면 아파 보인다", "빼는 표정·피곤의 갈래·잠든 눈·잠 깬 얼굴"),
 (4, "긍정 ①", "긍정 표정을 모두 웃음으로 그리면 넷이 같아진다", "진지함·장난기·상쾌함·우쭐함"),
 (5, "긍정 ②", "감동·부탁의 크기가 눈물과 손짓 하나로 정해지지 않는다", "감동의 섞기와 크기·편안함·부탁의 무게"),
 (6, "부정 ①", "부정 표정을 모두 찡그림으로 그리면 갈리지 않는다", "어이없음·참기·아픔의 시간·더위와 추위"),
 (7, "부정 ②", "악역의 웃음이 그냥 웃음이나 화로 읽힌다", "광기의 엇갈림·꿍꿍이·비웃음·얼버무림"),
 (8, "표정 아이템", "1~7부에서 쓴 기호가 얼마나, 어떻게 마음을 바꾸는지 모른다", "아이템 하나·바탕 × 아이템·둘까지·캐릭터 무너짐"),
 (9, "성격과 AI 문장", "같은 표정을 네 캐릭터가 똑같이 짓고, AI는 낱말 하나에 헤맨다", "성격·다섯 줄 문장·아이템 개수·장면 시트 12장"),
 (10, "실패 사례 실험실", "문장을 써도 표정은 틀릴 수 있다", "진단 순서·실패 8종·어려 보이는 쏠림"),
 (11, "실전 연습장", "배운 것을 한 화면에서 함께 다뤄 본다", "아이템 조립대·장면 감별대·문장 공방·진단 데스크·빈 장면 시트 12장"),
]
R6 = lambda name, lab, mn, mx, st, v: f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    files[11] = "practice/index.html"
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}부</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin-top:16px">' + "".join(cells) + "</div>"

def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])]
    if P.get("fails"): navl += [("#fails", "실패 8종")]
    navl += [("#make", "직접 만들기"), ("#drill", "연습 과제"), ("#judge", "평가"), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    if P.get("fails"):
        s += f'<section class="room" id="fails"><div class="wrap"><div class="roomno">{P["no"]}부 · 2단계</div><h2>장면·풍부한 표정 실패 8종 진단</h2><p class="muted">요청한 표정과 실패한 그림을 나란히 보고, 처음 걸리는 점검 항목을 고른 뒤 연결된 원리와 고치는 문장 조각을 확인합니다. 오른쪽은 고치는 조각을 넣어 다시 만든 그림입니다.</p>'
        s += "".join(failcard(f) for f in P["fails"])
        d = P["drift"]
        s += f'<div class="failcard" id="drift"><h3>{E(d["title"])}</h3>' + "".join(f"<p>{E(x)}</p>" for x in d["body"]) + f'<div class="panel"><div class="ph"><b>실험 {P["no"]}-3</b><small>{E(d["panel"]["note"])}</small></div><div data-panel="gen" data-spec=\'{E(json.dumps(d["panel"]["spec"], ensure_ascii=False)).replace("&#x27;", "&#39;")}\'></div><div class="ctrl">{d["panel"]["ctrl"]}</div><div class="readout" aria-live="polite"></div></div><p><span class="chip">연결된 원리</span><a href="01_romance.html#s1">1부 1단계 부끄러움</a> · <a href="08_items.html#s3">8부 3단계 아이템은 둘까지</a> · <a href="09_character_ai.html#s4">9부 4단계 장면 시트</a></p></div></div></section>'
    s += make_section(P)
    s += drill_section(P)
    s += judge(P["judge"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)


def build_index():
    t = f"{SERIES} — 장면 표정·풍부한 표정·표정 아이템"
    d = "연애·음식·휴식의 장면 표정 열한 가지, 진지함부터 얼버무림까지 풍부한 표정 열여섯 가지를 실험으로 익히고, 홍조·땀·그늘·창백·깜짝·눈물 여섯 아이템으로 속마음을 바꾼 뒤, 캐릭터 성격과 다섯 줄 문장으로 AI에게 장면 표정을 건네는 방법까지."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#grid", "표정 지도"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "연구실 표정 극장 · 장면 표정과 풍부한 표정을 연기하는 연구원들", [("fruitfly", "e09"), ("haru", "e15"), ("moa", "e19"), ("sia", "e13"), ("doctor", "e20"), ("jupanbot", "e16")])
    cards = [("haru","e15","1관 · 1부 · 모델 하루","연애","부끄러움의 크기와 까닭, 부끄러움 다음 표정, 설렘과 애틋함, 질투의 갈래."),
             ("moa","e19","1관 · 2부 · 모델 모아","음식","먹는 중의 맛있음, 맛없음의 단계와 맛의 방향, 취함(박사), 배고픔."),
             ("sia","e01","1관 · 3부 · 모델 시아","휴식","피곤은 빼는 표정, 피곤의 갈래, 잠든 얼굴의 눈, 잠 깬 얼굴."),
             ("moa","e13","2관 · 4부 · 모델 모아","긍정 ①","진지함, 장난기, 상쾌함, 우쭐함."),
             ("haru","e19","2관 · 5부 · 모델 하루","긍정 ②","감동의 섞기와 크기, 편안함, 부탁의 무게."),
             ("doctor","e20","2관 · 6부 · 모델 박사","부정 ①","어이없음, 참기 손잡이, 아픔의 시간, 더위와 추위."),
             ("sia","e13","2관 · 7부 · 모델 시아(무대)","부정 ②","광기의 엇갈림, 꿍꿍이, 비웃음, 얼버무림."),
             ("x2","e16","3관 · 8부 · 모델 모두","표정 아이템","아이템 하나, 바탕 × 아이템, 둘까지, 캐릭터 무너짐 막기."),
             ("sia","e10","3관 · 9부 · 모델 모두","성격과 AI 문장","성격과 표정, 다섯 줄 문장, 아이템 개수, 장면 시트 12장."),
             ("jupanbot","e20","3관 · 10부 · 의도적 실패 8종","실패 사례 실험실","요청 → 실패 → 처음 걸린 곳 → 고치는 조각, 어려 보이는 쏠림."),
             ("fruitfly","e09","11부 · 마지막 장","실전 연습장","아이템 조립대·장면 감별대·장면 문장 공방·진단 데스크, 빈 장면 시트 12장.")]
    files = [P["file"] for P in PARTS] + ["practice/index.html"]
    cardh = "".join(f'<a class="card" href="{files[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · 그리기와 렌더링 · 열세 번째 편</span>
<h1>구조 먼저 그리기 연구실 13<br>장면·풍부한 표정 편 — 장면이 표정을, 아이템이 속마음을</h1>
<p class="lead">08 감정 세기 편에서 기본 감정 여섯의 약·중·강을 배웠다면, 이번에는 <b>장면</b>과 <b>속마음</b>입니다. 같은 홍조도 부끄러움·설렘·취함·감동에서 다른 일을 합니다. 1관에서는 연애·음식·휴식의 <b>장면 표정</b>, 2관에서는 진지함부터 얼버무림까지 <b>풍부한 표정</b>을 실험으로 익힙니다. 3관에서는 홍조·땀·그늘·창백·깜짝·눈물을 <b>표정 아이템</b>으로 모아 속마음을 바꾸고, 캐릭터의 <b>성격</b>과 <b>다섯 줄 문장</b>으로 AI에게 장면 표정을 건넵니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("장면 표정 열한 가지와 풍부한 표정 열여섯 가지를 '바탕 표정 + 무엇'으로 나눠 그리고, 여섯 아이템으로 속마음을 바꾸고, 성격과 다섯 줄 문장으로 AI에게 건네는 방법을 배웁니다.", "장면 표정과 풍부한 표정은 웃음·홍조처럼 같은 부품을 많이 나눠 씁니다. 무엇이 표정을 가르는지(시선·몸짓·아이템·엇갈림) 모르면 장면이 읽히지 않거나 이웃 표정으로 넘어갑니다.", "웹툰·애니메이션의 장면 컷, 캐릭터 설정서와 표정 시트, AI에게 장면 표정을 요청하는 문장에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 6시간 안팎입니다. 1관(1~3부) → 2관(4~7부) → 3관(8~10부) → 11부 실전 연습장.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 낱말은 다시 설명합니다. 기본 감정 여섯의 세기는 <a href="{EMO_SITE}">08 감정 세기 편</a>, 표정 부품과 섞기는 <a href="{EXPR_SITE}">06 표정 편</a>, 빛·확산 모델 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>에 있습니다.</li>
<li><b>AI 표정이 급하다면</b>: 8부(아이템) → 9부(다섯 줄 문장) → 10부(진단) → 11부, 막히는 표정은 1~7부의 해당 단계로 되짚어 보세요.</li>
<li>부마다 <b>프롬프트로 직접 만들어 보기 3개</b>와 <b>프롬프트 연습 과제 3개</b>가 있습니다. 그림은 이 프롬프트로 직접 만들어 싣습니다(아직 만들지 않은 그림은 '그림 준비 중' 자리로 둡니다).</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈와 실전 연습장 미션으로 스스로 점검하세요.</li></ul></div></div></section>
<section id="grid"><div class="wrap"><h2>표정 지도 — 장면 표정 11 · 풍부한 표정 16</h2>
<p class="muted">실험 얼굴 하나에 눈썹·눈·입과 아이템만 바꿔 그린 27가지 표정입니다. 얼굴을 누르면 이름과 배우는 부가 나옵니다.</p>
<p class="hint">표정의 이름과 나눔은 그림 연습을 위한 이 편의 약속입니다. 실제 사람의 감정을 판정하는 기준이 아닙니다.</p>
<div class="panel"><div class="ph"><b>표정 지도</b><small>1관 장면 표정 · 2관 풍부한 표정 · 얼굴을 눌러 보세요</small></div><div data-panel="p0_map"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">모델은 하루(1·5부)·모아(2·4부)·시아(3·7부)·박사(6부, 2부 취함)·모두(8·9부), 화가는 주판봇과 초파리, 평가단은 X1·X2·X3, 해설은 박사입니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 11부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t, a, b in FLOW)}</tbody></table></div>
<h3 style="margin-top:22px">한눈에 보는 표정의 열쇠 (예시)</h3>
<div class="tbl"><table><thead><tr><th>묶음</th><th>표정</th><th>가르는 열쇠</th><th>자주 쓰는 아이템</th><th>배우는 곳</th></tr></thead><tbody>
<tr><td>연애</td><td>부끄러움·설렘·질투·애틋함</td><td>홍조의 양·시선 / 눈썹 방향·하이라이트 / 가는 눈과 상대</td><td>홍조·땀</td><td><a href="01_romance.html">1부</a></td></tr>
<tr><td>음식</td><td>맛있음·맛없음·취함·배고픔</td><td>먹는 중의 볼 / 단계와 모이는 방향 / 초점 풀림 / 빌려 오는 얼굴</td><td>홍조·창백·땀·둥근 기호</td><td><a href="02_food.html">2부</a></td></tr>
<tr><td>휴식</td><td>피곤·잠든 얼굴·잠 깬 얼굴</td><td>표정 × (1 − 피로) / 아래로 둥근 감은 눈 / 눈썹–눈 거리</td><td>눈 밑 그늘·땀·Z·둥근 기호</td><td><a href="03_rest.html">3부</a></td></tr>
<tr><td>긍정</td><td>진지함·장난기·상쾌함·우쭐함·감동·편안함·부탁</td><td>곧은 시선 / 몸짓 / 바람 / 위로 향한 부품 / 섞기 / 웃음과 잠 사이 / 무게</td><td>반짝임·홍조·눈물</td><td><a href="04_positive1.html">4부</a> · <a href="05_positive2.html">5부</a></td></tr>
<tr><td>부정</td><td>어이없음·참기·아픔·더위와 추위·광기·꿍꿍이·비웃음·얼버무림</td><td>한숨 / 가운데로 모임 / 시간 / 힘의 방향 / 엇갈림 / 비대칭 / 내려다봄 / 도망가는 시선</td><td>땀·한숨·그늘·창백·떨림</td><td><a href="06_negative1.html">6부</a> · <a href="07_negative2.html">7부</a></td></tr>
<tr><td>아이템과 AI</td><td colspan="3">아이템 하나가 속마음을 정하고 둘까지 · 다섯 줄 문장(장면 · 바탕 · 시선 · 아이템 · 몸짓) · 한 장씩 부분 수정</td><td><a href="08_items.html">8부</a> · <a href="09_character_ai.html">9부</a></td></tr>
</tbody></table></div></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["doctor","haru","sia","moa","jupanbot","fruitfly","x1","x2","x3"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아는 20대 성인 연구원, 박사는 성인 남성입니다. 실험 얼굴과 그림 속 인물도 모두 성인입니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>『デジタルイラストの「表情」描き方事典』(NextCreator編集部, SBクリエイティブ, 2017)의 Part 2 「장면을 물들이는 표정」(p.89~134)과 Part 3 「풍부한 표정」(p.135~171)을 참고해 원리를 정리했습니다. 장면마다 바탕 표정과 그 위의 기호가 따로 움직이고, 같은 기호도 바탕에 따라 뜻이 달라지며, 입을 크게 벌릴 때 캐릭터가 무너지지 않게 하는 방법이 있고, 성격이 표정을 정한다는 원리입니다. 책의 그림·문장·도식·구성 순서는 옮기지 않았고, 원리만 가져와 연구실 캐릭터와 직접 움직이는 실험으로 새로 만들었습니다. 책의 예시 가운데 어린 인물과 교복 차림은 쓰지 않았고, 성인을 위한 내용으로 읽힐 수 있는 예시는 공통 수위 기준에 따라 일상의 장면으로만 바꿨습니다.</p>
<p>부끄러움 점수·신맛의 모임·취기 점수·피로 식·우쭐 점수·감동의 섞기·참기 손잡이·아픔의 반감·엇갈림·아이템 읽힘·턱이 내려가는 몫·AI의 아이템 덧붙임 식은 이 편이 원리를 보이려고 만든 예시 모형입니다. 얼굴 근육과 섞인 감정은 Ekman·Friesen(1978)과 Ekman(1992), 화가를 위한 표정 해부는 Faigin(1990), 만화의 기호는 McCloud(1993), 과장과 캐릭터 설정표는 Thomas·Johnston(1981)을 참고해 쉽게 풀었습니다. AI 부분 수정과 캐릭터 일관성은 Rombach 외(2022), Lugmayr 외(2022), Ruiz 외(2023)를 참고했습니다.</p>
<p>실험 얼굴은 모두 페이지 안에서 직접 계산해 그립니다. 그림은 모두 {len(PROMPTS)}장(표지 12장은 16비트 RPG 픽셀풍, 본문·실습·연습·실패 그림은 애니풍)입니다. 표지 {sum(1 for k in PROMPTS if k.startswith('cover') and has_img(k))}장은 GPT 이미지로, 직접 만들기·연습 과제·실패와 고친 그림 {sum(1 for k in PROMPTS if not k.startswith('cover') and has_img(k))}장은 로컬 그림 모델 Qwen-Image-2.1로 만들어 실었고, 요청과 다르게 나온 곳은 설명과 '실제 결과'에 그대로 적었습니다. 아직 만들지 않은 그림은 '그림 준비 중' 자리로 두었으며, 페이지와 실험은 그림 없이도 모두 동작합니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS] + ["practice/index.html", "practice/sheet.html"])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

def build_practice():
    pre = "../"
    t = f"{SERIES} 11부 — 실전 연습장"
    d = "아이템 조립대(목표 장면 표정 맞추기), 장면 감별대(얼굴 보고 장면 맞히기), 장면 문장 공방(AI 다섯 줄 문장), 진단 데스크(실패 원인 맞히기) 네 곳을 직접 운영하며 1~10부를 함께 연습합니다. 인쇄용 빈 장면 시트 12장도 있습니다."
    s = head(t, d, "og_11.jpg", "practice/index.html", pre)
    s += nav([("#assemble", "아이템 조립대"), ("#guess", "장면 감별대"), ("#workshop", "공방"), ("#desk", "진단 데스크"), ("#wrap", "마무리"), ("sheet.html", "빈 장면 시트")], pre)
    s += cover("cover_11", "연구실 표정 연습대 · 실전 연습장", [("moa", "e19"), ("doctor", "e16"), ("fruitfly", "e09"), ("jupanbot", "e16")], pre)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">11부 · 마지막 장</span><h1>실전 연습장</h1>
<p class="lead">네 곳의 작업대를 직접 운영합니다. <span style="color:var(--green)">초록 조작판</span>은 주어진 목표, <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다. 다 하고 나면 <a href="sheet.html">빈 장면 시트 12장</a>에 내 캐릭터의 장면 표정을 정리해 보세요.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="practice"><div class="wrap">
<div class="tabs" role="tablist"><button type="button" data-t="assemble">아이템 조립대</button><button type="button" data-t="guess">장면 감별대</button><button type="button" data-t="workshop">장면 문장 공방</button><button type="button" data-t="desk">진단 데스크</button></div>
"""
    def sc(id_, title, situ, env, me, missions, back, extra_g1=""):
        ms = "".join(f"<li>{E(m)}</li>" for m in missions)
        bk = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in back)
        return f"""<div class="scene" id="{id_}"><h2>{E(title)}</h2><div class="box"><b>상황</b> — {E(situ)}</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 목표 · 파랑 = 내 결정</small></div>
<div class="ctrl ctl-env">{env}</div><div class="ctrl ctl-me">{me}</div>
<div class="board" aria-live="polite"></div>
<div class="pair"><div class="g1">{extra_g1}</div><div class="g2"></div></div>
<div class="talk"></div>
<h4>미션</h4><ol class="missions">{ms}</ol></div>
<p class="muted">배운 곳 다시 보기: {bk}</p></div>
"""
    s += sc("assemble", "아이템 조립대 — 바탕과 아이템으로 장면 표정 맞추기", "목표 장면이 주어집니다. 바탕 표정을 고르고 눈썹·눈·입을 움직이고, 아이템을 알맞은 수만큼 얹어 평가단이 목표 장면으로 읽게 만듭니다. 왼쪽은 내 얼굴, 오른쪽은 목표 견본입니다.",
            '<label>목표 <select name="target"><option value="shyangry" selected>부끄러워 화냄</option><option value="drunk">거나하게 취함</option><option value="tired">밤샘 피곤</option><option value="cold">추위</option></select></label>',
            R6("bIn", "눈썹 안쪽(머리)", -1, 1, 0.05, 0) + R6("bGap", "미간 모으기", 0, 1, 0.05, 0) + R6("open", "눈 뜬 정도", 0.05, 1.35, 0.05, 1) + R6("focus", "초점 풀림", 0, 1, 0.1, 0) + R6("mC", "입꼬리", -1, 1, 0.05, 0) + R6("mO", "입 벌림", 0, 1, 0.05, 0)
            + "".join(f'<label><input type="checkbox" name="{k}"> {t}</label>' for k, t in [("teeth", "이 악묾/보임"), ("blush", "홍조"), ("sweat", "땀"), ("gloom", "그늘"), ("pale", "창백"), ("jolt", "깜짝"), ("tear", "눈물"), ("dark", "눈 밑 그늘"), ("bubble", "둥근 기호"), ("shake", "떨림")]),
            ["부끄러워 화냄 맞추기 — 화난 바탕 + 홍조", "추위 맞추기 — 힘이 들어간 얼굴 + 창백·떨림, 땀은 없이", "목표 네 가지를 모두 한 번씩 맞추기"],
            [("01_romance.html#s2", "1부 2단계 부끄러움 다음"), ("02_food.html#s3", "2부 3단계 취함"), ("03_rest.html#s1", "3부 1단계 피곤"), ("06_negative1.html#s4", "6부 4단계 더위와 추위"), ("08_items.html#s3", "8부 3단계 아이템은 둘까지")])
    s += sc("guess", "장면 감별대 — 얼굴을 보고 장면 맞히기", "실험 얼굴이 무작위로 나옵니다. 장면 표정 하나를 고르세요. 바탕 표정, 시선, 아이템, 몸짓을 차례로 봅니다.",
            '<span class="hint">환경: 얼굴은 장면·풍부한 표정 열여섯 가지 가운데 무작위로 나옵니다.</span>',
            '<div class="gopts" style="width:100%"></div>',
            ["3개 연속 맞히기", "1관(장면 표정)을 다섯 가지 이상 맞히기", "2관(풍부한 표정)을 다섯 가지 이상 맞히기"],
            [("index.html#grid", "목차 표정 지도"), ("10_failure_lab.html#s1", "10부 진단 순서")])
    s += sc("workshop", "장면 문장 공방 — 다섯 줄 문장 조립", "요청 상황에 맞춰 장면 표정 문장을 조립합니다. 일곱 조각(장면·바탕·시선·아이템·몸짓·인물·구도)을 채우고, 서로 부딪히는 조각을 빼고, 상황에 꼭 필요한 조각을 넣습니다.",
            '<label>요청 상황 <select name="job"><option value="key">새 장면 한 장</option><option value="edit">얼굴만 바꾸기(부분 수정)</option><option value="sheet">장면 시트 한 장 더</option></select></label>',
            '<div class="ow" style="width:100%"></div>',
            ["점검표 7 / 7을 충돌 경고 없이 채우기", "'칭찬받아 부끄러움' 문장 — 장면·부끄러운 웃음·시선 피함·홍조와 땀 둘", "'밤샘 다음 날' 문장 — 장면·피곤·시선 아래·눈 밑 그늘 하나, 아이템 개수 지정"],
            [("09_character_ai.html#s2", "9부 2단계 다섯 줄 문장"), ("09_character_ai.html#s3", "9부 3단계 아이템 개수"), ("09_character_ai.html#s4", "9부 4단계 장면 시트")],
            '<div class="promptbox"><b>조립된 장면 문장</b><pre aria-live="polite"></pre><button type="button" class="btn copy">복사하기</button></div>')
    s += sc("desk", "진단 데스크 — 원인 맞히기", "장면 표정 실패의 증상이 하나씩 들어옵니다. 원인을 고르세요. 순서: ① 바탕 표정 → ② 시선·고개 → ③ 아이템 → ④ 몸짓·소품 → ⑤ 고정값·나이.",
            '<span class="hint">환경: 증상은 무작위로 들어옵니다.</span>',
            '<div style="width:100%"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div></div>',
            ["3개 연속 정답", "8종 원인을 모두 한 번 이상 맞히기", "틀리지 않고 5개 맞히기"],
            [("10_failure_lab.html#s1", "10부 진단 순서"), ("10_failure_lab.html#fails", "10부 실패 8종")])
    s += f"""</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 네 작업대를 하나로 묶으면</h2>
<div class="box"><p>아이템 조립대에서 얹은 바탕과 아이템은 장면 감별대에서 '왜 그 장면으로 읽히는지'로 되돌아옵니다. 감별대에서 본 시선과 몸짓은 공방의 '시선'과 '몸짓' 조각이 됩니다. 진단 데스크에서 틀린 원인은 대부분 앞의 세 곳 가운데 하나에서 빠진 조각입니다.</p>
<p><b>실제 그림으로 이어 가기</b> — ① <a href="sheet.html">빈 장면 시트 12장</a>에 내 캐릭터의 성격 세 줄과 장면 표정 메모를 적습니다. ② 장면 문장 공방에서 장마다 다섯 줄 문장을 조립해 그림 생성 AI에 넣습니다. ③ 기준 무표정을 먼저 확정하고, 나머지는 그 그림을 첨부해 얼굴만 부분 수정으로 한 장씩 만듭니다. ④ 나온 그림을 10부 진단 순서로 점검합니다.</p>
<p class="hint">주의할 점: 이 연습장의 기준값(부품 값의 허용 범위, 판정 방식)은 원리를 보이기 위한 예시입니다. 실제 사람의 표정과 도구마다 다릅니다.</p></div>
<div class="next"><a href="{pre}10_failure_lab.html">← 10부 실패 사례 실험실</a><a href="sheet.html">빈 장면 시트 12장 →</a></div></div></section>
"""
    s += kg_block("practice_index", ["practice/index.html"])
    s += footer(pre)
    open(os.path.join(ROOT, "practice", "index.html"), "w").write(s)

def build_sheet():
    pre = "../"
    t = f"{SERIES} — 빈 장면 시트 12장(인쇄용)"
    d = "한 캐릭터의 기준 무표정과 장면 표정 열한 가지(연애·음식·휴식), 바탕·시선·아이템·몸짓 메모와 성격 세 줄을 적는 인쇄용 빈 시트. 견본 표정으로 채워 볼 수도 있습니다."
    s = head(t, d, "og_11.jpg", "practice/sheet.html", pre)
    s += nav([("index.html", "실전 연습장"), (pre + "09_character_ai.html#s4", "9부 장면 시트")], pre)
    s += f"""<header class="hero noprint"><div class="wrap"><span class="kicker">11부 · 부록</span><h1>빈 장면 시트 12장</h1>
<p class="lead">기준 무표정 한 장과 장면 표정 열한 가지를 적는 시트입니다. 얼굴 자리에는 같은 캐릭터의 표정을 그리고, 아래에 바탕·시선·아이템·몸짓을 짧게 적습니다. 위쪽에는 캐릭터의 성격 세 줄(웃는 법·화내는 법·부끄러워하는 법)을 적습니다. 가로 A4로 인쇄됩니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="tpl"><div class="wrap">
<div class="tbtns"><button type="button" class="btn on" data-mode="blank">빈 시트</button><button type="button" class="btn" data-mode="sample">견본 표정으로 채우기</button><button type="button" class="btn" data-print>인쇄하기</button></div>
<div class="thead"><div><b>캐릭터</b><span data-sample="하루(20대 연구 조수)"></span></div><div><b>고정값</b><span data-sample="번 두 개 · 앞머리 가운데 남색 줄"></span></div><div><b>성격 세 줄</b><span data-sample="크게 웃음 · 버럭 · 얼굴이 터질 듯 빨개짐"></span></div><div><b>날짜</b><span data-sample="{DATE}"></span></div></div>
<div class="tsheet"></div>
<p class="hint noprint" style="margin-top:12px">적는 요령 — 바탕: 눈썹·눈·입 · 시선: 누구를, 어디를 · 아이템: 종류와 개수(둘까지) · 몸짓: 손·소품. 다 적었으면 <a href="index.html#workshop">장면 문장 공방</a>에서 장마다 다섯 줄 문장을 조립해 보세요.</p>
</div></section>
"""
    s += f"""<footer class="noprint"><div class="wrap"><p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER} · 시트는 자유롭게 인쇄해 쓰셔도 됩니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p>
<p>{" · ".join(f'<a href="{pre}{h}">{E(tt)}</a>' for h, tt in FOOT_LINKS)} · <a href="{REPO}">저장소</a></p></div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""
    open(os.path.join(ROOT, "practice", "sheet.html"), "w").write(s)

if __name__ == "__main__":
    JS = ["js_base.js", "js_practice_util.js", "js_tools.js", "js_face.js", "js_panels.js", "js_practice.js", "js_tail.js"]
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    build_sheet()
    import add_dolls; add_dolls.run()  # 인형으로 직접 돌려 보기
    print("built", len(PARTS) + 3, "pages")
