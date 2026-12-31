# -*- coding: utf-8 -*-
"""아직 없는 그림의 작업 목록을 만든다. python3 build/make_jobs_rest.py
  docs/local/jobs_3_본문과구조분해.jsonl  본문 그림(s*) + 구조 분해 다시 만들기(st13_*_a/_b) — 로컬 Qwen-Image-2.1
  docs/gpt_jobs/jobs_covers.jsonl          픽셀 표지(cover_*) — GPT 이미지 API
이미 assets/img에 있는 그림은 넣지 않는다. 꾸러미(zip)는 각 지침서의 pack_jobs.py로 묶는다."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_requests import PROMPTS, CONV_OF, ATTACH_OF
import structure_page as S
from structure_data import ITEMS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = """All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.
Rated for adult readers (15-18 TV drama and fantasy RPG level): natural adult body shapes, fitted or revealing outfits, affectionate touch, embraces and kisses between adults are fine, in any pose or camera angle (low angles included, as long as nothing is visible under a skirt or dress); no explicit sexual depiction, no sex acts or simulated sex acts, no exposed nipples or genitals.
School-look fashion (pleated skirt, blazer, ribbon tie) is worn as adult fashion by grown women; no school building or classroom.
Cosplay-style costumes are fine as generic genre outfits (maid, witch, knight, magical girl, idol) without copying any specific famous character; not resembling any real person; no text, letters, numbers or logos in the image."""
WHO = [("Haru", "haru"), ("Sia", "sia"), ("Moa", "moa"), ("the Professor", "doctor")]
def have(k): return os.path.exists(os.path.join(ROOT, "assets", "img", k + ".webp"))
def tail(p):
    """요청문 끝의 옛 수위 줄을 공통 기준선 4줄로 바꾼다."""
    L = [l for l in p.split("\n") if not l.startswith(("Content rating:", "No text, no letters"))]
    return "\n".join(L) + "\n" + BASE
def cast(p):
    return [(n, f) for n, f in WHO if re.search(r"(^|[\s:(])" + re.escape(n) + r" \(", p)]
local, gpt = [], []
for k, v in PROMPTS.items():
    if have(k): continue
    p = tail(v[4])
    if k.startswith("cover"):
        refs = [r.strip() for r in ATTACH_OF[CONV_OF[k]].split(",")]
        keep = [r for r in refs if "pixel_style" in r or "fruitfly" in r or "jupanbot" in r] + [r for n, f in cast(p) for r in refs if f in r and ("anime_base" in r or f == "doctor")]
        keep = sorted(set(keep), key=keep.index)
        # 참고 그림은 한 장에 5장까지(GPT 이미지 생성 한도). 넘치면 주판봇·초파리 단독 시트를 빼고,
        # 둘의 모습은 이전 표지(pixel_style_ref_prev_cover.png)에서 따르게 한다.
        for drop in ("jupanbot", "fruitfly"):
            if len(keep) > 5:
                keep = [r for r in keep if drop not in r]
                L = p.split("\n"); L.insert(3, "The Fruit Fly and AbaBot follow their designs in the pixel-art lab reference image (the wide scene with easels).") if "follow their designs" not in p else None; p = "\n".join(L)
        assert len(keep) <= 5, (k, keep)
        gpt.append(dict(key=k, size="1536x1024", refs=keep, prompt=p, page=v[1], part=v[2], alt=v[3]))
    else:
        c = cast(p); refs = [f"refs/{f}_bust.png" for _, f in c]
        note = " ".join(f"Picture {i} is the reference for {n}." for i, (n, _) in enumerate(c, 1)) + " Use only the character design from the pictures; do not copy their layout or their smiling expression: every panel shows the expression written for it."
        L = p.split("\n"); L.insert(1, note)
        local.append(dict(key=k, size="1536x1024", refs=refs, prompt="\n".join(L), page=v[1], part=v[2], alt=v[3]))
for it in ITEMS:
    f = next(f for n, f in WHO if it["who"].startswith(n))
    for s, g in (("a", 0), ("b", 1)):
        k = f'{it["key"]}_{s}'
        if have(k): continue
        refs = ([f'refs/{it["key"]}_guide.png'] if g else []) + [f"refs/{f}_bust.png"]
        p = S.prompt(it, g); p = p[:p.index("All characters are adults")] + BASE
        local.append(dict(key=k, size="1024x1536", refs=refs, prompt=p, page="structure.html", part=f'구조 분해 {it["name"].split(" — ")[0]} {s.upper()}', alt=f'{it["name"]} — {it["to"]} ({"문장과 구조도" if g else "문장만"})'))
def dump(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)); print(path, len(rows))
dump(os.path.join(ROOT, "docs", "local", "jobs_3_본문과구조분해.jsonl"), local)
dump(os.path.join(ROOT, "docs", "gpt_jobs", "jobs_covers.jsonl"), gpt)
