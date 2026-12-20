# 인퍼런스 스터디 북 · 08-T — 6장 다품종 라인 — 그림 · 숫자 좌표 · 소리 · 영상

> 『Inference Engineering』 스터디 8주차 교재 해설 (6장 Modalities 6.1–6.6) · 처음 오신 분을 위한 비전공자판 · 연구실 식구 여섯과 방청석 X1 · X2 · X3 출연 · **초보자 슬라이드 포함**

- **바로 읽기 (해설):** https://adminmrobo.github.io/inference_engineering_study/week_08_textbook_ch06/
- **쉬운 슬라이드 (발표용):** https://adminmrobo.github.io/inference_engineering_study/week_08_textbook_ch06/slides.html
- **스터디 북 목차:** https://adminmrobo.github.io/inference_engineering_study/
- **자료:** Kiely, P. (2026). Inference Engineering, Chapter 6 Modalities (6.1 VLM · 6.2 임베딩 · 6.3 ASR · 6.4 TTS · 6.5 그림 생성 · 6.6 영상 생성). Baseten Books
- **짝 논문 해설:** [8주차 논문편 · LLaVA](../week_08_article_01/)

> 여기 포스팅은 스터디 멤버의 발표자료가 아닌 ahnboat.xyz 주인장 안상선이 직접 정리한 자료입니다.

## 해설 페이지 구성 (`index.html`)

표지 → 공장 8F 층 안내 → 히어로(3줄 요약 · 영어 약어 풀이) → 등장인물(별명 카드 · 30분 코스) → 개념정리 단계 8개(큰 그림 · VLM · 영상 이해와 옴니 · 임베딩 · ASR · TTS · 그림 생성 · 영상 생성 — 단계마다 상황 질문 · 왜 이 방법 · 조수 수식 · 일상으로 치면 | 교재에서는 · 실험 앞 대화 · 계기판 · 풀이와 한계 · 업무에서는 · 다시 말하기 · 방청석 질문 · 퀴즈) → 실험실(라인 배치표) → 대결(1시간 녹음 받아 적기, 주판봇 승) → 다시 읽기(다이얼 정리) → 한 장 요약 → 아웃트로 → 강의자용 부록 → 지식 색인 → 온톨로지 · 서지 꾸러미

## 쉬운 슬라이드 (`slides.html`)

- 양식: 3주차 발표의 [`easy_guide.html`](https://adminmrobo.github.io/inference_engineering_study_week_02_textbook_ch02_p3_to_end_slide/easy_guide.html#s1) — 1280×720 무대, ← → 넘기기, N 발표자 노트, T 목차, G 용어 모음, F 전체 화면, 아래쪽 용어 띠. 연구실 스킬 방침대로 흰 배경.
- 68장 (계기판 42장 + 오프닝 · 파트 표지 5장 · 3줄 요약 + **"쉬운 말로 먼저" 용어 풀이 10장** + **실제 캐릭터 목소리 · 영상 제작 사례 6장** + **마트료시카 질문 · 실제 워드벡터 3장**): 표지 → 학습 목표와 여정 → 지도 → **PART 1** 오늘 만드는 것 → 대시보드 A · B · C → 모달리티 표(AI 열한 가지) → 복습 → **PART 2** ① VLM · ①-2 처방 다섯 가지(KV 양자화 · 접두사 캐싱 · 추측 디코딩 · 텐서 병렬 · 프리필 분리 + 다운샘플링) → ② 영상 이해 · ②-2 옴니 모델 vs 전문 모델 줄 → ③ 임베딩 · ③-2 두 가족(BERT식 · LLM 기반)과 마트료시카 → ④ 두 줄 · ④-2 서빙(엔진 · FP8 · 복제본 · 큐) → **PART 3** ⑤-0 Whisper 속(인코더 · 디코더 · MIG) · ⑤ ASR 실시간 → ⑥ 긴 녹음 · ⑥-2 되풀이 환각 잡기 · ⑥-3 화자 분리 → ⑦ TTS · ⑦-2 소리 토큰과 오디오 디코더(동적 배치 15ms) → ⑧ 이어 달리기 → **PART 4** ⑨-0a 그림 공장 · ⑨-0b 커널 고르기 · ⑨ 가이던스 끄기 → **⑨-1~⑨-9 실제 그림 생성 사례** → ⑩ 영상 생성 · ⑩-2 재사용과 골라서 8비트 · ⑩-3 컨텍스트 병렬 → **마무리** 어느 라인? → 한 장 정리 → 오늘의 3줄 요약(메시지 · 판단 질문) → 출처.
- **쉬운 말로 먼저 (2026-12-19 추가):** 어려운 말이 몰려 나오는 장 바로 앞에 용어 풀이 장 10장(ez1~ez10)을 넣었습니다. 낱말마다 "풀어 쓰면 · 비유 · 숫자로" 세 줄로 적었고(모달리티 · 토큰 · 프리필 · 디코드 · 병목 · KV 캐시 · 처방 이름 · 임베딩 · 서빙 낱말 · ASR · TTS · 커널 · VAE · 오프로딩 · 어텐션 등), 본문 장의 어려운 말(H100 · OCR · MIG · 파라미터 · GEMM · 시드 · nvidia-smi · Blackwell · MXFP8 · B200 등)에는 괄호로 풀이를 붙였습니다. 새 낱말은 용어 모음(G)에도 더했습니다.
- **실제 제작 사례 (2026-12-19 추가):** 캐릭터 목소리와 영상을 실제로 만드는 과정을 보여 주려고 6장을 넣었습니다. ⑧-1~⑧-3(6.4 뒤)은 [voice_x_ai](https://adminmrobo.github.io/voice_x_ai/)에서 하루 · 시아 · 모아 가상 목소리를 만든 길(높이 → 음색 → 숨소리 → 규칙 TTS → 확산 · v5 → v7), 목소리 설계표, 듣는 기계로 다시 채점한 결과를 단추로 들어 보게 했습니다. ⑩-4~⑩-6(6.6 뒤)은 [movie_x_ai 8회차](https://adminmrobo.github.io/movie_x_ai/episodes/08_diffusion_video/index.html)에서 잡음 → 잠재 영상 → CFG → I2V 네 단계, Google Veo로 만든 하루 트레이더 7장면, 로컬 Wan 2.2 제작 설정표와 클립 수 계산기를 가져왔습니다. 소리 · 영상 파일은 두 사이트의 주소를 그대로 불러옵니다.
- **마트료시카 질문 (2026-12-20 추가):** ③-2 제목에 갑자기 나오는 "마트료시카(матрёшка, Matryoshka)"를 두고 "왜 여기서 나와?"를 묻는 ③-3(숫자 1,024개 → 문서 100만 개면 약 4.1GB → 앞 256개면 약 1GB, 하루 인형 셋)과, 하루 인형 윤곽을 좌표평면 위 숫자 256개로 적어 앞에서부터 잘라 쓰는 ③-4(마트료시카 순서 vs 섞인 순서, 닮은 정도 비교)를 넣었습니다. 20쪽 카드도 문제를 먼저 보이고 이름은 마지막에 붙이도록 고쳤습니다.
- **하루봇 · 실제 워드벡터 (2026-12-20 추가):** 마트료시카 인형을 하루봇 2(하루 얼굴이 나오는 주황 모니터, 픽셀풍) 모습으로 바꿨습니다 — 화면 안에 더 작은 하루봇이 계속 나옵니다. ③-5는 같은 생각을 실제 워드벡터로 계산해 보여 줍니다(낱말 29개 · 예문 400개, 원핫 29개 → 함께 나온 횟수 → 특잇값 분해로 숫자 16개 → 앞 k개만으로 이웃 찾기).
- **하루 그림으로 다시 (2026-12-20):** 하루봇(모니터)이 개념을 어렵게 한다는 의견에 따라 하루 그림 자체로 바꿨습니다. 하루 픽셀 그림을 32×32 = 점 1,024개로 적고 16×16 = 256개, 8×8 = 64개, 4×4 = 16개로 줄입니다(숫자 1,024 → 256 → 64와 같은 개수). 마트료시카 순서(작게 줄여 큰 모양부터 남김)는 256개에서 닮은 정도 58%, 섞인 순서(점을 아무렇게나 남김)는 같은 개수로 0%입니다.
- 형식: 강의 슬라이드 양식(흰 바탕 · 남색 · 주황, 명조 제목과 밑줄, `PART n · 쪽 번호` 머리말, 크림색 카드 · 왼쪽 색 막대 강조, 남색 머리 표, 큰 숫자 파트 표지)에 맞춤. 연구실 식구는 오해를 바로잡는 장면(⑥-2 온도 · ⑨-9 초시계 · ⑩-3 무게 복사)에만 등장하고, 나머지 요점은 "한 줄 정리 · 주의" 상자로.
- 교재 6.1~6.6의 모든 세부 절(6.1.2 · 6.2.1 · 6.2.2 · 6.3 · 6.3.2 품질 · 6.3.3 · 6.4 · 6.4.1 · 6.5 · 6.5.1 · 6.6.1 · 6.6.2)에 각각 계기판이 있습니다. 교재 값은 `책`, 계산은 `일반 계산`, 설명용 숫자는 "예시" 도장.
- ⑨-1~⑨-9는 회원님 서버(RTX 5060 Ti 16GB · Qwen-Image-2.1)에서 실제로 잰 기록과 실제 그림으로 교재 6.5절을 확인합니다: 한 장 43초 타임라인, 잡음 → 그림 25단계 멈춤 보기, 단계 수와 품질, nvidia-smi 22번 기록(계산 병목 · 전력 180W 상한), 16GB 작업대와 묶음 번갈아 올리기, VAE 접기 · 펴기, 2511 vs 2.1 124쌍 비교. 그림과 기록은 `assets/real/`(WebP 38장 · `gpu_log.json`), 칩은 `실측`.
- 모든 계기판은 직접 움직이는 애니메이션 · 대시보드(▶ 단추 · 슬라이더 · 낱말 누르기). 모션 감소 설정에서는 애니메이션 없이 결과만.
- 관련 내용은 ahnboat.xyz 연구실 콘텐츠를 활용했고, 슬라이드마다 아래 "출처" 줄과 오른쪽 위 "더 보기" 단추, 마지막 출처 장에 주소를 적었습니다.

### 활용한 ahnboat.xyz 콘텐츠

| 콘텐츠 | 주소 | 쓴 곳 |
|---|---|---|
| ahnboat.xyz — 안상선의 연구실 | https://www.ahnboat.xyz | 전체 |
| 모든 데이터는 숫자가 된다 — 시리즈 목차 | https://adminmrobo.github.io/data_to_numbers_lab/ | 대시보드 A |
| 하루의 실험실 EP.05 : 글을 조각으로 — 토큰 나누기(BPE) | https://adminmrobo.github.io/Tokenization-BPE-tutorial/ | 대시보드 A |
| 하루의 실험실 : 필터를 미끄러뜨리는 망 (CNN) | https://adminmrobo.github.io/CNN-neural-network-tutorial/ | ① VLM |
| AI는 이미지를 어떻게 구분할까? | https://adminmrobo.github.io/AI_image_classification/ | ① VLM |
| 인퍼런스 스터디 북 8주차 논문편 · 그림을 글 토큰으로 — LLaVA | https://adminmrobo.github.io/inference_engineering_study/week_08_article_01/ | ① VLM |
| AI는 동작을 어떻게 알아보고 만들까? | https://adminmrobo.github.io/motion_ai_series_01/ | ② 영상 이해 · ⑩ 영상 생성 |
| 벡터 DB 연구실 2장 · 말을 좌표로 (임베딩과 유사도) | https://adminmrobo.github.io/vector_db_lab/02_embedding.html | ③ 임베딩 |
| 벡터 DB 연구실 3장 · 벡터 창고 (저장 · 색인 · 검색) | https://adminmrobo.github.io/vector_db_lab/03_vector_store.html | ④ 두 줄 |
| 말을 숫자로 바꾸는 20가지 방법 — NLP 치트시트를 5층 지도로 다시 읽기 | https://adminmrobo.github.io/nlp20_five_floor_map/ | ③ 임베딩 |
| 2장 후반 발표 · 병목을 찾아라 (쉬운 가이드) | https://adminmrobo.github.io/inference_engineering_study_week_02_textbook_ch02_p3_to_end_slide/easy_guide.html | 대시보드 B · 복습 · ⑨ 그림 생성 |
| AI 렌더링 연구실 3부작 | https://adminmrobo.github.io/ai_rendering/ | ⑨ 그림 생성 |
| 생성편 · 그리는 손 — 캐릭터 × 인공지능 | https://adminmrobo.github.io/character_x_ai_generate/ | ⑨ 그림 생성 |
| 인퍼런스 스터디 북 5장 전반 · 튜닝 공방 ① (양자화 · 추측 디코딩) | https://adminmrobo.github.io/inference_engineering_study/week_06_textbook_ch05_01/ | ① VLM · ③ 임베딩 |
| 인퍼런스 스터디 북 5장 후반 · 튜닝 공방 ② (캐싱 · 병렬 · 분리) | https://adminmrobo.github.io/inference_engineering_study/week_07_textbook_ch05_02/ | ① VLM · ⑩ 영상 생성 |
| 인퍼런스 스터디 북 5장 논문 · 같은 앞부분은 한 번만 (SGLang) | https://adminmrobo.github.io/inference_engineering_study/week_07_article_01/ | ① VLM |
| 인퍼런스 스터디 북 부록 A · CPU와 GPU는 실제로 어떻게 일할까 | https://adminmrobo.github.io/inference_engineering_study/appendix/a01_cpu_gpu_process/ | 복습 |
| 생성형 AI 시리즈 03 · 그림 한 장이 GPU를 지나가는 1분 (목차) | https://adminmrobo.github.io/ai_series_03/ | ⑨-1 ~ ⑨-7 |
| 생성형 AI 시리즈 03 · 7-3 잡음에서 그림으로 | https://adminmrobo.github.io/ai_series_03/7-3_noise_to_image.html | ⑨-2 · ⑨-3 · ⑨-4 |
| 생성형 AI 시리즈 03 · 7-4 한 단계 동안 GPU 안에서 | https://adminmrobo.github.io/ai_series_03/7-4_one_step_gpu.html | ⑨-1 · ⑨-5 |
| 생성형 AI 시리즈 03 · 7-5 16GB에 다 안 들어갈 때 | https://adminmrobo.github.io/ai_series_03/7-5_fit_16gb.html | ⑨-6 |
| 생성형 AI 시리즈 03 · 7-2 작게 그리고 나중에 키우기 (VAE) | https://adminmrobo.github.io/ai_series_03/7-2_small_then_large.html | ⑨-7 |
| 생성형 AI 시리즈 03 · 그림 한 장 계기판 (실측 43초 재생) | https://adminmrobo.github.io/ai_series_03/dashboard.html | ⑨-1 · ⑨-5 |
| 드로잉 연구실 · 로컬 그림편 1부 · 로컬로 그리기 | https://adminmrobo.github.io/drawing_lab_local_qwen21/01_local.html | ⑨-1 · ⑨-6 |
| 드로잉 연구실 · 로컬 그림편 2부 · 2511과 2.1 나란히 보기 | https://adminmrobo.github.io/drawing_lab_local_qwen21/02_compare.html | ⑨-8 |
| 드로잉 연구실 · 로컬 그림편 (목차) | https://adminmrobo.github.io/drawing_lab_local_qwen21/ | ⑨-8 |
| 인퍼런스 스터디 북 8주차 교재편 · 다품종 라인 (연구실 해설) | https://adminmrobo.github.io/inference_engineering_study/week_08_textbook_ch06/ | 전체 |

## 정확성 표시

- 교재 수치는 원문 그대로이며 `원문`(슬라이드는 `책`) 칩을 붙였습니다. 교재 숫자로 해 본 계산은 `일반 계산` 칩.
- "숫자로 한 번 해 보기"와 퀴즈의 계산 값(100번 → 80번, 96,000토큰, 코사인 0.96, RTF 1,000배, 4,000 ÷ 90 ≈ 44, 1 ÷ 0.625 = 1.6배 등)은 코드로 다시 계산해 확인했습니다.
- 계기판의 예시값 · 설명용 모형에는 노란 도장을 찍었습니다.

## 페르소나 평가 (9단계) · 교수법 자가 채점

| 페르소나 | 해설 (5점) | 슬라이드 (5점) | 한 줄 평 |
|---|---|---|---|
| 입문 독자 (처음 오신 직장인) | 4.2 | 4.4 | 빵집 · 페인트 두 라인 비유와 움직이는 계기판 덕분에 품종 차이가 눈에 들어옴. RTF 이름이 헷갈린다는 점을 미리 짚음 |
| 그 독자의 상사 | 4.1 | 4.3 | 음성 상담 = ASR + LLM + TTS 지연 합, GPU당 동시 사용자 같은 결정 숫자가 바로 나옴 |
| 숫자에 강한 실무자 | 4.3 | 4.0 | 원문 · 일반 계산 칩 구분 명확. 슬라이드는 예시값이 많아 노트로 보충 필요 |
| 성인 학습자 | 4.1 | 4.3 | 단계 리듬이 일정하고, 슬라이드는 한 장 한 개념 |
| 원자료 저자 관점 | 4.0 | 3.9 | 교재 순서 · 수치 존중. 슬라이드는 일부 수치를 간추림 |
| 분야 전문가 | 4.2 | 4.0 | 계산 병목 vs 메모리 병목, 실시간 상한, 배치 1, 어텐션 몫 상한까지 짚음 |

교수법 기준표(해설): P1 3 · P2 3 · P3 3 · P4 3 · P5 3 · P6 3 · P7 3 = **21 / 21** (슬라이드 P2는 계산을 노트로 넘겨 2점 → 20 / 21).
우선 보완 과제: ① 글 표지 · 아웃트로 장면 그림 받기(`COVER_ch06.md`) ② 슬라이드 7개 언어판 ③ 음악 생성 · 목소리 대 목소리는 교재 범위 밖이라 간단히만.

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 해설 페이지 |
| `assets/real/` | 실제 그림 생성 사례 그림(WebP 38장)과 GPU 기록 — 생성형 AI 시리즈 03 · 드로잉 연구실 로컬 그림편에서 가져옴 |
| `matryoshka.html` | 별지 · 하루 마트료시카(матрёшка) 7장 — 하루 그림을 점 1,024 → 256 → 64 → 16개로 줄이며 보기: 왜 갑자기 마트료시카? · 인형 열기 · 바깥부터 벗기기(열지도) · 좌표평면에서 점 줄여 보기 · 실제 워드벡터 · 그림 프롬프트를 잘라 그려 보기(그림은 `assets/prompt_trim/`). 하루 픽셀 그림(`assets/haru/`)은 [하루봇 2 · 두뇌 편](https://adminmrobo.github.io/deep_learning_class_lab/)에서 |
| `slides.html` | 초보자용 발표 슬라이드 (68장 · 움직이는 계기판 42장, 실제 그림 생성 사례 9장, "쉬운 말로 먼저" 용어 풀이 10장, 목소리 · 영상 실제 제작 사례 6장 포함) |
| `thumb.jpg` | 목록 카드 썸네일 (1200×630, 8F 다품종 라인 3D 층) |
| `COVER_ch06.md` | 글 표지 그림 지시문 (고해상도 16비트 RPG 픽셀아트) |
| `IMG_ch06.md` | 이미지 제작 명세서 |

다시 만들기: `tools/lab_build/pages/p_ch06.py`(해설) · `tools/lab_build/pages/s_ch06.py`(슬라이드) (형식: ai-lab-explainer-plain v1.6 · 낮의 연구실)

글 · 안상선 ((주)M-Robo 대표) · 교재의 요약 · 해설이며 원문을 대신하지 않습니다. 캐릭터 설정 · 그림은 저작권자 허락 없이 사용할 수 없습니다.
