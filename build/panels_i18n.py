# -*- coding: utf-8 -*-
"""실험 패널 스크립트(assets/panels.js)의 언어판을 만든다.
1) python3 build/panels_i18n.py wrap      → _panels_src.html (언어팩이 읽을 임시 페이지, 커밋하지 않음)
2) 언어팩 config.json의 pages에 "_panels_src.html"을 넣고 extract → 번역 → merge
3) python3 build/panels_i18n.py unwrap    → dist/_panels_src.<언어>.html 에서 assets/panels.<언어>.js 를 꺼냄
번역판 페이지는 언어팩 postReplace로 assets/panels.js → assets/panels.<언어>.js 를 가리킨다."""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B = "<script>\n", "\n</script>\n</body></html>\n"
def wrap():
    js = open(os.path.join(ROOT, "assets", "panels.js"), encoding="utf-8").read()
    assert "</script" not in js
    open(os.path.join(ROOT, "_panels_src.html"), "w", encoding="utf-8").write('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><title>panels</title></head><body>\n' + A + js + B)
def unwrap():
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "dist", "_panels_src.*.html"))):
        l = f.split(".")[-2]; s = open(f, encoding="utf-8").read()
        i = s.rindex(A) + len(A); j = s.rindex("\n</script>")
        open(os.path.join(ROOT, "assets", f"panels.{l}.js"), "w", encoding="utf-8").write(s[i:j] + "\n"); n += 1
    print("panels", n)
if __name__ == "__main__": {"wrap": wrap, "unwrap": unwrap}[sys.argv[1]]()
