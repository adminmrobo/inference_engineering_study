# AgentDojo · 쉬운 슬라이드 — 남이 쓴 글은 명령이 아니다

> 인퍼런스 스터디 북 9주차 논문(Debenedetti 외, NeurIPS 2024 · AgentDojo) 발표 슬라이드 · 처음 오신 분 전용 · 「AI로 하는 제조업 데이터 분석」 슬라이드 양식(흰 바탕 · 남색 · 주황 · 크림 상자, PART 구분 장). 연구실 식구는 꼭 필요한 설명 두 장에만 나온다

- **바로 보기:** https://adminmrobo.github.io/inference_engineering_study/week_09_article_01/slide/
- **해설 페이지(자세히):** https://adminmrobo.github.io/inference_engineering_study/week_09_article_01/
- 구성: 표지(PART 목록) → PART 1 도입(왜 듣나 · 공장 비유 · 계기판 A · B · C · ahnboat.xyz 사례 둘 · 학습 목표와 여정) → PART 2 복습 2장 → PART 3 키워드 12개(장마다 움직이는 그림) → 한 장 정리 → 지식 색인 · 꾸러미, 부록 4장(공격 문구 원문 · 표 3 · 표 5 · 출처) — 본편 38장 + 부록 4장 = 42장
- **쉬운 말로 먼저 (2026-12-19 추가):** 어려운 말이 나오는 장 바로 앞에 용어 풀이 장 10장(ez1~ez10)을 넣었습니다. 낱말마다 "풀어 쓰면 · 비유 · 숫자로" 세 줄(LLM · 에이전트 · 도구 호출 · 프롬프트 인젝션 · 확률 식 풀이 · 점수 읽는 말 · 사례 ①② 낱말 · LM 프로그램 · KV 캐시 · 보안 낱말 · 벤치마크 · 환경 · 상태 · 방어 넷 · G ⊆ T). 새 장이 들어가 머리말 번호와 음성 파일 번호(`AUDIO_agentdojo_slide.md`, s01~s42)를 다시 매겼습니다.
- 조작: ← → 넘기기 · N 발표자 노트 · T 목차 · G 용어 · V 음성 · F 전체 화면 · 색인 단추(지식 색인 · 꾸러미 창)

## ahnboat.xyz 콘텐츠 출처 (슬라이드에도 주소 표기)

| 쓴 곳 | 콘텐츠 | 주소 |
|---|---|---|
| 사례 ① · 키워드 ③ | 안상선, 「AI 추론을 막는 일은 나쁜가 — 방어 연구실」 | https://adminmrobo.github.io/defense_for_ai_lab/ |
| 사례 ② | 안상선, 「적대적 금융 데이터 공격과 통계적 방어」 | https://adminmrobo.github.io/my_article_04_adversarial_finance_attack/ |

## 음성 · 그림 (직접 만드는 것)

| 파일 | 내용 |
|---|---|
| `AUDIO_agentdojo_slide.md` | 슬라이드별 음성 대본. `audio/sNN.mp3`로 넣으면 🔊 단추가 재생 (없으면 브라우저 음성으로 임시 재생) |
| `IMG_agentdojo_slide.md` | 그림 지시문(고해상도 16비트 픽셀아트). `img/` 폴더에 넣으면 그 자리에 보임 |

## 정확성 표시

- 논문 수치는 원문 그대로이며 그림에 `표 3` · `표 5` 같은 번호 도장을 찍었습니다. `설명용` 도장은 이해를 돕는 가정입니다(넘어갈 확률 q, 속음 × 실행, 위치 곡선 모양 등).
- 원문 안에서 값이 다른 곳(표 3 vs 표 4 · 5의 GPT-4o, 도구 필터 7.5% vs 6.84%, 도구 74 vs 70)은 그대로 밝혔습니다.

다시 만들기: `tools/lab_build/pages/s_agentdojo.py` (엔진 `slide_engine.js` · 모양 `slide_easy.css` + 스크립트 안 제조업 양식 덧칠)

글 · 안상선 ((주)M-Robo 대표) · 논문의 요약 · 해설이며 원문을 대신하지 않습니다. 캐릭터 설정 · 그림은 저작권자 허락 없이 사용할 수 없습니다.
