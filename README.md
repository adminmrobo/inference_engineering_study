**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 인퍼런스 스터디 북 — 연구실 식구들과 읽는 『Inference Engineering』

> AI 모델을 더 빠르고, 더 싸고, 더 안정적으로 돌리려면 무엇을 알아야 할까?

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)을 10주 동안 주차마다 **교재 한 꼭지 + 논문 한 편**씩 읽고, 연구실 식구들(박사 · 조수(하루) · 초파리 연구원 · 주판봇 · 인턴 시아 · 인턴 모아, 그리고 방청석의 미공개 셋)이 진행하는 해설 페이지로 만든 스터디 북입니다.

> **여기 포스팅은 스터디 멤버의 발표자료가 아닌 ahnboat.xyz 주인장 안상선이 직접 정리한 자료입니다.**

- **표지·목차 (바로 읽기):** https://adminmrobo.github.io/inference_engineering_study/
- 주차별 해설은 모두 이 저장소의 폴더 하나씩입니다. 예전 주차별 저장소(`inference_engineering_study_week_…`)는 그대로 남아 있지만, 이제 이 저장소의 폴더가 정식 주소입니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 인퍼런스 공장 — 층 = 주차, 색 띠 = 책의 장

표지(목차) 첫 화면은 GPU로 답(토큰)을 만드는 3D 공장 건물입니다. 층을 누르면 그 층의 공정과 해설이 열리고, 각 해설 페이지 첫 화면에는 그 페이지가 맡은 층이 3D로 나와 기계 번호로 해설 단계를 안내합니다.

| 층 | 공정 | 주차 · 장 |
|---|---|---|
| RF 옥상 연구 전망대 | 공장 밖을 내다본다 — 부록 · 특별편 | 부록 |
| 10F 운영 관제 · 출하장 | 멈추지 않게 운영하고 손님에게 내보낸다 | 10주차 · 7장 운영 |
| 9F 출하 준비실 | 포장하고, 늘렸다 줄였다 — 컨테이너와 자동 확장 | 9주차 · 7장 운영 |
| 8F 다품종 라인 | 글만이 아니다 — 그림 · 소리 · 영상을 받고 내보내는 라인 | 8주차 · 6장 입출력 유형 |
| 7F 튜닝 공방 ② | 다시 쓰고, 나눠 싣고, 갈라 세운다 — 캐시 · 병렬화 · 분리 | 7주차 · 5장 최적화 기법 |
| 6F 튜닝 공방 ① | 같은 기계로 더 빨리 — 숫자를 줄이고, 초안을 먼저 쓰고 검수한다 | 6주차 · 5장 최적화 기법 |
| 5F 엔진 제어실 | 기계를 움직이는 소프트웨어 — CUDA부터 추론 엔진, 부하 시험까지 | 5주차 · 4장 소프트웨어 |
| 4F GPU 기계실 | 공장의 엔진룸 — GPU의 구조와 세대, 빌려 쓰는 단위 | 4주차 · 3장 하드웨어 |
| 3F 병목 진단실 | 느린 곳을 찾는다 — 계산이 막혔나, 메모리 통로가 막혔나 | 3주차 · 2장 모델 |
| 2F 모델 조립 라인 | 모델이라는 기계를 뜯어 본다 — 토큰 하나가 층을 지나 다음 토큰이 되기까지 | 2주차 · 2장 모델 |
| 1F 정문 · 설계실 | 주문 접수와 설계 — 무엇을, 누구에게, 어떤 눈금으로 만들지 정한다 | 1주차 · 서문 · 0장 · 1장 |

## 그래서, GPU로 LLM을 어떻게 돌리나 — 추론 공정 제어판

책 한 권을 한 장으로 줄인 순서입니다. 목차 첫 화면에 전체가 있고, 해설 페이지마다 첫 화면(공장 층 아래)에 **"그래서 이 편에서 돌리는 다이얼은?"** 상자가 다시 나와 그 편이 맡은 단계와 다이얼에 불이 켜집니다.

| 단계 | 하는 일 |
|---|---|
| ① 목표 정하기 | 빨리(지연시간) · 많이(처리량) · 싸게(비용) 중 무엇을 먼저 지킬까 |
| ② 모델 성질 보기 | 질문 읽기(프리필)는 계산이, 한 토큰씩 쓰기(디코드)는 메모리 통로가 막힌다 |
| ③ 기계 맞추기 | 모델이 VRAM에 들어가나, 메모리 대역폭은 충분한가 |
| ④ 다이얼 돌리기 | 배치 · 정밀도(양자화) · KV 캐시 · 나눠 싣기(병렬화·분리) · 계산 방식(커널) |
| ⑤ 재고 병목 찾기 | 계기판(TTFT · TPS · P99)과 루프라인으로 막힌 곳을 찾고 → 다시 ②로 |

다이얼 다섯은 설명을 위해 묶은 것이며 책의 공식 분류는 아닙니다. 업계 말로는 추론 최적화 · 서빙 최적화(inference optimization)라고 부릅니다. 데이터는 `tools/lab_build/series.py`의 `FLOW` · `DIALS` · `CARDS`.

## 목록 카드 한 틀 (썸네일 · 제목 · 소개)

ahnboat.xyz 카탈로그 등 목록에 나가는 카드는 모든 편이 같은 틀을 씁니다. 기준 파일은 루트의 [`catalog_cards.json`](catalog_cards.json)이고, 목록은 **책의 장 순서**로 묶습니다.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **제목**: 교재 `{장} · {제목}` (예: 2장 후반 · 병목을 찾아라), 논문 `{장} 논문 · {제목} ({논문 이름})` (예: 2장 논문 · 번개 어텐션 (FlashAttention))
- **소개 한 줄**: "이 편을 읽으면 …할 수 있습니다."
- 짝 저장소(스터디 보드 · 발표 자료)의 카드 그림은 `cards/`에 같은 틀로 둡니다.

## 다시 만드는 순서

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 목차

| 주차 | 구분 | 제목 | 폴더 | 상태 |
|---|---|---|---|---|
| 1주차 | 교재 · 서문 | 추론은 이제 모두의 일 | [week_01_textbook_preface](week_01_textbook_preface/) | 연구실판 완성 (확장판) |
| 1주차 | 교재 · 0장 | 추론이란 무엇인가 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 연구실판 완성 (확장판) |
| 1주차 | 교재 · 1장 | 시작 전에 정할 것 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 연구실판 완성 (확장판) |
| 1주차 | 논문 · 논문 1 | 라이브벤치 — 새 시험지로만 재는 성적표 | [week_01_article_01](week_01_article_01/) | 연구실판 완성 (확장판) |
| 2주차 | 교재 · 2장 전반 | 모델 속 들여다보기 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 연구실판 완성 (확장판) |
| 2주차 | 논문 · 논문 1 | 트랜스포머 — 어텐션만으로 충분하다 | [week_02_article_01](week_02_article_01/) | 연구실판 완성 (확장판) |
| 3주차 | 교재 · 2장 후반 | 병목을 찾아라 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 연구실판 완성 (확장판 · 본문 다시 씀 · 시뮬레이터 쉬운 해설판) |
| 3주차 | 논문 · 논문 1 | 번개 어텐션 — 창고를 덜 오가면 빨라진다 | [week_03_article_01](week_03_article_01/) | 연구실판 완성 (확장판) |
| 4주차 | 교재 · 3장 | GPU 기계실 — 하드웨어 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 연구실판 완성 (확장판) |
| 4주차 | 논문 · 논문 1 | 루프라인 — 지붕 두 개로 성능의 상한을 그린다 | [week_04_article_01](week_04_article_01/) | 연구실판 완성 (확장판) |
| 5주차 | 교재 · 4장 | 엔진 제어실 — 추론 소프트웨어 네 층 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 연구실판 완성 (비전공자판) |
| 5주차 | 논문 · 논문 1 | 페이지드 어텐션 — KV 캐시를 서랍처럼 나눠 담는다 | [week_05_article_01](week_05_article_01/) | 연구실판 완성 (비전공자판) |
| 6주차 | 교재 · 5장 전반 | 튜닝 공방 ① — 숫자를 줄이고, 초안을 먼저 쓴다 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 연구실판 완성 (비전공자판) |
| 6주차 | 논문 · 논문 1 | 한 번에 쓰는 초안 — DFlash 추측 디코딩 | [week_06_article_01](week_06_article_01/) | 연구실판 완성 (비전공자판) |
| 7주차 | 교재 · 5장 후반 | 최적화 기법 ② 캐시·병렬화·분리 | `week_07_textbook_ch05_p3_to_end/` (예정) | 준비 중 |
| 7주차 | 논문 · 논문 1 | SGLang (예정) | `week_07_article_01/` (예정) | 준비 중 |
| 8주차 | 교재 · 6장 | 입출력 유형 | `week_08_textbook_ch06/` (예정) | 준비 중 |
| 8주차 | 논문 · 논문 1 | LLaVA (예정) | `week_08_article_01/` (예정) | 준비 중 |
| 9주차 | 교재 · 7장 전반 | 운영 ① 컨테이너·자동 확장 | `week_09_textbook_ch07_p1_p2/` (예정) | 준비 중 |
| 9주차 | 논문 · 논문 1 | Orca (예정) | `week_09_article_01/` (예정) | 준비 중 |
| 10주차 | 교재 · 7장 후반 | 운영 ② 멀티 클라우드·배포·클라이언트 | `week_10_textbook_ch07_p3_to_end/` (예정) | 준비 중 |
| 10주차 | 논문 · 논문 1 | AgentDojo (예정) | `week_10_article_01/` (예정) | 준비 중 |
| 부록 | 부록 A | 특별편 1 (주제 준비 중) | `special_01/` (예정) | 준비 중 |
| 부록 | 부록 B | 특별편 2 (주제 준비 중) | `special_02/` (예정) | 준비 중 |
| 부록 | 부록 C | 특별편 3 (선택, 주제 준비 중) | `special_03/` (예정) | 준비 중 |

## 규칙

- 폴더 이름 = 옛 저장소 이름에서 `inference_engineering_study_`를 뺀 것: `week_{주차}_textbook_{장·범위}`, `week_{주차}_article_{번호}`, 부록은 `special_{번호}`.
- 한 주에 장이 바뀌면 장마다 따로 만든다(예: 3장, 5장, 7장). 큰 장은 범위로 나눈다(`_p1_p2`, `_p3_to_end`).
- 3주차 교재편(`week_03_textbook_ch02_p3_to_end/`)은 먼저 완성된 원본을 옮긴 뒤, 확장판에서 본문 문장까지 쉬운 말로 다시 썼다(바꾼 문장 목록은 `tools/lab_build/ext/w03t_repl.py`). "캐릭터 춤춰" GPU 시뮬레이터는 구성은 그대로 두고 해석 · 설명만 쉽게 고친 쉬운 해설판(v14)을 이 폴더(`gpu_dance_simulator.html`)에 두고, 해설 페이지의 링크도 여기로 바꿨다. 고치는 도구는 `tools/lab_build/sim_extend.py`(원본: 슬라이드 저장소의 v13).
- 나머지 페이지는 연구실 해설 스킬(ai-lab-explainer v1.12, 캐릭터 팩 1.4) 규격으로 식구 전원이 나오도록 다시 적용했다.
- 모든 페이지는 스킬 v1.14 "낮의 연구실"(흰 배경)이다. 생성기로 만드는 페이지(1·4주차, 목차)는 `light.css`를 바로 쓰고, 옮겨 온 2·3주차 페이지는 `daylight.py`로 흰 화면 색을 덧입혔다(그림 코드에 색이 박힌 그래프·도식은 어두운 모니터 화면으로 둠). 외국어판(`*.en.html` 등)은 이전 판 그대로다.
- 4주차부터 페이지마다 30분 코스(핵심 단계 바로가기)와 강의자용 부록(퀴즈 정답·해설)을 둔다.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6주차부터 비전공자판 v1.6: 페이지 머리에 스킬 표기(`ahnboat:skill`)와 픽셀 깨짐 보정(px-fix v1), 교재는 5장을 범위별 폴더(`week_06_textbook_ch05_01` = 도입 · 5.1 · 5.2)로 나눈다.
- 5주차부터 비전공자판(ai-lab-explainer-plain v1.1): 처음 오신 분께 3줄 요약, 단계마다 왜 이 방법 · 조수가 대신 묻는 수식 · 실험 앞 대화 · 업무에서는 · 인턴 시아 · 모아의 다시 말하기 · 방청석 X1~X3 질문, AI 판단 코너, 코드는 접기 상자로. 공용 조각은 `plain.py`.
- 페이지는 단일 HTML(외부 요청은 글꼴과, 첫 화면 공장 3D의 three.js뿐 — 불러오지 못해도 층·기계 목록 안내는 그대로 동작), 페이지마다 지식 색인(`#kg`)과 온톨로지·서지 꾸러미(`#export`)가 있다.
- 글 표지는 지금 대체 표지(여섯 식구 표정 그림 줄 세우기)이고, 그림 지시문은 폴더마다 `COVER_*.md`에 있다.

## 다시 만들기

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

캐릭터 그림은 `adminmrobo/ahnboat_lab_explainer`의 캐릭터 팩(`LAB_PACK` 환경 변수로 위치 지정)에서 읽습니다.

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표 · 교재와 논문의 요약·해설이며 원문을 대신하지 않습니다. 캐릭터 설정·그림은 저작권자 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="en"></a>

# Inference Study Book — *Inference Engineering*, read with the lab crew

> What do you need to know to run AI models faster, cheaper, and more reliably?

This is a study book for ***Inference Engineering*** (Philip Kiely, Baseten Books, 2026), read over 10 weeks with **one textbook section and one paper each week**. It was made into a commentary page run by the lab crew (Doctor · Assistant (Haru) · Fruit Fly Researcher · AbaBot · Intern Sia · Intern Moa, plus the audience of Secret members).

> **This post is not a presentation from a study member; it was compiled directly by the site owner, Ahn Sangsun (ahnboat.xyz).**

- **Cover and table of contents (start reading):** https://adminmrobo.github.io/inference_engineering_study/index.en.html
- Each week's commentary is a folder in this repository. The old per-week repositories (`inference_engineering_study_week_…`) remain, but the folders in this repository are now the official address.

## Language

This series is available in Korean (original) and six translated languages.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first open the Korean page, if your browser language is supported, it switches to that language's version. Opening a translated URL keeps you on it.
- Append `?lang=en` (or similar) to the URL to open that language directly.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference factory — floors = weeks, colored bands = book chapters

The cover (table of contents) first screen is a 3D factory building that produces answers (tokens) with GPUs. Click a floor to open its processes and commentary; each commentary page's first screen shows that page's floor in 3D, with numbered machines guiding you through the steps.

| Layer | Process | Week · chapter |
|---|---|---|
| RF rooftop research lookout | Looking outside the factory — appendix · special | Appendix |
| 10F operations control · shipping dock | Keep it running and deliver to customers | Week 10 · Chapter 7 operations |
| 9F shipping preparation room | Package, scale up and down — containers and autoscaling | Week 9 · Chapter 7 operations |
| 8F multi-product line | Not just text — a line that takes and emits images, sound, and video | Week 8 · Chapter 6 input/output types |
| 7F tuning workshop ② | Rewrite, split and ship, branch and scale — caching · parallelism · disaggregation | Week 7 · Chapter 5 optimization techniques |
| 6F tuning workshop ① | Faster on the same machine — shrink numbers, draft first, then verify | Week 6 · Chapter 5 optimization techniques |
| 5F Engine Control Room | The software that moves the machines — from CUDA to inference engines and load testing | Week 5 · Chapter 4 Software |
| 4F GPU machine room | The factory's engine room — GPU structure, generations, and the units you rent | Week 4 · Chapter 3 Hardware |
| 3F Bottleneck Diagnosis Room | Find what is slow — is the computation stuck, or the memory passage? | Week 3 · Chapter 2 Model |
| 2F Model Assembly Line | Taking the model machine apart — from one token passing through layers to becoming the next token | Week 2 · Chapter 2 Model |
| 1F Front Gate · Design Room | Order intake and design — deciding what to build, for whom, and on what scale | Week 1 · Preface · Chapter 0 · Chapter 1 |

## So, how do we run an LLM on a GPU — the inference process control panel

The whole book condensed into one sequence. The table of contents on the first screen shows everything, and each explanation page repeats the **"Which dials does this part turn?"** box on its first screen (under the factory floor), lighting up the stages and dials that part covers.

| Stage | What it does |
|---|---|
| ① Set the goal | Which to protect first: fast (latency), many (throughput), or cheap (cost)? |
| ② Look at the model's nature | Reading the prompt (prefill) is compute-bound; generating one token at a time (decode) is blocked by memory bandwidth |
| ③ Match the machine | Does the model fit in VRAM, and is memory bandwidth sufficient? |
| ④ Turn the dials | Batch · precision (quantization) · KV cache · splitting the load (parallelism and disaggregation) · compute method (kernels) |
| ⑤ Find the bottleneck again | Use the gauges (TTFT · TPS · P99) and the roofline to find the blockage → back to ② |

The five dial groups are bundled for explanation and are not the book's official classification. In industry terms this is inference optimization · serving optimization. Data lives in `tools/lab_build/series.py`: `FLOW` · `DIALS` · `CARDS`.

## Catalog card template (thumbnail · title · summary)

Cards shown in catalogs such as ahnboat.xyz follow the same template for every installment. The reference file is [`catalog_cards.json`](catalog_cards.json) at the root, and the catalog groups them in **book chapter order**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Title**: textbook `{chapter} · {title}` (e.g., Chapter 2 later half · Finding the bottleneck); paper `{chapter} paper · {title} ({paper name})` (e.g., Chapter 2 paper · Lightning attention (FlashAttention)).
- **One-line summary**: "After reading this, you will be able to …"
- Card images in the companion repository (study board · presentation materials) are kept in `cards/` with the same template.

## How to rebuild

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Contents

| Week | Type | Title | Folder | State |
|---|---|---|---|---|
| Week 1 | Textbook · Preface | Inference is now for everyone | [week_01_textbook_preface](week_01_textbook_preface/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 0 | What is inference? | [week_01_textbook_ch00](week_01_textbook_ch00/) | Lab edition complete (extended edition) |
| Week 1 | Textbook · Chapter 1 | What to decide before starting | [week_01_textbook_ch01](week_01_textbook_ch01/) | Lab edition complete (extended edition) |
| Week 1 | Paper · Paper 1 | LiveBench — a report card measured only with new test sheets | [week_01_article_01](week_01_article_01/) | Lab edition complete (extended edition) |
| Week 2 | Textbook · Chapter 2 first half | Looking inside the model | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Lab edition complete (extended edition) |
| Week 2 | Paper · Paper 1 | Transformer — attention alone is enough | [week_02_article_01](week_02_article_01/) | Lab edition complete (extended edition) |
| Week 3 | Textbook · Chapter 2 later half | Find the bottleneck | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Lab edition complete (extended edition · body rewritten · simpler simulator explanation) |
| Week 3 | Paper · Paper 1 | Lightning Attention — fewer trips to the warehouse make it faster | [week_03_article_01](week_03_article_01/) | Lab edition complete (extended edition) |
| Week 4 | Textbook · Chapter 3 | GPU machine room — hardware | [week_04_textbook_ch03](week_04_textbook_ch03/) | Lab edition complete (extended edition) |
| Week 4 | Paper · Paper 1 | Roofline — drawing the performance ceiling with two roofs | [week_04_article_01](week_04_article_01/) | Lab edition complete (extended edition) |
| Week 5 | Textbook · Chapter 4 | Engine control room — four layers of inference software | [week_05_textbook_ch04](week_05_textbook_ch04/) | Lab edition complete (non-specialist edition) |
| Week 5 | Paper · Paper 1 | PagedAttention — storing the KV cache in divided drawers | [week_05_article_01](week_05_article_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Textbook · Chapter 5 first part | Tuning workshop ① — reduce the numbers and write the draft first | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Lab edition complete (non-specialist edition) |
| Week 6 | Paper · Paper 1 | Draft in one go — DFlash speculative decoding | [week_06_article_01](week_06_article_01/) | Lab edition complete (non-specialist edition) |
| Week 7 | Textbook · Chapter 5 later part | Optimization techniques ② caching, parallelism, disaggregation | `week_07_textbook_ch05_p3_to_end/` (planned) | In preparation |
| Week 7 | Paper · Paper 1 | SGLang (planned) | `week_07_article_01/` (planned) | In preparation |
| Week 8 | Textbook · Chapter 6 | Input/output types | `week_08_textbook_ch06/` (planned) | In preparation |
| Week 8 | Paper · Paper 1 | LLaVA (planned) | `week_08_article_01/` (planned) | In preparation |
| Week 9 | Textbook · Chapter 7 first part | Operations ① containers and autoscaling | `week_09_textbook_ch07_p1_p2/` (planned) | In preparation |
| Week 9 | Paper · Paper 1 | Orca (planned) | `week_09_article_01/` (planned) | In preparation |
| Week 10 | Textbook · Chapter 7 later part | Operations ② multi-cloud, deployment, clients | `week_10_textbook_ch07_p3_to_end/` (planned) | In preparation |
| Week 10 | Paper · Paper 1 | AgentDojo (planned) | `week_10_article_01/` (planned) | In preparation |
| Appendix | Appendix A | Special 1 (topic in preparation) | `special_01/` (planned) | In preparation |
| Appendix | Appendix B | Special 2 (topic in preparation) | `special_02/` (planned) | In preparation |
| Appendix | Appendix C | Special 3 (optional, topic in preparation) | `special_03/` (planned) | In preparation |

## Rules

- Folder name = old repository name with `inference_engineering_study_` removed: `week_{week}_textbook_{chapter/range}`, `week_{week}_article_{number}`, appendices are `special_{number}`.
- When a week changes chapter, each chapter gets its own folder (e.g., Chapter 3, Chapter 5, Chapter 7). Large chapters are split by range (`_p1_p2`, `_p3_to_end`).
- The Week 3 textbook installment (`week_03_textbook_ch02_p3_to_end/`) first moved over the finished original, then the extended edition rewrote the body text in plainer language (list of changed sentences in `tools/lab_build/ext/w03t_repl.py`). The "Dancing character" GPU simulator keeps its structure and only has its interpretation and explanations simplified in the easy-explanation edition (v14), placed in this folder (`gpu_dance_simulator.html`), and the explanation page links were changed to point here. The editing tool is `tools/lab_build/sim_extend.py` (original: v13 in the slide repository).
- The remaining pages were re-applied to the lab explainer skill spec (ai-lab-explainer v1.12, character pack 1.4) so that the whole family appears.
- All pages use skill v1.14 "Daylight lab" (white background). Pages generated by the tool (Weeks 1 and 4, contents) use `light.css` directly, and migrated Week 2–3 pages had a white-screen color overlay applied via `daylight.py` (graphs and diagrams with colors baked into their figure code remain on a dark monitor screen). Foreign-language editions (`*.en.html` etc.) remain as in the previous version.
- From Week 4 on, each page has a 30-minute course (shortcuts to core stages) and an instructor appendix (quiz answers and explanations).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- From Week 6 on, the non-specialist edition v1.6: the page header carries the skill notation (`ahnboat:skill`) and pixel-distortion correction (px-fix v1); the textbook splits Chapter 5 into range folders (`week_06_textbook_ch05_01` = intro · 5.1 · 5.2).
- From Week 5 on, the non-specialist edition (ai-lab-explainer-plain v1.1): a 3-line summary for first-time readers, per stage: why this method · the assistant's formula questions · pre-experiment conversation · in work · intern Sia · Moa's restatement · audience questions X1–X3, an AI judgment corner, and code in collapsible boxes. Shared fragments are in `plain.py`.
- Pages are single HTML files (external requests only for the font and, on the first-screen factory 3D, three.js — if it fails to load, the floor and machine list guidance still works), and each page has a knowledge index (`#kg`) and an ontology & bibliography package (`#export`).
- The article cover is currently a placeholder cover (six family expressions lined up in a row), and the image directions are in `COVER_*.md` in each folder.

## Rebuilding

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Character images are read from the character pack in `adminmrobo/ahnboat_lab_explainer` (location set by the `LAB_PACK` environment variable).

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc. · Summaries and explanations of the textbook and papers; they do not replace the originals. Character settings and images may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 推理学习手册 — 实验室伙伴一起读的《Inference Engineering》

> 要想让AI模型跑得更快、更便宜、更稳定，需要了解什么？

这是一本学习手册，用10周时间，每周阅读《Inference Engineering》（Philip Kiely, Baseten Books, 2026）的**一节教材 + 一篇论文**，由实验室伙伴（博士 · 助手（Haru） · 果蝇研究员 · 算盘宝 · 实习生西娅 · 实习生茉雅，以及旁听席上的未公开成员）推进的解说页面组成。

> **本页面不是学习小组成员的发表资料，而是ahnboat.xyz站长安相善亲自整理的资料。**

- **封面 · 目录（直接阅读）：** https://adminmrobo.github.io/inference_engineering_study/index.zh.html
- 每周的解说都是本仓库中的一个文件夹。旧的每周仓库（`inference_engineering_study_week_…`）仍然保留，但现在本仓库中的文件夹才是正式地址。

## 语言

本系列有韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入时则保持原样。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推理工厂 — 层 = 周，色带 = 书的章节

封面（目录）首屏是用GPU生产答案（词元）的3D工厂大楼。点击楼层会打开该层的工序与解说，每个解说页面首屏也会用3D显示该页面所负责的楼层，并通过机器编号指引解说步骤。

| 层 | 工序 | 周 · 章 |
|---|---|---|
| RF 屋顶研究瞭望台 | 眺望工厂之外 — 附录 · 特别篇 | 附录 |
| 10F 运营控制 · 出货台 | 保持不停机，并交付给用户 | 第10周 · 第7章 运营 |
| 9F 出货准备室 | 打包，伸缩 — 容器与自动扩缩 | 第9周 · 第7章 运营 |
| 8F 多品种产线 | 不只是文字 — 接收并输出图像 · 声音 · 视频的产线 | 第8周 · 第6章 输入输出类型 |
| 7F 调优工坊 ② | 重新使用，分批装载，分开设立 — 缓存 · 并行化 · 分离 | 第7周 · 第5章 优化技术 |
| 6F 调优工坊 ① | 同一台机器更快 — 压缩数字，先用草稿再验证 | 第6周 · 第5章 优化技术 |
| 5F 引擎控制室 | 驱动机器的软件 — 从 CUDA 到推理引擎，再到负载测试 | 第 5 周 · 第 4 章 软件 |
| 4F GPU机房 | 工厂的发动机舱 — GPU的结构与世代、租用单位 | 第 4 周 · 第 3 章 硬件 |
| 3F 瓶颈诊断室 | 找到慢的地方 — 是计算卡住了，还是内存通道堵住了 | 第 3 周 · 第 2 章 模型 |
| 2F 模型装配线 | 拆开模型这台机器看看——一个 token 如何穿过各层，变成下一个 token | 第 2 周 · 第 2 章 模型 |
| 1F 大门 · 设计室 | 接单与设计——决定做什么、给谁用、用什么标尺来做 | 第 1 周 · 序言 · 第 0 章 · 第 1 章 |

## 那么，如何用 GPU 运行 LLM——推理工序控制面板

这是把一整本书压缩成一张图的顺序。目录首页有全貌，每个讲解页的首屏（工厂楼层下方）都会再次出现 **“这一篇要转的旋钮是？”** 框，该篇负责的环节和旋钮会亮起。

| 阶段 | 要做的事 |
|---|---|
| ① 确定目标 | 快（延迟）· 多（吞吐）· 省（成本）中，先守住哪一个？ |
| ② 查看模型特性 | 读取问题（预填充）靠计算，逐个词元输出（解码）则卡在内存通道 |
| ③ 匹配机器 | 模型能否装进 VRAM？内存带宽是否充足？ |
| ④ 转动旋钮 | 批处理 · 精度（量化）· KV 缓存 · 分散装载（并行化·分离）· 计算方式（内核） |
| ⑤ 复查瓶颈 | 用仪表盘（TTFT · TPS · P99）和 Roofline 找出卡住的地方 → 再回到 ② |

五个旋钮是为了说明而归类的，并非本书的正式分类。业内通常称为推理优化 · 服务优化（inference optimization）。数据位于 `tools/lab_build/series.py` 的 `FLOW` · `DIALS` · `CARDS`。

## 列表卡片的统一版式（缩略图 · 标题 · 简介）

ahnboat.xyz 目录等列表中出现的卡片，所有篇章都采用同一版式。基准文件是根目录的 [`catalog_cards.json`](catalog_cards.json)，列表按**书的章节顺序**分组。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **标题**：教材为 `{章} · {标题}`（例：第 2 章后半 · 找出瓶颈），论文为 `{章} 论文 · {标题} ({论文名})`（例：第 2 章 论文 · 闪电注意力 (FlashAttention)）
- **简介一行**：“读完这一篇，你就能……”
- 配套仓库（学习板 · 演示材料）的卡片图放在 `cards/` 中，采用同一版式。

## 重新生成的顺序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目录

| 周次 | 类别 | 标题 | 文件夹 | 状态 |
|---|---|---|---|---|
| 第 1 周 | 教材 · 序言 | 推理如今人人都会做 | [week_01_textbook_preface](week_01_textbook_preface/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 0 章 | 什么是推理 | [week_01_textbook_ch00](week_01_textbook_ch00/) | 实验室版完成（扩展版） |
| 第 1 周 | 教材 · 第 1 章 | 开始前先决定的事 | [week_01_textbook_ch01](week_01_textbook_ch01/) | 实验室版完成（扩展版） |
| 第 1 周 | 论文 · 论文 1 | LiveBench——只用新试卷测的成绩单 | [week_01_article_01](week_01_article_01/) | 实验室版完成（扩展版） |
| 第 2 周 | 教材 · 第 2 章前半 | 窥探模型内部 | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 实验室版完成（扩展版） |
| 第 2 周 | 论文 · 论文 1 | Transformer——只靠注意力就够了 | [week_02_article_01](week_02_article_01/) | 实验室版完成（扩展版） |
| 第 3 周 | 教材 · 第 2 章后半 | 找出瓶颈 | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 实验室版完成（扩展版 · 正文重写 · 模拟器通俗讲解版） |
| 第 3 周 | 论文 · 论文 1 | 闪电注意力 — 少跑仓库就更快 | [week_03_article_01](week_03_article_01/) | 实验室版完成（扩展版） |
| 第 4 周 | 教材 · 第 3 章 | GPU 机房——硬件 | [week_04_textbook_ch03](week_04_textbook_ch03/) | 实验室版完成（扩展版） |
| 第 4 周 | 论文 · 论文 1 | Roofline——用两个屋顶画出性能上限 | [week_04_article_01](week_04_article_01/) | 实验室版完成（扩展版） |
| 第 5 周 | 教材 · 第 4 章 | 引擎控制室——推理软件的四层 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 实验室版完成（非专业版） |
| 第 5 周 | 论文 · 论文 1 | 分页注意力——像抽屉一样分装 KV 缓存 | [week_05_article_01](week_05_article_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 教材 · 第 5 章前半 | 调优工坊 ① ——减少数字，先写初稿 | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 实验室版完成（非专业版） |
| 第 6 周 | 论文 · 论文 1 | 一次写完的初稿——DFlash 推测解码 | [week_06_article_01](week_06_article_01/) | 实验室版完成（非专业版） |
| 第 7 周 | 教材 · 第 5 章后半 | 优化技术 ② 缓存·并行化·分离 | `week_07_textbook_ch05_p3_to_end/`（计划中） | 准备中 |
| 第 7 周 | 论文 · 论文 1 | SGLang（计划中） | `week_07_article_01/`（计划中） | 准备中 |
| 第 8 周 | 教材 · 第 6 章 | 输入输出类型 | `week_08_textbook_ch06/`（计划中） | 准备中 |
| 第 8 周 | 论文 · 论文 1 | LLaVA（计划中） | `week_08_article_01/`（计划中） | 准备中 |
| 第 9 周 | 教材 · 第 7 章前半 | 运维 ① 容器·自动扩展 | `week_09_textbook_ch07_p1_p2/`（计划中） | 准备中 |
| 第 9 周 | 论文 · 论文 1 | Orca（计划中） | `week_09_article_01/`（计划中） | 准备中 |
| 第 10 周 | 教材 · 第 7 章后半 | 运维 ② 多云·部署·客户端 | `week_10_textbook_ch07_p3_to_end/`（计划中） | 准备中 |
| 第 10 周 | 论文 · 论文 1 | AgentDojo（计划中） | `week_10_article_01/`（计划中） | 准备中 |
| 附录 | 附录 A | 特别篇 1（主题准备中） | `special_01/`（计划中） | 准备中 |
| 附录 | 附录 B | 特别篇 2（主题准备中） | `special_02/`（计划中） | 准备中 |
| 附录 | 附录 C | 特别篇 3（可选，主题准备中） | `special_03/`（计划中） | 准备中 |

## 规则

- 文件夹名 = 旧仓库名去掉 `inference_engineering_study_`：`week_{周}_textbook_{章·范围}`、`week_{周}_article_{编号}`，附录为 `special_{编号}`。
- 若某周的章节变化，则每章单独建立（如第 3、5、7 章）。大章节按范围拆分（`_p1_p2`、`_p3_to_end`）。
- 第 3 周教材篇（`week_03_textbook_ch02_p3_to_end/`）先迁入已完成的原版，再在扩展版中把正文句子也改写成通俗语言（改写清单见 `tools/lab_build/ext/w03t_repl.py`）。“角色跳舞”GPU 模拟器保持结构不变，仅修改解释与说明，将通俗讲解版（v14）放在此文件夹（`gpu_dance_simulator.html`），讲解页的链接也改指这里。修改工具为 `tools/lab_build/sim_extend.py`（原版：幻灯片仓库中的 v13）。
- 其余页面已按实验室讲解技能（ai-lab-explainer v1.12，角色包 1.4）规格重新应用，全体家人角色都会出场。
- 所有页面都采用技能 v1.14 “白天的实验室”（白色背景）。由生成器制作的页面（第 1、4 周，目录）直接使用 `light.css`，迁移过来的第 2、3 周页面则用 `daylight.py` 叠加白色画面配色（图形代码中已写死颜色的图表·示意图保留为深色显示器画面）。外文版（`*.en.html` 等）保持之前的版本。
- 从第 4 周起，每页都有 30 分钟路线（核心步骤快捷入口）和面向讲师的附录（测验答案·解说）。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第 6 周起采用非专业版 v1.6：页面顶部标注技能（`ahnboat:skill`），加入像素错位修正（px-fix v1）；教材将第 5 章按范围拆分为文件夹（`week_06_textbook_ch05_01` = 引言 · 5.1 · 5.2）。
- 第 5 周起采用非专业版（ai-lab-explainer-plain v1.1）：为初次阅读者提供 3 行摘要，每个步骤包括“为什么用这个方法”·助手代替提问的公式·实验前对话·在工作中·实习生西娅·茉雅的复述·旁听席 X1–X3 提问，并加入 AI 判断角，代码放入折叠框。公共片段位于 `plain.py`。
- 页面为单个 HTML（外部请求仅有字体和首屏工厂 3D 的 three.js——即使无法加载，楼层与机器列表的导览也照常工作）。每页都有知识索引（`#kg`）和本体·文献包（`#export`）。
- 文章封面目前是替代封面（六位家人表情图排成一排），封面图的指示文本位于各文件夹的 `COVER_*.md` 中。

## 重新制作

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

角色图读取自 `adminmrobo/ahnboat_lab_explainer` 的角色包（通过 `LAB_PACK` 环境变量指定位置）。

作者 · 安尚善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO · 教材与论文的摘要和讲解，不替代原文。未经版权所有者许可，不得使用角色设定与图片。

---

<a id="ja"></a>

# 推論スタディブック — 研究室のみんなで読む『Inference Engineering』

> AIモデルをもっと速く、安く、安定して動かすには、何を知っておくべきでしょうか？

『Inference Engineering』(Philip Kiely, Baseten Books, 2026)を10週間、週ごとに**教材の1章分 + 論文1本**ずつ読み、研究室の仲間(博士 · 助手(ハル) · ショウジョウバエ研究員 · アバボット · インターンのシア · インターンのモア、そして傍聴席の未公開3名)が進める解説ページにまとめた勉強会ブックです。

> **ここの投稿はスタディメンバーの発表資料ではなく、ahnboat.xyz の管理人 安相善 が直接まとめた資料です。**

- **表紙・目次(すぐ読む):** https://adminmrobo.github.io/inference_engineering_study/index.ja.html
- 週ごとの解説はすべてこのリポジトリのフォルダ1つずつです。以前の週別リポジトリ(`inference_engineering_study_week_…`)はそのまま残っていますが、今後はこのリポジトリのフォルダが正式なアドレスです。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部メニューの 🌐 言語選択ボックスや、右下の 🌐 バナーから選べます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入った場合は、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## 推論工場 — 階 = 週、色の帯 = 教材の章

表紙（目次）の最初の画面は、GPUで答え（トークン）を作る3Dの工場の建物です。階を押すと、その階の工程と解説が開きます。各解説ページの最初の画面には、そのページが担当する階が3Dで出て、機械の番号で解説のステップを案内します。

| 階層 | 工程 | 週 · 章 |
|---|---|---|
| RF屋上の研究展望台 | 工場の外を眺める — 付録・特別編 | 付録 |
| 10F 運用管制・出荷場 | 止まらないように運用し、お客さんへ届ける | 10週目 · 7章 運用 |
| 9F 出荷準備室 | 梱包して、伸ばしたり縮めたり — コンテナと自動スケール | 9週目 · 7章 運用 |
| 8F 多品種ライン | 文字だけではない — 画像・音・動画を受け取り、出すライン | 8週目 · 6章 入出力の種類 |
| 7F チューニング工房② | 書き直し、分けて載せ、分けて立てる — キャッシュ・並列化・分離 | 7週目 · 5章 最適化技法 |
| 6F チューニング工房① | 同じ機械でもっと速く — 数値を減らし、下書きを先に書いて検査する | 6週目 · 5章 最適化技法 |
| 5F エンジン制御室 | 機械を動かすソフトウェア — CUDAから推論エンジン、負荷試験まで | 第5週 · 第4章 ソフトウェア |
| 4F GPU機械室 | 工場のエンジンルーム — GPUの構造と世代、借りて使う単位 | 第4週 · 第3章 ハードウェア |
| 3F ボトルネック診断室 | 遅い場所を探す — 計算が詰まったのか、メモリの通路が詰まったのか | 第3週 · 第2章 モデル |
| 2F model assembly line | Taking apart the machine called a model — the path from one token through the layers to the next token | 第2週 · 第2章 モデル |
| 1F 正門 · 設計室 | 注文の受付と設計 — 何を、誰に、どんな目盛りで作るかを決める | 第1週 · 序文 · 第0章 · 第1章 |

## では、GPUでLLMをどう動かすか — 推論工程の制御盤

本1冊を1枚に縮めた順序です。目次の最初の画面に全体があり、解説ページの最初の画面（工場の階の下）に**「この編で回すダイヤルは？」**の箱が再び出て、その編が担う段階とダイヤルに明かりがつきます。

| 段階 | やること |
|---|---|
| ① 目標を決める | 速く（レイテンシ）・多く（スループット）・安く（コスト）のどれを先に守るか |
| ② モデルの性質を見る | 質問を読む（プリフィル）は計算が、1トークンずつ書く（デコード）はメモリの通路が詰まる |
| ③ 機械を合わせる | モデルがVRAMに入るか、メモリ帯域は十分か |
| ④ ダイヤルを回す | バッチ · 精度（量子化） · KVキャッシュ · 分けて載せる（並列化・分離） · 計算方式（カーネル） |
| ⑤ 再び詰まりを探す | 計器盤（TTFT · TPS · P99）とルーフラインで詰まった場所を探し → ②に戻る |

ダイヤル5つは説明のためにまとめたもので、本の公式な分類ではありません。業界の言葉では推論最適化 · サービング最適化（inference optimization）と呼びます。データは `tools/lab_build/series.py` の `FLOW` · `DIALS` · `CARDS`。

## 一覧カード1枚の型（サムネイル · タイトル ·紹介）

ahnboat.xyz のカタログなど一覧に出るカードは、すべての編が同じ型を使います。基準ファイルはルートの [`catalog_cards.json`](catalog_cards.json) で、一覧は**本の章の順**でまとめます。

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **タイトル**：教材 `{章} · {タイトル}`（例：第2章後半 · ボトルネックを探せ）、論文 `{章} 論文 · {タイトル} ({論文名})`（例：第2章 論文 · 稲妻アテンション (FlashAttention)）
- **紹介一行**：「この編を読むと…できます。」
- 姉妹リポジトリ（スタディボード · 発表資料）のカード画像は `cards/` に同じ型で置きます。

## 作り直す順序

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## 目次

| 週 | 区分 | タイトル | フォルダ | 状態 |
|---|---|---|---|---|
| 第1週 | 教材 · 序文 | 推論はもう皆の仕事 | [week_01_textbook_preface](week_01_textbook_preface/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第0章 | 推論とは何か | [week_01_textbook_ch00](week_01_textbook_ch00/) | 研究室版完成（拡張版） |
| 第1週 | 教材 · 第1章 | 始める前に決めること | [week_01_textbook_ch01](week_01_textbook_ch01/) | 研究室版完成（拡張版） |
| 第1週 | 論文 · 論文1 | LiveBench — 新しい試験用紙だけで測る成績表 | [week_01_article_01](week_01_article_01/) | 研究室版完成（拡張版） |
| 第2週 | 教材 · 第2章前半 | モデルの中をのぞく | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | 研究室版完成（拡張版） |
| 第2週 | 論文 · 論文1 | トランスフォーマー — アテンションだけで十分だ | [week_02_article_01](week_02_article_01/) | 研究室版完成（拡張版） |
| 第3週 | 教材 · 第2章後半 | ボトルネックを探せ | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | 研究室版完成（拡張版 · 本文を書き直し · シミュレーターのやさしい解説版） |
| 第3週 | 論文 · 論文1 | 稲妻アテンション — 倉庫への往復を減らせば速くなる | [week_03_article_01](week_03_article_01/) | 研究室版完成（拡張版） |
| 第4週 | 教材 · 第3章 | GPU機械室 — ハードウェア | [week_04_textbook_ch03](week_04_textbook_ch03/) | 研究室版完成（拡張版） |
| 第4週 | 論文 · 論文1 | ルーフライン — 屋根2つで性能の上限を描く | [week_04_article_01](week_04_article_01/) | 研究室版完成（拡張版） |
| 第5週 | 教材 · 第4章 | エンジン制御室 — 推論ソフトウェア4層 | [week_05_textbook_ch04](week_05_textbook_ch04/) | 研究室版完成（非専門家版） |
| 第5週 | 論文 · 論文1 | ページドアテンション — KVキャッシュを引き出しのように分けて入れる | [week_05_article_01](week_05_article_01/) | 研究室版完成（非専門家版） |
| 第6週 | 教材 · 第5章前半 | チューニング工房① — 数を減らし、下書きを先に書く | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | 研究室版完成（非専門家版） |
| 第6週 | 論文 · 論文1 | 一度に書く下書き — DFlash 投機的デコード | [week_06_article_01](week_06_article_01/) | 研究室版完成（非専門家版） |
| 第7週 | 教材 · 第5章後半 | 最適化技法② キャッシュ・並列化・分離 | `week_07_textbook_ch05_p3_to_end/`（予定） | 準備中 |
| 第7週 | 論文 · 論文1 | SGLang（予定） | `week_07_article_01/`（予定） | 準備中 |
| 第8週 | 教材 · 第6章 | 入出力の種類 | `week_08_textbook_ch06/`（予定） | 準備中 |
| 第8週 | 論文 · 論文1 | LLaVA（予定） | `week_08_article_01/`（予定） | 準備中 |
| 第9週 | 教材 · 第7章前半 | 運用① コンテナ・自動スケール | `week_09_textbook_ch07_p1_p2/`（予定） | 準備中 |
| 第9週 | 論文 · 論文1 | Orca（予定） | `week_09_article_01/`（予定） | 準備中 |
| 第10週 | 教材 · 第7章後半 | 運用② マルチクラウド・デプロイ・クライアント | `week_10_textbook_ch07_p3_to_end/`（予定） | 準備中 |
| 第10週 | 論文 · 論文1 | AgentDojo（予定） | `week_10_article_01/`（予定） | 準備中 |
| 付録 | 付録A | 特別編1（テーマ準備中） | `special_01/`（予定） | 準備中 |
| 付録 | 付録B | 特別編2（テーマ準備中） | `special_02/`（予定） | 準備中 |
| 付録 | 付録C | 特別編3（任意、テーマ準備中） | `special_03/`（予定） | 準備中 |

## ルール

- フォルダ名 = 旧リポジトリ名から `inference_engineering_study_` を除いたもの：`week_{週}_textbook_{章·範囲}`、`week_{週}_article_{番号}`、付録は `special_{番号}`。
- 同じ週で章が変わるときは章ごとに別に作る（例：第3章、第5章、第7章）。大きい章は範囲で分ける（`_p1_p2`、`_p3_to_end`）。
- 第3週教材編（`week_03_textbook_ch02_p3_to_end/`）は、先に完成した原本を移したあと、拡張版で本文の文章までやさしい言葉に書き直した（直した文の一覧は `tools/lab_build/ext/w03t_repl.py`）。「キャラクターが踊る」GPUシミュレーターは構成はそのままに、解釈・説明だけをやさしく直したやさしい解説版（v14）をこのフォルダ（`gpu_dance_simulator.html`）に置き、解説ページのリンクもここへ変えた。直すツールは `tools/lab_build/sim_extend.py`（原本はスライド・リポジトリのv13）。
- 残りのページは研究室解説スキル（ai-lab-explainer v1.12、キャラクターパック1.4）の規格で、家族全員が出るように作り直した。
- すべてのページはスキルv1.14「昼の研究室」（白い背景）。生成器で作るページ（1・4週、目次）は `light.css` をそのまま使い、移してきた2・3週のページは `daylight.py` で白い画面の色を重ねた（図のコードに色が入ったグラフ・図式は暗いモニター画面のまま）。外国語版（`*.en.html` など）は以前の版のままである。
- 第4週からページごとに30分コース（主要段階へのショートカット）と講師用の付録（クイズの答え・解説）を置く。
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 第6週からは非専門家版 v1.6：ページ頭にスキル表記（`ahnboat:skill`）とピクセル崩れ補正（px-fix v1）を置き、教材は第5章を範囲ごとのフォルダ（`week_06_textbook_ch05_01` = 導入 · 5.1 · 5.2）に分ける。
- 第5週からは非専門家版（ai-lab-explainer-plain v1.1）：初めての方に3行の要約、段階ごとに「なぜこの方法か」· 助手が代わりに聞く数式 · 実験の前の会話 · 業務では · インターンのシア · モアの言い直し · 傍聴席のX1〜X3の質問、AI判断コーナー、コードは折りたたみの箱に。共通部品は `plain.py`。
- ページは単一のHTML（外部リクエストはフォントと、最初の画面の工場3D用のthree.jsだけ — 読み込めなくても階・機械の一覧の案内はそのまま動く）。ページごとに知識索引（`#kg`）とオントロジー・書誌パッケージ（`#export`）がある。
- 本の表紙は今は代替の表紙（家族6人の表情の絵を並べたもの）で、絵の指示文はフォルダごとに `COVER_*.md` にある。

## 作り直し

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

キャラクターの絵は `adminmrobo/ahnboat_lab_explainer` のキャラクターパック（`LAB_PACK` 環境変数で場所を指定）から読みます。

著 · アン・サンソン（https://adminmrobo.github.io/who_am_i/who_am_i.html）· 株式会社M-Robo 代表 · 教材と論文の要約・解説であり、原文の代わりにはなりません。キャラクターの設定・絵は著作権者の許諾なしに使用できません。

---

<a id="uz"></a>

# Inference study book — tadqiqot xonasi bilan oʻqiladigan "Inference Engineering"

> AI modelini tezroq, arzonroq va barqarorroq ishlatish uchun nimalarni bilish kerak?

"Inference Engineering" (Philip Kiely, Baseten Books, 2026) kitobini 10 hafta davomida har hafta **darslikning bir boʻlimi + maqolaning bir qismi** tarzida oʻqib, tadqiqot xonasi aʼzolari (doktor · yordamchi (Haru) · Drosophila tadqiqotchisi · AbaBot · stajyor Sia · stajyor Moa, shuningdek tomoshabin sifatida nomsiz uchta aʼzo) tomonidan yuritiladigan sharh sahifalari bilan yaratilgan oʻquv qoʻllanma.

> **Bu post guruh aʼzosining taqdimoti emas, ahnboat.xyz egasi An Sangsun tomonidan toʻgʻridan-toʻgʻri tayyorlangan material.**

- **Muqova · mundarija (tezda oʻqish):** https://adminmrobo.github.io/inference_engineering_study/index.uz.html
- Haftalik sharhlarning hammasi shu repozitoriyadagi alohida papkalar. Eski haftalik repozitoriylar (`inference_engineering_study_week_…`) saqlangan, lekin endi rasmiy manzil bu repozitoriydagi papkalar.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida mavjud.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirishda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtadi. Tarjima manzili bilan kirilsa, oʻsha holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Inference fabrikasi — qavat = hafta, rangli chiziq = kitob bobi

Muqovada (mundarija) birinchi ekranda GPU bilan javob (token) ishlab chiqaradigan 3D fabrika binosi koʻrinadi. Qavatni bosing — oʻsha qavatning jarayoni va sharhi ochiladi. Har bir sharh sahifasining birinchi ekranida sahifa mas'ul qavati 3D koʻrinishda chiqadi va mashina raqamlari sharh bosqichlarini koʻrsatadi.

| Qavat | Jarayon | Hafta · bob |
|---|---|---|
| RF tom tadqiqot minorasi | Fabrikadan tashqariga qarash — ilova · maxsus son | Ilova |
| 10-qavat operatsion nazorat · chiqish maydoni | Toʻxtamasdan ishlash va mijozlarga yetkazish | 10-hafta · 7-bob operatsiya |
| 9-qavat jo'natishga tayyorlash xonasi | Qadoqlash, kengaytirish va qisqartirish — konteyner va avtomatik kengayish | 9-hafta · 7-bob operatsiya |
| 8-qavat koʻp turli liniya | Faqat matn emas — rasm · ovoz · video qabul qilish va chiqarish liniyasi | 8-hafta · 6-bob kirish-chiqish turlari |
| 7-qavat sozlash ustaxonasi ② | Qayta yozish, boʻlib yuklash, ajratib qoʻyish — keshlash · parallellashtirish · ajratish | 7-hafta · 5-bob optimallashtirish usullari |
| 6-qavat sozlash ustaxonasi ① | Oʻsha mashina bilan tezroq — sonlarni kamaytirish, avval qoralama yozib tekshirish | 6-hafta · 5-bob optimallashtirish usullari |
| 5-qavat dvigatel boshqaruv xonasi | Mashinani boshqaruvchi dasturiy taʼminot — CUDAdan tortib inference motori va yuklama sinovigacha | 5-hafta · 4-bob dasturiy taʼminot |
| 4F GPU mashinaxonasi | Zavodning dvigatel xonasi — GPU tuzilishi va avlodlari, ijaraga beriladigan birlik | 4-hafta · 3-bob apparat taʼminot |
| 3-qavat tor joylarni tekshirish xonasi | Sekin joyni topish — hisoblash toʻxtadimi yoki xotira yoʻli tiqilibmi | 3-hafta · 2-bob model |
| 2-qavat model yigʻish liniyasi | Model mashinasini ochib koʻramiz — bir token qatlamlardan oʻtib keyingi tokenga aylanguncha | 2-hafta · 2-bob model |
| 1-qavat kirish eshigi · loyiha xonasi | Buyurtmani qabul qilish va loyihalash — nimani, kimga, qanday oʻlchovda yasashni belgilaymiz | 1-hafta · muqaddima · 0-bob · 1-bob |

## Xoʻsh, LLMni GPUda qanday ishga tushiramiz — inference jarayoni boshqaruv paneli

Kitobning bir sahifaga siqilgan tartibi. Mundarija birinchi ekranida hammasi bor, har bir sharh sahifasining birinchi ekranida (zavod qavatlari ostida) **"Bu qismda qaysi tugmani buraymiz?"** kartochkasi qayta chiqadi va qism bajaradigan bosqich hamda tugmalar yoriladi.

| bosqich | Nima qilinadi |
|---|---|
| ① Maqsadni belgilash | Tez (kechikish) · koʻp (oʻtkazuvchanlik) · arzon (xarajat) — qaysi birini avval ushlaymiz |
| ② Model xususiyatlarini koʻrish | Savolni oʻqish (prefill) hisoblashga, har bir tokenni yozish (decode) xotira yoʻliga bogʻliq |
| ③ Mashinani moslashtirish | Model VRAMga sigadimi, xotira oʻtkazuvchanligi yetarlimi |
| ④ Tugmalarni burash | Batch · aniqlik (kvantlash) · KV kesh · boʻlib yuklash (parallellashtirish va ajratish) · hisoblash usuli (kernel) |
| ⑤ Toʻsiqni qidirish | Oʻlchagichlar (TTFT · TPS · P99) va roofline bilan tiqilgan joyni topamiz → yana ②ga |

Beshta tugma tushuntirish uchun guruhlangan, kitobning rasmiy tasnifi emas. Sohada bu inference optimization (xizmat koʻrsatish optimizatsiyasi) deb ataladi. Maʼlumotlar: `tools/lab_build/series.py`dagi `FLOW` · `DIALS` · `CARDS`.

## Roʻyxat kartochkasi shabloni (eskiz · sarlavha · tavsif)

ahnboat.xyz katalogi kabi roʻyxatlarga chiqadigan kartochkalarning hammasi bir shablondan foydalanadi. Asosiy fayl ildizdagi [`catalog_cards.json`](catalog_cards.json), roʻyxat esa **kitob boblari tartibida** guruhlanadi.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Sarlavha**: darslik `{bob} · {sarlavha}` (masalan 2-bob ikkinchi yarmi · toʻsiqni toping), maqola `{bob} maqola · {sarlavha} ({maqola nomi})` (masalan 2-bob maqola · Chaqmoq diqqati (FlashAttention))
- **Bir qatorli tavsif**: "Bu qismni oʻqisangiz … qila olasiz."
- Juft repozitoriyadagi (oʻquv doskasi · taqdimot materiallari) kartochka rasmlari `cards/` papkasida xuddi shu shablonda saqlanadi.

## Qayta yasash tartibi

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mundarija

| Hafta | Turi | Sarlavha | Papka | holat |
|---|---|---|---|---|
| 1-hafta | Darslik · muqaddima | Inference endi hammaniki | [week_01_textbook_preface](week_01_textbook_preface/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 0-bob | Inference nima | [week_01_textbook_ch00](week_01_textbook_ch00/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Darslik · 1-bob | Boshlashdan oldin nimani belgilash kerak | [week_01_textbook_ch01](week_01_textbook_ch01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 1-hafta | Maqola · 1-maqola | LiveBench — faqat yangi test bilan oʻlchanadigan natija jadvali | [week_01_article_01](week_01_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Darslik · 2-bob birinchi yarmi | Model ichiga qarash | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 2-hafta | Maqola · 1-maqola | Transformer — faqat diqqat (attention) yetarli | [week_02_article_01](week_02_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 3-hafta | Darslik · 2-bob ikkinchi yarmi | Toʻsiqni toping | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Laboratoriya nashri tayyor (kengaytirilgan · matn qayta yozilgan · simulyatorning oson sharhi) |
| 3-hafta | Maqola · 1-maqola | Chaqmoq diqqati — omborga kam borilsa, tez ishlaydi | [week_03_article_01](week_03_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Darslik · 3-bob | GPU mashina zali — apparat taʼminot | [week_04_textbook_ch03](week_04_textbook_ch03/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 4-hafta | Maqola · 1-maqola | Roofline — ikki tom bilan unumdorlik chegarasini chizish | [week_04_article_01](week_04_article_01/) | Laboratoriya nashri tayyor (kengaytirilgan) |
| 5-hafta | Darslik · 4-bob | Dvigatel boshqaruv xonasi — inference dasturiy taʼminotining toʻrt qatlami | [week_05_textbook_ch04](week_05_textbook_ch04/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 5-hafta | Maqola · 1-maqola | Sahifalangan diqqat — KV keshni javonlarga boʻlib saqlash | [week_05_article_01](week_05_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Darslik · 5-bob birinchi yarmi | Sozlash ustaxonasi ① — raqamlarni kamaytirish, avval qoralama yozish | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 6-hafta | Maqola · 1-maqola | Bir zumda qoralama — DFlash taxminiy dekodlash | [week_06_article_01](week_06_article_01/) | Laboratoriya nashri tayyor (noyob mutaxassis uchun) |
| 7-hafta | Darslik · 5-bob ikkinchi yarmi | Optimizatsiya usullari ② kesh, parallellashtirish, ajratish | `week_07_textbook_ch05_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 7-hafta | Maqola · 1-maqola | SGLang (rejada) | `week_07_article_01/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Darslik · 6-bob | Kirish-chiqish turlari | `week_08_textbook_ch06/` (rejada) | Tayyorlanmoqda |
| 8-hafta | Maqola · 1-maqola | LLaVA (rejada) | `week_08_article_01/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Darslik · 7-bob birinchi yarmi | Boshqaruv ① konteynerlar va avtomatik kengayish | `week_09_textbook_ch07_p1_p2/` (rejada) | Tayyorlanmoqda |
| 9-hafta | Maqola · 1-maqola | Orca (rejada) | `week_09_article_01/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Darslik · 7-bob ikkinchi yarmi | Boshqaruv ② koʻp bulutli joylashtirish, tarqatish va mijozlar | `week_10_textbook_ch07_p3_to_end/` (rejada) | Tayyorlanmoqda |
| 10-hafta | Maqola · 1-maqola | AgentDojo (rejada) | `week_10_article_01/` (rejada) | Tayyorlanmoqda |
| Ilova | A ilova | Maxsus son 1 (mavzu tayyorlanmoqda) | `special_01/` (rejada) | Tayyorlanmoqda |
| Ilova | B ilova | Maxsus son 2 (mavzu tayyorlanmoqda) | `special_02/` (rejada) | Tayyorlanmoqda |
| Ilova | C ilova | Maxsus son 3 (ixtiyoriy, mavzu tayyorlanmoqda) | `special_03/` (rejada) | Tayyorlanmoqda |

## Qoidalar

- Papka nomi = eski repozitoriya nomidan `inference_engineering_study_` ni olib tashlash: `week_{hafta}_textbook_{bob·qism}`, `week_{hafta}_article_{raqam}`, ilovalar uchun `special_{raqam}`.
- Hafta ichida bob oʻzgarsa, har bob alohida yaratiladi (masalan 3-bob, 5-bob, 7-bob). Katta bob qismlarga boʻlinadi (`_p1_p2`, `_p3_to_end`).
- 3-hafta darslik qismi (`week_03_textbook_ch02_p3_to_end/`) avval tayyor asl nusxadan koʻchirildi, soʻng kengaytirilgan nashrda matn jumlalari hatto oddiy tilga qayta yozildi (oʻzgartirilgan jumlalar roʻyxati `tools/lab_build/ext/w03t_repl.py`da). "Qahramonlar raqsga tushadi" GPU simulyatorida tuzilma oʻzgarmadi, faqat izoh va tushuntirishlar osonlashtirildi — oson sharhli nashr (v14) shu papkada (`gpu_dance_simulator.html`), sharh sahifasidagi havolalar ham shu yerga yoʻnaltirildi. Tuzatish vositasi `tools/lab_build/sim_extend.py` (asl nusxa slayd repozitoriyasidagi v13).
- Qolgan sahifalar laboratoriya sharhi koʻnikmasi (ai-lab-explainer v1.12, qahramonlar toʻplami 1.4) talabiga koʻra qayta qoʻllandi, oilaning olti aʼzosi hammasi chiqadi.
- Barcha sahifalar koʻnikma v1.14 "Kunduzgi laboratoriya" (oq fon). Generator bilan yasalgan sahifalar (1 va 4-hafta, mundarija) toʻgʻridan `light.css`dan foydalanadi, koʻchirilgan 2- va 3-hafta sahifalariga `daylight.py` bilan oq ekran ranglari qoʻshildi (rasm kodiga rang yozilgan grafik va sxemalar qorongʻi monitor koʻrinishida qoldirildi). Chet tilidagi nashrlar (`*.en.html` va h.k.) oldingi holatida.
- 4-haftadan boshlab har bir sahifada 30 daqiqalik kurs (asosiy bosqichlarga tez oʻtish) va oʻqituvchi uchun ilova (test javoblari va izohlar) bor.
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- 6-haftadan boshlab oddiy nashr v1.6: sahifa boshida koʻnikma belgisi (`ahnboat:skill`) va piksel buzilishini tuzatish (px-fix v1), darslikda 5-bob qismlarga boʻlinadi (`week_06_textbook_ch05_01` = kirish · 5.1 · 5.2).
- 5-haftadan boshlab oddiy nashr (ai-lab-explainer-plain v1.1): yangi kelganlar uchun 3 qatorli xulosa, har bosqichda nega shu usul · yordamchi soʻraydigan formula · tajriba oldi suhbati · ishda esa · stajyor Sia · Moaning qayta aytishi · tomoshabin X1–X3 savollari, AI hukmi boʻlimi, kod esa yigʻiladigan quti ichida. Umumiy boʻlaklar `plain.py`da.
- Sahifa bitta HTML (tashqi soʻrovlar — shrift va birinchi ekrandagi zavod 3D uchun three.js; yuklanmasa ham qavat va mashina roʻyxati boʻyicha yoʻriqnoma ishlayveradi); har sahifada bilimlar indeksi (`#kg`) va ontologiya · bibliografiya toʻplami (`#export`) bor.
- Hozirgi muqova vaqtinchalik (oilaning olti aʼzosi ifodalari qatori), rasm koʻrsatmalari har papkada `COVER_*.md`da.

## Qayta yaratish

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Qahramon rasmlari `adminmrobo/ahnboat_lab_explainer` dagi qahramonlar toʻplamidan olinadi (joyini `LAB_PACK` muhit oʻzgaruvchisi bilan koʻrsating).

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari · Darslik va maqolalarning xulosasi hamda sharhi, asl matnning oʻrnini bosmaydi. Qahramon sozlamalari va rasmlari muallif roziligisiz ishlatilmaydi.

---

<a id="ru"></a>

# Inference Study Book — «Inference Engineering» для чтения вместе с коллегами по лаборатории

> Что нужно знать, чтобы запускать модели ИИ быстрее, дешевле и стабильнее?

Это учебное пособие на основе книги «Inference Engineering» (Philip Kiely, Baseten Books, 2026): 10 недель, каждая неделя — один раздел учебника и одна статья. Страницы с разбором ведут члены лаборатории: Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · стажёрки Сия и Моа и участники «Секрет».

> **Этот пост написан не членом кружка, а владельцем ahnboat.xyz Ан Сансуном.**

- **Обложка и оглавление (сразу читать):** https://adminmrobo.github.io/inference_engineering_study/index.ru.html
- Разборы каждой недели — отдельная папка в этом репозитории. Старые репозитории по неделям (`inference_engineering_study_week_…`) сохранены, но основной адрес теперь здесь.

## Язык

Серия доступна на корейском языке и в шести переводах.

- Выбор: в верхнем меню выберите 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод. Адреса переводов открываются как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Завод инференса — этаж = неделя, цветная полоса = глава книги

Первый экран обложки (оглавления) — трёхмерное здание завода, где GPU производит ответы (токены). Нажмите этаж, чтобы открыть его процессы и разборы. На первом экране каждой страницы разбора трёхмерно показан этаж, который она охватывает, с номерами машин, указывающими шаги разбора.

| Этаж | Процесс | Неделя · глава |
|---|---|---|
| Исследовательская обсерватория на крыше | Взгляд за пределы завода — приложение · спецвыпуск | Приложение |
| 10 этаж · диспетчерская · отгрузка | Работать без остановок и отправлять клиентам | 10 неделя · глава 7 · эксплуатация |
| 9 этаж · подготовка к отгрузке | Упаковка, расширение и сжатие — контейнеры и автомасштабирование | 9 неделя · глава 7 · эксплуатация |
| 8 этаж · многопрофильная линия | Не только текст — линия приёма и выдачи изображений, звука и видео | 8 неделя · глава 6 · типы ввода и вывода |
| 7 этаж · мастерская настройки ② | Переписать, разделить по частям, разнести — кэш · распараллеливание · разделение | 7 неделя · глава 5 · методы оптимизации |
| 6 этаж · мастерская настройки ① | Быстрее на том же оборудовании — уменьшить числа, сначала написать черновик и проверить | 6 неделя · глава 5 · методы оптимизации |
| 5 этаж · пульт управления движком | Программное обеспечение, которое приводит машину в движение — от CUDA до движка инференса и нагрузочных тестов | 5-я неделя · Глава 4 Программное обеспечение |
| 4F Машинный зал GPU | Моторный отсек фабрики — устройство и поколения GPU, единицы, которые можно арендовать | 4-я неделя · Глава 3 Аппаратное обеспечение |
| 3F Диагностика узких мест | Найти медленное место — застряли вычисления или канал памяти | 3-я неделя · Глава 2 Модель |
| 2F Линия сборки модели | Разбираем модель как машину — путь токена через слои до следующего токена | 2-я неделя · Глава 2 Модель |
| 1F Главный вход · Конструкторское бюро | Приём заказа и проектирование — что делаем, для кого и по каким меркам | 1-я неделя · Предисловие · Глава 0 · Глава 1 |

## Итак, как запустить LLM на GPU — пульт управления процессом инференса

Порядок — сокращённая версия целой книги. На первом экране оглавления видно всё сразу, а на первом экране (под этажами фабрики) каждой страницы-разбора снова появляется блок **«Какие ручки крутит эта часть?»**: подсвечиваются шаги и ручки, за которые отвечает эта часть.

| Шаг | Что делаем |
|---|---|
| ① Определить цель | Что соблюдать в первую очередь: быстро (задержка), много (пропускная способность) или дёшево (стоимость) |
| ② Посмотреть свойства модели | Чтение запроса (prefill) упирается в вычисления, а пословная генерация (decode) — в канал памяти |
| ③ Подобрать машину | Помещается ли модель в VRAM и хватает ли пропускной способности памяти |
| ④ Крутить ручки | Batch · точность (квантование) · KV-кэш · распределение нагрузки (параллелизм, разделение) · способ вычислений (ядра) |
| ⑤ Найти узкое место по приборам | По приборной панели (TTFT · TPS · P99) и roofline найти, где застряло → снова к ② |

Пять ручек сгруппированы для объяснения, это не официальная классификация книги. В профессиональной речи это называют оптимизацией инференса / оптимизацией обслуживания (inference optimization). Данные — в `tools/lab_build/series.py`: `FLOW`, `DIALS`, `CARDS`.

## Шаблон карточки в каталоге (миниатюра · заголовок · описание)

Карточки в каталогах, например на ahnboat.xyz, для всех частей оформлены одинаково. Эталон — [`catalog_cards.json`](catalog_cards.json) в корне; каталог группируется по **порядку глав книги**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Заголовок**: учебник `{глава} · {название}` (например, Глава 2, вторая половина · Найдите узкое место), статья `{глава} статья · {название} ({название статьи})` (например, Глава 2 статья · Молниеносное внимание (FlashAttention))
- **Описание в одну строку**: «После этой части вы сможете …»
- Картинки карточек в парном репозитории (доска для учёбы · материалы для доклада) лежат в `cards/` в том же формате.

## Порядок пересборки

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Оглавление

| Неделя | Тип | Название | Папка | Статус |
|---|---|---|---|---|
| 1-я неделя | Учебник · Предисловие | Инференс — теперь дело всех | [week_01_textbook_preface](week_01_textbook_preface/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 0 | Что такое инференс | [week_01_textbook_ch00](week_01_textbook_ch00/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Учебник · Глава 1 | Что решить до старта | [week_01_textbook_ch01](week_01_textbook_ch01/) | Лабораторная версия готова (расширенное издание) |
| 1-я неделя | Статья · Статья 1 | LiveBench — табель, который меряет только новыми заданиями | [week_01_article_01](week_01_article_01/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Учебник · Глава 2, первая половина | Заглядываем внутрь модели | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Лабораторная версия готова (расширенное издание) |
| 2-я неделя | Статья · Статья 1 | Трансформер — хватает одного внимания | [week_02_article_01](week_02_article_01/) | Лабораторная версия готова (расширенное издание) |
| 3-я неделя | Учебник · Глава 2, вторая половина | Найдите узкое место | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Лабораторная версия готова (расширенное издание · текст переписан · упрощённое пояснение к симулятору) |
| 3-я неделя | Статья · Статья 1 | Молниеносное внимание — быстрее, если меньше бегать к складу | [week_03_article_01](week_03_article_01/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Учебник · Глава 3 | Машинный зал GPU — аппаратное обеспечение | [week_04_textbook_ch03](week_04_textbook_ch03/) | Лабораторная версия готова (расширенное издание) |
| 4-я неделя | Статья · Статья 1 | Roofline — две крыши задают потолок производительности | [week_04_article_01](week_04_article_01/) | Лабораторная версия готова (расширенное издание) |
| 5-я неделя | Учебник · Глава 4 | Пульт управления двигателем — четыре слоя программного обеспечения инференса | [week_05_textbook_ch04](week_05_textbook_ch04/) | Лабораторная версия готова (для не-специалистов) |
| 5-я неделя | Статья · Статья 1 | PagedAttention — KV-кэш, разложенный по ящикам | [week_05_article_01](week_05_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Учебник · Глава 5, первая часть | Мастерская настройки ① — уменьшить числа и сначала написать черновик | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Лабораторная версия готова (для не-специалистов) |
| 6-я неделя | Статья · Статья 1 | Черновик за один проход — спекулятивное декодирование DFlash | [week_06_article_01](week_06_article_01/) | Лабораторная версия готова (для не-специалистов) |
| 7-я неделя | Учебник · Глава 5, вторая часть | Методы оптимизации ② кэш, параллелизм, разделение | `week_07_textbook_ch05_p3_to_end/` (в планах) | Готовится |
| 7-я неделя | Статья · Статья 1 | SGLang (в планах) | `week_07_article_01/` (в планах) | Готовится |
| 8-я неделя | Учебник · Глава 6 | Типы входа и выхода | `week_08_textbook_ch06/` (в планах) | Готовится |
| 8-я неделя | Статья · Статья 1 | LLaVA (в планах) | `week_08_article_01/` (в планах) | Готовится |
| 9-я неделя | Учебник · Глава 7, первая часть | Эксплуатация ① контейнеры и автомасштабирование | `week_09_textbook_ch07_p1_p2/` (в планах) | Готовится |
| 9-я неделя | Статья · Статья 1 | Orca (в планах) | `week_09_article_01/` (в планах) | Готовится |
| 10-я неделя | Учебник · Глава 7, вторая часть | Эксплуатация ② мультиоблако, развёртывание, клиенты | `week_10_textbook_ch07_p3_to_end/` (в планах) | Готовится |
| 10-я неделя | Статья · Статья 1 | AgentDojo (в планах) | `week_10_article_01/` (в планах) | Готовится |
| Приложение | Приложение A | Спецвыпуск 1 (тема готовится) | `special_01/` (в планах) | Готовится |
| Приложение | Приложение B | Спецвыпуск 2 (тема готовится) | `special_02/` (в планах) | Готовится |
| Приложение | Приложение C | Спецвыпуск 3 (по желанию, тема готовится) | `special_03/` (в планах) | Готовится |

## Правила

- Имя папки = старое имя репозитория без `inference_engineering_study_`: `week_{неделя}_textbook_{глава·диапазон}`, `week_{неделя}_article_{номер}`, приложения — `special_{номер}`.
- Если на неделе меняется глава, каждая глава делается отдельно (например, главы 3, 5, 7). Большие главы делятся по диапазону (`_p1_p2`, `_p3_to_end`).
- Учебный блок 3-й недели (`week_03_textbook_ch02_p3_to_end/`) сначала перенесён из готового оригинала, затем в расширенном издании текст переписан простыми словами (список замен — `tools/lab_build/ext/w03t_repl.py`). Симулятор GPU «Танцующие персонажи» оставлен в том же составе, но его толкование и пояснения упрощены: упрощённая версия (v14) лежит в этой папке (`gpu_dance_simulator.html`), ссылки на неё на страницах-разборах тоже указывают сюда. Инструмент правки — `tools/lab_build/sim_extend.py` (оригинал — v13 в репозитории слайдов).
- Остальные страницы заново приведены к формату разборов лаборатории (навык ai-lab-explainer v1.12, пакет персонажей 1.4), так что все члены команды выходят на сцену.
- Все страницы на навыке v1.14 «Дневная лаборатория» (белый фон). Страницы, созданные генератором (1–4 недели, оглавление), сразу используют `light.css`; перенесённые страницы 2–3 недель переведены на белый фон через `daylight.py` (графики и схемы, у которых цвета прошиты в коде, оставлены в тёмной палитре монитора). Иноязычные версии (`*.en.html` и др.) остались в прежнем виде.
- С 4-й недели у каждой страницы есть 30-минутный маршрут (быстрые переходы к ключевым шагам) и приложение для преподавателя (ответы и разборы викторины).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Со 6-й недели — версия для не-специалистов v1.6: в шапке страницы указан навык (`ahnboat:skill`), исправлены «рваные» пиксели (px-fix v1), а глава 5 учебника разбита по папкам по диапазонам (`week_06_textbook_ch05_01` = введение · 5.1 · 5.2).
- Со 5-й недели — версия для не-специалистов (ai-lab-explainer-plain v1.1): для новичков краткое резюме в три строки, на каждом шаге — почему этот метод, формулы, которые спрашивает ассистент, разговор перед экспериментом, «в работе это», стажёр Сия, пересказ Моа и вопросы зала X1–X3; раздел «Суждение ИИ»; код — в сворачиваемых блоках. Общие фрагменты — в `plain.py`.
- Страницы — один HTML-файл (внешние запросы: только шрифты и three.js для 3D фабрики на первом экране — если не загрузятся, навигация по этажам и машинам всё равно работает). На каждой странице есть база знаний (`#kg`) и пакет онтологии и библиографии (`#export`).
- Обложка текста сейчас временная (построение шести членов команды в ряд с разными выражениями), текст для рисунка лежит в `COVER_*.md` в каждой папке.

## Как пересобрать

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Картинки персонажей читаются из пакета персонажей в `adminmrobo/ahnboat_lab_explainer` (путь задаётся переменной окружения `LAB_PACK`).

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo. Это резюме и разбор учебника и статей, они не заменяют оригинал. Настройки персонажей и изображения нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Sách học suy luận — cuốn 『Inference Engineering』 đọc cùng các thành viên phòng thí nghiệm

> Để chạy mô hình AI nhanh hơn, rẻ hơn và ổn định hơn, cần biết những gì?

Đây là sách học nhóm đọc 『Inference Engineering』(Philip Kiely, Baseten Books, 2026) trong 10 tuần, mỗi tuần **một mục giáo trình + một bài báo**, được làm thành trang giải thích do các thành viên phòng thí nghiệm (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Thực tập sinh Sia · Thực tập sinh Moa, cùng ba người bí mật trong khán phòng) dẫn dắt.

> **Bài này không phải tài liệu thuyết trình của thành viên nhóm mà do chủ blog ahnboat.xyz Ahn Sangsun trực tiếp tổng hợp.**

- **Bìa · mục lục (đọc ngay):** https://adminmrobo.github.io/inference_engineering_study/index.vi.html
- Mỗi trang giải thích theo tuần là một thư mục trong kho này. Các kho theo tuần cũ (`inference_engineering_study_week_…`) vẫn còn, nhưng thư mục trong kho này nay là địa chỉ chính thức.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Chọn: dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem |
|---|---|---|
| 한국어 | `index.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.html) |
| English | `index.en.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.en.html) |
| 中文 | `index.zh.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.uz.html) |
| Русский | `index.ru.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem](https://adminmrobo.github.io/inference_engineering_study/index.vi.html) |
<!-- /i18n:langtable -->

## Nhà máy suy luận — tầng = tuần, dải màu = chương sách

Màn hình đầu tiên của bìa (mục lục) là tòa nhà nhà máy 3D tạo ra câu trả lời (token) bằng GPU. Bấm một tầng để mở công đoạn và giải thích của tầng đó; màn hình đầu của mỗi trang giải thích cũng hiển thị tầng mà trang đó phụ trách bằng 3D và chỉ dẫn các bước giải thích bằng số máy.

| Tầng | Công đoạn | Tuần · chương |
|---|---|---|
| Đài quan sát nghiên cứu mái RF | Nhìn ra ngoài nhà máy — phụ lục · đặc biệt | Phụ lục |
| Phòng điều khiển vận hành tầng 10 · bến xuất hàng | Vận hành không ngừng và giao cho khách | Tuần 10 · Chương 7 vận hành |
| Phòng chuẩn bị xuất hàng tầng 9 | Đóng gói, co giãn lên xuống — container và tự động mở rộng | Tuần 9 · Chương 7 vận hành |
| Dây chuyền đa sản phẩm tầng 8 | Không chỉ chữ — dây chuyền nhận và xuất hình ảnh · âm thanh · video | Tuần 8 · Chương 6 loại đầu vào/đầu ra |
| Xưởng tinh chỉnh ② tầng 7 | Viết lại, chia tải, tách đường — bộ nhớ đệm · song song hóa · phân tách | Tuần 7 · Chương 5 kỹ thuật tối ưu |
| Xưởng tinh chỉnh ① tầng 6 | Nhanh hơn trên cùng máy — giảm con số, soạn nháp trước rồi kiểm tra | Tuần 6 · Chương 5 kỹ thuật tối ưu |
| Phòng điều khiển động cơ tầng 5 | Phần mềm điều khiển máy móc — từ CUDA, động cơ suy luận đến kiểm thử tải | Tuần 5 · Chương 4 Phần mềm |
| Tầng 4 · Phòng máy GPU | Phòng động cơ của nhà máy — cấu trúc và thế hệ GPU, đơn vị thuê bao | Tuần 4 · Chương 3 Phần cứng |
| Tầng 3 · Phòng chẩn đoán nút thắt | Tìm chỗ chậm — tính toán bị kẹt hay đường truyền bộ nhớ bị tắc | Tuần 3 · Chương 2 Mô hình |
| Tầng 2 · Dây chuyền lắp ráp mô hình | Mổ xẻ cỗ máy mô hình — từ một token đi qua các tầng để thành token tiếp theo | Tuần 2 · Chương 2 Mô hình |
| Tầng 1 · Cổng chính · Phòng thiết kế | Tiếp nhận đơn và thiết kế — quyết định làm gì, cho ai, theo thước đo nào | Tuần 1 · Lời mở đầu · Chương 0 · Chương 1 |

## Vậy, chạy LLM trên GPU như thế nào — bảng điều khiển quy trình suy luận

Đây là thứ tự rút gọn của cả cuốn sách trong một trang. Màn hình đầu tiên của mục lục hiển thị toàn bộ; mỗi trang giải thích lại có hộp **"Trong phần này, núm nào được vặn?"** ở đầu (dưới tầng nhà máy), đèn sáng ở các bước và núm mà phần đó đảm nhiệm.

| Bước | Việc làm |
|---|---|
| ① Đặt mục tiêu | Ưu tiên giữ nhanh (độ trễ) · nhiều (thông lượng) · rẻ (chi phí) điều nào trước? |
| ② Xem tính chất mô hình | Đọc câu hỏi (prefill) là bài toán tính toán; sinh từng token (decode) thì đường truyền bộ nhớ bị nghẽn |
| ③ Ghép máy | Mô hình có lọt vào VRAM không, băng thông bộ nhớ có đủ không? |
| ④ Vặn núm | Batch · độ chính xác (lượng tử hóa) · KV cache · chia tải (song song hóa · tách) · cách tính (kernel) |
| ⑤ Tìm nút thắt tồn kho | Dùng đồng hồ đo (TTFT · TPS · P99) và roofline để tìm chỗ tắc → quay lại ② |

Năm nhóm núm chỉ là cách gom để giải thích, không phải phân loại chính thức của sách. Trong ngành gọi là tối ưu suy luận · tối ưu phục vụ (inference optimization). Dữ liệu nằm ở `tools/lab_build/series.py` · `FLOW` · `DIALS` · `CARDS`.

## Khuôn thẻ danh mục (ảnh thu nhỏ · tiêu đề · giới thiệu)

Thẻ đưa lên danh mục như ahnboat.xyz dùng cùng một khuôn cho mọi tập. File chuẩn là [`catalog_cards.json`](catalog_cards.json) ở thư mục gốc, và danh mục được gom theo **thứ tự chương của sách**.

- **썸네일** `<폴더>/thumb.jpg` (1200×630): 위는 그 편이 맡은 공장 층(3D), 아래 흰 띠에 층·주차 / 제목 / 교재·논문 꼬리표, 왼쪽에 장 색 막대
- **Tiêu đề**: giáo trình `{chương} · {tiêu đề}` (ví dụ: Nửa sau chương 2 · Hãy tìm nút thắt), bài báo `{chương} bài báo · {tiêu đề} ({tên bài báo})` (ví dụ: Bài báo chương 2 · Chú ý chớp nhoáng (FlashAttention)).
- **Giới thiệu một dòng**: "Đọc tập này, bạn sẽ có thể …"
- Hình thẻ của kho đi kèm (bảng học tập · tài liệu thuyết trình) đặt trong `cards/` theo cùng khuôn.

## Thứ tự làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..      # 목차
python3 daylight.py ../..         # 옮겨 온 옛 페이지 · 목차를 낮의 연구실(흰 배경)로
python3 factory.py ../..          # 각 해설 첫 화면의 공장 층 + 제어판 상자
python3 cards.py ../.. --shots <three@0.170.0 패키지 폴더>   # 썸네일 · og 메타 · catalog_cards.json (그림 없이 메타만: --shots 생략)
```

## Mục lục

| Tuần | Phân loại | Tiêu đề | Thư mục | Trạng thái |
|---|---|---|---|---|
| Tuần 1 | Giáo trình · Lời mở đầu | Suy luận giờ là việc của tất cả mọi người | [week_01_textbook_preface](week_01_textbook_preface/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 0 | Suy luận là gì | [week_01_textbook_ch00](week_01_textbook_ch00/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Giáo trình · Chương 1 | Những gì cần quyết định trước khi bắt đầu | [week_01_textbook_ch01](week_01_textbook_ch01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 1 | Bài báo · Bài báo 1 | LiveBench — bảng điểm chỉ đo bằng đề thi mới | [week_01_article_01](week_01_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Giáo trình · Nửa đầu chương 2 | Nhìn vào bên trong mô hình | [week_02_textbook_ch02_p1_p2](week_02_textbook_ch02_p1_p2/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 2 | Bài báo · Bài báo 1 | Transformer — chỉ cần cơ chế chú ý là đủ | [week_02_article_01](week_02_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 3 | Giáo trình · Nửa sau chương 2 | Hãy tìm nút thắt | [week_03_textbook_ch02_p3_to_end](week_03_textbook_ch02_p3_to_end/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng · viết lại phần chính · bản giải thích dễ hiểu cho mô phỏng) |
| Tuần 3 | Bài báo · Bài báo 1 | Chú ý chớp nhoáng — ít đi lại kho thì nhanh hơn | [week_03_article_01](week_03_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Giáo trình · Chương 3 | Phòng máy GPU — phần cứng | [week_04_textbook_ch03](week_04_textbook_ch03/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 4 | Bài báo · Bài báo 1 | Roofline — vẽ trần hiệu năng bằng hai mái | [week_04_article_01](week_04_article_01/) | Hoàn thành bản phòng thí nghiệm (bản mở rộng) |
| Tuần 5 | Giáo trình · Chương 4 | Phòng điều khiển động cơ — bốn tầng phần mềm suy luận | [week_05_textbook_ch04](week_05_textbook_ch04/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 5 | Bài báo · Bài báo 1 | PagedAttention — chia KV cache vào các ngăn kéo | [week_05_article_01](week_05_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Giáo trình · Nửa đầu chương 5 | Xưởng chỉnh ① — giảm con số, viết bản nháp trước | [week_06_textbook_ch05_01](week_06_textbook_ch05_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 6 | Bài báo · Bài báo 1 | Bản nháp viết một lần — giải mã suy đoán DFlash | [week_06_article_01](week_06_article_01/) | Hoàn thành bản phòng thí nghiệm (bản cho người không chuyên) |
| Tuần 7 | Giáo trình · Nửa sau chương 5 | Kỹ thuật tối ưu ② cache · song song hóa · tách | `week_07_textbook_ch05_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 7 | Bài báo · Bài báo 1 | SGLang (dự kiến) | `week_07_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Giáo trình · Chương 6 | Các loại đầu vào · đầu ra | `week_08_textbook_ch06/` (dự kiến) | Đang chuẩn bị |
| Tuần 8 | Bài báo · Bài báo 1 | LLaVA (dự kiến) | `week_08_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Giáo trình · Nửa đầu chương 7 | Vận hành ① container · tự động mở rộng | `week_09_textbook_ch07_p1_p2/` (dự kiến) | Đang chuẩn bị |
| Tuần 9 | Bài báo · Bài báo 1 | Orca (dự kiến) | `week_09_article_01/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Giáo trình · Nửa sau chương 7 | Vận hành ② đa đám mây · triển khai · client | `week_10_textbook_ch07_p3_to_end/` (dự kiến) | Đang chuẩn bị |
| Tuần 10 | Bài báo · Bài báo 1 | AgentDojo (dự kiến) | `week_10_article_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục A | Số đặc biệt 1 (đang chuẩn bị chủ đề) | `special_01/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục B | Số đặc biệt 2 (đang chuẩn bị chủ đề) | `special_02/` (dự kiến) | Đang chuẩn bị |
| Phụ lục | Phụ lục C | Số đặc biệt 3 (tùy chọn, đang chuẩn bị chủ đề) | `special_03/` (dự kiến) | Đang chuẩn bị |

## Quy tắc

- Tên thư mục = tên kho cũ bỏ `inference_engineering_study_`: `week_{tuần}_textbook_{chương·phạm vi}`, `week_{tuần}_article_{số}`, phụ lục là `special_{số}`.
- Khi trong một tuần đổi chương thì làm riêng từng chương (ví dụ: chương 3, chương 5, chương 7). Chương lớn chia theo phạm vi (`_p1_p2`, `_p3_to_end`).
- Phần giáo trình tuần 3 (`week_03_textbook_ch02_p3_to_end/`) trước hết được chuyển từ bản gốc đã hoàn thành, sau đó viết lại đến từng câu trong phần chính theo bản mở rộng (danh sách câu đã đổi nằm trong `tools/lab_build/ext/w03t_repl.py`). Mô phỏng GPU "Nhảy múa cùng nhân vật" giữ nguyên cấu trúc, chỉ sửa cách diễn giải · giải thích cho dễ hiểu, bản giải thích dễ hiểu (v14) được đặt trong thư mục này (`gpu_dance_simulator.html`), và các liên kết trong trang giải thích cũng đã đổi sang đây. Công cụ chỉnh là `tools/lab_build/sim_extend.py` (bản gốc: v13 trong kho slide).
- Các trang còn lại được áp dụng lại theo quy cách kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer v1.12, bộ nhân vật 1.4) để cả gia đình đều xuất hiện.
- Mọi trang đều theo kỹ năng v1.14 "Phòng thí nghiệm ban ngày" (nền trắng). Các trang do máy phát sinh (tuần 1·4, mục lục) dùng thẳng `light.css`, còn trang tuần 2·3 chuyển sang được phủ màu nền sáng bằng `daylight.py` (đồ thị · sơ đồ có màu gắn trong mã hình được giữ ở màn hình tối). Bản tiếng nước ngoài (`*.en.html` v.v.) vẫn là bản cũ.
- Từ tuần 4 mỗi trang có lộ trình 30 phút (đường tắt đến các bước chính) và phụ lục dành cho người giảng (đáp án · giải thích quiz).
- 1~4주차는 확장판(ai-lab-extend v1.2): 수식 · 기계 장치 이야기가 어렵다는 반응에 맞춰, 본문 틀은 그대로 두고 처음 오신 분께 3줄 상자(영어 약어 풀이 포함), 단계마다 박사의 현장 질문 · 왜 이 방법 · 조수가 대신 묻는 수식(학교 수학 단원 + 숫자로 한 번 해 보기, 값은 모두 코드로 검산) · 기계로 보면(일상 예시) · 실험 앞 대화 · 박사의 업무 해석 · 인턴 다시 말하기, 페이지마다 AI 판단 코너를 덧붙였다. 문구는 `tools/lab_build/ext/<폴더>.py`, 끼우는 도구는 `extend.py`, 약어 사전은 `abbr.py`. 외국어판(`*.en.html` 등)에는 아직 반영되지 않았다.
- Từ tuần 6 là bản cho người không chuyên v1.6: trên đầu trang có ghi chú kỹ năng (`ahnboat:skill`), sửa lỗi vỡ điểm ảnh (px-fix v1), và giáo trình tuần 6 chia chương 5 theo thư mục từng phạm vi (`week_06_textbook_ch05_01` = mở đầu · 5.1 · 5.2).
- Từ tuần 5 là bản cho người không chuyên (ai-lab-explainer-plain v1.1): tóm tắt 3 dòng cho người mới, mỗi bước có vì sao dùng cách này · công thức trợ lý hỏi thay · đối thoại trước thí nghiệm · trong công việc · thực tập sinh Sia · Moa nói lại · câu hỏi khán giả X1~X3, góc phán đoán AI, và mã nằm trong hộp gấp. Mảnh dùng chung là `plain.py`.
- Trang là một file HTML duy nhất (ngoài yêu cầu bên ngoài chỉ có phông chữ và three.js cho mô hình 3D nhà máy ở màn hình đầu — dù không tải được thì hướng dẫn danh sách tầng·máy vẫn hoạt động), mỗi trang có chỉ mục tri thức (`#kg`) và gói bản thể học · thư mục (`#export`).
- Ảnh bìa bài hiện là ảnh thay thế (gia đình sáu người xếp hàng với biểu cảm), còn chỉ dẫn vẽ nằm trong `COVER_*.md` của từng thư mục.

## Cách làm lại

```bash
cd tools/lab_build
python3 build_index.py ../..                    # 목차
python3 pages/p_preface.py ../..                # 1주차 서문 (p_ch00, p_ch01, p_livebench, 4주차 p_ch03 · p_roofline, 5주차 p_ch04 · p_paged, 6주차 p_ch05a · p_dflash 같은 방식)
python3 run_retrofit.py <옛 저장소 사본 폴더> ../..  # 2·3주차 페이지에 식구 전원 더하기
python3 factory.py ../..                        # 모든 해설 페이지 첫 화면에 공장 층 안내 (층·기계 정의는 factory.py)
python3 build_index.py ../..                    # 목차 다시 (공장 3D 상태 반영)
python3 docs.py ../..                           # README·표지 지시문·cover_manifest.json
python3 daylight.py ../..                       # 2·3주차 옮겨 온 페이지와 목차를 흰 배경(낮의 연구실)으로
python3 extend.py ../..                         # 1~4주차 확장판 블록 · 용어 정리 · 바닥글 소개 주소 — 맨 마지막에 (다시 돌려도 됨)
python3 cards.py ../..                          # 목록 카드 og 메타 · catalog_cards.json (썸네일은 --shots <three.js 폴더>)
```

Ảnh nhân vật đọc từ bộ nhân vật của `adminmrobo/ahnboat_lab_explainer` (chỉ định vị trí bằng biến môi trường `LAB_PACK`).

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo · Là tóm tắt · giải thích của giáo trình và bài báo, không thay thế bản gốc. Thiết lập nhân vật và hình ảnh không được dùng khi chưa có sự cho phép của chủ bản quyền.
