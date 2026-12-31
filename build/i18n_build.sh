#!/bin/sh
# 한국어 원본을 다시 만든 뒤 외국어판까지 한 번에 조립한다. 저장소 루트에서: sh build/i18n_build.sh
# 필요: ./langpack (https://github.com/adminmrobo/ahnboat_lab_langpack 의 langpack 폴더 + config.json, 번역 메모리 work/)
# 순서: 한국어 빌드 → 구조 분해 → 패널 스크립트 감싸기 → 추출·조립 → 패널 언어판 꺼내기 → 루트에 반영 → 인형 부분 넣기
set -e
python3 build/build.py
python3 build/structure_page.py
python3 build/panels_i18n.py wrap
python3 langpack/langpack.py extract
python3 langpack/langpack.py roundtrip
python3 langpack/langpack.py pending all   # 번역할 문장이 남았으면 여기서 멈추고 번역·check 후 다시 실행
rm -rf dist
python3 langpack/langpack.py merge
python3 build/panels_i18n.py unwrap
rm -f dist/_panels_src*.html _panels_src.html
cp dist/*.html . && cp dist/practice/*.html practice/ && cp dist/README.md README.md
python3 -c "import sys; sys.path.insert(0,'build'); import add_dolls; add_dolls.run()"
