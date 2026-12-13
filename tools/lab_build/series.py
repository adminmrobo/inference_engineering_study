# -*- coding: utf-8 -*-
"""스터디 북 시리즈 목록 — 목차(index)·README·cover_manifest가 함께 읽는 한 벌의 데이터."""
BASE = 'https://adminmrobo.github.io/inference_engineering_study/'
REPO = 'https://github.com/adminmrobo/inference_engineering_study'
OLD = 'https://github.com/adminmrobo/inference_engineering_study_'

# 책 장 (출판사 공개 목차 기준)
CHAPTERS = [
    (0, 'Inference', '추론이란', ['0 Inference']),
    (1, 'Prerequisites', '시작 전에 정할 것', ['1.1 Scale and Specialization', '1.2 About Your App', '1.3 Model Selection', '1.4 Measuring Latency and Throughput']),
    (2, 'Models', '모델', ['2.1 Neural Networks', '2.2 LLM Inference Mechanics', '2.3 Image Generation Inference Mechanics', '2.4 Calculating Inference Bottlenecks', '2.5 Optimizing Attention']),
    (3, 'Hardware', '하드웨어', ['3.1 GPU Architecture', '3.2 GPU Architecture Generations', '3.3 Instances', '3.4 Other Datacenter Accelerator Options', '3.5 Local Inference']),
    (4, 'Software', '소프트웨어', ['4.1 CUDA', '4.2 Deep Learning Frameworks and Libraries', '4.3 Inference Engines', '4.4 NVIDIA Dynamo', '4.5 Performance Benchmarking and Load Testing']),
    (5, 'Techniques', '최적화 기법', ['5.1 Quantization', '5.2 Speculative Decoding', '5.3 Caching', '5.4 Model Parallelism', '5.5 Disaggregation']),
    (6, 'Modalities', '입출력 유형', ['6.1 Vision Language Models', '6.2 Embedding Models', '6.3 ASR Models', '6.4 TTS Models', '6.5 Image Generation Models', '6.6 Video Generation Models']),
    (7, 'Production', '운영', ['7.1 Containerization', '7.2 Autoscaling', '7.3 Multi-Cloud Capacity Management', '7.4 Testing and Deployment', '7.5 Client Code', '7.6 Production Inference with Baseten']),
]

# status: done(연구실 스킬 재제작 완료) · kept(원본 그대로) · plan(예정) · wip(재제작 중)
# 폴더 이름 규칙: week_{NN}_textbook_{장·범위} / week_{NN}_article_{NN} / 부록은 appendix/a{NN}_{주제} (예정 자리는 special_{NN})
WEEKS = [
    {'no': 1, 'title': '추론의 개념과 성능 평가', 'items': [
        {'kind': 'textbook', 'folder': 'week_01_textbook_preface', 'label': '서문', 'title': '추론은 이제 모두의 일', 'range': 'Preface', 'status': 'done', 'old': 'week_01_textbook_preface'},
        {'kind': 'textbook', 'folder': 'week_01_textbook_ch00', 'label': '0장', 'title': '추론이란 무엇인가', 'range': 'Chapter 0 Inference', 'status': 'done', 'old': 'week_01_textbook_ch00'},
        {'kind': 'textbook', 'folder': 'week_01_textbook_ch01', 'label': '1장', 'title': '시작 전에 정할 것', 'range': 'Chapter 1 Prerequisites 1.1–1.4', 'status': 'done', 'old': 'week_01_textbook_ch01'},
        {'kind': 'article', 'folder': 'week_01_article_01', 'label': '논문 1', 'title': '라이브벤치 — 새 시험지로만 재는 성적표', 'range': 'White et al. (ICLR 2025) LiveBench', 'status': 'done', 'old': 'week_01_article_01'}]},
    {'no': 2, 'title': '신경망과 언어 모델의 생성 과정', 'items': [
        {'kind': 'textbook', 'folder': 'week_02_textbook_ch02_p1_p2', 'label': '2장 전반', 'title': '모델 속 들여다보기', 'range': 'Chapter 2 Models 2.1–2.2', 'status': 'done', 'old': 'week_02_textbook_ch02_p1_p2'},
        {'kind': 'article', 'folder': 'week_02_article_01', 'label': '논문 1', 'title': '트랜스포머 — 어텐션만으로 충분하다', 'range': 'Vaswani et al. (2017) Attention Is All You Need', 'status': 'done', 'old': 'week_02_article_01'}]},
    {'no': 3, 'title': '이미지 생성과 추론 성능의 병목', 'items': [
        {'kind': 'textbook', 'folder': 'week_03_textbook_ch02_p3_to_end', 'label': '2장 후반', 'title': '병목을 찾아라', 'range': 'Chapter 2 Models 2.3–2.5', 'status': 'kept', 'old': 'week_03_textbook_ch02_p3_to_end'},
        {'kind': 'article', 'folder': 'week_03_article_01', 'label': '논문 1', 'title': '번개 어텐션 — 창고를 덜 오가면 빨라진다', 'range': 'Dao et al. (2022) FlashAttention', 'status': 'done', 'old': 'week_03_article_01'}]},
    {'no': 4, 'title': 'GPU 구조와 추론 실행 환경', 'items': [
        {'kind': 'textbook', 'folder': 'week_04_textbook_ch03', 'label': '3장', 'title': 'GPU 기계실 — 하드웨어', 'range': 'Chapter 3 Hardware 3.1–3.5', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_04_article_01', 'label': '논문 1', 'title': '루프라인 — 지붕 두 개로 성능의 상한을 그린다', 'range': 'Williams, Waterman & Patterson (2008) Roofline', 'status': 'done'}]},
    {'no': 5, 'title': '추론 소프트웨어와 성능 측정', 'items': [
        {'kind': 'textbook', 'folder': 'week_05_textbook_ch04', 'label': '4장', 'title': '엔진 제어실 — 추론 소프트웨어 네 층', 'range': 'Chapter 4 Software 4.1–4.5', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_05_article_01', 'label': '논문 1', 'title': '페이지드 어텐션 — KV 캐시를 서랍처럼 나눠 담는다', 'range': 'Kwon et al. (2023) PagedAttention · vLLM (SOSP 2023)', 'status': 'done'}]},
    {'no': 6, 'title': '양자화와 추측 디코딩', 'items': [
        {'kind': 'textbook', 'folder': 'week_06_textbook_ch05_01', 'label': '5장 전반', 'title': '튜닝 공방 ① — 숫자를 줄이고, 초안을 먼저 쓴다', 'range': 'Chapter 5 Techniques 도입 · 5.1–5.2', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_06_article_01', 'label': '논문 1', 'title': '한 번에 쓰는 초안 — DFlash 추측 디코딩', 'range': 'Chen, Liang & Liu (ICML 2026) DFlash', 'status': 'done'}]},
    {'no': 7, 'title': '캐시 재사용과 모델 병렬화', 'items': [
        {'kind': 'textbook', 'folder': 'week_07_textbook_ch05_02', 'label': '5장 후반', 'title': '튜닝 공방 ② — 다시 쓰고, 나눠 싣고, 갈라 세운다', 'range': 'Chapter 5 Techniques 5.2 마무리 · 5.3–5.5', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_07_article_01', 'label': '논문 1', 'title': '같은 앞부분은 한 번만 — SGLang', 'range': 'Zheng et al. (2024) SGLang · RadixAttention', 'status': 'done'}]},
    {'no': 8, 'title': '입출력 유형에 따른 모델과 추론 방식', 'items': [
        {'kind': 'textbook', 'folder': 'week_08_textbook_ch06', 'label': '6장', 'title': '다품종 라인 — 그림 · 숫자 좌표 · 소리 · 영상', 'range': 'Chapter 6 Modalities 6.1–6.6', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_08_article_01', 'label': '논문 1', 'title': '그림을 글 토큰으로 — LLaVA', 'range': 'Liu et al. (NeurIPS 2023) Visual Instruction Tuning · LLaVA', 'status': 'done'}]},
    {'no': 9, 'title': '서비스 배포 · 자원 조절 · 에이전트 보안', 'items': [
        {'kind': 'textbook', 'folder': 'week_09_textbook_ch07', 'label': '7장', 'title': '출하 준비 · 운영 관제실 — 포장하고, 늘렸다 줄였다, 멈추지 않게', 'range': 'Chapter 7 Production 7.1–7.6', 'status': 'done'},
        {'kind': 'article', 'folder': 'week_09_article_01', 'label': '논문 1', 'title': '도구 결과에 숨은 명령 — AgentDojo', 'range': 'Debenedetti et al. (NeurIPS 2024) AgentDojo', 'status': 'done'}]},
    {'no': 10, 'title': '추론 서비스의 안정적 운영과 전체 복습', 'items': [
        {'kind': 'textbook', 'folder': 'week_10_review', 'label': '복습', 'title': '전체 복습 (예정)', 'range': '1–7장 다시 보기', 'status': 'plan'},
        {'kind': 'article', 'folder': 'week_10_article_01', 'label': '논문 1', 'title': '논문 (준비 중)', 'range': '주제 준비 중', 'status': 'plan'}]},
]
SPECIALS = [
    {'folder': 'appendix/a01_cpu_gpu_process', 'label': '부록 A', 'title': 'CPU와 GPU는 실제로 어떻게 일할까', 'status': 'done',
     'desc': '똑똑한 일꾼 몇 명(CPU)과 단순한 일꾼 수천 명(GPU) — 그림 경주 · 처리 과정 · 옮기는 비용 · 행렬곱을 움직이는 계기판으로'},
    {'folder': 'special_02', 'label': '부록 B', 'title': '특별편 2 (주제 준비 중)', 'status': 'plan'},
    {'folder': 'special_03', 'label': '부록 C', 'title': '특별편 3 (선택, 주제 준비 중)', 'status': 'plan'},
]
STATUS_KO = {'done': '연구실판 완성', 'kept': '원본 그대로', 'plan': '준비 중', 'wip': '다시 만드는 중'}

# ── 추론 공정 제어판 ───────────────────────────────────────────────
# "그래서 GPU로 LLM을 어떻게 돌리나?"에 대한 책 전체의 답을 한 장의 제어판으로 정리한 것.
# 목차 첫 화면(build_index)과 각 해설 첫 화면(factory.floor_block), 목록 카드(cards.py)가 함께 읽는다.
FLOW = [  # (키, 이름, 한 줄)
    ('goal', '목표 정하기', '빨리(지연시간) · 많이(처리량) · 싸게(비용) 중 무엇을 먼저 지킬까'),
    ('model', '모델 성질 보기', '질문 읽기(프리필)는 계산이 막히고, 한 토큰씩 쓰기(디코드)는 메모리 통로가 막힌다'),
    ('hw', '기계 맞추기', '모델이 VRAM에 들어가나, 메모리 대역폭은 충분한가'),
    ('dial', '다이얼 돌리기', '아래 다섯 다이얼을 목표에 맞춰 조절한다'),
    ('measure', '재고 병목 찾기', '계기판(TTFT · TPS · P99)과 루프라인으로 막힌 곳을 찾고 → 다시 ②로'),
]
DIALS = [  # (키, 이름, 무엇을 정하나, 돌리면)
    ('batch', '배치', '한 번에 몇 주문을 함께 돌릴까', '많이 묶을수록 처리량은 오르고, 주문 하나의 기다림은 길어질 수 있다'),
    ('precision', '정밀도', '숫자를 몇 자리로 담을까 (양자화)', '작게 담으면 메모리와 속도에서 이득, 품질은 다시 재 봐야 한다'),
    ('kv', 'KV 캐시', '앞 토큰의 메모를 어떻게 쌓고 다시 쓸까', '메모가 길고 많을수록 GPU 메모리를 차지한다'),
    ('split', '나눠 싣기', '모델과 공정을 GPU 여러 대에 어떻게 나눌까 (병렬화 · 분리)', '한 대에 안 들어가거나 더 빨라야 할 때 쓴다'),
    ('kernel', '계산 방식', '같은 답을 어떤 순서로 계산할까 (커널)', '메모리 왕복을 줄이면 답은 같고 빨라진다'),
]
# 폴더별 카드: chap(목록 묶음 = 책의 장) · card(목록 소개 한 줄, "이 편을 읽으면 …") · flow · dials · so("그래서" 한 줄)
CARDS = {
    'week_01_textbook_preface': dict(chap='서문', card='이 편을 읽으면 추론이 왜 모두의 일이 됐는지 지연시간 · 가용성 · 비용 세 저울로 설명할 수 있습니다.',
        flow=['goal'], dials={},
        so='다이얼을 만지기 전에 무엇을 위해 돌리는지부터 정합니다. 이 편의 세 저울이 제어판의 목표 눈금이에요.'),
    'week_01_textbook_ch00': dict(chap='0장', card='이 편을 읽으면 학습과 추론을 나누고, 추론 일이 놓인 세 층(런타임 · 인프라 · 도구)을 짚을 수 있습니다.',
        flow=['goal'], dials={'precision': '런타임 층 — 모델을 실제로 돌리는 소프트웨어에서 정합니다.', 'kernel': '런타임 층 — 같은 답을 내는 계산 순서도 여기서 바꿉니다.',
                              'split': '인프라 층 — GPU 몇 대를 어떻게 묶어 쓸지 정합니다.'},
        so='다섯 다이얼이 공장의 어느 층에 붙어 있는지 위치를 익히는 편입니다.'),
    'week_01_textbook_ch01': dict(chap='1장', card='이 편을 읽으면 우리 앱에 맞는 모델과 목표 눈금(TTFT · TPS · P99)을 정할 수 있습니다.',
        flow=['goal', 'measure'], dials={'batch': '처리량과 지연시간은 서로 당기는 줄다리기 — 배치 다이얼은 이 두 눈금을 보며 돌립니다.'},
        so='다이얼을 돌리기 전에 계기판부터 답니다. 무엇을 재는지 정해야 돌린 결과가 나아졌는지 알 수 있어요.'),
    'week_01_article_01': dict(chap='1장', paper='LiveBench', card='이 편을 읽으면 문제가 새어 나간 시험지와 매달 바뀌는 새 시험지의 차이로, 모델 성적을 믿을 만하게 재는 법을 설명할 수 있습니다.',
        flow=['goal', 'measure'], dials={'precision': '정밀도를 낮추거나 모델을 바꾼 뒤 품질이 버티는지 잴 때 이런 시험지가 필요합니다.'},
        so='다이얼은 속도를 바꾸지만 품질도 흔들 수 있어요. 이 편은 품질 계기판을 고르는 법입니다.'),
    'week_02_textbook_ch02_p1_p2': dict(chap='2장', card='이 편을 읽으면 질문 한 줄이 토큰으로 쪼개져 모델을 지나 다음 토큰 하나로 나오기까지를 따라갈 수 있습니다.',
        flow=['model'], dials={'kv': 'KV 캐시가 처음 나옵니다 — 앞 토큰을 매번 다시 계산하지 않으려고 쌓아 두는 메모예요.',
                               'batch': '질문 읽기(프리필)와 한 토큰씩 쓰기(디코드)는 성질이 달라서 배치의 효과도 다릅니다.',
                               'precision': '모델이 하는 일 대부분이 숫자 표 곱하기라, 숫자 크기가 곧 메모리와 속도입니다.'},
        so='모델 안의 공정을 알아야 다이얼 손잡이마다 무슨 뜻인지 보입니다.'),
    'week_02_article_01': dict(chap='2장', paper='Transformer', card='이 편을 읽으면 어텐션이 문장의 어디를 볼지 고르는 원리와, 문장이 길수록 일이 커지는 이유를 설명할 수 있습니다.',
        flow=['model'], dials={'kv': '어텐션의 키 · 값이 바로 KV 캐시에 쌓이는 메모입니다.',
                               'kernel': '어텐션 계산은 문장이 길수록 크게 늘어서, 계산 방식 다이얼의 주된 대상이 됩니다.'},
        so='오늘날 LLM의 출발점입니다. KV 캐시와 계산 방식, 두 다이얼이 바로 이 구조에서 나와요.'),
    'week_03_textbook_ch02_p3_to_end': dict(chap='2장', card='이 편을 읽으면 느린 원인이 계산(요리사)인지 메모리 통로(재료 통로)인지 판정할 수 있습니다.',
        flow=['model', 'measure'], dials={'batch': '주문을 여러 개 묶으면 한 번 꺼낸 재료로 더 많이 요리해 메모리 통로 병목이 덜해집니다.',
                                          'kernel': '메모리 왕복을 줄이는 어텐션 최적화가 이 편 끝에 나옵니다.'},
        so='다이얼을 아무거나 돌리지 않으려면 어디가 막혔는지부터 판정해야 합니다. 이 편이 그 진단법이에요.'),
    'week_03_article_01': dict(chap='2장', paper='FlashAttention', card='이 편을 읽으면 답은 그대로 두고 작은 창고와 큰 창고 사이 왕복만 줄여 어텐션을 빠르게 하는 원리를 설명할 수 있습니다.',
        flow=['dial'], dials={'kernel': '계산 방식 다이얼의 대표 사례 — 타일로 쪼개 작은 창고(SRAM) 안에서 끝내고 큰 창고(HBM) 왕복을 줄입니다.'},
        so='모델은 그대로, 계산 순서만 바꿔 빨라지는 다이얼입니다. 모델 구조(어텐션)와 GPU 구조(메모리 계층)를 둘 다 알아야 돌릴 수 있어요.'),
    'week_04_textbook_ch03': dict(chap='3장', card='이 편을 읽으면 모델이 어떤 GPU에 들어가고 얼마나 빠를지 VRAM과 메모리 대역폭으로 어림할 수 있습니다.',
        flow=['hw'], dials={'split': '한 대에 안 들어가면 여러 대로 — NVLink로 묶인 인스턴스가 나눠 싣기의 무대입니다.',
                            'precision': '숫자를 작게 담으면 같은 VRAM에 더 큰 모델이 들어갑니다.',
                            'kv': '모델 무게를 싣고 남은 VRAM이 KV 캐시 자리 — 동시에 받을 수 있는 주문 수를 정합니다.'},
        so='다이얼이 붙은 기계 자체를 아는 편입니다. VRAM과 대역폭이 다이얼을 어디까지 돌릴 수 있는지 정해요.'),
    'week_04_article_01': dict(chap='3장', paper='Roofline', card='이 편을 읽으면 지붕선 두 개로 성능의 상한을 그리고, 어떤 최적화부터 할지 고를 수 있습니다.',
        flow=['measure'], dials={'batch': '작업 강도를 올려 경사 지붕(메모리) 구간에서 평평한 지붕(계산) 쪽으로 옮깁니다.',
                                 'kernel': '최적화 하나마다 천장이 한 겹씩 걷힙니다 — 남은 다이얼이 무엇인지 보여 줘요.'},
        so='제어판의 계기판입니다. 지금 점이 지붕 어디에 있는지 보면 다음에 돌릴 다이얼이 정해집니다.'),
    'week_05_textbook_ch04': dict(chap='4장', card='이 편을 읽으면 CUDA부터 추론 엔진 · Dynamo까지 추론 소프트웨어 네 층을 구분하고, 우리 일에 맞는 엔진과 측정 방법을 고를 수 있습니다.',
        flow=['dial', 'measure'], dials={'kernel': '커널 고르기와 커널 합치기(퓨전) — 같은 답을 메모리 왕복을 줄여 계산합니다.',
                                         'batch': '추론 엔진은 연속 배치(요청을 토큰 단위로 넣고 빼기)를 기본으로 돌립니다.',
                                         'split': '엔진의 병렬 설정(예: 텐서 병렬 8)과 Dynamo의 분리 · 여러 노드가 나눠 싣기 다이얼입니다.',
                                         'kv': 'Dynamo는 KV 캐시를 요청 사이에 다시 쓰고, 앞부분이 같은 요청을 같은 곳으로 보냅니다.'},
        so='다이얼은 손으로 돌리지 않아요. 추론 엔진의 설정값으로 돌리고, 돌린 결과는 벤치마크로 확인합니다.'),
    'week_05_article_01': dict(chap='4장', paper='PagedAttention', card='이 편을 읽으면 KV 캐시를 작은 블록으로 나눠 담아 메모리 낭비를 줄이고, 같은 GPU로 동시에 더 많은 요청을 받는 원리를 설명할 수 있습니다.',
        flow=['dial'], dials={'kv': 'KV 캐시를 16토큰짜리 블록으로 나눠 필요할 때만 꺼내 씁니다. 낭비가 4% 안쪽으로 줄어요.',
                              'batch': '메모리에 자리가 남으니 한 번에 묶는 요청 수가 2~4배 늘어 처리량이 오릅니다.'},
        so='KV 캐시 다이얼을 "어떻게 쌓을까"까지 내려가 본 편입니다. 같은 GPU, 같은 모델로 동시에 받는 손님 수가 늘어요.'),
    'week_06_textbook_ch05_01': dict(chap='5장', card='이 편을 읽으면 숫자를 작게 담는 양자화로 무엇을 얻고 무엇을 조심할지, 작은 모델이 초안을 쓰고 큰 모델이 검수하는 추측 디코딩이 언제 빨라지는지 설명할 수 있습니다.',
        flow=['dial', 'measure'], dials={'precision': '양자화 — 16비트를 8 · 4비트로. 한 단계 내리면 보통 30~50% 빨라지고, 품질은 세 가지 시험으로 다시 잽니다.',
                                         'kv': 'KV 캐시도 양자화할 수 있어요. 더 많이 담고 더 빨리 읽지만, 오차가 토큰마다 쌓일 수 있어요.',
                                         'batch': '추측 디코딩은 배치가 작아 계산기가 놀 때만 이득이에요. 배치가 크면 꺼야 할 수도 있어요.'},
        so='같은 기계 · 같은 모델로 더 빨리 — 정밀도 다이얼(양자화)과, 노는 계산기로 여러 토큰을 한 번에 검수하는 추측 디코딩을 돌려 봅니다.'),
    'week_06_article_01': dict(chap='5장', paper='DFlash', card='이 편을 읽으면 추측 디코딩의 초안을 빈자리 채우기(디퓨전)로 한 번에 쓰고, 큰 모델의 속 메모를 건네 품질 손해 없이 최대 6배 남짓 빨라지는 원리와 그 조건을 설명할 수 있습니다.',
        flow=['dial', 'measure'], dials={'batch': '손님이 적을 때 노는 계산기로 검수해요. 손님 1명 5.1배 → 32명 2.8배로 배치가 커지면 이득이 줄어요.',
                                         'kv': '큰 모델의 속 메모를 초안 작가 모든 층의 KV 자리에 꽂아 줍니다(약 42MB).'},
        so='추측 디코딩 다이얼의 새 손잡이입니다. 초안을 한 번에 쓰니 초안 비용이 거의 늘지 않고, 받아들인 길이가 길어져요.'),
    'week_07_textbook_ch05_02': dict(chap='5장', card='이 편을 읽으면 KV 캐시를 요청 사이에 다시 쓰는 접두사 캐싱과 길 안내, GPU 수를 정하고 TP · EP로 나눠 싣는 법, 프리필과 디코드를 나누는 분리를 언제 쓸지 설명할 수 있습니다.',
        flow=['hw', 'dial'], dials={'kv': '접두사 캐싱 — 안 바뀌는 앞부분의 KV를 요청 사이에 다시 써요. 바뀌는 값은 뒤로, KV는 G1~G4에 나눠 보관.',
                                    'split': 'GPU 수 = 바이트 × 파라미터 × 1.8을 올림. 노드 안은 TP, MoE는 EP, 노드 사이는 PP. 큰 서비스는 프리필 · 디코드 분리.',
                                    'batch': '캐시를 아는 길 안내로 같은 손님을 같은 복제본에. 분리는 xPyD로 엔진 수를 트래픽에 맞춰요.'},
        so='다시 쓰는 다이얼(KV 캐시)과 나눠 싣는 다이얼(병렬화 · 분리)을 함께 돌립니다. 언제 쓰면 이득이고 언제는 낭비인지가 핵심이에요.'),
    'week_07_article_01': dict(chap='5장', paper='SGLang', card='이 편을 읽으면 같은 앞부분의 KV 캐시를 나무에 보관해 다시 쓰고(RadixAttention), 요청 순서를 바꿔 적중률을 올리고, 양식 글자를 건너뛰어 빠르게 만드는 원리를 설명할 수 있습니다.',
        flow=['dial', 'measure'], dials={'kv': 'KV 캐시를 기수 트리에 보관해 요청 사이에 다시 써요. 적중률 50~99%, 실제 서비스 52.4~74.1%.',
                                         'batch': '아낀 메모리로 배치를 키우고, 앞부분이 긴 요청부터 받아 적중률을 올려요.',
                                         'kernel': '압축 양식 지도로 정해진 글자를 한 번에 써 JSON 생성 처리량 1.6배.'},
        so='KV 캐시 다이얼을 "한 요청의 메모"에서 "모두가 함께 쓰는 보관함"으로 바꾼 편입니다. 같은 GPU로 처리량이 최대 6.4배.'),
    'week_08_textbook_ch06': dict(chap='6장', card='이 편을 읽으면 그림 · 임베딩 · 음성 인식 · 음성 합성 · 그림 · 영상 생성이 각각 어디서 막히고, 어떤 눈금(첫 토큰 대신 첫 단어 · 실시간 배율 · 동시 사용자 수)으로 재고, 어떤 다이얼을 돌리는지 설명할 수 있습니다.',
        flow=['model', 'dial', 'measure'], dials={'kv': 'VLM은 그림 토큰이 입력을 길게 만들어 KV 캐시 양자화 · 접두사 캐싱이 더 중요해져요.',
                                                  'batch': '임베딩은 큰 배치와 줄 세우기(큐), TTS는 실시간 스트림 수에 맞춘 배치, 영상은 배치 1.',
                                                  'precision': 'FP8 — 임베딩 무게, TTS 무게 · KV, 그림 · 영상은 계산(GEMM)과 어텐션까지.',
                                                  'split': '임베딩 · ASR · TTS는 GPU 한 장(또는 MIG)씩 옆으로 늘리고, 영상은 8장이 컨텍스트 병렬로 한 편을.',
                                                  'kernel': '그림 · 영상은 어텐션 커널(FlashAttention 3 · 4, SageAttention)과 Torch 컴파일이 핵심.'},
        so='같은 다섯 다이얼이라도 입출력 유형마다 돌리는 방향이 다릅니다. 글 공장의 요령이 어디까지 통하고 어디서 바뀌는지 보는 편이에요.'),
    'week_08_article_01': dict(chap='6장', paper='LLaVA', card='이 편을 읽으면 그림 조각을 얇은 표 하나로 글 토큰 자리에 옮겨 LLM에게 보여 주는 원리와, 글만 읽는 GPT-4로 그림 지시 데이터를 만들어 두 단계로 가르치는 방법, 그림 한 장이 추론 비용을 얼마나 늘리는지 설명할 수 있습니다.',
        flow=['model', 'measure'], dials={'kv': '그림 한 장 = 그림 토큰 256개(224px), 448px면 1,024개. 같은 사진은 KV를 다시 써요.',
                                          'precision': '해상도가 품질과 속도를 함께 바꾸는 새 다이얼 — 두 배 해상도면 토큰 네 배.'},
        so='교재 6.1절 VLM의 기본 설계도입니다. 그림이 곧 "긴 앞부분"이라는 것, 그래서 KV 캐시 다이얼이 더 중요해진다는 것이 핵심이에요.'),
    'week_09_textbook_ch07': dict(chap='7장', card='이 편을 읽으면 모델을 컨테이너로 포장하고, 손님 수에 맞춰 복제본을 늘리고 줄이고(콜드 스타트 · 배치 · 길 안내), 여러 클라우드로 안 멈추게 하고, 카나리로 배포하고 비용을 총액으로 비교하는 법을 설명할 수 있습니다.',
        flow=['goal', 'hw', 'dial', 'measure'], dials={'batch': '동시 처리 목표 = 배치 크기. 모든 복제본이 차면 늘리고, 반쯤 빈 배치가 많으면 줄여요. 연속 배치가 기본이에요.',
                                                       'precision': '양자화한 가중치는 작아서 콜드 스타트(가중치 불러오기)도 빨라져요.',
                                                       'kv': 'KV 캐시 앞부분이 맞는 복제본으로 보내는 길 안내 — 늘어난 복제본 사이에서도 캐시를 다시 써요.',
                                                       'split': '복제본을 늘리고 줄이고, 여러 클러스터 · 클라우드에 나누고, 여러 모델 파이프라인은 단계마다 따로 늘려요.'},
        so='다섯 다이얼을 서비스의 설정값으로 옮기는 편입니다. 다이얼을 잘 돌린 모델도 손님이 몰리는 날을 버텨야 쓸모가 있어요.'),
    'week_09_article_01': dict(chap='7장', paper='AgentDojo', card='이 편을 읽으면 도구를 쓰는 AI 에이전트가 남이 쓴 글 속 숨은 명령(프롬프트 인젝션)에 얼마나 넘어가는지 세 점수로 재고, 필요한 도구만 열어 주는 방어가 왜 통하고 어디서 한계가 있는지 설명할 수 있습니다.',
        flow=['goal', 'measure'], dials={'split': '도구 권한도 운영 설정이에요. 읽기만 하는 일에 쓰기 도구를 주지 않는 것이 가장 값싼 방어(공격 성공률 57.69% → 6.84%)예요.'},
        so='다이얼이 아니라 운영의 마지막 관문 — 보안을 재는 편입니다. 빠르고 싼 에이전트도 남의 글에 속으면 서비스로 내보낼 수 없어요.'),
}
