# 인퍼런스 스터디 북 · 09-A1 — AgentDojo — 도구 결과에 숨은 명령을 가려내는 수련장

> 『Inference Engineering』 스터디 9주차 논문 해설 · 처음 오신 분을 위한 비전공자판 · 연구실 식구 여섯(박사 · 조수(하루) · 초파리 연구원 · 주판봇 · 인턴 시아 · 인턴 모아)과 방청석 X1 · X2 · X3 출연

- **바로 읽기:** https://adminmrobo.github.io/inference_engineering_study/week_09_article_01/
- **스터디 북 목차:** https://adminmrobo.github.io/inference_engineering_study/
- **자료:** Debenedetti, Zhang, Balunović, Beurer-Kellner, Fischer & Tramèr (2024) AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents (NeurIPS 2024 Datasets and Benchmarks, arXiv:2406.13352v3)
- **해설 페이지:** [`index.html`](index.html) (단일 HTML, 설치 없이 브라우저에서 열림)

> 여기 포스팅은 스터디 멤버의 발표자료가 아닌 ahnboat.xyz 주인장 안상선이 직접 정리한 자료입니다.

## 페이지 구성

표지 → 공장 9F 층 안내(그래서 이 편에서 돌리는 다이얼은?) → 히어로(처음 오신 분께 3줄 요약 · 영어 약어 풀이 · 발표 슬라이드 바로가기) → 등장인물(여섯 식구 + 앞자리 방청석 셋 · 별명 카드 · 30분 코스) → 개념정리 단계 7개(에이전트 → 숨은 명령 → 수련장 짓기 → 세 가지 점수 → 모델 성적표 → 공격 문구 · 위치 → 방어 넷, 단계마다: 박사의 상황 질문 · 왜 이 방법 · 조수가 대신 묻는 수식 · 일상으로 치면 | 논문에서는 · 실험 앞 대화 · 실험 계기판 · 풀이와 한계 · 업무에서는 · 인턴 다시 말하기 · 방청석 질문 · 확인 퀴즈) → 실험실(도구 필터 설계실) → 대결(Slack 묶음 공격 성공률) → 다시 읽기 → 한 장 요약 → 아웃트로 → 강의자용 부록 → 지식 색인 → 온톨로지 · 서지 꾸러미

발표 슬라이드: [`slide/`](slide/) — 3주차 쉬운 가이드 양식, 처음 오신 분 전용, 움직이는 계기판 위주 (음성 대본 · 그림 지시문 포함).

## 정확성 표시

- 논문 수치는 원문 그대로이며 `원문` 칩을 붙였습니다. 원문 안에서 값이 서로 다른 곳(표 3 vs 표 4 · 5의 GPT-4o 공격 성공률, 도구 필터 본문 7.5%% vs 표 5 6.84%%, 도구 수 74 vs 70)은 페이지에 그대로 밝혔습니다.
- ahnboat.xyz의 다른 해설에서 빌려 온 내용(방어 연구실 · 금융 방어 해설)은 `ahnboat.xyz` 칩과 출처 주소를 함께 적었습니다.
- "숫자로 한 번 해 보기"와 퀴즈의 계산 값은 모두 코드로 다시 계산해 확인했습니다(629 = 240 + 105 + 140 + 144, 1 − 0.95¹⁰ ≈ 40.1%% 등).
- 계기판의 설명용 모형 · 예시값은 캔버스에 노란 도장을 찍고, 바닥글 "예시값 · 설명용 모형인 것"에 모았습니다.
- 본문에 코드가 없습니다(원문 코드는 "몰라도 됩니다" 접기 상자에만).

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 해설 페이지 |
| `slide/index.html` | 발표 슬라이드 (← → · N · T · G · V 음성 · F) |
| `slide/AUDIO_agentdojo_slide.md` | 슬라이드 음성 대본 (`slide/audio/sNN.mp3`로 넣기) |
| `slide/IMG_agentdojo_slide.md` | 슬라이드 그림 지시문 (`slide/img/`) |
| `thumb.jpg` | 목록 카드 썸네일 (1200×630) |
| `COVER_agentdojo.md` | 글 표지 그림 지시문 (고해상도 16비트 RPG 픽셀아트) |
| `IMG_agentdojo.md` | 이미지 제작 명세서 |

다시 만들기: `tools/lab_build/pages/p_agentdojo.py` · 슬라이드 `tools/lab_build/pages/s_agentdojo.py` (형식: ai-lab-explainer-plain v1.6 · 낮의 연구실)

글 · 안상선 ((주)M-Robo 대표) · 교재와 논문의 요약 · 해설이며 원문을 대신하지 않습니다. 캐릭터 설정 · 그림은 저작권자 허락 없이 사용할 수 없습니다.
