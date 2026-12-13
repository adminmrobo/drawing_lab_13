# -*- coding: utf-8 -*-
"""Genspark 그림 요청 꾸러미(docs/image_requests) 생성 — 13 장면·풍부한 표정 편. python3 build/make_requests.py
페이지의 A 프롬프트·B 프롬프트·연습 과제 프롬프트도 여기서 가져간다(이 파일이 원본).
그림 하나 = PROMPTS[키] = (파일 이름, 페이지, 쓰는 곳, 그림 설명, 프롬프트, 화풍)"""
import os, csv, sys
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")

PIX = "Art style (required, always): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look.\nMatch the characters' proportions and colors of the attached reference images exactly, drawn in this same pixel-art style.\nBright daytime laboratory mood, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly (face shape, hair, colors, accessories). All characters are adults in their twenties (the Professor is an adult man in his thirties); modest outfits exactly as described."
SEMI = "Art style: semi-realistic anime illustration, soft painterly shading, realistic skin tones, natural adult proportions.\nMatch the attached reference images (hair, colors, accessories). The character is an adult in her twenties."
REAL = "Art style: photorealistic cosplay photograph of a FICTIONAL adult model (in her twenties) dressed as the character in the attached reference, soft studio light. The model must not resemble any real person or celebrity."
END = "Content rating: broadcast-safe, general TV level (natural adult body shapes and fitted everyday clothing are fine; no nudity, no underwear or lingerie, no see-through clothing, no sexualized poses or camera angles that focus on specific body parts). All characters are adults with adult faces, about 7 heads tall, never childlike. No school uniform. No text, no letters, no numbers, no logos, no watermark, no speech bubbles. Not resembling any real person or famous anime character."
ENDC = "No text, no letters, no numbers, no logos, no weapons, no blood, no real brands, everyone an adult with an adult face, broadcast-safe (no nudity, no lingerie, no sexualized poses)."
SAFE = "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, small ahoge, big blue eyes)",
 "sia": "Sia (adult intern in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings)",
 "moa": "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled maid headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, adult male build, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads)",
 "judges": "three small cute dark navy silhouette judges with white dot eyes (one with a pink side-ponytail bow, one with a beret and teal round glasses, one with a cat-ear hood and yellow pompoms) holding blank score paddles",
}
OUT = {"haru": "lavender hoodie with white drawstrings over a white t-shirt, open white knee-length lab coat",
       "sia": "charcoal-black long-sleeved maid dress, large gray bow at the collar, long white frilled apron",
       "moa": "camel knit cardigan over a white blouse, red and navy plaid bow tie, white frilled apron",
       "doctor": "white lab coat over a black vest, white shirt and black tie"}
STAGE = {"haru": "a homemade knight stage costume: a felt tabard over her lavender hoodie and a round cardboard paper shield (no weapon)",
         "sia": "a homemade wizard stage costume: a dark navy cape over her maid dress and a toy wand with a glowing star on the tip"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"],
        "doctor": ["doctor_sheet.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "judges": []}
PAGE = {0: "index.html", 1: "01_romance.html", 2: "02_food.html", 3: "03_rest.html", 4: "04_positive1.html", 5: "05_positive2.html", 6: "06_negative1.html", 7: "07_negative2.html", 8: "08_items.html", 9: "09_character_ai.html", 10: "10_failure_lab.html", 11: "practice/index.html"}

def who(k, outfit=None):
    return CH[k] + ", wearing " + (outfit or OUT[k])

PROMPTS, CONV_OF, ATTACH_OF, WHO_OF = {}, {}, {}, {}
def add(key, page, part, alt, prompt, style, chars):
    PROMPTS[key] = (key + ".webp", page, part, alt, prompt, style)
    WHO_OF[key] = chars

def cover(key, no, alt, scene, chars, meta, mood):
    p = f"Website top cover illustration, wide 16:9.\n{PIX}\nScene: {scene}\nCharacters:\n  " + ";\n  ".join(who(c) if c in OUT else CH[c] for c in chars) + f".\nVisual metaphor: {meta}\n{SAFE}\nMood: {mood}\n{ENDC}"
    add(key, PAGE[no], f"{no}부 표지" if no else "목차 표지", alt, p, "pixel", chars)

def face_img(key, no, part, alt, ratio, layout, panels, chars, style="anime", bg="Plain off-white studio background, soft even front light.", outfit=None, extra=""):
    """panels: [(누구, 표정 설명 영어)] 한 그림 안에 나란히 놓는 얼굴들"""
    st = {"anime": ANI, "semi": SEMI, "real": REAL}[style]
    head = "Illustration, wide 16:9." if ratio == "16:9" else "Illustration, vertical 2:3."
    if style == "real":
        head = head.replace("Illustration", "Photograph")
    lines = []
    for i, (c, ex) in enumerate(panels, 1):
        o = (outfit or {}).get(c) if outfit else None
        tag = f"Panel {i}" if len(panels) > 1 else "Character"
        lines.append(f"{tag}: {who(c, o) if c in OUT else CH[c]}. Expression: {ex}")
    p = f"{head}\n{st}\n{layout}\n" + "\n".join(lines) + (f"\n{extra}" if extra else "") + f"\n{bg}\n{END}"
    add(key, PAGE[no], part, alt, p, style, chars)

# ---------------- 표지 12장 (16비트 RPG 픽셀풍)
cover("cover_index", 0, "연구실 표정 극장에서 장면 표정과 풍부한 표정을 연기하는 연구원들 — 픽셀풍 표지",
      "a bright lab turned into a small theater with three stage areas (a romance corner with a chocolate box, a dining table with buns, a sofa with a blanket); Haru blushes, Moa chews with puffed cheeks, Sia yawns, the Professor holds back a sigh; the Fruit Fly holds a small box of expression symbols (blush, sweat drop, tear); AbaBot's screen shows a pixel face with a sweat drop.",
      ["haru", "sia", "moa", "doctor", "fly", "bot"], "a box of expression symbols that changes what a face really feels", "playful, warm, curious")
COVERS = [(1, "연구실 화이트데이 · 초콜릿 상자를 받고 얼굴이 빨개진 하루와 홍조 붓을 든 주판봇", "Haru holds a small chocolate box, cheeks deeply blushed, glancing away shyly; AbaBot holds a giant pink paintbrush dripping pixel blush; the Fruit Fly peeks with a magnifying glass.", ["haru", "bot", "fly"], "a blush that shows a heart moved, and eyes that show why"),
          (2, "연구실 회식 · 볼이 빵빵하게 먹는 모아와 빈 접시를 든 주판봇", "A lab table set for a small staff dinner with buns, soup and juice glasses; Moa chews with puffed cheeks and closed happy eyes; the Professor sits with a flushed face holding a glass; AbaBot holds an empty plate; the Fruit Fly sips through a straw.", ["moa", "doctor", "bot", "fly"], "a face busy with eating"),
          (3, "연구실 새벽 · 책상에 엎드려 잠든 시아와 담요를 덮어 주는 초파리", "Early morning light through big windows; Sia sleeps with her head on her arms at a desk full of notes; the Fruit Fly gently lays a small blanket on her shoulders; a coffee mug; AbaBot's screen shows a dim Z.", ["sia", "fly", "bot"], "a face that rests by letting go"),
          (4, "연구실 발표회 · 단상의 모아와 박수 치는 주판봇, 반짝이는 조명", "Moa stands at a small podium with a confident bright smile, hair blowing lightly; AbaBot claps; the Fruit Fly holds a spotlight; small sparkles in the air.", ["moa", "bot", "fly"], "everything pointing upward"),
          (5, "연구실 선물 · 실험 노트를 받고 눈이 반짝이는 하루와 리본을 든 초파리", "Haru receives a handmade lab notebook tied with a ribbon from the Professor; her eyes sparkle with welling tears; the Fruit Fly holds the ribbon end; soft warm light.", ["haru", "doctor", "fly"], "sparkle and tears mixed"),
          (6, "고장 난 냉난방기 앞 · 공구를 든 박사와 연기를 뿜는 주판봇", "The Professor stands in front of a broken air conditioner holding a wrench, half-lidded exasperated eyes, a sigh puff; AbaBot puffs a small pixel smoke cloud; Haru peeks holding a fan in one hand and a scarf in the other.", ["doctor", "bot", "haru"], "a face that shows where its strength goes"),
          (7, "연구실 송년 연극 · 악역 망토를 두른 시아와 조명을 비추는 초파리, 객석의 연구원들", "A small stage built in the lab: Sia in a dark theater cape strikes a dramatic villain pose with a sly one-sided smile; the Fruit Fly operates a spotlight; Haru and Moa watch from folding chairs clapping; paper stars hang above.", ["sia", "fly", "haru", "moa"], "eyes and mouth telling different stories, all in play"),
          (8, "연구실 아이템 상자 · 홍조 스티커와 땀방울을 고르는 연구원들", "A big open toolbox full of expression symbols (pink blush stickers, blue sweat drops, gray shadow film, blue vertical lines, spiky surprise marks, tear drops); Haru, Sia, Moa and the Professor each pick one and hold it next to their face; AbaBot tries to stick all of them on its screen.", ["haru", "sia", "moa", "doctor", "bot"], "one symbol changes the whole feeling"),
          (9, "연구실 캐릭터 소개 촬영 · 같은 '웃음'을 서로 다르게 짓는 네 사람", "A photo corner with a backdrop; Haru laughs big, Sia smiles only with her eyes, Moa smiles gently with drooping brows, the Professor lifts only his mouth corners; the Fruit Fly holds a camera; AbaBot holds a clipboard.", ["haru", "sia", "moa", "doctor", "fly"], "four people, four ways to smile"),
          (10, "연구실 진단 책상 · 실패작 여덟 장 앞의 주판봇과 다섯 줄 점검표를 든 초파리", "A diagnosis desk with eight slightly-wrong face drawings pinned up (a blushing face that looks angry, a smug face looking down, a cold face sweating); AbaBot looks embarrassed; the Fruit Fly holds a clipboard with five blank lines; the three small judges peek over the desk.", ["bot", "fly", "judges"], "finding the first thing that went wrong"),
          (11, "연구실 표정 연습대 · 실전 연습장", "A practice desk with a mirror and a tray of expression symbols; Moa tries a sticker of a sweat drop on the mirror reflection; the Professor watches with arms crossed and a small smile; the Fruit Fly and AbaBot cheer.", ["moa", "doctor", "fly", "bot"], "a mixing table for scenes and symbols")]
for no, alt, scene, chars, meta in COVERS:
    cover(f"cover_{no:02d}", no, alt + " — 픽셀풍 표지", scene, chars, meta, "bright, friendly, curious")

# ---------------- 본문 단계 그림 36장
L3 = "Layout: three bust portraits side by side, same size and same framing, same lighting."
L2 = "Layout: two bust portraits side by side, same size and same framing, same lighting."
L2U = "Layout: two upper-body portraits side by side (head to waist), same size and framing, hands visible."
L4 = "Layout: four bust portraits side by side in one row, same size and framing."
STG = " (stage acting in a dark theater cape on a lit stage, theatrical)"
STEP = [
 ("s1_1_blush", 1, L3, [("haru", "slightly shy: light blush, small closed smile, glancing up"), ("haru", "deeply embarrassed: strong blush across the cheeks and nose with diagonal blush lines, one sweat drop, wavy mouth"), ("haru", "the same strong blush but eyes looking down at the floor, lips pressed")]),
 ("s1_2_next", 1, L3, [("haru", "shy smile: eyes softly curved, mouth corners up, blush with lines"), ("haru", "angry to hide embarrassment: brows down, teeth clenched, the same blush, sweat drop"), ("haru", "embarrassed sulk: lips pushed out, one cheek puffed, sidelong glance, the same blush")]),
 ("s1_3_doki", 1, L2, [("haru", "heart-pounding: brows raised evenly, eyes wide with three sparkling highlights, lips parted, soft blush"), ("haru", "bittersweet longing: inner brows raised (slanted), moist eyes with large soft highlights, mouth corners slightly down, the same soft blush")]),
 ("s1_4_jealous", 1, L3, [("haru", "sulky jealousy: eyes narrowed, one cheek puffed, glancing sideways"), ("haru", "glaring jealousy: furrowed brows, narrowed eyes glancing sideways at someone off-frame, lips pressed"), ("haru", "envy: eyes narrowed and NOT smiling while the mouth smiles slightly, glancing sideways")]),
 ("s2_1_yummy", 2, L2U, [("moa", "holding a bun and smiling widely, nothing in her mouth"), ("moa", "mid-bite: cheeks puffed while chewing, eyes closed in bliss, brows lowered, crumb at the mouth corner")]),
 ("s2_2_taste", 2, L3, [("moa", "forcing herself to swallow: cheeks puffed, pale blue vertical lines under the eyes, sweat drop"), ("moa", "too spicy: mouth open, tongue out, sweat drops, flushed cheeks"), ("moa", "very sour: the whole face scrunched toward the center, eyes squeezed, lips pursed")]),
 ("s2_3_drunk", 2, "Layout: three upper-body portraits side by side, same framing.", [("doctor", "slightly tipsy: only the cheeks flushed, eyes clear, holding a glass, mild smile"), ("doctor", "merry drunk: flushed face, unfocused eyes without highlights, uneven brows, loose grin, round bubble symbols, holding a glass"), ("doctor", "crying drunk: flushed face, slanted brows, eyes squeezed, tears, holding a glass")]),
 ("s2_4_hungry", 2, L3, [("moa", "a little peckish: normal face, licking her lips"), ("moa", "hungry: slanted brows, eyes closed, tiny drool, thought bubble with a rice ball"), ("moa", "too hungry to move: half-open drooping eyes, shadows under the eyes, slack mouth")]),
 ("s3_1_fatigue", 3, L3, [("sia", "smiling normally"), ("sia", "the same smile made smaller, drooping eye corners, light dark circles"), ("sia", "almost expressionless from fatigue, drooping brows, half-open eyes, dark circles, lips slightly parted")]),
 ("s3_2_kinds", 3, L3, [("sia", "out of breath: mouth open, chin lifted, sweat, breath puffs"), ("sia", "mentally worn out: brows knitted, eyes closed, sigh puff, gray shadow over the face"), ("sia", "dazed and limp: unfocused eyes, mouth half open, one sweat drop")]),
 ("s3_3_sleep", 3, L3, [("sia", "asleep: flat brows, closed eyelids curving downward, lips slightly parted, Z symbol"), ("sia", "good dream: asleep with mouth corners softly lifted, light blush"), ("sia", "bad dream: asleep with brows knitted, teeth clenched, sweat drop")]),
 ("s3_4_wake", 3, L3, [("sia", "just woke up dazed: brows raised, eyelids half open, messy bed hair, round symbols"), ("sia", "big yawn: eyes closed, mouth wide open with the jaw lowered, a tear at the eye"), ("sia", "refreshed morning: stretching one arm, one eye closed, bright smile, slightly messy hair")]),
 ("s4_1_serious", 4, L3, [("moa", "brows pulled down hard, looks angry"), ("moa", "gaze drifting to the side, blank"), ("moa", "serious: straight gaze at the viewer, eyebrow tails slightly raised, lips firmly closed")]),
 ("s4_2_joke", 4, L3, [("moa", "bright tease: wink, tongue tip peeking out"), ("moa", "little imp: troubled brows but smiling eyes, finger at the lips"), ("moa", "mischievous grin showing teeth")]),
 ("s4_3_fresh", 4, L2, [("moa", "refreshed: bright open smile, hair blowing in one direction, small sparkles"), ("moa", "refreshed with chin lifted and eyes gently closed, smiling, hair blowing")]),
 ("s4_4_doya", 4, L3, [("moa", "only the mouth corners lifted, plain smile"), ("moa", "proud: brow tails, cheeks and mouth corners lifted, chin raised, straight gaze, sparkles"), ("moa", "the same features but looking DOWN with shadow over the eyes — reads as a sneer")]),
 ("s5_1_moved", 5, L3, [("haru", "moved with admiration: wide sparkling eyes, mouth open in awe"), ("haru", "sparkling eyes with tears welling, warm blush, faint smile"), ("haru", "deeply touched: tears streaming, blush, trembling lips")]),
 ("s5_2_level", 5, L3, [("haru", "slightly moved: only moist eyes, faint smile"), ("haru", "moved: tears flowing, lips trembling"), ("haru", "overwhelmed: inner brows high, mouth open, flushed nose and cheeks, tears streaming")]),
 ("s5_3_comfy", 5, L2, [("haru", "soaking in a hot spring, submerged up to the shoulders, bare shoulders above the water (no clothes visible), water surface and steam cover everything below the shoulders, a folded towel on the head: half-closed eyes, drooping brows, soft blush, steam"), ("haru", "melting with happiness after praise: drooping brows, half-closed eyes, gentle smile, small flower symbols")]),
 ("s5_4_please", 5, L2U, [("haru", "light request: wink, smile, one hand raised vertically"), ("haru", "desperate plea: furrowed brows, tense mouth, strong blush, sweat, both hands clasped tightly")]),
 ("s6_1_amazed", 6, L3, [("doctor", "exasperated: half-lidded eyes, lopsided mouth, sigh puff"), ("doctor", "speechless: eyes and mouth wide open, frozen"), ("doctor", "irritated exasperation: knitted brows, half-lidded eyes")]),
 ("s6_2_endure", 6, L3, [("doctor", "mild: eyes narrowed, lips pressed a little"), ("doctor", "eyes half closed, teeth showing"), ("doctor", "strong: eyes squeezed shut, teeth clenched, vein symbol at the temple, sweat")]),
 ("s6_3_pain", 6, L2U, [("doctor", "the instant of bumping a finger: one eye squeezed, mouth twisted, jolt lines (no injury)"), ("doctor", "a few seconds later: teeth clenched, pale face with blue lines, holding his hand (no injury)")]),
 ("s6_4_temp", 6, L2U, [("doctor", "summer heat: relaxed drooping face, mouth open, heavy sweat, flushed cheeks, fanning himself"), ("doctor", "winter cold: scarf, brows knitted, teeth clenched, wavy mouth, pale with blue lines, shivering, visible breath")]),
 ("s7_1_madness", 7, L2, [("sia", "angry eyes with a closed mouth — plain anger" + STG), ("sia", "eyes too wide with tiny pupils and no highlights, shadow over the upper face, mouth grinning widely" + STG)]),
 ("s7_2_scheme", 7, L2U, [("sia", "one mouth corner raised, half-lidded eyes rolled up and aside" + STG), ("sia", "finger at the chin, band of shadow across the eyes, glancing at a target" + STG)]),
 ("s7_3_sneer", 7, L3, [("sia", "looking down with chin raised, brows knitted, one mouth corner up" + STG), ("sia", "head thrown back laughing loudly" + STG), ("sia", "cold smile: only the mouth smiling, cold eyes without highlights" + STG)]),
 ("s7_4_cover", 7, L2, [("sia", "light cover-up: looking up and away, wink, whistling lips, one sweat drop"), ("sia", "heavy cover-up: forced closed-eye smile with worried drooping brows, cold sweat")]),
 ("s8_1_items", 8, "Layout: seven small bust portraits of the same character in one row, identical face and framing, plain white background.", [("haru", "identical neutral face in all seven; from left: no symbol, blush, one sweat drop, gray shadow over the upper face, blue vertical lines, spiky surprise marks, one tear")]),
 ("s8_2_matrix", 8, "Layout: a grid of 18 small bust portraits of the same character in 3 rows of 6, identical framing, plain white background, thin light-gray borders.", [("moa", "rows: happy, angry, sad base faces; columns from left: blush, sweat drop, gray shadow, blue vertical lines, surprise marks, tear; the ribbon over her LEFT ear in all eighteen")]),
 ("s8_3_stack", 8, L3, [("haru", "happy face with ONLY a blush"), ("haru", "flustered with ONLY a blush and one sweat drop"), ("haru", "the same face covered with blush, sweat drops, tears, blue lines and surprise marks — confusing")]),
 ("s8_4_jaw", 8, L3, [("moa", "shocked, mouth wide open with the jaw dropped realistically so the face looks much longer"), ("moa", "shocked, mouth wide open but the face outline unchanged, the mouth sharing the jawline"), ("moa", "comedic shout: the open mouth bursting outside the face outline")]),
 ("s9_1_persona", 9, L4, [("haru", "laughing big with mouth wide open"), ("sia", "calm, only a faint smile in the eyes, small mouth"), ("moa", "gentle smile with drooping brows"), ("doctor", "stern face, only the mouth corners lifted")]),
 ("s9_2_prompt", 9, L2U, [("haru", "made from one word 'embarrassed': blush, sweat, tears and shock marks all at once, staring at the viewer"), ("haru", "made from five lines: one hand on her cheek, glancing down, small shy smile, ONLY a blush and one sweat drop")]),
 ("s9_3_count", 9, L2, [("haru", "a shy face with blush, sweat drops and tears all added"), ("haru", "the same shy face with ONLY a blush, no other symbols")]),
 ("s9_4_sheet", 9, "Layout: an expression sheet of 12 small bust portraits of the same character in 2 rows of 6, identical framing, plain white background, thin light-gray borders.", [("haru", "neutral, shy, heart-pounding, jealous, longing, eating happily, disgusted by a taste, hungry, tired, asleep, just woke up, yawning; EXACTLY TWO hair buns and ONE navy streak in the CENTER of the bangs in all twelve")]),
]
from content_a import P1, P2, P3
from content_b import P4, P5, P6, P7
from content_c import P8, P9, P10, FAILS
PS = [P1, P2, P3, P4, P5, P6, P7, P8, P9]
for key, no, lay, panels in STEP:
    alt = [s["img"][1] for s in PS[no - 1]["steps"] if s.get("img") and s["img"][0] == key][0]
    chars = sorted({c for c, _ in panels})
    extra = "Keep identity, outfit and framing identical across panels; change only what is described." if len(panels) > 1 else ""
    face_img(key, no, f"{no}부 본문", alt, "16:9", lay, panels, chars, "anime", "Plain off-white studio background, soft even front light.", None, extra)

# ---------------- 실패 8종 + 고친 그림
for f in FAILS:
    lay = "Layout: one bust portrait (head and shoulders), facing three-quarter toward the viewer."
    chars = [f["who"]]
    face_img(f["key"], 10, "10부 실패 " + f["key"].split("_")[0], f["alt"], "2:3", lay, [(f["who"], f["bad"] + " (intentional failure example)")], chars, "anime",
             "Plain off-white studio background, soft even front light.", None, "This picture is a deliberate failure example for a tutorial; draw it cleanly and clearly.")
    face_img(f["fix_key"], 10, "10부 고친 그림 " + f["key"].split("_")[0], f["fix_alt"], "2:3", lay, [(f["who"], f["good"])], chars, "anime")

# ---------------- 직접 만들기 A·B, 연습 과제
from content_make import MAKE_SPEC
from content_drill import DRILL_SPEC
for key, no, part, alt, ratio, lay, panels, style, bg in MAKE_SPEC + DRILL_SPEC:
    chars = sorted({c for c, _ in panels})
    face_img(key, no, part, alt, ratio, lay, panels, chars, style, bg or "Plain off-white studio background, soft even front light.")

# ---------------- 대화(요청문 파일) 묶기
GROUPS = []
def group(name, keys, size=6):
    for i in range(0, len(keys), size):
        GROUPS.append((f"{name}{chr(65 + i // size) if len(keys) > size else ''}", keys[i:i + size]))
group("C01_covers_", [k for k in PROMPTS if k.startswith("cover")], 6)
for no in range(1, 10):
    group(f"P{no:02d}_1_steps", [k for k in PROMPTS if k.startswith(f"s{no}_")])
    group(f"P{no:02d}_2_make", [k for k in PROMPTS if k.startswith(f"m{no}_")])
    group(f"P{no:02d}_3_drill", [k for k in PROMPTS if k.startswith(f"d{no}_")])
group("P10_fails_", [k for f in FAILS for k in (f["key"], f["fix_key"])], 4)
for g, keys in GROUPS:
    att = []
    for k in keys:
        for c in WHO_OF[k]:
            for r in REFS[c]:
                if r not in att:
                    att.append(r)
    if any(PROMPTS[k][5] == "pixel" for k in keys):
        att.append("pixel_style_ref_prev_cover.png")
    ATTACH_OF[g] = ", ".join("refs/" + a for a in att) if att else "(첨부 없음)"
    for k in keys:
        CONV_OF[k] = g

TITLE = "구조먼저그리기연구실_13_장면풍부한표정편"
def write():
    import shutil, zipfile
    if os.path.exists(D):
        shutil.rmtree(D)
    os.makedirs(os.path.join(D, "prompts"))
    os.makedirs(os.path.join(D, "refs"))
    for f in os.listdir(os.path.join(ROOT, "assets", "refs")):
        shutil.copy(os.path.join(ROOT, "assets", "refs", f), os.path.join(D, "refs", f))
    rows = []
    for g, keys in GROUPS:
        out = [f"# {g} — Genspark 대화 하나\n", f"첨부할 참고 그림: {ATTACH_OF[g]}\n",
               "요령: 그림마다 아래 프롬프트 전체를 붙여 넣습니다. ★표시(B·비교 그림, 고친 그림)는 같은 첨부로 **새 대화**에서 만듭니다. 고칠 그림은 첨부하지 않습니다. 받은 그림은 '저장 이름' 그대로 저장해 주세요.\n"]
        for i, k in enumerate(keys, 1):
            fn, page, part, alt, pr, st = PROMPTS[k]
            star = " ★새 대화" if (k.endswith("b") and (k.startswith("m") or k.startswith("d"))) or k.endswith("_fixed") else ""
            out.append(f"\n## {i}. {fn}{star}\n- 쓰는 곳: {page} · {part}\n- 그림 설명: {alt}\n\n```\n{pr}\n```\n")
            rows.append([fn, page, part, st, g, alt])
        open(os.path.join(D, "prompts", g + ".md"), "w").write("".join(out))
    with open(os.path.join(D, "checklist.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["저장 이름", "페이지", "쓰는 곳", "화풍", "요청문 파일", "그림 설명"]); w.writerows(rows)
    n = len(rows)
    cnt = lambda p: sum(1 for r in rows if r[0].startswith(p))
    open(os.path.join(D, "README.md"), "w").write(f"""# 구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편 — 그림 요청 꾸러미

- 모두 **{n}장**: 표지 {cnt('cover')}장(16비트 RPG 픽셀풍) · 본문 단계 {cnt('s')}장 · 직접 만들기 A·B {cnt('m')}장 · 연습 과제 {cnt('d')}장 · 실패 8장 + 고친 그림 8장.
- `prompts/` 의 파일 하나 = Genspark 대화 하나(3~6장). 파일 맨 위의 참고 그림(`refs/`)을 첨부하고, 그림마다 프롬프트 **전체**를 붙여 넣습니다.
- ★새 대화 표시(B 비교 그림, 고친 그림)는 같은 참고 그림을 첨부한 **새 대화**에서 만듭니다.
- 고칠 그림(실패 그림)은 첨부하지 않습니다. 첨부하면 그대로 따라 그립니다.
- 고정값은 개수와 자리까지 적었습니다(하루: 번 EXACTLY TWO, 남색 줄 CENTER / 모아: 리본은 LEFT ear = 보는 사람의 오른쪽 / 시아: 머리 장식 없음 / 박사: 청록 사각 안경).
- 수위: 공통 수위 기준(방송 수준까지 · 성인). 모든 인물은 성인(약 7두신), 노출·속옷·교복 없음. 7부 악역 장면은 무대 연기(망토·조명)로만 그립니다. 술 장면은 성인 박사의 회식 잔 정도, 아픔 장면에 상처·피 없음.
- 받은 그림은 `checklist.csv` 의 '저장 이름'(WebP 또는 PNG) 그대로 보내 주세요. 크기: 표지 1600×900, 가로 1200×675, 세로 600×900으로 맞춰 넣습니다.
- 받는 순서(권장): ① 1번 zip 표지와 본문 단계 → ② 4번 zip 실패와 고친 그림 → ③ 2번 zip 직접 만들기 A·B → ④ 3번 zip 연습 과제. 받은 만큼 바로 반영합니다.
""")
    zips = [(f"{TITLE}_그림요청_1_표지와본문.zip", lambda g: g.startswith("C01") or g.endswith("steps")),
            (f"{TITLE}_그림요청_2_직접만들기.zip", lambda g: "_make" in g),
            (f"{TITLE}_그림요청_3_연습과제.zip", lambda g: "_drill" in g),
            (f"{TITLE}_그림요청_4_실패와고친그림.zip", lambda g: g.startswith("P10_fails"))]
    for zn, cond in zips:
        zp = os.path.join(ROOT, "docs", zn)
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(D, "README.md"), "README.md")
            z.write(os.path.join(D, "checklist.csv"), "checklist.csv")
            used = set()
            for g, keys in GROUPS:
                if cond(g):
                    z.write(os.path.join(D, "prompts", g + ".md"), "prompts/" + g + ".md")
                    for a in ATTACH_OF[g].split(", "):
                        if a.startswith("refs/") and a not in used:
                            used.add(a); z.write(os.path.join(D, a), a)
    print("requests", n, "images in", len(GROUPS), "conversations")

if __name__ == "__main__":
    write()
