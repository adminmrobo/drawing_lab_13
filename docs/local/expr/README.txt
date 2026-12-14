구조 먼저 그리기 연구실 13 — 표정 2단계 꾸러미 (124장)

까닭: 고화질판 1단계 그림은 인물·옷·화질은 좋지만, 바스트 참고 그림의 웃는 얼굴을 따라가 표정이 거의 다 '살짝 웃음'으로 나왔다.
그래서 1단계 그림을 그대로 두고 "표정만 바꿔라"로 한 번 더 고친다(Qwen-Image-Edit가 잘하는 편집).

준비
1) 이 zip을 I:\AI\qwen\dl13_expr 에 푼다.
2) 1단계 결과 PNG 124장(두 꾸러미의 out 폴더 안 m*, d*, f* 파일)을 모두
   I:\AI\qwen\dl13_expr\prev 폴더에 복사한다. (파일 이름은 그대로: m1_1a.png …)
3) ComfyUI 창은 켜 둔다.

시험 (6장: 화남·잠든 얼굴·섬뜩한 연기·참기·불안·의도적 실패)
    conda activate D:\users\mrobo\comfyui
    cd /d I:\AI\qwen\dl13_expr
    python qwen_local.py --jobs jobs_test6.jsonl

전체 (시험이 괜찮을 때)
    python qwen_local.py
   - 시험에서 만든 6장은 건너뛴다.
   - 결과는 out 폴더에 쌓인다. 끝나면 out 을 zip으로 보내 주세요.
