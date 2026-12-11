# -*- coding: utf-8 -*-
"""본문 '숫자로 한 번 해 보기'·퀴즈 숫자와 평가 점수 검산. python3 build/check_numbers.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6, P7
from content_c import P8, P9, P10
ok = True
def chk(name, got, want, tol=0.01):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    print(("OK " if good else "XX "), name, round(got, 4), "기대", want)
shy = lambda b, l, s: 0.5 * b + 0.1 * l + 0.2 * s
chk("1-1 a", shy(0.4, 2, 0), 0.4); chk("1-1 b", shy(0.6, 4, 1), 0.9); chk("1-1 c", shy(0.2, 0, 1), 0.3); chk("1-1 퀴즈", shy(0.8, 2, 0), 0.6)
sour = lambda d, s: d * (1 - 0.3 * s)
chk("2-2 a", sour(0.4, 1), 0.28); chk("2-2 b", sour(0.5, 0.5), 0.425); chk("2-2 퀴즈", sour(0.5, 1), 0.35)
chk("2-3 a", 0.4 + 0 + 0, 0.4); chk("2-3 b", 0.8 + 0.6, 1.4); chk("2-3 c", 1 + 1 + 1, 3)
fat = lambda o, f: o * (1 - f)
chk("3-1 a", fat(0.9, 0), 0.9); chk("3-1 b", fat(0.9, 0.6), 0.36); chk("3-1 c", fat(0.9, 1), 0); chk("3-1 퀴즈", fat(0.8, 0.5), 0.4)
chk("4-4 a", 1 / 5, 0.2); chk("4-4 b", 3 / 5, 0.6); chk("4-4 c", 5 / 5, 1); chk("4-4 퀴즈", 4 / 5, 0.8)
mix = lambda w, a, b: w * a + (1 - w) * b
chk("5-1 a", mix(0.5, 3, 1), 2); chk("5-1 b", mix(0.7, 0, 1), 0.3); chk("5-1 c", mix(1, 3, 1), 3); chk("5-1 퀴즈", mix(0.5, 3, 1), 2)
end = lambda t: 0.6 + t * (0.05 - 0.6)
chk("6-2 a", end(0.5), 0.325, 0.001); chk("6-2 b", end(0), 0.6); chk("6-2 c", end(1), 0.05); chk("6-2 퀴즈", end(1), 0.05)
pain = lambda s: 0.5 ** (s / 2)
chk("6-3 a", pain(0), 1); chk("6-3 b", pain(2), 0.5); chk("6-3 c", pain(4), 0.25); chk("6-3 퀴즈", pain(6), 0.125, 0.001)
chk("7-1 a", abs(0 - 0.8), 0.8); chk("7-1 b", abs(-0.8 - 0.9), 1.7); chk("7-1 c", abs(-0.8 - 0), 0.8); chk("7-1 퀴즈", abs(-0.7 - 0.8), 1.5)
clar = lambda n, c=0: 1 - 0.25 * (n - 1) - 0.2 * c
chk("8-3 a", clar(1), 1); chk("8-3 b", clar(2), 0.75); chk("8-3 c", clar(4), 0.25); chk("8-3 퀴즈", clar(3), 0.5); chk("8-3 부딪힘 둘", clar(2, 1), 0.55)
jaw = lambda m, z: 0.7 * m * z
chk("8-4 a", jaw(0.5, 0.6), 0.21); chk("8-4 b", jaw(1, 0.6), 0.42); chk("8-4 c", jaw(1, 0.4), 0.28); chk("8-4 퀴즈", jaw(0.5, 1), 0.35)
cnt = lambda n, cute=0: max(n, round(1 + 0.6 * n + cute))
chk("9-3 a", cnt(1), 2); chk("9-3 b", cnt(2, 1), 3); chk("9-3 퀴즈", cnt(2), 2)
chk("9-4 a", 0.9 ** 2, 0.81); chk("9-4 b", 0.9 ** 12, 0.28, 0.005); chk("9-4 c", 0.95 ** 12, 0.54, 0.005)
for P in [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10]:
    J = P["judge"]
    for who, sc in (J["a"], J["b"]):
        for t in J["result"]:
            if f"{who} " in t[2] or f": {who}" in t[2]:
                pass
    txt = J["result"][0][2]
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    good = f"{J['b'][0]} {sb}" in txt and f"{J['a'][0]} {sa}" in txt
    ok &= good
    print(("OK " if good else "XX "), P["no"], "부 평가 합계", J["b"][0], sb, J["a"][0], sa)
print("숫자 검산 통과" if ok else "숫자 검산 실패")
sys.exit(0 if ok else 1)
