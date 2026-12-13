# 구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편

**장면이 표정을, 아이템이 속마음을.** 연애·음식·휴식의 장면 표정 열한 가지와 진지함부터 얼버무림까지 풍부한 표정 열여섯 가지를 실험으로 익히고, 홍조·땀·그늘·창백·깜짝·눈물 여섯 아이템으로 속마음을 바꾼 뒤, 캐릭터 성격과 다섯 줄 문장으로 AI에게 장면 표정을 건네는 연구실 해설입니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_13/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 구성

| 관 | 부 | 파일 | 모델 | 단계 |
|---|---|---|---|---|
| 1관 장면 표정 | 1부 연애 | `01_romance.html` | 하루 | 부끄러움의 크기와 까닭 · 부끄러움 다음 표정 · 설렘과 애틋함 · 질투의 갈래 |
| | 2부 음식 | `02_food.html` | 모아(취함은 박사) | 먹는 중의 맛있음 · 맛없음 단계와 맛 · 취함 · 배고픔 |
| | 3부 휴식 | `03_rest.html` | 시아 | 피곤은 빼는 표정 · 피곤의 갈래 · 잠든 얼굴 · 잠 깬 얼굴 |
| 2관 풍부한 표정 | 4부 긍정 ① | `04_positive1.html` | 모아 | 진지함 · 장난기 · 상쾌함 · 우쭐함 |
| | 5부 긍정 ② | `05_positive2.html` | 하루 | 감동의 섞기 · 감동의 크기 · 편안함 · 부탁의 무게 |
| | 6부 부정 ① | `06_negative1.html` | 박사 | 어이없음 · 참기 · 아픔의 시간 · 더위와 추위 |
| | 7부 부정 ② | `07_negative2.html` | 시아(무대 연기) | 광기의 엇갈림 · 꿍꿍이 · 비웃음 · 얼버무림 |
| 3관 아이템과 AI | 8부 표정 아이템 | `08_items.html` | 모두 | 아이템 하나 · 바탕 × 아이템 · 둘까지 · 캐릭터 무너짐 |
| | 9부 성격과 AI 문장 | `09_character_ai.html` | 모두 | 성격과 표정 · 다섯 줄 문장 · 아이템 개수 · 장면 시트 12장 |
| | 10부 실패 실험실 | `10_failure_lab.html` | 전원 | 진단 순서 + 실패 8종 + 어려 보이는 쏠림 |
| | 11부 실전 연습장 | `practice/index.html` · `practice/sheet.html` | 전원 | 아이템 조립대 · 장면 감별대 · 장면 문장 공방 · 진단 데스크 · 빈 장면 시트 12장 |

## 원리와 출처

『デジタルイラストの「表情」描き方事典』(NextCreator編集部, SBクリエイティブ, 2017) Part 2(p.89~134)·Part 3(p.135~171)의 원리만 참고했습니다. 책의 그림·문장·도식·구성 순서는 옮기지 않았고, 어린 인물과 교복은 쓰지 않았습니다. 수식 모형과 숫자는 모두 설명용 예시값입니다. 그림 수위는 프로젝트 공통 수위 기준(방송 수준까지 · 성인)을 따릅니다.

## 빌드와 점검

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 그림 요청 꾸러미(docs/*.zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py   # 연습장 미션 판정 (로컬 서버 8765)
```

그림 172장은 Genspark로 만들어 `assets/img/{이름}.webp`로 넣습니다. 그림이 없으면 '그림 준비 중' 자리가 보이며, 페이지와 실험은 그림 없이도 동작합니다.

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)
