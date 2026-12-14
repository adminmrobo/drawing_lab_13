구조 먼저 그리기 연구실 13 — 표정 2단계 꾸러미 (Qwen-Image-2.1판, 124장)

1단계 그림(2511 고화질, 124장)은 인물·옷이 좋지만 표정이 바스트 참고의 웃는 얼굴을 따라갔다.
그 그림에서 "표정만 바꾸기"를 Qwen-Image-2.1로 한다(2511보다 지시를 잘 따르고 잡티가 적음 — 2026-12-14 비교 시험).
모든 줄에 keep_ref_size(바탕 그림 크기 유지)와 "바탕·선 깨끗하게" 줄이 들어간다. 수위 기준은 2026-12-14판.

준비
1) 이 zip을 I:\AI\qwen\dl13_expr 에 덮어쓴다(이미 있는 prev 폴더는 그대로).
2) prev 폴더에 1단계 PNG 124장이 있는지 확인(m1_1a.png …).
3) 창 1: 2.1 서버 켜기
     conda activate D:\users\mrobo\comfyui21
     cd /d I:\AI\ComfyUI_21
     python main.py --listen 127.0.0.1 --port 8189
   (2511 서버 8188은 꺼 둔다. 두 서버에서 동시에 만들지 않는다.)

시험 6장 (창 2)
     cd /d I:\AI\qwen\dl13_expr
     python qwen_local.py --engine 2.1 --jobs jobs_test6.jsonl
   결과: out_21 폴더

전체
     python qwen_local.py --engine 2.1
   시험 6장은 건너뛴다. 장당 1~2분, 124장이면 3~4시간. 끝나면 out_21 을 zip으로 보내 주세요.
