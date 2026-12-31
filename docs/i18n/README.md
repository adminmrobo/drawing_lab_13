# 외국어판 만들기 (13편)

외국어판 6개(en·zh·ja·uz·ru·vi)는 언어팩(https://github.com/adminmrobo/ahnboat_lab_langpack)으로 만든다. 번역판 HTML과 `assets/panels.<언어>.js`는 결과물이므로 직접 고치지 않고, 한국어 원본(`build/`)을 고친 뒤 다시 조립한다.

## 다시 조립하는 순서

1. 언어팩의 `langpack/` 폴더를 저장소 루트에 복사한다.
2. `docs/i18n/config.json` → `langpack/config.json`, `docs/i18n/20_topic_drawing13.json` → `langpack/rules/glossary/`, `docs/i18n/tm/<언어>.json` → `langpack/work/<언어>/tm.json` (번역 메모리. 바뀐 문장만 다시 번역하게 해 준다)
3. `sh build/i18n_build.sh` — 번역할 문장이 남았다고 나오면 `langpack/work/<언어>_001.json`을 번역해 `check`로 넣고 다시 실행한다.
4. 점검: `node langpack/browser_check.js --shots`(dist에 assets를 이어 둔 뒤), `python3 build/check_pages.py`, `python3 build/check_missions.py`
5. 새 번역이 생겼으면 `langpack/work/<언어>/tm.json`을 `docs/i18n/tm/`에 다시 넣어 둔다.

## 이 편에서 따로 한 일

- 실험 패널 스크립트도 번역한다: `build/panels_i18n.py`가 `assets/panels.js`를 임시 페이지로 감싸 언어팩에 넣고, 조립 뒤 `assets/panels.<언어>.js`로 꺼낸다. 번역판 페이지는 그 파일을 읽는다(config의 `postReplace`).
- 패널 설정값(`data-spec`)과 견본 채우기 값(`data-sample`)도 번역 대상이다(config의 `jsonAttrs`·`attrs`). `data-spec`은 작은따옴표 속성으로 쓰고 문자열 안의 작은따옴표는 `&#39;`로 적는다(언어팩이 읽는 형식).
- 지식 색인(#kg)은 페이지 언어의 이름·정의를 먼저 보여 준다(없으면 영어, 그다음 한국어).
- 번역은 기계 번역이며 원어민 검수 전이다. 특히 uz·ru·vi는 검수가 필요하다.
- 그림 48장(표지 12 · 본문 36)과 구조 분해 다시 만들기 12장이 들어오면 '실제 결과' 문장이 바뀌므로 위 순서로 다시 조립한다.
