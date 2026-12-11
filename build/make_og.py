# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편 — 공유 미리보기(og) 그림을 만든다. 표지 그림(assets/img/cover_*.webp)이 들어오면 그것을 잘라 쓰고, 없으면 글자+캐릭터로 만든다."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
ITEMS = [("og_index", "cover_index", "구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편", "장면이 표정을, 아이템이 속마음을", ["fruitfly", "haru", "moa", "sia", "doctor"]),
 ("og_01", "cover_01", "1부 연애", "부끄러움·설렘·질투·애틋함", ["doctor", "haru", "fruitfly"]),
 ("og_02", "cover_02", "2부 음식", "맛있음·맛없음·취함·배고픔", ["moa", "doctor", "fruitfly"]),
 ("og_03", "cover_03", "3부 휴식", "피곤·잠든 얼굴·잠 깬 얼굴", ["sia", "fruitfly", "jupanbot"]),
 ("og_04", "cover_04", "4부 긍정 ①", "진지함·장난기·상쾌함·우쭐함", ["moa", "fruitfly", "jupanbot"]),
 ("og_05", "cover_05", "5부 긍정 ②", "감동·편안함·부탁", ["haru", "doctor", "fruitfly"]),
 ("og_06", "cover_06", "6부 부정 ①", "어이없음·참기·아픔·더위와 추위", ["doctor", "haru", "jupanbot"]),
 ("og_07", "cover_07", "7부 부정 ②", "광기·꿍꿍이·비웃음·얼버무림", ["sia", "fruitfly", "moa"]),
 ("og_08", "cover_08", "8부 표정 아이템", "홍조·땀·그늘·창백·깜짝·눈물", ["haru", "sia", "moa", "doctor"]),
 ("og_09", "cover_09", "9부 성격과 AI 문장", "성격·다섯 줄 문장·장면 시트", ["haru", "sia", "moa", "doctor"]),
 ("og_10", "cover_10", "10부 실패 사례 실험실", "진단 순서·실패 8종", ["jupanbot", "fruitfly", "doctor"]),
 ("og_11", "cover_11", "11부 실전 연습장", "아이템 조립대·장면 감별대·공방·진단", ["moa", "doctor", "fruitfly"])]
os.makedirs(os.path.join(ROOT, "assets", "og"), exist_ok=True)
for key, cover, t1, t2, cast in ITEMS:
    cp = os.path.join(ROOT, "assets", "img", cover + ".webp")
    if os.path.exists(cp):
        im = Image.open(cp).convert("RGB"); w, h = im.size; nh = int(w * 630 / 1200)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh)).resize((1200, 630))
    else:
        im = Image.new("RGB", (1200, 630), "#ffffff"); d = ImageDraw.Draw(im)
        for x in range(0, 1200, 40):
            for y in range(0, 630, 40):
                if (x // 40 + y // 40) % 2 == 0: d.rectangle([x, y, x + 39, y + 39], fill="#f3f6fa")
        d.rectangle([0, 0, 1200, 8], fill="#0f8f84")
        d.text((60, 70), t1, font=ImageFont.truetype(F, 58), fill="#16212b")
        d.text((60, 160), t2, font=ImageFont.truetype(F, 36), fill="#0f8f84")
        d.text((60, 560), "안상선 · ahnboat lab", font=ImageFont.truetype(F, 24), fill="#5b6874")
        for i, c in enumerate(cast):
            f = Image.open(os.path.join(ROOT, "assets", "chars", f"{c}_e01.webp")).convert("RGBA").resize((220, 220), Image.NEAREST)
            im.paste(f, (1200 - 60 - 230 * (len(cast) - i), 330), f)
    im.save(os.path.join(ROOT, "assets", "og", key + ".jpg"), quality=82)
print("og done")
