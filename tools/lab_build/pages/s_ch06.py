# -*- coding: utf-8 -*-
"""8주차 교재편 초보자 슬라이드 — 『Inference Engineering』 6장 Modalities.
양식: week_02_textbook_ch02_p3_to_end_slide/easy_guide.html (1280×720 무대, ← → 넘기기, N 노트, T 목차, G 용어, F 전체 화면) · 흰 배경.
관련 내용은 ahnboat.xyz 연구실 콘텐츠를 활용하고, 슬라이드마다 출처 주소를 적는다.
사용: python3 s_ch06.py <스터디 북 루트>
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab import sprites

SLUG = 'week_08_textbook_ch06'
GH = 'https://adminmrobo.github.io/'
SB = GH + 'inference_engineering_study/'
# 활용한 ahnboat.xyz 콘텐츠 (제목, 주소, 이 슬라이드에서 쓴 곳)
SRC = {
 'home': ('ahnboat.xyz — 안상선의 연구실', 'https://www.ahnboat.xyz', '전체'),
 'd2n': ('모든 데이터는 숫자가 된다 — 시리즈 목차', GH + 'data_to_numbers_lab/', '대시보드 A'),
 'bpe': ('하루의 실험실 EP.05 : 글을 조각으로 — 토큰 나누기(BPE)', GH + 'Tokenization-BPE-tutorial/', '대시보드 A'),
 'cnn': ('하루의 실험실 : 필터를 미끄러뜨리는 망 (CNN)', GH + 'CNN-neural-network-tutorial/', '① VLM'),
 'imgcls': ('AI는 이미지를 어떻게 구분할까?', GH + 'AI_image_classification/', '① VLM'),
 'llava': ('인퍼런스 스터디 북 8주차 논문편 · 그림을 글 토큰으로 — LLaVA', SB + 'week_08_article_01/', '① VLM'),
 'motion': ('AI는 동작을 어떻게 알아보고 만들까?', GH + 'motion_ai_series_01/', '② 영상 이해 · ⑩ 영상 생성'),
 'emb': ('벡터 DB 연구실 2장 · 말을 좌표로 (임베딩과 유사도)', GH + 'vector_db_lab/02_embedding.html', '③ 임베딩'),
 'vstore': ('벡터 DB 연구실 3장 · 벡터 창고 (저장 · 색인 · 검색)', GH + 'vector_db_lab/03_vector_store.html', '④ 두 줄'),
 'nlp20': ('말을 숫자로 바꾸는 20가지 방법 — NLP 치트시트를 5층 지도로 다시 읽기', GH + 'nlp20_five_floor_map/', '③ 임베딩'),
 'easy3': ('2장 후반 발표 · 병목을 찾아라 (쉬운 가이드)', GH + 'inference_engineering_study_week_02_textbook_ch02_p3_to_end_slide/easy_guide.html', '대시보드 B · 복습 · ⑨ 그림 생성'),
 'render': ('AI 렌더링 연구실 3부작', GH + 'ai_rendering/', '⑨ 그림 생성'),
 'charai': ('생성편 · 그리는 손 — 캐릭터 × 인공지능', GH + 'character_x_ai_generate/', '⑨ 그림 생성'),
 'w06': ('인퍼런스 스터디 북 5장 전반 · 튜닝 공방 ① (양자화 · 추측 디코딩)', SB + 'week_06_textbook_ch05_01/', '① VLM · ③ 임베딩'),
 'w07': ('인퍼런스 스터디 북 5장 후반 · 튜닝 공방 ② (캐싱 · 병렬 · 분리)', SB + 'week_07_textbook_ch05_02/', '① VLM · ⑩ 영상 생성'),
 'sgl': ('인퍼런스 스터디 북 5장 논문 · 같은 앞부분은 한 번만 (SGLang)', SB + 'week_07_article_01/', '① VLM'),
 'a01': ('인퍼런스 스터디 북 부록 A · CPU와 GPU는 실제로 어떻게 일할까', SB + 'appendix/a01_cpu_gpu_process/', '복습'),
 's03': ('생성형 AI 시리즈 03 · 그림 한 장이 GPU를 지나가는 1분 (목차)', GH + 'ai_series_03/', '⑨-1 ~ ⑨-7'),
 's03_3': ('생성형 AI 시리즈 03 · 7-3 잡음에서 그림으로', GH + 'ai_series_03/7-3_noise_to_image.html', '⑨-2 · ⑨-3 · ⑨-4'),
 's03_4': ('생성형 AI 시리즈 03 · 7-4 한 단계 동안 GPU 안에서', GH + 'ai_series_03/7-4_one_step_gpu.html', '⑨-1 · ⑨-5'),
 's03_5': ('생성형 AI 시리즈 03 · 7-5 16GB에 다 안 들어갈 때', GH + 'ai_series_03/7-5_fit_16gb.html', '⑨-6'),
 's03_2': ('생성형 AI 시리즈 03 · 7-2 작게 그리고 나중에 키우기 (VAE)', GH + 'ai_series_03/7-2_small_then_large.html', '⑨-7'),
 's03_dash': ('생성형 AI 시리즈 03 · 그림 한 장 계기판 (실측 43초 재생)', GH + 'ai_series_03/dashboard.html', '⑨-1 · ⑨-5'),
 'dl01': ('드로잉 연구실 · 로컬 그림편 1부 · 로컬로 그리기', GH + 'drawing_lab_local_qwen21/01_local.html', '⑨-1 · ⑨-6'),
 'dl02': ('드로잉 연구실 · 로컬 그림편 2부 · 2511과 2.1 나란히 보기', GH + 'drawing_lab_local_qwen21/02_compare.html', '⑨-8'),
 'dl': ('드로잉 연구실 · 로컬 그림편 (목차)', GH + 'drawing_lab_local_qwen21/', '⑨-8'),
 'ch06': ('인퍼런스 스터디 북 8주차 교재편 · 다품종 라인 (연구실 해설)', SB + SLUG + '/', '전체'),
}
def src(*keys):
    return '<div class="src">출처 · ' + ' · '.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (SRC[k][1], SRC[k][0]) for k in keys) + '</div>'
def app(key, label='ahnboat.xyz에서 더 보기 ↗'):
    return '<a class="applink" href="%s" target="_blank" rel="noopener">%s</a>' % (SRC[key][1], label)
NAME = {'doc': '박사', 'asst': '조수 하루', 'fly': '초파리 연구원', 'robo': '주판봇', 'sia': '인턴 시아', 'moa': '인턴 모아'}
def say(who, mood, text, flip=False):
    return '<div class="say" data-w="%s"><img %sdata-who="%s" data-mood="%s" alt=""><div><span class="nm">%s</span>%s</div></div>' % (who, 'class="flip" ' if flip else '', who, mood, NAME[who], text)
def note(label, text, o=True):
    return '<div class="note%s"><p class="lab%s">%s</p><p>%s</p></div>' % (' o' if o else '', ' o' if o else '', label, text)

TERM = {
 'modal': ['모달리티', 'modality', '모델이 받는 것과 내는 것의 종류 (글 · 그림 · 소리 · 영상 · 숫자 좌표)'],
 'token': ['토큰', 'token', '모델이 한 번에 읽고 쓰는 조각. 글은 낱말 조각, 그림은 그림 조각'],
 'ar': ['자기회귀', 'autoregressive', '쓴 것을 다시 넣어 다음 토큰 하나를 고르는 방식'],
 'dn': ['반복 디노이징', 'iterative denoising', '잡음판을 여러 번 닦아 결과에 다가가는 방식'],
 'ttft': ['첫 토큰 시간', 'TTFT', '질문을 보내고 첫 토큰이 나올 때까지'],
 'ttfb': ['첫 바이트 시간', 'TTFB', '목소리의 첫 소리 조각이 나올 때까지 (TTS의 TTFT)'],
 'rtf': ['실시간 배율', 'RTF', '소리 길이 ÷ 처리 시간. 클수록 빠르다'],
 'vlm': ['그림 읽는 언어 모델', 'VLM', '작은 눈(비전 인코더) + 큰 머리(LLM)'],
 'patch': ['그림 조각', 'patch', '사진을 바둑판처럼 자른 작은 네모. 하나가 그림 토큰 하나'],
 'down': ['다운샘플링', 'downsampling', '해상도 · 프레임 수를 줄여 토큰을 덜 쓰기'],
 'kv': ['KV 캐시', 'KV cache', '앞 토큰의 키 · 값 메모. 입력이 길수록 커진다'],
 'emb': ['임베딩', 'embedding', '뜻을 정해진 길이의 숫자 줄(좌표)로 바꾼 것'],
 'cos': ['코사인 유사도', 'cosine similarity', '두 화살표가 같은 쪽을 가리키는 정도. 1이면 같다'],
 'queue': ['줄 세우기', 'queue', '몰려든 요청을 줄 세워 차례로 넘기는 장치'],
 'asr': ['음성 인식', 'ASR', '말을 글로 받아 적기 (예: Whisper)'],
 'vad': ['말소리 구간 찾기', 'VAD', '말하는 곳과 조용한 곳을 가려 소리를 자르는 작은 모델'],
 'stream': ['스트리밍', 'streaming', '소리를 계속 받고 글을 계속 보내는 연결 (WebSocket)'],
 'tts': ['음성 합성', 'TTS', '글을 목소리로 (예: Orpheus)'],
 'cascade': ['이어 달리기', 'cascade', '받아 적기 → LLM → 목소리 합성을 차례로 잇는 구조'],
 'cfg': ['가이던스', 'guidance', '프롬프트를 쓴 계산과 안 쓴 계산의 차이를 키워 프롬프트를 따르게 함'],
 'comp': ['계산 병목', 'compute bound', '계산하는 손이 모자라 기다리는 상태'],
 'mem': ['메모리 병목', 'memory bound', '자재(데이터)가 들어오기를 기다리는 상태'],
 'cp': ['컨텍스트 병렬', 'context parallelism', '무게는 GPU마다 복사하고 어텐션 계산을 나눠 맡기기'],
 'ring': ['링 어텐션', 'ring attention', 'GPU가 원으로 앉아 중간 결과를 옆으로 넘기기'],
 'amdahl': ['나머지가 정하는 상한', 'Amdahl', '일부만 빨라지면, 안 빨라진 나머지가 전체 속도의 상한을 정한다'],
 'seed': ['시드', 'seed', '어떤 잡음에서 시작할지 정하는 번호. 같으면 같은 그림이 다시 나온다'],
 'step': ['단계 수', 'steps', '잡음을 걷어 내는 횟수. 이 서버는 25단계'],
 'vae': ['색 되살리기', 'VAE', '작게 접힌 작업용 숫자를 사람 눈에 보이는 그림으로 펼치는 부품'],
 'vram': ['그래픽 메모리', 'VRAM', '그래픽카드 안의 작업대. 이 서버는 16GB'],
 'ref': ['참고 그림', 'reference image', '인물의 생김새를 알려 주려고 함께 붙이는 그림'],
 'mig': ['GPU 나눠 쓰기', 'MIG', 'GPU 한 장을 작은 GPU 여러 개로 나눠 쓰기'],
}

SLIDES = []
def S(sid, title, sec, note, body, mod='', terms='', cls=''):
    SLIDES.append('<section class="slide%s"%s data-title="%s" data-sec="%s"%s%s data-note="%s">%s</section>' % (
        (' ' + cls) if cls else '', (' id="%s"' % sid) if sid else '', title, sec, (' data-mod="%s"' % mod) if mod else '', (' data-terms="%s"' % terms) if terms else '', note.replace('"', '&quot;'), body))

# 0 표지
S('s0', '표지', '', '오늘 약 50분: 오프닝(학습 목표 · 지도) → PART 1 다품종 라인 입문 → PART 2 읽고 찾는 AI → PART 3 듣고 말하는 AI → PART 4 그리는 AI(실제 서버 사례 포함) → 마무리(어느 라인 · 한 장 정리 · 3줄 요약). ← → 넘기기, N 노트, T 목차, G 용어, F 전체 화면.', """
<div class="cover"><div class="cv-l"><div class="cv-k">인퍼런스러닝 × 8주차</div><h1>다품종 라인</h1>
<p class="cv-sub">그림 · 숫자 좌표 · 소리 · 영상 — 글 공장 요령은 어디까지 통할까</p><p class="cv-tags">VLM · 임베딩 · 음성 인식 · 음성 합성 · 그림 생성 · 영상 생성 · 실제 서버 사례</p>
<div class="cv-rule"></div><p class="cv-parts">PART 1 다품종 라인 입문 · PART 2 읽고 찾는 AI · PART 3 듣고 말하는 AI · PART 4 그리는 AI</p>
<p class="cv-by">글 · 안상선 ((주)M-Robo 대표) · 처음 오신 분을 위한 쉬운 슬라이드<br>원전 Philip Kiely, 『Inference Engineering』 6장 Modalities (Baseten Books, 2026)</p></div>
<div class="cv-r"><div class="cv-img"><img src="thumb.jpg" alt="다품종 라인 표지 그림" width="420"></div></div></div>""" + src('home', 'ch06'))

# 오프닝 · 학습 목표와 여정
S('sGoal', '오늘의 학습 목표와 여정', '오프닝', '이 수업이 끝나면 할 수 있는 것 세 가지. ① 원형 두 가지로 품종을 나누고 ② 품종마다 먼저 돌릴 다이얼을 고르고 ③ 실제 서버 기록으로 교재의 원리를 확인한다. 오른쪽은 오늘의 여정: 네 파트, 각 파트는 계기판 → 세부 장 → 실제 사례 순서.', """
<div class="kicker">오프닝 <span class="sec">학습 목표</span></div><h2>오늘의 학습 목표와 여정</h2>
<div class="row"><div class="col w2"><p class="lab">이 수업이 끝나면 할 수 있는 것 세 가지</p>
<div class="goal"><b>1</b><div><h4>그림 · 소리 · 영상 AI가 글 AI(LLM)와 무엇이 같고 다른지 자기 말로 설명한다</h4><p>원형 두 가지(토큰 이어 쓰기 · 판 여러 번 닦기) · 눈금 · 막히는 곳을 비교한다</p></div></div>
<div class="goal"><b>2</b><div><h4>품종마다 먼저 돌릴 다이얼을 고른다</h4><p>다운샘플링 · 두 줄 · 스트리밍 · 가이던스 끄기 · 컨텍스트 병렬 — 막힌 곳에 맞춰</p></div></div>
<div class="goal"><b>3</b><div><h4>실제 서버 기록으로 교재의 원리를 확인한다</h4><p>RTX 5060 Ti에서 그림 한 장 43초 — 단계 · 전력 · 메모리 숫자를 읽는다</p></div></div></div>
<div class="col" style="flex:.62"><div class="journey"><p class="lab o">오늘의 여정</p><div><b>PART 1</b><span>다품종 라인 입문</span></div><div><b>PART 2</b><span>읽고 찾는 AI · VLM · 임베딩</span></div><div><b>PART 3</b><span>듣고 말하는 AI · ASR · TTS</span></div><div><b>PART 4</b><span>그리는 AI · 그림 · 영상</span></div><p class="tiny" style="border-top:1px solid var(--rule);padding-top:8px;margin-top:6px">계기판 → 세부 장 → 실제 사례 → 정리</p></div></div></div>""" + src('ch06'))

# 1 오늘 만드는 것
S('sIntro', '오늘 우리가 직접 만드는 것', '도입', '이번 주는 글만이 아니라 그림을 읽고, 말을 받아 적고, 목소리를 만들고, 그림 · 영상을 그리는 AI를 직접 돌려 보는 주간. 카드를 눌러 각 품종이 무엇을 받고 무엇을 내는지 보여 주세요. 핵심: 같은 GPU 위에서 돌지만 일하는 방식이 다르다.', '''
<div class="kicker">도입 <span class="sec">6장 도입 · 모달리티 표</span></div><h2>오늘 직접 돌려 볼 AI 네 가지</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="inC" width="700" height="360"></canvas></div><div class="ctrl" id="inB"><button class="bt" data-in="see" aria-pressed="true">사진 읽기</button><button class="bt" data-in="hear" aria-pressed="false">말 받아 적기</button><button class="bt" data-in="speak" aria-pressed="false">목소리 만들기</button><button class="bt" data-in="draw" aria-pressed="false">그림 · 영상 그리기</button></div></div>
<div class="col"><div class="card"><h4 class="i">한 줄 핵심</h4><p class="small">입출력 유형은 열한 가지가 넘지만, 일하는 방식(원형)은 <b>두 가지</b>뿐이에요 <span class="chip book">책</span></p></div><div class="card" id="inTxt"></div></div></div>''' + src('d2n', 'ch06'), 'intro', 'modal,token')

# 2 대시보드 A
S('sA', '대시보드 A · 모든 데이터는 숫자가 된다', '도입', '글은 낱말 조각(토큰), 그림은 바둑판 조각(패치), 소리는 짧은 시간 조각(프레임), 영상은 프레임 × 패치. 모두 숫자 줄이 되어 모델에 들어간다. ahnboat.xyz "모든 데이터는 숫자가 된다" 시리즈와 BPE 편에서 가져온 관점. 슬라이더로 길이를 바꾸면 토큰 수가 얼마나 달라지는지 보여 주세요.', app('d2n') + '''
<div class="kicker">대시보드 A <span class="sec">숫자로 바꾸기 · 토큰 세기</span></div><h2>글 · 그림 · 소리 · 영상 — 모두 숫자 조각이 된다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="aC" width="700" height="330"></canvas></div>
 <div class="ctrl"><button class="bt" data-a="txt" aria-pressed="true">글</button><button class="bt" data-a="img" aria-pressed="false">그림</button><button class="bt" data-a="aud" aria-pressed="false">소리</button><button class="bt" data-a="vid" aria-pressed="false">영상</button><label>크기</label><input type="range" id="aS" min="1" max="10" value="4"><span class="val" id="aSV"></span></div></div>
 <div class="col"><div class="kpis" style="--n:1" id="aK"></div><div class="card"><p class="small" id="aT"></p></div></div></div>''' + src('d2n', 'bpe'), 'dataA', 'token,patch')

# 3 대시보드 B
S('sB', '대시보드 B · 두 원형', '도입', '왼쪽: 자기회귀 — 토큰을 하나씩 이어 쓴다. 매번 가볍게, 대신 순서대로라 메모리 통로가 막힌다(LLM 디코드 · ASR 디코더 · TTS). 오른쪽: 반복 디노이징 — 판 전체를 여러 번 닦는다. 매번 무겁게, 계산이 막힌다(그림 · 영상). ▶ 단추로 둘을 동시에 돌려 비교하세요. 3주차 쉬운 가이드의 디노이징 슬라이드와 같은 그림.', app('easy3', '3주차 쉬운 가이드 ↗') + '''
<div class="kicker">대시보드 B <span class="sec">원형 두 가지 · 2장 복습</span></div><h2>한 토큰씩 이어 쓰기 vs 판 전체를 여러 번 닦기</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="bC" width="720" height="330"></canvas></div><div class="ctrl"><button class="bt primary" id="bPlay">▶ 둘 다 돌리기</button><label>진행</label><input type="range" id="bS" min="0" max="100" value="0"><span class="val" id="bSV"></span></div></div>
<div class="col"><div class="pair2" style="grid-template-columns:1fr"><div class="side inf"><h4>자기회귀 · VLM · 임베딩 · ASR · TTS</h4><p class="small">토큰 하나에 모델 한 번. <b class="i">메모리 통로</b>가 막혀요.</p></div><div class="side fac"><h4>반복 디노이징 · 그림 · 영상</h4><p class="small">단계 하나에 모델 두 번(가이던스). <b class="a">계산</b>이 막혀요.</p></div></div></div></div>''' + src('easy3', 'ch06'), 'twoB', 'ar,dn,comp,mem')

# 4 대시보드 C
S('sC', '대시보드 C · 눈금이 바뀐다', '도입', '품종마다 재는 눈금이 다르다. LLM은 첫 토큰(TTFT), TTS는 첫 소리 · 첫 문장(토큰 하나는 안 들림), 실시간 ASR은 조각 하나 왕복 200ms, 긴 녹음 ASR은 실시간 배율(RTF), 그림 · 영상은 한 장 · 한 편 시간. 단추를 바꾸면 시간축 위에서 무엇을 재는지 깃발이 움직입니다.', '''
<div class="kicker">대시보드 C <span class="sec">무엇으로 재나</span></div><h2>품종마다 "빠르다"의 뜻이 다르다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="cC" width="720" height="300"></canvas></div><div class="ctrl" id="cB"><button class="bt" data-c="llm" aria-pressed="true">LLM</button><button class="bt" data-c="tts" aria-pressed="false">TTS</button><button class="bt" data-c="asr" aria-pressed="false">ASR 실시간</button><button class="bt" data-c="rtf" aria-pressed="false">ASR 긴 녹음</button><button class="bt" data-c="img" aria-pressed="false">그림 · 영상</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="cK"></div><div class="card"><p class="small" id="cT"></p></div></div></div>''' + src('ch06'), 'metricC', 'ttft,ttfb,rtf')

# 5 지도
S('sMap', '오늘의 지도', '도입', '도입 다음은 복습 한 장, 그리고 교재 순서대로 품종 열 개의 계기판. 카드를 누르면 그 장으로 갑니다.', '''
<div class="kicker">오늘의 지도 <span class="sec">누르면 그 장으로 · 품종마다 세부 장이 이어져요</span></div><h2>교재 6.1 → 6.6, 계기판 열 개 + 세부 장</h2>
<div class="agenda"><a href="#sMod" data-go="sMod"><b>모달리티 표</b><span>AI 열한 가지</span></a><a href="#sRev" data-go="sRev"><b>복습</b><span>프리필 · 디코드 · 병목</span></a><a href="#s1" data-go="s1"><b>① VLM</b><span>토큰 1,000개 · ①-2 처방 다섯</span></a><a href="#s2" data-go="s2"><b>② 영상 이해</b><span>4초에 10만 · ②-2 옴니</span></a><a href="#s3" data-go="s3"><b>③ 임베딩</b><span>뜻을 좌표로 · ③-2 마트료시카</span></a>
<a href="#s4" data-go="s4"><b>④ 두 줄</b><span>대량 vs 조회 · ④-2 서빙</span></a><a href="#s5" data-go="s5"><b>⑤ ASR</b><span>⑤-0 Whisper 속 · 200ms</span></a><a href="#s6" data-go="s6"><b>⑥ ASR 긴 녹음</b><span>4초에 · ⑥-2 환각 · ⑥-3 화자</span></a><a href="#s7" data-go="s7"><b>⑦ TTS</b><span>더 많이 · ⑦-2 소리 토큰</span></a>
<a href="#s8" data-go="s8"><b>⑧ 이어 달리기</b><span>받아 적기 → LLM → 목소리</span></a><a href="#s9" data-go="s9"><b>⑨ 그림 생성</b><span>⑨-0a 공장 · ⑨-0b 커널 · 끄기 요령</span></a><a href="#sR1" data-go="sR1"><b>⑨-1~9 실제 사례</b><span>우리 서버로 그려 보기</span></a><a href="#s10" data-go="s10"><b>⑩ 영상 생성</b><span>70~80% · ⑩-2 · ⑩-3 병렬</span></a><a href="#sLine" data-go="sLine"><b>어느 라인?</b><span>내 일 고르기</span></a></div>''' + src('ch06'))

# 6 복습
S('sRev', '복습 · 프리필 · 디코드 · 병목', '복습 · 2~5장', '질문을 한꺼번에 읽는 프리필은 계산이, 한 토큰씩 쓰는 디코드는 메모리 통로가 막힌다(2장). 그림 생성은 계산이 막힌다. GPU를 손(계산)과 통로(메모리)로 보는 부록 A, 병목 판정은 3주차 쉬운 가이드. 막대를 움직여 어느 쪽이 기다리는지 보여 주세요.', app('a01', '부록 A · CPU와 GPU ↗') + '''
<div class="kicker">복습 <span class="sec">2장 · 3장 · 5장</span></div><h2>계산하는 손이 모자란가, 자재 통로가 막혔나</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="rC" width="700" height="300"></canvas></div><div class="ctrl"><label>일의 성질 (1바이트당 계산)</label><input type="range" id="rS" min="1" max="600" value="62"><span class="val" id="rSV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="rK"></div><div class="card"><p class="small">H100 기준선 <b>295</b>보다 작으면 통로가 막히고(메모리 병목), 크면 손이 모자라요(계산 병목) <span class="chip book">책 2장</span></p></div></div></div>''' + src('a01', 'easy3'), 'rev', 'comp,mem')

# 7 ① VLM
S('s1', '① VLM — 그림 한 장 = 토큰 약 1,000개', '6.1', 'VLM = 작은 눈(비전 인코더) + 큰 머리(LLM). Mistral Large 3은 눈 20억, 머리 6,730억. 그림은 바둑판 조각으로 잘려 그림 토큰이 되고, 고해상도 한 장이 약 1,000토큰(책). 해상도를 두 배로 올리면 토큰은 네 배. 짝 논문 LLaVA는 224px에서 256개(14픽셀 조각). 그림 조각 원리는 ahnboat.xyz CNN · 이미지 분류 편.', app('llava', '짝 논문 LLaVA ↗') + '''
<div class="kicker">① VLM <span class="sec">교재 6.1 · 그림 6.1</span></div><h2>사진은 조각 토큰이 되어 질문보다 길어진다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="vC" width="720" height="320"></canvas></div><div class="ctrl"><label>해상도</label><button class="bt" data-v="224" aria-pressed="true">224</button><button class="bt" data-v="448" aria-pressed="false">448</button><button class="bt" data-v="896" aria-pressed="false">896</button><label>사진</label><input type="range" id="vN" min="1" max="6" value="1"><span class="val" id="vNV"></span><button class="bt primary" id="vPlay">▶ 조각내기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="vK"></div><div class="card"><p class="small">입력이 길어지면 <b>KV 캐시</b>가 커져요 → KV 양자화 · 같은 그림 접두사 캐싱 · 다운샘플링 <span class="chip book">책</span></p></div></div></div>''' + src('cnn', 'imgcls', 'llava', 'w06', 'sgl'), 'vlm', 'vlm,patch,kv,down')

# 8 ② 영상 이해
S('s2', '② 영상 이해 — 4초에 토큰 거의 10만', '6.1.1', '영상 1초 = 24프레임, 프레임 하나 = 고화질 그림 약 1,000토큰 → 4초면 96,000(책: 거의 10만). 그래서 다운샘플링(해상도 · 프레임 줄이기)이 사실상 필수. 움직임을 보려면 한 조각을 한 번에 넣어야 한다. 동작을 알아보는 AI는 ahnboat.xyz 모션 AI 시리즈.', app('motion', '모션 AI 시리즈 ↗') + '''
<div class="kicker">② 영상 이해 <span class="sec">교재 6.1.1 · 6.1.2</span></div><h2>프레임 수 × 길이 × 해상도 = 토큰</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="dC" width="720" height="300"></canvas></div><div class="ctrl"><label>초당 프레임</label><input type="range" id="dF" min="1" max="30" value="24"><span class="val" id="dFV"></span><label>길이</label><input type="range" id="dS" min="1" max="10" value="4"><span class="val" id="dSV"></span><button class="bt" id="dR" aria-pressed="false">저해상도</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="dK"></div><div class="card"><p class="small">많은 VLM은 소리를 못 들어요 → 받아 적기(ASR) 모델을 따로 붙여 글로 넣어요 <span class="chip book">책</span></p></div></div></div>''' + src('motion', 'ch06'), 'vid', 'down,token')

# 9 ③ 임베딩
S('s3', '③ 임베딩 — 뜻을 좌표로', '6.2', '임베딩은 글 · 그림의 뜻을 정해진 길이의 숫자 줄(좌표)로. 비슷한 뜻은 가까이. 낱말 두 개를 눌러 화살표 사이 각도(코사인 유사도)를 보세요. FP8로 양자화한 뒤 원본과 코사인 99% 이상이면 합격(책). ahnboat.xyz 벡터 DB 연구실 2장 · NLP 20가지 방법에서 가져온 그림.', app('emb', '벡터 DB 연구실 2장 ↗') + '''
<div class="kicker">③ 임베딩 <span class="sec">교재 6.2 · 그림 6.2</span></div><h2>비슷한 뜻은 가까이 — 화살표 각도로 잰다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="eC" width="720" height="330"></canvas></div><p class="tiny" style="margin:6px 0 0">낱말 점을 두 번 눌러 고르세요. 처음 고른 낱말 → 다음 고른 낱말 사이 코사인을 계산해요.</p></div>
<div class="col"><div class="kpis" style="--n:1" id="eK"></div><div class="card"><p class="small">양자화 검사: 같은 입력을 원본 · 양자화 모델에 넣어 <b>코사인 99% 이상</b>인지 <span class="chip book">책</span></p></div></div></div>''' + src('emb', 'nlp20', 'w06'), 'emb', 'emb,cos')

# 10 ④ 두 줄
S('s4', '④ 임베딩의 두 줄 — 대량 작업 vs 빠른 조회', '6.2', '트래픽이 두 종류: 밤샘 대량 작업(문서 수백만 개 색인, 처리량)과 손님 조회(검색어 하나, 1ms가 체감). 둘 다 필요하면 시스템을 따로(책). 한 줄로 섞으면 대량 묶음 뒤에서 손님이 기다린다. 단추로 "한 줄 / 두 줄"을 바꿔 손님 대기 시간을 보세요. 큰 배치와 줄 세우기(큐)가 핵심. 벡터 창고는 ahnboat.xyz 벡터 DB 연구실 3장.', app('vstore', '벡터 DB 연구실 3장 ↗') + '''
<div class="kicker">④ 두 줄 <span class="sec">교재 6.2 · 6.2.2 · 그림 6.3</span></div><h2>밤샘 대량 작업과 손님 조회는 줄을 나눈다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="qC" width="720" height="320"></canvas></div><div class="ctrl"><button class="bt" data-q="one" aria-pressed="false">한 줄로 섞기</button><button class="bt" data-q="two" aria-pressed="true">두 줄로 나누기</button><button class="bt primary" id="qPlay">▶ 흘려 보기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="qK"></div><div class="card"><p class="small">모델이 작아 GPU 여러 장을 묶지 않고 <b>GPU마다 복제본</b>, 옆으로 늘려요 <span class="chip book">책</span></p></div></div></div>''' + src('vstore', 'ch06'), 'queue', 'queue,emb')

# 11 ⑤ ASR 실시간
S('s5', '⑤ ASR 실시간 — 왕복 200ms', '6.3.1', '실시간 받아 적기는 소리 한 조각의 왕복 시간을 본다. 목표 200ms(사람 평균 반응 시간). 엔진(TensorRT-LLM)은 이미 빠르니, 가장 큰 향상은 스트리밍(WebSocket) — VAD가 말 구간마다 자르고, 같은 GPU에서 앞 조각 글을 다음 조각의 앞부분으로 써 품질을 올린다. ▶로 말이 흘러가며 조각나는 모습을 보여 주세요. 소리가 숫자가 되는 과정은 "모든 데이터는 숫자가 된다".', app('d2n', '소리도 숫자로 ↗') + '''
<div class="kicker">⑤ ASR 실시간 <span class="sec">교재 6.3 · 6.3.1 · 그림 6.4</span></div><h2>말을 들으며 바로 받아 적기 — 스트리밍과 VAD</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="stC" width="720" height="320"></canvas></div><div class="ctrl"><button class="bt primary" id="sPlay">▶ 말하기 시작</button><label>왕복 시간</label><input type="range" id="sL" min="80" max="600" step="10" value="180"><span class="val" id="sLV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="sK"></div><div class="card"><p class="small">Whisper 최대 <b>15억 5천만</b> 파라미터 · 30초 조각 · 시간 대부분은 디코더 <span class="chip book">책</span></p></div></div></div>''' + src('d2n', 'ch06'), 'stream', 'asr,vad,stream')

# 12 ⑥ ASR 긴 녹음
S('s6', '⑥ ASR 긴 녹음 — 1시간을 4초 안에', '6.3.2', '긴 녹음은 실시간 배율(RTF = 소리 길이 ÷ 처리 시간)로 잰다. 가장 빠른 타자수가 1시간을 30분에 받아 적으면 2배, 최적화 배포는 1시간을 4초 안 → 약 1,000배(책). VAD로 자르고, 여러 GPU · MIG가 조각을 동시에 받아 적고, 시간 표시로 잇는다. GPU를 늘리면 거의 직선으로 빨라진다. 슬라이더를 올리며 RTF가 오르는 걸 보여 주세요.', '''
<div class="kicker">⑥ ASR 긴 녹음 <span class="sec">교재 6.3.2 · 그림 6.5</span></div><h2>자르고 → 동시에 받아 적고 → 잇는다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="lC" width="720" height="320"></canvas></div><div class="ctrl"><label>GPU</label><input type="range" id="lG" min="1" max="16" value="8"><span class="val" id="lGV"></span><label>녹음</label><input type="range" id="lL" min="10" max="120" step="10" value="60"><span class="val" id="lLV"></span><button class="bt primary" id="lPlay">▶ 받아 적기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="lK"></div><div class="card"><p class="small">같은 말이 되풀이되는 환각은 <b>압축률 · 분당 낱말 수</b>로 찾아 다시 돌려요 <span class="chip book">책</span></p></div></div></div>''' + src('ch06'), 'long', 'rtf,vad,mig')

# 13 ⑦ TTS
S('s7', '⑦ TTS — 더 빨리 말고 더 많이', '6.4', 'TTS는 미세조정한 LLM(Orpheus = Llama 3.2 3B) + 소리 토큰을 파형으로 바꾸는 오디오 디코더. 실시간에는 초당 80~100토큰이면 충분하고 그 이상은 이득이 없다(책). 남는 힘은 동시 사용자로 → 사용자당 비용이 크게 준다. 슬라이더로 사람당 필요한 토큰을 바꾸면 GPU 한 장이 받는 사람 수(점)가 바뀝니다. Orpheus TTFB 150ms(H100).', '''
<div class="kicker">⑦ TTS <span class="sec">교재 6.4 · 6.4.1 · 그림 6.6</span></div><h2>목소리는 실시간이면 충분 — 남는 힘은 동시 사용자로</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="tC" width="720" height="320"></canvas></div><div class="ctrl"><label>GPU 처리량(예시)</label><input type="range" id="tG" min="1000" max="8000" step="100" value="4000"><span class="val" id="tGV"></span><label>사람당</label><input type="range" id="tP" min="60" max="200" step="5" value="90"><span class="val" id="tPV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="tK"></div><div class="card"><p class="small">TTS는 긴 입력에 약해 <b>30초쯤</b> 지나면 목소리가 무너져요 → 문장 단위로 <span class="chip book">책</span></p></div></div></div>''' + src('ch06'), 'tts', 'tts,ttfb,mig')

# 14 ⑧ 이어 달리기
S('s8', '⑧ 이어 달리기 vs 목소리 대 목소리', '6.4.2', '지금 음성 시스템 대부분은 ASR → LLM → TTS 이어 달리기(그림 6.7) + VAD · 임베딩. 목소리 대 목소리 모델(gpt-realtime 등)은 하나로 합치지만, 출간 시점에는 쓸 만한 공개 모델이 없고 닫힌 모델은 덜 유능하고 비싸다(책). 단추로 "차례로 / 겹쳐서(스트리밍)"를 바꿔 손님이 느끼는 첫 반응을 비교하세요. 숫자는 교재 목표치를 참고한 예시.', '''
<div class="kicker">⑧ 이어 달리기 <span class="sec">교재 6.4.2 · 그림 6.7</span></div><h2>듣고 → 생각하고 → 말한다 · 지연이 더해진다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="kC" width="720" height="300"></canvas></div><div class="ctrl"><button class="bt" data-k="seq" aria-pressed="true">차례로 다 끝나고</button><button class="bt" data-k="str" aria-pressed="false">겹쳐서 (스트리밍)</button><button class="bt primary" id="kPlay">▶ 손님이 말한다</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="kK"></div><div class="card"><p class="small">세 모델이 비슷한 구조(특히 디코더)라서 하나로 합치는 연구가 활발해요 <span class="chip book">책</span></p></div></div></div>''' + src('ch06'), 'cascade', 'cascade,asr,tts')

# 15 ⑨ 그림 생성
S('s9', '⑨ 그림 생성 — 가이던스 끄기 요령', '6.5', '그림 생성은 계산이 막힌다. 최전선 LLM보다 10~20배 작다. 좋은 어텐션 커널(FlashAttention 3 · 4), FP8 GEMM(2배 FLOPS), 돌릴 GPU에서 Torch 컴파일. 요령: 윤곽은 앞 단계에서 정해지니 뒤 20단계는 가이던스를 꺼서 100번이 80번(책). ▶로 닦는 모습을, 슬라이더로 끄는 단계 수를 보여 주세요. 디노이징은 3주차 쉬운 가이드, AI로 그리는 이야기는 ahnboat.xyz AI 렌더링 · 생성편.', app('render', 'AI 렌더링 연구실 ↗') + '''
<div class="kicker">⑨ 그림 생성 <span class="sec">교재 6.5 · 6.5.1 · 6.5.2 · 그림 6.9</span></div><h2>뒤쪽 붓질에는 주문서를 다시 안 봐도 된다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="gC" width="720" height="320"></canvas></div><div class="ctrl"><button class="bt primary" id="gPlay">▶ 처음부터 닦기</button><label>가이던스 끄는 마지막 단계</label><input type="range" id="gK" min="0" max="50" value="20"><span class="val" id="gKV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="gKp"></div><div class="card"><p class="small">한 단계 = 프롬프트 있는 계산 + 없는 계산 = <b>두 번</b>. 끄면 한 번 <span class="chip book">책</span></p></div></div></div>''' + src('easy3', 'render', 'charai'), 'img', 'cfg,dn,comp')

# ⑨ 실제 사례 — 회원님 서버(RTX 5060 Ti 16GB · Qwen-Image-2.1 · ComfyUI)의 실측 기록과 실제 그림
RI = 'assets/real/'
def strip(prefix, keys, w, label='단계', on=None, ids=''):
    return '<div class="strip"%s>' % ids + ''.join('<figure data-k="%s"%s><img src="%s%s_%s.webp" width="%d" alt="%s %s"><figcaption>%s %d</figcaption></figure>' % (
        k, ' class="on"' if k == on else '', RI, prefix, k, w, label, int(k), label, int(k)) for k in keys) + '</div>'
REAL = '<span class="chip real">실측</span>'
BOOK = '<span class="chip book">책</span>'

S('sR1', '⑨-1 실제 사례 · 우리 서버로 한 장 그리기', '6.5 · 실제 사례', '여기부터 ⑨-9까지는 교재 6.5절의 원리를 회원님 서버에서 실제로 그린 기록으로 확인합니다. 장비: RTX 5060 Ti 16GB, 모델 Qwen-Image-2.1, ComfyUI, 25단계. 한 장은 약 43초: 잡음 걷어 내기 반복 25단계(한 단계 1.03초, 약 26초) + 반복 밖(글 이해 · 모델 옮겨 싣기 · 색 되살리기 · 저장) 약 17초. ▶를 누르면 실제 기록 시간을 4배 빠르게 재생합니다. 출처: ai_series_03 7-4 · 계기판, 드로잉 연구실 1부.', app('s03_dash', '실측 43초 계기판 ↗') + '''
<div class="kicker">⑨-1 실제 사례 <span class="sec">교재 6.5 · RTX 5060 Ti 16GB · Qwen-Image-2.1</span></div><h2>내 컴퓨터에서 그림 한 장 = 약 43초</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="r1C" width="720" height="330"></canvas></div><div class="ctrl"><button class="bt primary" id="r1Play">▶ 실제 기록대로 그리기 (4배 빠르게)</button><span class="tiny">25단계 · 832×1216 · 시드 고정</span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="r1K"></div><div class="card"><p class="small">교재: 그림 모델은 단계를 반복하는 <b>디노이저</b> 줄이에요 ''' + BOOK + '''<br>우리 서버: 그 반복이 <b>25번</b>, 한 번에 약 1초 ''' + REAL + '''</p></div></div></div>''' + src('s03_4', 's03_dash', 'dl01'), 'real1', 'step,seed,vae')

S('sR2', '⑨-2 잡음에서 그림으로 — 실제 단계별 그림', '6.5 · 실제 사례', '같은 시드로 1·5·10·15·20·25단계에서 멈춘 실제 그림입니다. 왼쪽은 잡음이 남은 그대로 펼친 그림(20단계까지 보라 · 초록 얼룩), 오른쪽은 그 순간 모델이 예상한 완성 그림입니다. 아래 그래프는 25단계 그림과의 차이를 큰 모양(흐리게 본 구도 · 색 덩어리)과 세부로 나눠 잰 값입니다. 큰 모양 차이는 5단계 만에 28.01에서 5.18로 82% 줄어듭니다. 슬라이더를 움직이세요.', app('s03_3', '7-3 잡음에서 그림으로 ↗') + '''
<div class="kicker">⑨-2 실제 사례 <span class="sec">교재 6.5.2 · 단계마다 멈춘 실제 그림</span></div><h2>잡음이 그림이 되는 25단계를 멈춰 보기</h2>
<div class="row"><div class="col" style="flex:.55"><div class="row" style="flex:none;gap:8px"><figure style="margin:0;text-align:center"><img id="r2N" src="assets/real/noise_05.webp" width="150" alt="잡음이 남은 그대로 펼친 그림" style="border:1px solid var(--rule);border-radius:8px"><figcaption class="tiny">잡음 그대로</figcaption></figure><figure style="margin:0;text-align:center"><img id="r2G" src="assets/real/guess_05.webp" width="190" alt="그 순간 예상한 완성 그림" style="border:1px solid var(--rule);border-radius:8px"><figcaption class="tiny">그 순간 예상한 완성 그림</figcaption></figure></div>
<div class="ctrl"><label>멈춘 단계</label><input type="range" id="r2S" min="0" max="5" value="1"><span class="val" id="r2SV"></span><button class="bt primary" id="r2Play">▶ 1 → 25</button></div></div>
<div class="col"><div class="fig"><canvas id="r2C" width="520" height="290"></canvas></div><div class="kpis" style="--n:3" id="r2K"></div></div></div>''' + src('s03_3', 's03'), 'real2', 'step,seed,vae')

S('sR3', '⑨-3 앞 단계는 윤곽, 뒤 단계는 세부', '6.5 · 실제 사례', '교재는 "그림의 대략적인 윤곽은 앞 단계에서 정해진다, 그래서 뒤 20단계는 가이던스를 꺼도 품질이 대체로 유지된다"고 합니다. 실제 그림으로 보면: 단계 사이 변화량이 1→5에서 6.95, 그 뒤로는 1.39 · 0.75 · 0.67 · 0.70으로 작아집니다. 세 번째 전신은 5 · 10단계에 뒷모습이다가 15단계에 얼굴이 보이는 옆모습으로 바뀌고, 얼굴의 회색 얼룩 같은 세부는 20단계부터 보입니다. 주의: 이 기록은 가이던스를 끈 실험이 아니라, 왜 뒤쪽에서 꺼도 되는지를 보여 주는 근거입니다.', '''
<div class="kicker">⑨-3 실제 사례 <span class="sec">교재 6.5.2 · 가이던스 끄기의 근거</span></div><h2>큰 모양은 앞에서 거의 정해지고, 뒤에서는 다듬는다</h2>
<div class="row"><div class="col w2"><p class="small" style="margin:0">얼굴 부분 (같은 시드 · 단계마다 멈춤) ''' + REAL + '''</p>''' + strip('face', ['01', '05', '10', '15', '20', '25'], 112, ids=' id="r3F"') + '''
<p class="small" style="margin:8px 0 0">세 번째 전신 — 15단계에서 뒷모습 → 옆모습 ''' + REAL + '''</p>''' + strip('turn', ['01', '05', '10', '15', '20', '25'], 52, ids=' id="r3T"') + '''</div>
<div class="col"><div class="fig"><canvas id="r3C" width="420" height="250"></canvas></div><div class="card"><p class="small">그래서 뒤쪽 단계에서는 "주문서(프롬프트)를 다시 보는 계산"을 빼도 돼요 → 50단계 중 20단계 끄면 100번이 80번 ''' + BOOK + '''</p></div></div></div>''' + src('s03_3', 'easy3'), 'real3', 'cfg,step')

S('sR4', '⑨-4 단계 수 줄이기의 저울', '6.5 · 실제 사례', '같은 그림(하루 카페, 832×1216, 시드 20261217)을 단계 수만 10 · 15 · 20 · 25로 바꿔 처음부터 끝까지 그렸습니다. 시간: 10.6 · 15.1 · 18.2 · 22.7초 — 단계 수에 거의 직선. 25단계 그림과의 차이: 25.40 · 16.89 · 12.50 · 0. 교재 6.5.2절 "생성 시간은 단계 수에 직선으로 비례, 단계를 줄이면 품질이 기준 아래로 떨어질 수 있다"를 그대로 보여 줍니다. 그림을 눌러 비교하세요.', '''
<div class="kicker">⑨-4 실제 사례 <span class="sec">교재 6.5.2 · 단계 수만 바꿔 끝까지</span></div><h2>단계를 줄이면 빨라지지만, 그림이 달라진다</h2>
<div class="row"><div class="col w2">''' + strip('full', ['10', '15', '20', '25'], 150, on='25', ids=' id="r4F"') + '''<p class="tiny" style="margin:6px 0 0">그림을 누르면 그 단계 수가 선택돼요. 눈, 손의 컵, 문 장식을 비교해 보세요.</p></div>
<div class="col"><div class="fig"><canvas id="r4C" width="420" height="300"></canvas></div><div class="kpis" style="--n:2" id="r4K"></div></div></div>''' + src('s03_3', 's03'), 'real4', 'step')

S('sR5', '⑨-5 범인은 계산 — 숫자로 확인', '6.5 · 실제 사례', '교재: 그림 생성은 메모리 통로가 아니라 계산이 막힌다. 우리 서버로 확인: 그림 모델 6,920MB를 메모리 통로(448GB/s)로 한 번 읽는 데 약 0.015초인데, 한 단계는 1.03초 — 70배 가까이 계산 쪽이 오래 걸립니다. nvidia-smi 2초 간격 기록(43초, 22번)을 재생하면 전력이 카드 상한 180W에 붙고, 온도 78~80°C에서 클럭이 2,850 → 2,685MHz로 약 6% 내려갑니다. 손(계산)이 쉬지 않고 일하는 모습. 그래서 교재는 FP8 GEMM으로 FLOPS를 두 배로 쓰라고 해요.', app('s03_4', '7-4 한 단계 동안 GPU 안에서 ↗') + '''
<div class="kicker">⑨-5 실제 사례 <span class="sec">교재 6.5 · 계산 병목 · nvidia-smi 기록</span></div><h2>한 단계 1초 중 읽기는 0.015초 — 나머지는 계산</h2>
<div class="row"><div class="col"><div class="fig"><canvas id="r5A" width="460" height="300"></canvas></div></div>
<div class="col"><div class="fig"><canvas id="r5B" width="560" height="270"></canvas></div><div class="ctrl"><button class="bt primary" id="r5Play">▶ 43초 기록 재생</button><button class="bt" data-r5="pw" aria-pressed="true">전력</button><button class="bt" data-r5="tp" aria-pressed="false">온도</button><button class="bt" data-r5="ck" aria-pressed="false">클럭</button><button class="bt" data-r5="vr" aria-pressed="false">VRAM</button></div></div></div>''' + src('s03_4', 's03_dash', 'easy3'), 'real5', 'comp,mem,vram')

S('sR6', '⑨-6 16GB 작업대에 24.9GB 올리기', '6.5 · 실제 사례', '교재는 그림 모델이 최전선 LLM보다 10~20배 작다고 하지만, 우리 16GB 카드에는 그래도 큽니다. 실행 기록의 네 묶음: 글 이해 모델 8,916MB, KVCacheModel 8,381~8,473MB(요청에 따라 크기가 바뀜, 역할 확인 중), 그림 모델 6,920MB, VAE 644MB — 합계 약 24.9GB > 16GB. 그래서 ComfyUI가 필요한 묶음을 그때그때 작업대에 올리고 내립니다. nvidia-smi로 본 VRAM은 10.2~15.8GB, 거의 16GB에 붙어 있습니다. 참고 그림을 6~7장 + 큰 원본으로 붙였을 때는 16GB를 넘어 600초 시간 초과가 났고, 최대 5장 · 긴 변 1024px로 줄여 해결했습니다(실제로 일어난 일).', app('s03_5', '7-5 16GB에 다 안 들어갈 때 ↗') + '''
<div class="kicker">⑨-6 실제 사례 <span class="sec">교재 6.5 · 5장 오프로딩 복습 · 모델 묶음 넷</span></div><h2>작업대(VRAM)보다 큰 짐은 번갈아 올린다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="r6C" width="720" height="330"></canvas></div><div class="ctrl"><button class="bt primary" id="r6Play">▶ 한 장 그리는 동안</button><label>참고 그림</label><input type="range" id="r6R" min="1" max="7" value="2"><span class="val" id="r6RV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="r6K"></div><div class="card"><p class="small" id="r6T"></p></div></div></div>''' + src('s03_5', 'dl01', 'w07'), 'real6', 'vram,ref')

S('sR7', '⑨-7 VAE — 그림을 12분의 1로 접었다 편다', '6.5 · 6.6 · 실제 사례', '그림 모델은 그림을 그대로 다루지 않고, VAE가 접어 둔 작은 작업용 숫자 위에서 일합니다(교재: 잠재 공간, 영상에서는 VAE 풀기가 3~5%). 실제 왕복 실험: 하루 전신 그림(숫자 2,113,536개)을 VAE로 176,128개(12분의 1)로 접었다가 펼치니, 점마다 평균 차이 1.91(0~255), PSNR 38.3dB. 같은 그림을 단순히 8×8 평균으로 줄였다 늘리면 차이 9.81 — VAE는 훨씬 적은 손실로 접습니다. 가운데 막대를 끌어 원본과 되돌린 그림을 비교하세요.', app('s03_2', '7-2 작게 그리고 나중에 키우기 ↗') + '''
<div class="kicker">⑨-7 실제 사례 <span class="sec">교재 6.5 잠재 공간 · 6.6 VAE 풀기</span></div><h2>작게 접어서 일하고, 마지막에 펼친다</h2>
<div class="row"><div class="col" style="flex:.6;align-items:center"><div class="wipe" id="r7W" style="width:280px;height:416px"><img src="assets/real/haru_roundtrip.webp" width="280" alt="VAE로 접었다 펼친 그림"><div class="top" id="r7Top" style="width:140px;height:416px"><img src="assets/real/haru_full_local.webp" width="280" alt="원본 그림"></div><span class="lab" style="left:6px">원본</span><span class="lab" style="right:6px">접었다 펼침</span></div>
<div class="ctrl"><label>비교 막대</label><input type="range" id="r7S" min="0" max="100" value="50"></div></div>
<div class="col"><div class="fig"><canvas id="r7C" width="560" height="300"></canvas></div><div class="kpis" style="--n:3" id="r7K"></div></div></div>''' + src('s03_2', 's03'), 'real7', 'vae')

S('sR8', '⑨-8 엔진 비교는 눈과 초시계로', '6.5 · 실제 사례', '교재: 그림 품질은 자동 평가가 어려워 사람 눈으로 고른다. 드로잉 연구실은 같은 문장 · 같은 참고 그림 · 같은 시드로 엔진만 바꿔(Qwen-Image-Edit-2511 ↔ Qwen-Image-2.1) 124쌍을 만들었습니다. 2.1은 픽셀 계단 테두리가 사라졌지만, 같은 인물 여러 번(24쌍) · 몸 잘림(9) · 소품 빠짐(7)이 생겼고, 문제없는 그림은 83장. 시간은 2511(4단계, 빠른 LoRA) 평균 47.5초, 2.1(25단계) 45.2초로 비슷 — 단계 수만으로 속도를 짐작할 수 없습니다(한 단계의 무게가 다름). 시간을 크게 바꾼 건 참고 그림 수(1장 → 2장이면 14.4초 더).', app('dl02', '드로잉 연구실 2부 ↗') + '''
<div class="kicker">⑨-8 실제 사례 <span class="sec">교재 6.5 평가 · 몇 단계 모델 · 같은 시드 124쌍</span></div><h2>같은 조건, 엔진만 바꿔 나란히 보기</h2>
<div class="row"><div class="col" style="flex:.75;align-items:center"><div class="wipe" id="r8W" style="width:300px;height:439px"><img id="r8B" src="assets/real/p21_m1_1a.webp" width="300" alt="Qwen-Image-2.1 결과"><div class="top" id="r8Top" style="width:150px;height:439px"><img id="r8A" src="assets/real/p2511_m1_1a.webp" width="300" alt="Qwen-Image-Edit-2511 결과"></div><span class="lab" style="left:6px">2511 · 4단계</span><span class="lab" style="right:6px">2.1 · 25단계</span></div>
<div class="ctrl"><input type="range" id="r8S" min="0" max="100" value="50"><button class="bt" data-r8="m1_1a" aria-pressed="true">쌍 1</button><button class="bt" data-r8="d1_1a" aria-pressed="false">쌍 2</button><button class="bt" data-r8="m2_1a" aria-pressed="false">쌍 3</button><button class="bt" data-r8="m5_1a" aria-pressed="false">쌍 4</button></div></div>
<div class="col"><div class="fig"><canvas id="r8C" width="520" height="300"></canvas></div><div class="ctrl"><button class="bt primary" id="r8Play">▶ 장당 시간 달리기</button><button class="bt" data-r8v="race" aria-pressed="true">시간</button><button class="bt" data-r8v="cnt" aria-pressed="false">문제 유형 (2.1)</button></div><p class="small" id="r8T" style="margin:4px 0 0"></p></div></div>''' + src('dl02', 'dl'), 'real8', 'seed,step,ref')

S('sR9', '⑨-9 정리 · 교재와 우리 서버', '6.5 · 실제 사례', '교재 6.5절의 다섯 주장을 우리 서버 기록으로 하나씩 확인했습니다. 교재는 H100 같은 데이터센터 GPU를 기준으로 하므로 숫자 크기를 직접 비교하지 않고, 같은 원리가 작은 카드에서도 보이는지만 봅니다.', '''
<div class="kicker">⑨-9 정리 <span class="sec">교재 6.5 ↔ RTX 5060 Ti 16GB 실측</span></div><h2>교재의 원리가 내 컴퓨터에서도 보인다</h2>
<table class="tb"><tr><th>교재 6.5절 ''' + BOOK + '''</th><th>우리 서버에서 본 것 ''' + REAL + '''</th><th>슬라이드</th></tr>
<tr><td>그림 생성은 단계를 반복하는 디노이저 줄</td><td>한 장 약 43초 = 25단계 반복 약 26초 + 반복 밖 약 17초</td><td><a href="#sR1" data-go="sR1">⑨-1</a></td></tr>
<tr><td>윤곽은 앞 단계에서 정해진다 → 뒤 단계 가이던스 끄기</td><td>큰 모양 차이 5단계 만에 82% 줄어듦 · 세부는 뒤에서</td><td><a href="#sR2" data-go="sR2">⑨-2</a> · <a href="#sR3" data-go="sR3">⑨-3</a></td></tr>
<tr><td>시간은 단계 수에 직선, 줄이면 품질 저하</td><td>3.7초 + 1.0초 × 단계 수 · 10단계 그림 차이 25.40</td><td><a href="#sR4" data-go="sR4">⑨-4</a></td></tr>
<tr><td>메모리 통로가 아니라 계산이 막힌다</td><td>읽기 0.015초 vs 계산 1.03초 · 전력 180W 상한에 붙음</td><td><a href="#sR5" data-go="sR5">⑨-5</a></td></tr>
<tr><td>모델은 작아도 줄(파이프라인)로 여럿이 일한다</td><td>네 묶음 24.9GB를 16GB에 번갈아 · VAE는 12분의 1로 접기</td><td><a href="#sR6" data-go="sR6">⑨-6</a> · <a href="#sR7" data-go="sR7">⑨-7</a></td></tr>
<tr><td>품질 평가는 사람 눈 · 몇 단계 모델이 더 빠를 수 있다</td><td>124쌍 1:1 비교 · 4단계 47.5초 vs 25단계 45.2초</td><td><a href="#sR8" data-go="sR8">⑨-8</a></td></tr></table>
<div class="row" style="margin-top:12px;flex:none">''' + say('doc', 'judge', '원리는 같고, 숫자의 크기만 장비에 따라 달라요. 측정부터!') + say('robo', 'coin', '단계 수만 보고 6배 느리다고 했는데… 초시계가 이겼네요.') + '</div>' + src('s03', 'dl'))

# 16 ⑩ 영상 생성
S('s10', '⑩ 영상 생성 — 어텐션이 70~80%', '6.6', '영상 생성은 가장 무거운 품종. 약 50단계 · 계산 병목 · GPU 8장 노드에 배치 1. 계산의 70~80%가 어텐션 → 커널, 캐싱(30~40% 빨라짐), MXFP8로 골라 양자화(앞 단계 · 첫 · 마지막 층은 FP16), 컨텍스트 병렬(무게 복사 + 링 어텐션). 어텐션만 빠르게 하면 나머지가 상한을 정한다. ▶로 링을 돌리고 슬라이더로 어텐션 속도를 바꿔 보세요. 병렬화는 5장 후반, 동작 · 영상 생성은 ahnboat.xyz 모션 AI.', app('w07', '5장 후반 · 병렬 ↗') + '''
<div class="kicker">⑩ 영상 생성 <span class="sec">교재 6.6 · 6.6.1 · 6.6.2 · 그림 6.11</span></div><h2>배치로는 못 줄인다 — 한 편을 빠르게</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="wC" width="720" height="320"></canvas></div><div class="ctrl"><label>어텐션 빠르게</label><input type="range" id="wS" min="10" max="40" value="20"><span class="val" id="wSV"></span><button class="bt" id="wCache" aria-pressed="false">캐싱 켜기</button><button class="bt primary" id="wPlay">▶ 링 돌리기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="wK"></div><div class="card"><p class="small">VAE 잠재 풀기(3~5%)도 GPU에 나눠 돌려요. 가능하면 <b>Blackwell</b>에서 <span class="chip book">책</span></p></div></div></div>''' + src('w07', 'motion'), 'vgen', 'cp,ring,amdahl')

# 17 어느 라인?
S('sLine', '내 작업은 어느 라인?', '정리', '내가 만들 AI를 고르면 원형 · 막히는 곳 · 눈금 · 먼저 돌릴 다이얼 · 배치 · GPU 배치가 카드로 나온다. 청중에게 자기 일을 하나씩 골라 보게 하세요. 음성 상담 = ASR + LLM + TTS.', '''
<div class="kicker">정리 <span class="sec">6장 전체</span></div><h2>내가 만들 AI를 고르면 공장 배치가 나온다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="pC" width="720" height="330"></canvas></div><div class="ctrl" id="pB"><button class="bt" data-p="vlm" aria-pressed="true">사진 읽기</button><button class="bt" data-p="emb" aria-pressed="false">검색 · 추천</button><button class="bt" data-p="asr" aria-pressed="false">받아 적기</button><button class="bt" data-p="tts" aria-pressed="false">목소리</button><button class="bt" data-p="img" aria-pressed="false">그림</button><button class="bt" data-p="vid" aria-pressed="false">영상</button></div></div>
<div class="col">''' + note('한 줄 정리', '같은 GPU라도 <b>막힌 곳이 다르면 다이얼도 반대로</b> 돌린다', False) + note('주의', '임베딩은 배치를 크게, 영상은 배치 1 — 같은 GPU 풀에 섞지 않는다') + '</div></div>' + src('ch06'), 'place', 'comp,mem,mig')

# 18 한 장 정리
S('sSum', '한 장 정리', '정리', '6장의 요지: 원형은 둘, 품종마다 눈금과 막힌 곳이 다르다. 글 공장 요령이 통하는 곳(VLM · 임베딩 · ASR · TTS 엔진)과 바뀌는 곳(계산 병목 · 실시간 상한 · 배치 1).', '''
<div class="kicker">한 장 정리 <span class="sec">교재 6장</span></div><h2>품종마다 눈금 · 병목 · 다이얼</h2>
<table class="tb"><tr><th>품종</th><th>눈금</th><th>막히는 곳</th><th>먼저 돌릴 다이얼</th></tr>
<tr><td>VLM · 영상 이해</td><td>TTFT · 토큰 수</td><td>긴 입력 · KV</td><td>다운샘플링 · KV 양자화 · 접두사 캐싱</td></tr>
<tr><td>임베딩</td><td>처리량 / 지연 · 코사인 99%</td><td>트래픽 섞임</td><td>두 줄 · FP8 · 큰 배치 · 큐</td></tr>
<tr><td>ASR</td><td>왕복 200ms · RTF 1,000배</td><td>디코더 (메모리)</td><td>스트리밍 · VAD · 조각 병렬</td></tr>
<tr><td>TTS</td><td>TTFB 150ms · 동시 사용자</td><td>실시간 흐름 수</td><td>FP8 · 스트리밍 · MIG</td></tr>
<tr><td>그림 생성</td><td>한 장 시간 · 사람 눈</td><td>계산</td><td>어텐션 커널 · FP8 GEMM · 가이던스 끄기</td></tr>
<tr><td>영상 생성</td><td>한 편 시간</td><td>계산 (어텐션 70~80%)</td><td>캐싱 · MXFP8 골라서 · 컨텍스트 병렬</td></tr></table>
''' + note('한 줄 정리', '원형은 둘 · 눈금은 품종마다 · 막힌 곳에 맞는 다이얼부터 — 목소리는 실시간(초당 80~100토큰)이면 충분하다') + src('ch06'))

# 19 출처
rows = ''.join('<tr><td>%s</td><td><a href="%s" target="_blank" rel="noopener">%s</a></td><td>%s</td></tr>' % (v[0], v[1], v[1].replace('https://', ''), v[2]) for k, v in SRC.items())
S('sSrc', '출처 — 활용한 ahnboat.xyz 콘텐츠', '출처', '이 슬라이드에서 활용한 ahnboat.xyz 연구실 콘텐츠와 주소. 교재 숫자는 Kiely (2026) 6장 원문, 예시값은 슬라이드에 "예시" 도장으로 표시.', '''
<div class="kicker">출처 <span class="sec">활용한 콘텐츠 · 교재</span></div><h2>이 슬라이드가 빌려 온 연구실 콘텐츠</h2>
<div style="overflow:auto;max-height:470px"><table class="tb small"><tr><th>콘텐츠</th><th>주소</th><th>쓴 곳</th></tr>''' + rows + '''</table></div>
<p class="tiny" style="margin-top:8px">교재: Kiely, P. (2026). <i>Inference Engineering</i>, Chapter 6 Modalities. Baseten Books. · 노란 "예시" 도장이 찍힌 그래프 숫자는 설명용 예시값이고, <span class="chip book">책</span> 칩은 교재 원문 값입니다. · 글 · 안상선 ((주)M-Robo 대표) · 캐릭터 설정 · 그림 저작권 안상선</p>''')


# ===== 교재 세부 절 보강 (6.1–6.6에서 생략했던 내용) =====
def S_after(after, sid, title, sec, note, body, mod='', terms='', cls=''):
    S(sid, title, sec, note, body, mod, terms, cls)
    new = SLIDES.pop()
    idx = [i for i, s in enumerate(SLIDES) if ('id="%s"' % after) in s[:200]][0]
    SLIDES.insert(idx + 1, new)

TERM.update({
 'omni': ['옴니 모델', 'omni-modal', '여러 종류를 받고 여러 종류를 내는 한 덩어리 모델'],
 'ocr': ['글자 읽기', 'OCR', '그림 속 글자를 읽는 전용 모델. VLM보다 훨씬 작다'],
 'bert': ['BERT식 모델', 'BERT-style', '인코더만 있는 작은 모델(대개 10억 미만). 빠른 분류에 쓰임'],
 'mrl': ['마트료시카 표현', 'Matryoshka', '좌표의 앞부분만 잘라 써도 뜻이 많이 남게 만든 임베딩'],
 'dim': ['차원', 'dimensionality', '임베딩 좌표의 숫자 개수. 수백~수천'],
 'mel': ['로그 멜 그림', 'log-Mel spectrogram', '소리를 시간 × 높낮이 그림으로 바꾼 것. Whisper의 입력'],
 'ifb': ['진행 중 배치', 'in-flight batching', '끝난 요청이 빠지면 그 자리에 새 요청을 바로 끼우는 배치'],
 'diar': ['화자 분리', 'diarization', '누가 언제 말했는지 받아 쓴 글에 표시하기'],
 'temp': ['온도', 'temperature', '다음 토큰을 고를 때의 무작위 정도. 높을수록 다양'],
 'snac': ['오디오 디코더', 'audio decoder (SNAC)', '소리 토큰을 실제 파형으로 펴는 부품'],
 'dyn': ['동적 배치', 'dynamic batching', '아주 잠깐(예: 15ms) 기다려 모인 것끼리 묶어 한 번에'],
 'fa': ['플래시 어텐션', 'FlashAttention', '메모리 왕복을 줄인 어텐션 계산법. 3은 Hopper, 4는 Blackwell용'],
 'fuse': ['커널 합치기', 'kernel fusion', '작은 계산 여러 개를 하나로 묶어 메모리 왕복을 줄임'],
 'gemm': ['행렬 곱셈', 'GEMM', '선형 층의 큰 곱셈. 8비트로 바꾸면 계산 속도 2배'],
 'tcomp': ['Torch 컴파일', 'torch.compile', '모델을 그 GPU에 맞게 다시 짜기. 몇 분 걸리고 결과는 저장해 재사용'],
 'mxfp8': ['MXFP8', 'microscaling FP8', '작은 묶음마다 눈금을 따로 두는 8비트. 튀는 값을 잘 지킨다'],
 'tcache': ['단계 재사용', 'timestep caching', '어떤 단계의 결과를 다시 써서 단계를 통째로 건너뛰기'],
 'lcache': ['층 재사용', 'transformer caching', '중간 계산값을 다시 써서 층 몇 개를 건너뛰기'],
 'tp': ['텐서 병렬', 'tensor parallelism', '모델 무게를 GPU 여러 장에 나눠 싣기'],
 'head': ['어텐션 머리', 'attention head', '어텐션을 여러 갈래로 나눠 따로 계산하는 단위. 서로 독립'],
})

BOOK = '<span class="chip book">책</span>'
GEN = '<span class="chip">일반 계산</span>'

# --- 6장 도입 · 모달리티 표 ---
MROWS = [('글 + 그림 · 영상', '글', '그림 읽는 언어 모델 (VLM)', 'ar', '6.1'), ('글 또는 그림 · 영상', '숫자 좌표 (벡터)', '임베딩', 'ar', '6.2'),
 ('소리 (말)', '글', '받아 적기 (ASR)', 'ar', '6.3'), ('글', '소리 (말)', '음성 합성 (TTS)', 'ar', '6.4'), ('글', '소리 (음악)', '음악 생성', 'x', '—'),
 ('소리 (말)', '소리 (말)', '목소리 대 목소리', 'ar', '6.4.2'), ('글 · 그림', '3D 모델', '생성형 CAD', 'x', '—'), ('글 · 그림', '그림 · 영상', '그림 · 영상 생성', 'dn', '6.5–6.6'),
 ('그림 · 영상', '글', '설명 달기 (캡셔닝)', 'x', '—'), ('그림 · 영상', '마스크', '영역 나누기 (세그멘테이션)', 'x', '—'), ('글 + 그림', '그림', '그림 편집', 'x', '— (⑨-8의 2511)')]
mt = ''.join('<tr data-g="%s"><td>%s</td><td>%s</td><td><b>%s</b></td><td>%s</td></tr>' % (g, a, b, c, d) for a, b, c, g, d in MROWS)
S_after('sC', 'sMod', '모달리티 표 — 받는 것 · 내는 것', '도입 · 6장 표', '교재 6장 첫 표: 입력과 출력으로 나눈 AI 열한 가지. 이 중 교재가 절을 두고 다루는 건 여섯 가지(VLM · 임베딩 · ASR · TTS · 그림 · 영상), 목소리 대 목소리는 6.4.2에서 짧게. 원형 단추를 누르면 두 원형(토큰 이어 쓰기 · 판 닦기)으로 묶입니다. 교재가 원형을 밝히지 않은 품종(음악 · CAD · 캡셔닝 · 세그멘테이션 · 그림 편집)은 "교재 범위 밖"으로 둡니다. ⑨-8에서 쓴 Qwen-Image-Edit-2511이 마지막 줄 그림 편집 품종입니다.', '''
<div class="kicker">도입 <span class="sec">6장 도입 · 모달리티 표</span></div><h2>받는 것과 내는 것으로 나눈 AI 열한 가지</h2>
<div class="row"><div class="col w2"><table class="tb small mtab" id="mT"><tr><th>받는 것</th><th>내는 것</th><th>품종</th><th>교재 절</th></tr>''' + mt + '''</table>
<div class="ctrl"><button class="bt" data-mt="all" aria-pressed="true">전체</button><button class="bt" data-mt="ar" aria-pressed="false">토큰 이어 쓰기</button><button class="bt" data-mt="dn" aria-pressed="false">판 여러 번 닦기</button><button class="bt" data-mt="x" aria-pressed="false">교재 범위 밖</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="mK"></div>''' + note('한 줄 정리', '종류는 열한 가지가 넘어도 <b>일하는 방식은 두 가지</b> — 그래서 글 공장 요령이 반쯤은 그대로 통한다', False) + note('주의', '눈금은 같지 않다 — 목소리는 토큰 하나가 안 들리니 <b>첫 낱말 · 첫 문장 시간</b>으로 잰다 ' + BOOK) + '</div></div>' + src('d2n', 'ch06'), 'modtab', 'modal,ar,dn')

# --- ①-2 VLM 처방 ---
S_after('s1', 's1b', '①-2 VLM — 긴 입력에 쓰는 처방 다섯 가지', '6.1', 'VLM의 숙제는 길어진 입력과 커진 KV 캐시(책). 프리필에서는 그림이 조각 → 임베딩 → 토큰이 되어 같이 들어가고, 디코드는 LLM과 같되 문맥이 길다. 5장에서 배운 다섯 가지가 다 쓰인다: KV 양자화 · 추측 디코딩(EAGLE) · 접두사 캐싱(같은 그림으로 여러 번 묻기) · 텐서 병렬 · 프리필 분리. 여기에 새 저울 하나: 다운샘플링 — 고해상도는 저해상도보다 토큰이 약 4배(책). 한 장이면 대개 필요 없고, 여러 장 · 영상일 때 쓴다. KV 크기는 짝 논문 LLaVA-13B 기준 토큰당 0.78MiB(일반 계산).', app('w06', '5장 전반 · 양자화 ↗') + '''
<div class="kicker">①-2 VLM <span class="sec">교재 6.1 · 프리필 · 디코드 · 다운샘플링</span></div><h2>5장의 다섯 가지 처방이 그대로 쓰인다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="v2C" width="720" height="320"></canvas></div>
<div class="ctrl"><label>사진</label><input type="range" id="v2N" min="1" max="8" value="3"><span class="val" id="v2NV"></span><button class="bt" id="v2Lo" aria-pressed="false">저해상도로 (토큰 ¼)</button></div>
<div class="ctrl" id="v2T"><button class="bt" data-v2="kvq" aria-pressed="false">KV 양자화</button><button class="bt" data-v2="pc" aria-pressed="false">접두사 캐싱</button><button class="bt" data-v2="spec" aria-pressed="false">추측 디코딩</button><button class="bt" data-v2="tp" aria-pressed="false">텐서 병렬</button><button class="bt" data-v2="dis" aria-pressed="false">프리필 분리</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="v2K"></div><div class="card"><p class="small">고해상도 = 저해상도의 약 <b>4배</b> 토큰 ''' + BOOK + '''<br>사진 한 장이면 줄이지 않아도 되고, 여러 장 · 영상일 때 줄여요 ''' + BOOK + '''</p></div></div></div>''' + src('llava', 'w06', 'w07', 'sgl'), 'vlm2', 'kv,down,vlm')

# --- ②-2 옴니 모델 vs 전문 모델 줄 ---
S_after('s2', 's2b', '②-2 옴니 모델 vs 작은 전문 모델 줄', '6.1.2', '옴니 모델은 여러 종류를 받고 내는 한 덩어리. 고유한 능력이 있지만, 특정 분야에서는 작은 전문 모델이 더 빠르고 정확한 경우가 많다(책). 예: 많은 VLM이 글자 읽기를 배웠지만, 몇 분의 일 크기인 전용 OCR에 못 미친다. 그래서 실제 서비스는 PDF 뽑기 · OCR · 소리 받아 적기 · VLM을 잇는 줄이 되고, 각 단계를 따로 빠르게 하고 따로 늘려야 병목이 안 생긴다(책). 단계 상자 아래 + 단추로 일꾼을 늘려 가장 느린 단계가 바뀌는 걸 보세요. 숫자는 예시.', '''
<div class="kicker">②-2 옴니 모델 <span class="sec">교재 6.1.2</span></div><h2>한 덩어리로 다 할까, 작은 전문가를 이을까</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="oC" width="720" height="300"></canvas></div>
<div class="ctrl"><button class="bt" data-ov="pipe" aria-pressed="true">전문 모델 줄</button><button class="bt" data-ov="omni" aria-pressed="false">옴니 한 덩어리</button><span class="tiny">일꾼 늘리기:</span><button class="bt" data-om="0">+ PDF</button><button class="bt" data-om="1">+ OCR</button><button class="bt" data-om="2">+ 받아 적기</button><button class="bt" data-om="3">+ VLM</button><button class="bt" id="oR">처음으로</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="oK"></div><div class="card"><p class="small">VLM의 글자 읽기는 몇 분의 일 크기인 <b>전용 OCR</b>에 못 미쳐요 ''' + BOOK + '''<br>줄의 각 단계는 <b>따로 빠르게, 따로 늘려야</b> 해요 ''' + BOOK + '''</p></div></div></div>''' + src('motion', 'ch06'), 'omni', 'omni,ocr')

# --- ③-2 임베딩 모델 두 가족 · 마트료시카 ---
S_after('s3', 's3b', '③-2 임베딩 모델 두 가족 · 좌표의 길이', '6.2.1', '허깅페이스의 임베딩 모델 수만 개는 두 구조 중 하나(책): BERT식(인코더만, 대개 10억 미만, 가려 둔 낱말 맞히기로 만든 모델)과 LLM 기반(대개 80억 이하). 지금은 LLM 기반이 훨씬 유능하고, BERT식은 빠른 분류에 남아 있다. 새 저울은 좌표 길이(차원, 수백~수천). 마트료시카 표현은 앞부분만 잘라 써도 뜻이 많이 남게 만든 것. 차원은 모델 추론 시간에는 거의 영향이 없고 저장 · 검색 · 유사도 계산 시간에 영향(책). 다른 모델의 좌표끼리는 길이가 같아도 비교할 수 없다(책). 저장 공간은 문서 수 × 차원 × 4바이트(32비트 실수, 일반 계산).', app('vstore', '벡터 DB 연구실 3장 ↗') + '''
<div class="kicker">③-2 임베딩 <span class="sec">교재 6.2.1</span></div><h2>짧게 잘라 써도 뜻이 남는 좌표 — 마트료시카</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="e2C" width="720" height="300"></canvas></div>
<div class="ctrl"><label>좌표 길이</label><input type="range" id="e2D" min="0" max="9" value="4"><span class="val" id="e2DV"></span><label>문서</label><input type="range" id="e2N" min="1" max="100" value="10"><span class="val" id="e2NV"></span><button class="bt" id="e2X" aria-pressed="false">다른 모델 좌표와 비교</button></div></div>
<div class="col"><div class="pair2" style="grid-template-columns:1fr 1fr"><div class="side inf"><h4>BERT식</h4><p class="small">인코더만 · 대개 <b>10억 미만</b> · 빠른 분류 ''' + BOOK + '''</p></div><div class="side fac"><h4>LLM 기반</h4><p class="small">대개 <b>80억 이하</b> · 훨씬 유능 ''' + BOOK + '''</p></div></div><div class="kpis" style="--n:1" id="e2K"></div></div></div>''' + src('vstore', 'emb', 'nlp20'), 'emb2', 'bert,mrl,dim,emb')

# --- ④-2 임베딩 서빙 ---
S_after('s4', 's4b', '④-2 임베딩 서빙 — 엔진 · FP8 · 옆으로 늘리기 · 줄 세우기', '6.2.2', 'LLM 뼈대 임베딩(예: Qwen 3 Embed 8B)은 작은 LLM 서빙과 같은 도구를 쓴다. 엔진은 vLLM · SGLang · Infinity · TEI가 있지만 가장 빠른 건 TensorRT-LLM을 맞춘 것(XQA 어텐션 커널 · 커널 합치기)(책). FP8 무게는 품질 손실이 아주 작다(코사인 99% 검사). 토큰을 한꺼번에 처리하니 접두사 캐싱 · 분리는 해당 없고, 작아서 GPU 여러 장 묶기도 효과가 없다 → GPU마다 복제본으로 옆으로 늘린다. 요청 하나에 글 수십 · 수백 개, 배치가 아주 크다. 그래도 대량 작업 · 몰림이면 넘치니 튼튼한 줄 세우기(큐)가 필수(책). 슬라이더로 몰려오는 양과 GPU 수를 바꿔 대기열이 쌓이는지 보세요. 처리 능력 숫자는 예시.', '''
<div class="kicker">④-2 임베딩 서빙 <span class="sec">교재 6.2.2 · 그림 6.3</span></div><h2>묶지 말고 옆으로 늘리고, 넘치면 줄 세운다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="q2C" width="720" height="300"></canvas></div>
<div class="ctrl"><label>들어오는 요청 (초당)</label><input type="range" id="q2I" min="200" max="4000" step="100" value="2400"><span class="val" id="q2IV"></span><label>GPU 복제본</label><input type="range" id="q2G" min="1" max="8" value="3"><span class="val" id="q2GV"></span><button class="bt" id="q2F" aria-pressed="false">FP8 무게</button><button class="bt primary" id="q2P">▶ 10초 흘려 보기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="q2K"></div><table class="tb small"><tr><th>처방</th><th>임베딩에서는</th></tr><tr><td>접두사 캐싱 · 분리</td><td>해당 없음 (한꺼번에 처리) ''' + BOOK + '''</td></tr><tr><td>GPU 여러 장 묶기</td><td>효과 없음 (작음) ''' + BOOK + '''</td></tr><tr><td>복제본 · 큰 배치 · 큐</td><td><b class="g">핵심</b> ''' + BOOK + '''</td></tr></table></div></div>''' + src('vstore', 'w06', 'ch06'), 'embsrv', 'queue,emb,ifb')

# --- ⑤-0 Whisper 속 ---
S_after('s4b', 'sAsr', '⑤-0 Whisper 속 — 인코더는 짧게, 디코더가 대부분', '6.3', '가장 많이 쓰는 공개 받아 적기 모델은 OpenAI의 Whisper. 가장 큰 모델도 15억 5천만 파라미터라 H100을 잘게 나눈 MIG 한 조각에서도 아주 빠르다. 실제로는 가장 좋은 Whisper 3 Large · Turbo로도 대부분의 지연 목표를 맞춘다(책). 구조: 인코더가 소리를 로그 멜 그림으로 받아 특징으로 만들고, 디코더가 특징을 글 토큰으로 이어 쓴다. 시간 대부분은 LLM과 닮은 디코더 → TensorRT-LLM(진행 중 배치 · C++ 런타임 · CUDA 커널)로 빠르게(책). ▶로 소리가 글이 되는 길을 보고, 슬라이더로 GPU를 몇 조각으로 나눌지 정하세요. H100 MIG 최대 7조각은 NVIDIA 사양.', app('d2n', '소리도 숫자로 ↗') + '''
<div class="kicker">⑤-0 ASR <span class="sec">교재 6.3 · 그림 6.4</span></div><h2>Whisper — 소리 그림을 보고, 글을 이어 쓴다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="aw" width="720" height="320"></canvas></div>
<div class="ctrl"><button class="bt primary" id="awP">▶ 소리 넣기</button><label>H100을 몇 조각으로 (MIG)</label><input type="range" id="awM" min="1" max="7" value="7"><span class="val" id="awMV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="awK"></div><div class="card"><p class="small">시간 대부분은 <b>디코더</b> — LLM과 거의 같은 구조라 LLM 도구가 그대로 통해요 ''' + BOOK + '''</p></div></div></div>''' + src('d2n', 'ch06'), 'whisper', 'asr,mel,mig,ifb')

# --- ⑥-2 환각 잡기 ---
S_after('s6', 's6b', '⑥-2 되풀이 환각을 숫자로 잡기', '6.3.2', '조각을 동시에 받아 적으면 앞 조각 글을 다음 조각 앞에 넣는 요령을 못 쓴다. 대신 품질을 지키는 다른 방법이 이를 넘어선다(책): 같은 말이 되풀이되는 환각을 압축률과 분당 낱말 수로 자동 발견하고, ① 온도를 올려 다시 돌린다(보통은 온도가 높으면 환각이 늘지만, 되풀이 고리를 끊으려는 것), ② 그 부분을 더 잘게 다시 잘라 다시 돌린다. 여기서는 압축률을 "전체 낱말 ÷ 서로 다른 낱말"로 간단히 보고, 기준(2.4 · 분당 250)은 예시값입니다. 단추를 눌러 고쳐 보세요.', '''
<div class="kicker">⑥-2 ASR 긴 녹음 <span class="sec">교재 6.3.2 · 품질 지키기</span></div><h2>같은 말이 되풀이되면 숫자가 먼저 알아챈다</h2>
<div class="row"><div class="col w2"><div id="hT"></div>
<div class="ctrl"><button class="bt primary" data-hf="temp">① 온도 올려 다시 돌리기</button><button class="bt primary" data-hf="split">② 더 잘게 잘라 다시 돌리기</button><button class="bt" id="hR">처음으로</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="hK"></div>''' + say('fly', 'point', '온도를 <b>올린다고?</b> 환각이 더 늘 텐데…', True) + say('doc', 'board', '보통은 그래요. 여기선 <b>되풀이 고리를 끊으려고</b> 일부러 다른 답을 받는 거예요 ' + BOOK) + '</div></div>' + src('ch06'), 'halluc', 'temp,rtf,vad')

# --- ⑥-3 화자 분리 ---
S_after('s6b', 's6c', '⑥-3 누가 말했나 — 화자 분리', '6.3.3', '화자 분리는 받아 쓴 글에 누가 언제 말했는지 붙이는 일. 목소리 특징으로 소리를 나누고, 잘라서 묶어 화자가 바뀌는 시각을 찍는다(책). Whisper와 완전히 다른 종류: pyannote 같은 시스템은 고전 머신러닝 모델의 줄(구간 나누기 → 목소리 임베딩 → 묶기). 각 모델을 빠르게 하고 줄 전체를 잘 이어야 한다. PyTorch · Torch 컴파일로 빠르게 해도, 받아 적기보다 적어도 두 배 오래 걸린다(책). ▶로 네 단계를 따라가 보세요. 소리와 점 위치는 예시.', app('emb', '목소리도 좌표로 (임베딩) ↗') + '''
<div class="kicker">⑥-3 화자 분리 <span class="sec">교재 6.3.3</span></div><h2>나누고 → 좌표로 바꾸고 → 묶으면 "누가"가 보인다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="dzC" width="720" height="330"></canvas></div>
<div class="ctrl"><button class="bt primary" id="dzP">▶ 네 단계 따라가기</button><label>단계</label><input type="range" id="dzS" min="0" max="4" value="4"><span class="val" id="dzSV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="dzK"></div><div class="card"><p class="small">Whisper(인코더-디코더 트랜스포머)와 달리 <b>고전 머신러닝 모델 여러 개의 줄</b>이에요 ''' + BOOK + '''</p></div></div></div>''' + src('emb', 'ch06'), 'diar', 'diar,emb')

# --- ⑦-2 TTS 속 ---
S_after('s7', 's7b', '⑦-2 TTS 속 — 소리 토큰과 오디오 디코더', '6.4 · 6.4.1', 'TTS는 LLM의 낱말 사전에 소리 토큰 수만 개를 더 붙이고, 글 → 소리 토큰 짝으로 학습한 것(책). 그래서 소리 토큰을 파형으로 펴는 오디오 디코더(SNAC)가 하나 더 필요하고, 여기가 새 병목이 될 수 있다. 디코더는 PyTorch로 짜서 컴파일하고, 진행 중 배치는 안 되니 짧게(예: 15ms) 기다렸다 묶는 동적 배치를 쓴다(책). ASR과 달리 무게 · KV를 FP8로 줄일 수 있다. 실시간이면 스트리밍(WebSocket)이 가장 큰 향상이고, 엔진이 버티는 동시 흐름 수만큼 배치 크기와 열어 둘 WebSocket 수를 맞춘다(책). 슬라이더로 기다리는 시간과 동시 흐름 수를 바꿔 보세요. 디코더 계산 시간은 예시.', '''
<div class="kicker">⑦-2 TTS <span class="sec">교재 6.4 · 6.4.1</span></div><h2>소리 토큰은 디코더에서 파형이 된다 — 15ms 모아서</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="t2C" width="720" height="320"></canvas></div>
<div class="ctrl"><label>디코더가 기다리는 시간</label><input type="range" id="t2W" min="2" max="60" value="15"><span class="val" id="t2WV"></span><label>동시 흐름</label><input type="range" id="t2S" min="1" max="40" value="16"><span class="val" id="t2SV"></span></div></div>
<div class="col"><div class="kpis" style="--n:1" id="t2K"></div><table class="tb small"><tr><th>눈금</th><th>뜻</th></tr><tr><td>TTFB</td><td>첫 소리 조각까지 ''' + BOOK + '''</td></tr><tr><td>첫 문장 시간</td><td>사람이 느끼는 첫 반응 ''' + BOOK + '''</td></tr><tr><td>TPS</td><td>초당 토큰 · 80~100이면 실시간 ''' + BOOK + '''</td></tr></table></div></div>''' + src('ch06'), 'tts2', 'snac,dyn,ifb,stream')

# --- ⑨-0a 그림 공장은 다르다 ---
S_after('s8', 'sImg0', '⑨-0a 그림 공장은 무엇이 다른가', '6.5', '그림 · 영상 모델은 LLM과 여러 축에서 다르다(책). ① 구조: 대부분 토큰을 이어 쓰지 않고 반복해서 닦는다. 하나의 디코더가 아니라 작은 모델 여러 개가 잠재 공간에서 함께 일하는 줄. ② 도구: SGLang Diffusion · vLLM Omni는 갓 나왔고, 대부분 PyTorch · TensorRT로 직접. ③ 제약: 최전선 LLM보다 10~20배 작고, 통로가 아니라 계산이 막힌다. ④ 품질과 속도를 직접 맞바꾸는 다이얼이 많다. ⑤ 품질은 프로그램으로 재기 어렵다 — 사람에게 수천 장을 고르게 해 모은다. 오른쪽은 회원님 서버에서 실제로 올라간 세 부품 크기(⑨-6과 같은 기록).', app('s03', '생성형 AI 시리즈 03 ↗') + '''
<div class="kicker">⑨-0a 그림 생성 <span class="sec">교재 6.5 · 그림 6.8</span></div><h2>하나의 큰 머리가 아니라, 작은 부품 여러 개의 줄</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="i0C" width="720" height="320"></canvas></div>
<div class="ctrl"><button class="bt" data-i0="llm" aria-pressed="false">LLM 공장</button><button class="bt" data-i0="img" aria-pressed="true">그림 공장</button></div></div>
<div class="col"><table class="tb small"><tr><th></th><th>LLM</th><th>그림 모델</th></tr><tr><td>크기</td><td>최전선</td><td><b>10~20배 작음</b> ''' + BOOK + '''</td></tr><tr><td>막히는 곳</td><td>통로 (디코드)</td><td><b class="a">계산</b> ''' + BOOK + '''</td></tr><tr><td>도구</td><td>vLLM · SGLang</td><td>PyTorch · TensorRT ''' + BOOK + '''</td></tr><tr><td>품질 재기</td><td>자동 점수</td><td>사람 눈으로 고르기 ''' + BOOK + '''</td></tr></table>''' + note('한 줄 정리', '작지만 계산이 막힌다 — 그래서 메모리보다 <b>계산을 줄이는</b> 다이얼부터 돌린다', False) + '</div></div>' + src('s03', 'dl01', 'ch06'), 'img0', 'dn,comp,vae')

# --- ⑨-0b 커널 고르기 ---
S_after('sImg0', 'sKer', '⑨-0b 커널 고르기 — 예제 코드 그대로는 느리다', '6.5.1', '모델 카드의 예제는 대개 diffusers로 최적화를 거의 안 한 코드(책). 이론상 계산 병목인데도, 메모리를 아끼는 커널을 고르고 합쳐야 겨우 그 병목에 닿는다. 길은 셋: SGLang Diffusion(인기 구조용 빠른 엔진) · TensorRT(NVIDIA 자체 커널의 완성품) · PyTorch(직접 고르고 합치기, 가장 깊게 손댈 수 있음). 가장 중요한 건 어텐션 커널 — 기본은 FlashAttention 2, Hopper는 3, Blackwell은 4가 빠르다. RMSNorm 같은 작은 커널은 합치기 좋은 후보. 선형 층 GEMM은 8비트로 바꿔 Tensor Core FLOPS 2배. Torch 컴파일은 몇 분 걸리니 결과를 저장해 두고, 돌릴 GPU에서 직접 컴파일(책). 단추를 하나씩 켜 보세요. 시간 나눔(어텐션 40 · GEMM 40 · 작은 커널 20)과 줄어드는 비율은 예시.', app('a01', '부록 A · GPU 손과 통로 ↗') + '''
<div class="kicker">⑨-0b 그림 생성 <span class="sec">교재 6.5.1</span></div><h2>계산 병목에 닿으려면, 먼저 커널을 고른다</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="kn" width="720" height="300"></canvas></div>
<div class="ctrl"><button class="bt" data-kn="fa" aria-pressed="false">FlashAttention 3 · 4</button><button class="bt" data-kn="fuse" aria-pressed="false">작은 커널 합치기</button><button class="bt" data-kn="fp8" aria-pressed="false">FP8 GEMM</button><button class="bt" data-kn="comp" aria-pressed="false">Torch 컴파일</button></div>
<div class="ctrl"><span class="tiny">길 고르기:</span><button class="bt" data-kl="sgl" aria-pressed="false">SGLang Diffusion</button><button class="bt" data-kl="trt" aria-pressed="false">TensorRT</button><button class="bt" data-kl="pt" aria-pressed="true">PyTorch</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="knK"></div><div class="card"><p class="small" id="knT"></p></div></div></div>''' + src('a01', 's03_4', 'ch06'), 'kern', 'fa,fuse,gemm,tcomp,comp')

# --- ⑩-2 캐싱과 골라서 양자화 ---
S_after('s10', 's10b', '⑩-2 어텐션 다이어트 — 재사용과 골라서 8비트', '6.6.1', '어텐션 최적화는 커널 고르기부터(FlashAttention · DeepGEMM · CuTe · CUTLASS 시험). LLM은 KV 캐시를 쓰지만 영상 모델은 다른 재사용을 쓴다: 단계 재사용(어떤 단계 결과를 다시 써서 단계를 건너뜀)과 층 재사용(중간값을 다시 써서 층을 건너뜀). 실제로 30~40% 빨라지지만, 방법에 따라 품질이 거의 그대로부터 못 쓸 정도까지 갈리니 꼭 시험(책). 양자화: LLM은 통로를 덜 쓰려고 무게를 줄이지만, 영상은 낮은 정밀도 Tensor Core로 FLOPS 2배를 얻으려고 어텐션을 줄인다. 어텐션은 가장 위험한 부분 → 묶음별 MXFP8, 그리고 골라서: 앞 단계 · 첫 층 · 마지막 층은 FP16으로 두고 나머지만 8비트(책). 이 요령을 담은 커널이 SageAttention. 오른쪽 격자는 50단계 × 12층(층 수와 앞 단계 10개, 위험 가중치는 예시).', app('w06', '5장 전반 · 양자화 ↗') + '''
<div class="kicker">⑩-2 영상 생성 <span class="sec">교재 6.6.1</span></div><h2>중요한 곳은 지키고, 나머지만 8비트 · 재사용</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="vqC" width="720" height="300"></canvas></div>
<div class="ctrl"><button class="bt" data-vq="fp16" aria-pressed="true">전부 FP16</button><button class="bt" data-vq="all" aria-pressed="false">전부 8비트</button><button class="bt" data-vq="step" aria-pressed="false">앞 단계는 지키기</button><button class="bt" data-vq="layer" aria-pressed="false">첫 · 끝 층 지키기</button><button class="bt" data-vq="both" aria-pressed="false">둘 다 (SageAttention 식)</button></div>
<div class="ctrl"><button class="bt" id="vqT" aria-pressed="false">단계 재사용</button><button class="bt" id="vqL" aria-pressed="false">층 재사용</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="vqK"></div><div class="card"><p class="small">8비트는 <b>MXFP8 · 묶음별</b>로 — 튀는 값을 잘 지켜 어텐션 정확도를 살려요 ''' + BOOK + '''</p></div></div></div>''' + src('w06', 'w07', 'ch06'), 'vq', 'mxfp8,tcache,lcache,fa')

# --- ⑩-3 컨텍스트 병렬 ---
S_after('s10b', 's10c', '⑩-3 컨텍스트 병렬 — 무게는 복사, 영상 덩어리는 나눠', '6.6 · 6.6.2', '예전 영상 모델은 한 프레임씩 만들어 흐름이 끊겼다. 지금은 잠재 공간에서 영상 전체를 한꺼번에 닦는다 — 그림은 가로 × 세로 2차원, 영상은 가로 × 세로 × 시간 3차원(책). 그래서 어텐션 한 번에 엄청난 데이터가 지나간다. 계산 병목이라 배치가 소용없고, GPU 8장이 배치 1로 영상 한 편을 함께 만든다. 처리량 · 비용을 줄이는 길은 모델 자체를 빠르게 하는 것뿐(책). 8장은 텐서 병렬이 아니라 컨텍스트 병렬: 무게를 8장 모두에 복사(B200이면 가능)하고, 어텐션 계산을 나눠 링 어텐션으로 중간 결과를 옆 GPU로 넘긴다. 어텐션 머리는 서로 독립이라 따로 계산해 합칠 수 있고, VAE 잠재 풀기(3~5%)도 나눈다(책). 단추로 두 방식을 비교하세요. 무게 · 덩어리 크기는 예시.', app('w07', '5장 후반 · 병렬 ↗') + '''
<div class="kicker">⑩-3 영상 생성 <span class="sec">교재 6.6 · 6.6.2 · 그림 6.11</span></div><h2>텐서 병렬이 아니라 컨텍스트 병렬</h2>
<div class="row"><div class="col w2"><div class="fig"><canvas id="cpC" width="720" height="320"></canvas></div>
<div class="ctrl"><button class="bt" data-cp="tp" aria-pressed="false">텐서 병렬 (무게 나누기)</button><button class="bt" data-cp="cp" aria-pressed="true">컨텍스트 병렬 (덩어리 나누기)</button><button class="bt primary" id="cpP">▶ 링 돌리기</button></div></div>
<div class="col"><div class="kpis" style="--n:1" id="cpK"></div>''' + say('fly', 'point', '무게를 8번이나 복사하면 메모리 낭비 아냐?', True) + say('doc', 'judge', '메모리는 좀 쓰지만 B200이면 감당돼요. 대신 GPU 사이로 <b>무게 조각을 주고받을 일이 없어요</b> ' + BOOK) + '</div></div>' + src('w07', 'motion', 'ch06'), 'cp', 'cp,ring,tp,head')


# ===== 레퍼런스 형식: 파트 표지 · 3줄 요약 · 순서 =====
def divider(after, sid, num, title, sub, items, note):
    S_after(after, sid, 'PART %d · %s' % (num, title), 'PART %d' % num, note, '<div class="dv"><div class="dv-l"><div class="dv-k">PART %d · 섹션</div><div class="bignum">%02d</div><h2 class="dv-t">%s</h2><p class="dv-s">%s</p></div><div class="dv-r"><p class="lab o">이 섹션에서 다룰 것</p><ul>%s</ul></div></div>' % (num, num, title, sub, ''.join('<li>%s</li>' % i for i in items)), cls='divider')

def move_after(sid, after):
    i = [k for k, x in enumerate(SLIDES) if ('id="%s"' % sid) in x[:200]][0]; x = SLIDES.pop(i)
    j = [k for k, y in enumerate(SLIDES) if ('id="%s"' % after) in y[:200]][0]; SLIDES.insert(j + 1, x)

S('sClose', '오늘의 3줄 요약', '마무리', '세 줄로 닫는다. ① 원형은 둘 ② 눈금과 병목은 품종마다 ③ 막힌 곳에 맞는 다이얼부터. 메시지와 판단 질문을 읽고, 청중이 자기 일 하나를 골라 적어 보게 하세요.', """
<div class="kicker">마무리 <span class="sec">6장 전체</span></div><h2>오늘의 3줄 요약</h2>
<div class="three"><div><p class="lab">① 원형은 둘</p><h4>토큰을 이어 쓰거나,<br>판 전체를 여러 번 닦거나</h4></div><div class="o"><p class="lab o">② 눈금과 병목은 품종마다</p><h4>TTFT · 200ms 왕복 · RTF ·<br>한 장 시간 — 막히는 곳도 다르다</h4></div><div><p class="lab">③ 다이얼은 막힌 곳에 맞춰</p><h4>통로면 메모리를 덜, 계산이면<br>계산을 덜 — 배치 1까지</h4></div></div>
<div class="msg"><p class="lab">메시지</p><p class="big">같은 GPU라도 품종이 다르면 다이얼도 다르다 — 오늘 본 계기판이 그 지도다</p></div>
<div class="judge"><p class="lab">판단 질문</p><p>내가 만들 AI 하나를 골라 — 재야 할 눈금 하나와 먼저 돌릴 다이얼 하나를 적는다면 무엇일까?</p></div>""" + src('ch06'))
move_after('sClose', 'sSum')
move_after('sMap', 'sGoal')
divider('sMap', 'sP1', 1, '다품종 라인 입문', '글 공장의 요령은 어디까지 통할까 — 원형 · 눈금 · 품종 표부터', ['오늘 직접 돌려 볼 AI 네 가지', '모든 데이터는 숫자 조각이 된다', '두 원형 · 품종마다 다른 눈금', '모달리티 표 · 복습'], 'PART 1: 같은 GPU 위의 다른 품종을 한 장의 지도로. 원형 두 가지와 눈금을 먼저 잡고 들어갑니다.')
divider('sRev', 'sP2', 2, '읽고 찾는 AI', '사진과 영상을 읽고, 뜻을 좌표로 바꿔 찾는다 — VLM · 영상 이해 · 임베딩', ['그림 한 장 = 토큰 약 1,000개', '처방 다섯 가지와 다운샘플링', '옴니 모델 vs 전문 모델 줄', '임베딩 두 가족 · 두 줄 · 서빙'], 'PART 2: 교재 6.1–6.2. 입력이 길어지는 품종과, 처리량과 지연이 갈리는 품종.')
divider('s4b', 'sP3', 3, '듣고 말하는 AI', '말을 받아 적고, 글을 목소리로 — ASR · TTS · 이어 달리기', ['Whisper 속 · 실시간 200ms', '긴 녹음 1시간을 4초에 · 환각 · 화자 분리', '목소리는 실시간이면 충분', '이어 달리기 vs 목소리 대 목소리'], 'PART 3: 교재 6.3–6.4. 눈금이 시간(200ms · RTF · TTFB)으로 바뀌는 품종.')
divider('s8', 'sP4', 4, '그리는 AI', '판 전체를 여러 번 닦는다 — 그림 · 영상 생성과 실제 서버 사례', ['그림 공장 · 커널 고르기 · 가이던스 끄기', '실제 사례 ⑨-1~⑨-9 (RTX 5060 Ti)', '영상: 어텐션 70~80% · 8비트 골라 쓰기', '컨텍스트 병렬 · 배치 1'], 'PART 4: 교재 6.5–6.6. 통로가 아니라 계산이 막히는 품종. 중간에 회원님 서버의 실제 기록이 들어갑니다.')
divider('s10c', 'sP5', 5, '마무리', '내 일은 어느 라인인가 — 한 장 정리와 3줄 요약', ['내 작업은 어느 라인?', '품종마다 눈금 · 병목 · 다이얼', '오늘의 3줄 요약 · 판단 질문', '출처'], '마무리: 고르고, 정리하고, 질문 하나를 들고 나갑니다.')

CSS = r'''
:root{--bg:#EEF1F5;--stage:#FFFFFF;--panel:#F4F6F9;--panel2:#E7EBF1;--rule:#D5DAE2;--text:#1F2533;--muted:#5B6474;--stain:#A23FB0;--gfp:#178A50;--eye:#D33F2A;--amber:#B86E0A;--info:#2F6FEB;
 --c-doc:#7B4FD6;--c-asst:#D24A86;--c-fly:#C93A3A;--c-robo:#1C8C99;--c-sia:#5a5a6e;--c-moa:#93651a;--font:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;color-scheme:light}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--text);font:400 20px/1.55 var(--font);overflow:hidden;-webkit-font-smoothing:antialiased}
#viewport{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
#stage{position:relative;width:1280px;height:720px;flex:none;transform-origin:center center;background:var(--stage);border-radius:6px;overflow:hidden;box-shadow:0 10px 40px rgba(20,30,50,.14)}
.slide{position:absolute;inset:0;padding:36px 64px 70px;display:none;flex-direction:column}.slide.on{display:flex}
.kicker{font-size:15px;font-weight:700;letter-spacing:.06em;color:var(--gfp);display:flex;gap:10px;align-items:center}.kicker .sec{color:var(--muted);font-weight:500}
h1{font-size:64px;line-height:1.15;margin:.2em 0 .25em}h2{font-size:34px;line-height:1.22;margin:.2em 0 .45em}
.lead{font-size:22px;color:var(--muted)}.muted{color:var(--muted)}.small{font-size:16.5px}.tiny{font-size:13.5px;color:var(--muted)}
b.g,.g{color:var(--gfp)}.m{color:var(--stain)}.r{color:var(--eye)}.a{color:var(--amber)}.i{color:var(--info)}
.row{display:flex;gap:22px;min-height:0;flex:1}.col{flex:1;min-width:0;display:flex;flex-direction:column;gap:12px}.col.w2{flex:1.6}
.card{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:14px 18px}.card h4{margin:0 0 6px;font-size:18px}.card p{margin:.2em 0}
.fig{background:#FAFBFC;border:1px solid var(--rule);border-radius:12px;padding:8px}
canvas{display:block;cursor:pointer}
.ctrl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-top:8px}.ctrl label{font-size:14.5px;color:var(--muted)}
.val{font-variant-numeric:tabular-nums;color:var(--amber);font-size:15px;min-width:3.4em;display:inline-block}
input[type=range]{accent-color:var(--gfp);width:150px}
.bt{font:500 15px var(--font);color:var(--text);background:#fff;border:1px solid var(--rule);border-radius:9px;padding:6px 12px;cursor:pointer}.bt:hover{border-color:var(--muted)}
.bt[aria-pressed="true"]{background:rgba(23,138,80,.1);border-color:var(--gfp);color:var(--gfp)}.bt.primary{background:var(--gfp);border-color:var(--gfp);color:#fff;font-weight:700}
:focus-visible{outline:2px solid var(--amber);outline-offset:2px}
.kpis{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:8px}.kpi{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:8px 14px}
.kpi b{display:block;font-size:28px;font-variant-numeric:tabular-nums;line-height:1.2}.kpi span{font-size:13.5px;color:var(--muted)}
table.tb{border-collapse:collapse;width:100%;font-size:17px}.tb th,.tb td{border-bottom:1px solid var(--rule);padding:7px 10px;text-align:left;vertical-align:top}.tb th{color:var(--muted);font-weight:500;background:var(--panel)}
.tb.small{font-size:14px}.tb a{color:var(--info);word-break:break-all}
.chip{display:inline-block;font-size:12.5px;padding:1px 9px;border-radius:999px;border:1px solid var(--rule);color:var(--muted)}.chip.book{border-color:rgba(184,110,10,.55);color:var(--amber)}.chip.real{border-color:rgba(47,111,235,.55);color:var(--info)}
.strip{display:flex;gap:6px;align-items:flex-end}.strip figure{margin:0;text-align:center}.strip img{display:block;border:1px solid var(--rule);border-radius:6px;background:#fff}.strip figcaption{font-size:12.5px;color:var(--muted)}.strip figure.on img{outline:3px solid var(--gfp)}.strip figure.on figcaption{color:var(--gfp);font-weight:700}
.wipe{position:relative;overflow:hidden;border:1px solid var(--rule);border-radius:10px;background:#fff}.wipe img{display:block}.wipe .top{position:absolute;left:0;top:0;overflow:hidden;border-right:3px solid var(--gfp)}.wipe .lab{position:absolute;top:6px;font-size:12px;font-weight:700;background:rgba(255,255,255,.9);border-radius:6px;padding:1px 7px}
.say{display:flex;gap:10px;align-items:flex-start}.say img{width:58px;height:58px;border-radius:12px;background:var(--panel2);border:2px solid var(--rule);object-fit:contain;flex:none}
.say div{background:var(--panel);border:1px solid var(--rule);border-radius:4px 14px 14px 14px;padding:7px 12px;font-size:16px}
.say[data-w=doc] img,.say[data-w=doc] div{border-color:var(--c-doc)}.say[data-w=asst] img,.say[data-w=asst] div{border-color:var(--c-asst)}.say[data-w=fly] img,.say[data-w=fly] div{border-color:var(--c-fly)}
.say[data-w=robo] img,.say[data-w=robo] div{border-color:var(--c-robo)}.say[data-w=sia] img,.say[data-w=sia] div{border-color:var(--c-sia)}.say[data-w=moa] img,.say[data-w=moa] div{border-color:var(--c-moa)}
img.flip{transform:scaleX(-1)}
.pair2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.side{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:12px 14px}.side h4{margin:0 0 6px;font-size:16px}.side.fac h4{color:var(--amber)}.side.inf h4{color:var(--info)}
.agenda{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:6px}.agenda a{display:block;text-decoration:none;color:var(--text);background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:12px 14px}
.agenda a b{display:block;color:var(--gfp);font-size:15px}.agenda a span{font-size:16.5px}.agenda a:hover{border-color:var(--gfp)}
.applink{position:absolute;right:64px;top:16px;font-size:13.5px;color:var(--info);text-decoration:none;background:rgba(47,111,235,.07);border:1px solid rgba(47,111,235,.35);border-radius:999px;padding:3px 12px;z-index:3}.applink:hover{background:rgba(47,111,235,.15)}
.src{position:absolute;left:64px;right:64px;bottom:34px;font-size:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.src a{color:var(--info);text-decoration:none}.src a:hover{text-decoration:underline}
.slide.hasterms .src{bottom:64px}.slide.hasterms{padding-bottom:96px}
.terms{position:absolute;left:64px;right:64px;bottom:30px;display:flex;flex-wrap:nowrap;overflow:hidden;gap:6px 10px;align-items:center;border-top:1px dashed var(--rule);padding-top:6px}
.terms::before{content:"용어";font-size:12px;font-weight:700;color:var(--c-asst);margin-right:2px}
.term{font-size:12.5px;color:var(--muted);background:rgba(210,74,134,.05);border:1px solid rgba(210,74,134,.25);border-radius:8px;padding:1px 8px;white-space:nowrap}.term b{color:var(--text)}.term i{font-style:normal;color:var(--c-asst)}
.foot{position:absolute;left:64px;right:64px;bottom:8px;display:flex;justify-content:space-between;font-size:12px;color:var(--muted);pointer-events:none}
#bar{position:absolute;left:0;bottom:0;height:4px;background:var(--gfp);transition:width .3s}
#nav{position:fixed;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));display:flex;gap:6px;z-index:10;align-items:center}#nav .bt{background:rgba(255,255,255,.96);font-size:14px;padding:6px 10px}
#num{font-variant-numeric:tabular-nums;font-size:14px;color:var(--muted);padding:0 6px}
#notes{position:fixed;left:12px;right:12px;bottom:calc(56px + env(safe-area-inset-bottom,0px));max-width:880px;margin:0 auto;background:#FFFBF2;border:1px solid var(--amber);border-radius:12px;padding:12px 16px;font-size:15px;line-height:1.6;z-index:9}#notes b{color:var(--amber)}
#toc,#gloss{position:fixed;inset:0;z-index:20;background:#F7F8FA;overflow:auto;padding:24px 16px 40px}#toc .grid{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px}
#toc button{font:15px var(--font);text-align:left;background:#fff;color:var(--text);border:1px solid var(--rule);border-radius:10px;padding:8px 12px;cursor:pointer}#toc button span{color:var(--muted);margin-right:6px}
#toc h2,#gloss h2{max-width:1100px;margin:0 auto 12px;font-size:24px}#gloss .gl{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px}
#gloss .gl div{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:8px 12px;font-size:14.5px}#gloss .gl i{font-style:normal;color:var(--c-asst);margin-left:6px}#gloss .gl span{display:block;color:var(--muted);font-size:13.5px}
.mtab tr.dim{opacity:.32}.mtab tr.hl td{background:rgba(23,138,80,.08)}.mtab td,.mtab th{padding:4px 10px}
#hT tr.bad td{background:#fdecea}#hT tr.fixd td{background:#e7f5ec}#hT .tb td{padding:4px 8px}
.bt:disabled{opacity:.4;cursor:default}

/* ===== 레퍼런스 형식 (흰 바탕 · 남색 · 주황 · 명조 제목) ===== */
:root{--bg:#ECEDEF;--stage:#FFFFFF;--panel:#F9F7F2;--panel2:#EEEBE5;--rule:#E5E1D8;--text:#1F2937;--muted:#5F6673;--navy:#1E3A8A;--org2:#C2501C;--amber:#C2501C;--info:#1E3A8A;--serif:"Noto Serif KR","Nanum Myeongjo","AppleMyungjo","Batang",serif}
body{font-family:var(--font)}
.slide{padding:34px 64px 70px}
.kicker{font-size:12.5px;letter-spacing:.18em;color:var(--navy);font-weight:700;gap:8px}.kicker .sec{letter-spacing:.04em;color:var(--muted);font-weight:500}.kicker .pn{color:var(--navy)}
h1,h2,.bignum,.dv-t{font-family:var(--serif);font-weight:900;color:#141B2D}
h2{font-size:33px;margin:.18em 0 .55em;padding-bottom:12px;position:relative}h2::after{content:"";position:absolute;left:0;bottom:0;width:58%;height:2px;background:var(--navy)}
.card{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--navy);border-radius:2px}
.card h4{color:var(--navy)}
.fig{background:#fff;border:1px solid var(--rule);border-radius:3px}
.kpi{background:var(--panel);border:1px solid var(--rule);border-radius:2px}
.tb th{background:var(--navy);color:#fff;font-weight:700}.tb td{border-bottom:1px solid var(--rule)}.tb tr:nth-child(odd) td{background:#FBFAF7}
.bt{border-radius:3px;border-color:#D8D4CA}.bt[aria-pressed="true"]{background:rgba(30,58,138,.08);border-color:var(--navy);color:var(--navy)}.bt.primary{background:var(--navy);border-color:var(--navy)}
input[type=range]{accent-color:var(--navy)}
.chip{border-radius:3px}.chip.book{border-color:rgba(194,80,28,.55);color:var(--org2)}
.side{background:var(--panel);border:1px solid var(--rule);border-top:3px solid var(--navy);border-radius:2px}.side.fac{border-top-color:var(--org2)}.side.fac h4{color:var(--org2)}.side.inf h4{color:var(--navy)}
.agenda a{border-radius:2px;background:var(--panel)}.agenda a b{color:var(--navy)}.agenda a:hover{border-color:var(--navy)}
.applink{color:var(--navy);background:#fff;border-color:rgba(30,58,138,.35);border-radius:3px}
.say div{background:var(--panel);border-radius:2px 10px 10px 10px;font-size:15.5px}.say img{border-radius:6px}
.strip figure.on img{outline-color:var(--navy)}.strip figure.on figcaption{color:var(--navy)}
#bar{background:var(--navy)}
.lab{font-size:13px;font-weight:700;color:var(--navy);margin:0 0 8px}.lab.o{color:var(--org2);letter-spacing:.06em}
/* 표지 */
.cover{display:flex;gap:40px;align-items:center;flex:1}.cv-l{flex:1.35}.cv-r{flex:1;display:flex;flex-direction:column;gap:14px;align-items:center}
.cv-k{font-size:13px;letter-spacing:.2em;color:var(--navy);font-weight:700;padding-top:14px;border-top:3px solid var(--navy);display:inline-block}
.cover h1{font-size:74px;margin:.28em 0 .2em;line-height:1.1}.cv-sub{font-size:21px;font-weight:700;margin:.2em 0}.cv-tags{font-size:15px;color:var(--muted);margin:.2em 0}
.cv-rule{height:1px;background:var(--rule);margin:22px 0 14px}.cv-parts{font-size:14px;color:var(--muted);margin:0}.cv-by{font-size:13.5px;color:var(--muted);margin-top:16px}
.cv-img{background:var(--panel);border:1px solid var(--rule);padding:12px}.cv-img img{display:block;width:420px;height:auto}
.cv-cast{display:flex;gap:10px}.cv-cast span{display:flex;flex-direction:column;align-items:center;font-size:12px;color:var(--muted)}.cv-cast img{width:46px;height:46px;border:1px solid var(--rule);border-radius:4px;background:var(--panel)}
/* 학습 목표 */
.goal{display:flex;gap:14px;background:var(--panel);border:1px solid var(--rule);padding:14px 16px;margin-bottom:10px}.goal>b{flex:none;width:30px;height:30px;background:var(--navy);color:#fff;font-family:var(--serif);font-size:18px;display:flex;align-items:center;justify-content:center;border-radius:3px}
.goal h4{margin:0 0 4px;font-size:17px}.goal p{margin:0;font-size:14px;color:var(--muted)}
.journey{border:1px solid var(--rule);padding:16px 18px}.journey>div{margin:10px 0}.journey>div b{display:block;font-size:14px}.journey>div span{font-size:13.5px;color:var(--muted)}
/* 파트 표지 */
.slide.divider .foot,.slide.divider .src{display:none}
.dv{display:flex;gap:40px;flex:1;align-items:stretch}.dv-l{flex:1.6;display:flex;flex-direction:column;justify-content:center}.dv-k{font-size:13px;letter-spacing:.2em;color:var(--navy);font-weight:700;padding-top:14px;border-top:3px solid var(--navy);align-self:flex-start}
.bignum{font-size:168px;line-height:1;color:var(--navy);margin:40px 0 30px}.dv-t{font-size:40px;margin:0 0 10px;padding:0}.dv-t::after{display:none}.dv-s{font-size:17px;color:var(--muted);margin:0}
.dv-r{flex:.75;background:var(--panel);border:1px solid var(--rule);padding:22px 20px;margin:24px 0}.dv-r ul{margin:10px 0 0;padding-left:0;list-style:none}.dv-r li{font-size:15px;margin:9px 0}.dv-r li::before{content:"· ";color:var(--muted)}
.note{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--navy);padding:10px 14px}.note.o{border-left-color:var(--org2)}.note p{margin:0;font-size:15.5px}.note p.lab{font-size:12.5px;margin-bottom:4px}
.say .nm{display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:2px}
/* 3줄 요약 */
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.three>div{border:1px solid var(--rule);border-top:3px solid var(--navy);padding:14px 16px;min-height:120px}.three>div.o{border-top-color:var(--org2)}.three h4{font-family:var(--serif);font-size:19px;margin:6px 0 0;line-height:1.45}
.msg{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--org2);padding:14px 18px;margin-top:18px}.msg .big{font-size:20px;font-weight:700;color:var(--navy);margin:0}
.judge{border:1px solid var(--rule);padding:12px 18px;margin-top:12px}.judge p:last-child{margin:0;font-size:16px}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
'''

JS = r'''
var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function fmt(x,n){return Number(x).toLocaleString('ko-KR',{minimumFractionDigits:n||0,maximumFractionDigits:n||0})}
var FONT='"IBM Plex Sans KR",system-ui,sans-serif',SCALE=1;
var C={bg:'#FFFFFF',panel:'#F9F7F2',rule:'#E5E1D8',text:'#1F2937',muted:'#5F6673',gfp:'#178A50',eye:'#C8372A',amber:'#C2501C',info:'#1E3A8A',stain:'#A23FB0',robo:'#1C8C99',org:'#E08A4E',lgfp:'#A8D5B5',linfo:'#C7D2EA'};
function ctx2(cv){var w=+cv.getAttribute('width'),h=+cv.getAttribute('height');if(!cv.dataset.w){cv.dataset.w=w;cv.dataset.h=h;cv.style.width='100%';cv.style.maxWidth=w+'px';cv.style.height='auto';cv.style.aspectRatio=w+'/'+h}
  w=+cv.dataset.w;h=+cv.dataset.h;var k=Math.min(3,(window.devicePixelRatio||1)*Math.max(1,SCALE));if(cv.width!==Math.round(w*k)){cv.width=Math.round(w*k);cv.height=Math.round(h*k)}
  var x=cv.getContext('2d');x.setTransform(k,0,0,k,0,0);x.W=w;x.H=h;x.fillStyle=C.bg;x.fillRect(0,0,w,h);return x}
function T(x,s,X,Y,col,size,al,wt){x.fillStyle=col||C.text;x.font=(wt||400)+' '+(size||14)+'px '+FONT;x.textAlign=al||'left';x.textBaseline='middle';x.fillText(s,X,Y)}
function RR(x,X,Y,w,h,r,fill,st){x.beginPath();if(x.roundRect)x.roundRect(X,Y,w,h,r);else x.rect(X,Y,w,h);if(fill){x.fillStyle=fill;x.fill()}if(st){x.strokeStyle=st;x.lineWidth=1.5;x.stroke();x.lineWidth=1}}
function AR(x,X1,Y1,X2,Y2,col){x.strokeStyle=col;x.fillStyle=col;x.lineWidth=2;x.beginPath();x.moveTo(X1,Y1);x.lineTo(X2,Y2);x.stroke();var a=Math.atan2(Y2-Y1,X2-X1);x.beginPath();x.moveTo(X2,Y2);x.lineTo(X2-9*Math.cos(a-.4),Y2-9*Math.sin(a-.4));x.lineTo(X2-9*Math.cos(a+.4),Y2-9*Math.sin(a+.4));x.closePath();x.fill();x.lineWidth=1}
function kp(el,arr){el.innerHTML=arr.map(function(k){return '<div class="kpi"><b class="'+(k[2]||'')+'">'+k[0]+'</b><span>'+k[1]+'</span></div>'}).join('')}
function press(btns,on){btns.forEach(function(b){b.setAttribute('aria-pressed',b===on?'true':'false')})}
function seg(sel,attr,cb){var bs=$$(sel);bs.forEach(function(b){b.onclick=function(){press(bs,b);cb(b.dataset[attr])}})}
function stamp(x,s){x.save();x.font='700 11px '+FONT;var w=x.measureText(s).width+14;RR(x,x.W-w-8,8,w,20,10,'rgba(184,110,10,.12)','rgba(184,110,10,.6)');x.fillStyle=C.amber;x.textBaseline='middle';x.textAlign='left';x.fillText(s,x.W-w-1,18);x.restore()}
function fillCast(){$$('img[data-who]').forEach(function(i){var k=i.dataset.who+'_'+(i.dataset.mood||'');k=(SPRITE_ALIAS[k]||k);i.src=SPRITE[k]||'';i.setAttribute('aria-hidden','true')})}
var MOD={},TICK=null;
/* 픽셀 그림 (그림 생성 · VLM에 공용) */
var PIX=(function(){var G=16,TG=[],NZ=[],r=rng(5);for(var y=0;y<G;y++)for(var xx=0;xx<G;xx++){var c=[244,246,250],dx=xx-7.5,dy=y-8.5;if(dx*dx+dy*dy<42)c=[247,200,120];if(Math.abs(dx)<2.5&&y>=3&&y<=5)c=[60,64,80];if((xx===5||xx===10)&&y===8)c=[30,30,40];if(y===11&&xx>=6&&xx<=9)c=[205,80,95];if((xx===3||xx===12)&&y<=4&&y>=2)c=[247,200,120];TG.push(c);NZ.push([r()*255,r()*255,r()*255])}
  function draw(x,X0,Y0,size,noise,adh){var cs=size/G;for(var i=0;i<G*G;i++){var col=[0,0,0];for(var q=0;q<3;q++){var tv=TG[i][q]*adh+200*(1-adh);col[q]=Math.round(tv*(1-noise)+NZ[i][q]*noise)}x.fillStyle='rgb('+col+')';x.fillRect(X0+(i%G)*cs,Y0+Math.floor(i/G)*cs,cs+.5,cs+.5)}x.strokeStyle=C.rule;x.strokeRect(X0,Y0,size,size)}
  return {draw:draw,G:G}})();

/* 1 오늘 만드는 것 */
MOD.intro=function(s){var cur='see',t=0;var D={see:['사진 + 질문','그림 토큰 + 글 토큰','글 대답','VLM (6.1)',C.info,'사진 한 장이 토큰 약 1,000개. 질문보다 사진이 훨씬 길어요.'],hear:['말소리','소리 조각','받아 적은 글','ASR (6.3)',C.robo,'실시간은 200ms 왕복, 긴 녹음은 1시간을 4초 안에.'],
  speak:['글','소리 토큰','목소리','TTS (6.4)',C.stain,'실시간이면 충분. 남는 힘은 동시 사용자로.'],draw:['글 (주문)','잡음판을 여러 번 닦기','그림 · 영상','그림 · 영상 생성 (6.5–6.6)',C.amber,'계산이 막히는 반복 디노이징. 영상은 GPU 8장에 배치 1.']};
  function u(){var d=D[cur];$('#inTxt').innerHTML='<h4 style="color:'+d[4]+'">'+d[3]+'</h4><p class="small">'+d[5]+'</p>'}
  function draw(){var x=ctx2($('#inC')),d=D[cur],p=REDUCE?1:Math.min(1,t);var bx=[30,265,500],lab=[d[0],d[1],d[2]];
    bx.forEach(function(X,k){var on=p>k/3;RR(x,X,120,190,110,16,on?'#fff':'#f2f4f7',on?d[4]:C.rule);T(x,lab[k],X+95,175,on?d[4]:C.muted,k===1?15:18,'center',700);if(k<2)AR(x,X+196,175,X+228,175,on?d[4]:C.rule)});
    T(x,d[3],350,60,d[4],26,'center',700);T(x,'받는 것 → 모델 안에서 → 내는 것',350,300,C.muted,15,'center');
    var px=30+Math.min(2,Math.floor(p*3))*235+95+Math.sin(t*6)*20;x.fillStyle=d[4];x.beginPath();x.arc(px,250,7,0,7);x.fill();}
  seg('[data-in]','in',function(v){cur=v;t=0;u()});u();TICK=function(dt){t+=dt*.7;if(t>3)t=0;draw()};draw()};

/* A 숫자로 바꾸기 */
MOD.dataA=function(s){var m='txt',sz=4;var W=['오늘','은',' 날','씨','가',' 맑','다','.'];
  function u(){sz=+$('#aS').value;var n,lab,txt;if(m==='txt'){n=sz*12;lab='글 '+sz*3+'문장';txt='글은 낱말 조각(토큰)으로 잘려요. "오늘은 날씨가 맑다." → 8토큰. 문장이 늘면 토큰도 늘어요.'}
    else if(m==='img'){var r=sz*112,g=Math.round(r/14);n=g*g;lab=r+'×'+r+' 픽셀';txt='그림은 14픽셀 바둑판 조각으로 잘려요. 한 변이 2배면 조각은 4배.'}
    else if(m==='aud'){n=sz*15*50;lab=sz*15+'초';txt='소리는 짧은 시간 조각으로 잘려 숫자 줄(스펙트로그램 같은)이 돼요. 길이에 비례해요(초당 50조각으로 어림).'}
    else{n=24*sz*1000;lab=sz+'초 영상';txt='영상 = 프레임 × 그림 조각. 1초 24프레임 × 고화질 약 1,000토큰.'}
    $('#aSV').textContent=lab;kp($('#aK'),[[fmt(n),'숫자 조각(토큰) 수',n>20000?'r':n>2000?'a':'g'],[m==='vid'?'책':'예시',m==='vid'?'교재 6.1.1 어림':'설명용 어림','']]);$('#aT').textContent=txt;draw(n)}
  function draw(n){var x=ctx2($('#aC'));stamp(x,m==='vid'?'교재 어림':'예시');
    if(m==='txt'){W.forEach(function(w,i){RR(x,24+i*82,60,76,40,8,i%2?C.linfo:'#dbe7fd',C.info);T(x,w.trim()||'␣',62+i*82,80,C.text,16,'center',700)});T(x,'→ 토큰 번호',24,130,C.muted,13);W.forEach(function(w,i){T(x,String(1000+i*37),62+i*82,155,C.info,13,'center')})}
    else if(m==='img'){var g=Math.min(32,Math.round(sz*112/14)),S=210,cs=S/g;for(var i=0;i<g;i++)for(var j=0;j<g;j++){x.fillStyle='hsl('+(190+((i*7+j*13)%40))+',45%,'+(68+((i+j)%3)*5)+'%)';x.fillRect(24+j*cs,60+i*cs,cs-.6,cs-.6)}T(x,g+' × '+g+' 조각',24+S/2,286,C.text,14,'center',700)}
    else if(m==='aud'){for(var k=0;k<160;k++){var h=10+60*Math.abs(Math.sin(k*.37)*Math.cos(k*.11));x.fillStyle=C.robo;x.fillRect(24+k*4,140-h/2,3,h)}for(var c=0;c<16;c++){RR(x,24+c*40,210,36,30,6,'#d6f0f2',C.robo)}T(x,'시간 조각마다 숫자 줄 하나',24,262,C.muted,13)}
    else{for(var f=0;f<Math.min(48,24*sz);f++){var X=24+(f%24)*27,Y=60+Math.floor(f/24)*70;RR(x,X,Y,24,56,4,'hsl('+(200+f*3)+',50%,70%)',null);x.fillStyle='#16212b';x.beginPath();x.arc(X+12,Y+18+((f%24)/24)*20,3,0,7);x.fill()}T(x,'프레임 하나 = 그림 한 장 (약 1,000토큰)',24,220,C.muted,13)}
    var bx=m==='img'?300:24,by=m==='img'?85:255,bw=m==='img'?300:460;T(x,'토큰 수',bx,by-15,C.muted,13);RR(x,bx,by,bw,26,6,'#eef1f4');RR(x,bx,by,Math.max(4,bw*Math.min(1,Math.log10(n+1)/5.2)),26,6,n>20000?C.eye:n>2000?C.org:C.gfp);T(x,fmt(n),bx+bw+16,by+13,C.text,22,'left',700);T(x,'(막대는 로그 눈금)',bx,by+42,C.muted,12)}
  seg('[data-a]','a',function(v){m=v;u()});$('#aS').oninput=u;u()};

/* B 두 원형 */
MOD.twoB=function(s){var p=0,play=false;var TX='오늘은 날씨가 맑고 바람이 시원하다'.split('');
  function draw(){var x=ctx2($('#bC'));T(x,'자기회귀 — 한 토큰씩',20,22,C.info,16,'left',700);T(x,'반복 디노이징 — 판 전체를 여러 번',380,22,C.amber,16,'left',700);
    var n=Math.floor(p/100*TX.length);for(var i=0;i<TX.length;i++){var on=i<n,X=20+(i%9)*36,Y=60+Math.floor(i/9)*46;RR(x,X,Y,32,38,6,on?'#dbe7fd':'#f2f4f7',on?C.info:C.rule);if(on)T(x,TX[i],X+16,Y+19,C.text,16,'center',700);if(i===n&&p<100){x.strokeStyle=C.eye;x.lineWidth=2;x.strokeRect(X-1,Y-1,34,40);x.lineWidth=1}}
    T(x,'모델 실행 '+n+'번 (토큰 하나에 한 번, 가볍게)',20,250,C.muted,13);
    var st=Math.round(p/100*50);PIX.draw(x,420,50,170,Math.pow(1-st/50,1.3),1);T(x,'단계 '+st+' / 50 · 모델 실행 '+st*2+'번 (매번 판 전체, 무겁게)',380,250,C.muted,13);
    x.strokeStyle=C.rule;x.beginPath();x.moveTo(360,40);x.lineTo(360,290);x.stroke();$('#bSV').textContent=Math.round(p)+'%';$('#bS').value=p}
  $('#bS').oninput=function(){p=+this.value;play=false;draw()};$('#bPlay').onclick=function(){p=0;play=!REDUCE;if(REDUCE)p=100;draw()};TICK=function(dt){if(play){p+=dt*22;if(p>=100){p=100;play=false}draw()}};draw()};

/* C 눈금 */
MOD.metricC=function(s){var m='llm',t=0;var D={llm:[['질문 보냄',0],['첫 토큰',0.35],['답 끝',2.4]],'tts':[['글 보냄',0],['첫 소리 (TTFB)',0.15],['첫 문장',0.9],['말 끝',4]],asr:[['말 조각 끝',0],['글 도착',0.2]],rtf:[['1시간 녹음 시작',0],['받아 적기 끝',3.6]],img:[['주문',0],['그림 한 장 완성',4]]};
  var K={llm:['TTFT','첫 토큰까지 (지연)','i'],tts:['TTFB · 첫 문장','첫 소리 150ms (Orpheus · H100)','g'],asr:['200ms','조각 하나 왕복 목표 (사람 반응 시간)','g'],rtf:['RTF 1,000배','3,600초 ÷ 3.6초','g'],img:['한 장 시간','배치보다 한 장을 빠르게','a']};
  var TX={llm:'LLM은 첫 토큰이 나오기까지(TTFT)와 초당 토큰(TPS)을 봐요.',tts:'목소리 토큰 하나는 들리지 않아요. 첫 소리(TTFB)와 첫 문장까지를 봐요.',asr:'실시간 받아 적기는 말 한 조각을 보내고 글이 돌아오는 왕복 시간을 봐요.',rtf:'긴 녹음은 실시간의 몇 배로 처리했는지(RTF)를 봐요. 이름과 달리 클수록 빨라요.',img:'그림 · 영상은 한 장 · 한 편을 만드는 시간과 사람 눈으로 본 품질을 봐요.'};
  function u(){var k=K[m];kp($('#cK'),[[k[0],k[1],k[2]]]);$('#cT').textContent=TX[m]}
  function draw(){var x=ctx2($('#cC')),d=D[m],mx=d[d.length-1][1]*1.1||1,L0=40,R=680,Y=150,p=REDUCE?1:Math.min(1,t/2.2);x.strokeStyle=C.rule;x.lineWidth=3;x.beginPath();x.moveTo(L0,Y);x.lineTo(R,Y);x.stroke();x.lineWidth=1;
    x.strokeStyle=C.gfp;x.lineWidth=6;x.beginPath();x.moveTo(L0,Y);x.lineTo(L0+(R-L0)*p,Y);x.stroke();x.lineWidth=1;
    d.forEach(function(e,i){var X=L0+(R-L0)*e[1]/mx,on=p*mx>=e[1];x.fillStyle=on?(i===1?C.eye:C.gfp):C.rule;x.beginPath();x.arc(X,Y,9,0,7);x.fill();T(x,e[0],X,Y+(i%2?-34:34),on?C.text:C.muted,14,'center',700);T(x,e[1]+'초',X,Y+(i%2?-16:54),C.muted,12,'center')});
    if(d.length>1){var X1=L0,X2=L0+(R-L0)*d[1][1]/mx;x.strokeStyle=C.eye;x.setLineDash([4,3]);x.beginPath();x.moveTo(X1,Y-60);x.lineTo(X1,Y-48);x.lineTo(X2,Y-48);x.lineTo(X2,Y-60);x.stroke();x.setLineDash([]);T(x,'재는 것',(X1+X2)/2,Y-72,C.eye,13,'center',700)}
    T(x,'시간 →',R,Y+80,C.muted,12,'right');stamp(x,'교재 · 예시')}
  seg('[data-c]','c',function(v){m=v;t=0;u()});u();TICK=function(dt){t+=dt;if(t>4)t=0;draw()};draw()};

/* 복습 */
MOD.rev=function(s){function u(){var ai=+$('#rS').value,mb=ai<295,util=Math.min(1,ai/295);$('#rSV').textContent=ai;kp($('#rK'),[[mb?'메모리 병목':'계산 병목','지금 막힌 곳',mb?'i':'a'],[Math.round(util*100)+'%','계산 손이 일하는 몫',''],[ai===62?'62 (책 예제)':'—','어텐션 예제 산술 강도','m']]);
    var x=ctx2($('#rC'));T(x,'자재 통로 (메모리)',40,40,C.info,15,'left',700);T(x,'계산하는 손',420,40,C.amber,15,'left',700);RR(x,40,60,300,40,8,'#eef1f4');RR(x,40,60,300*Math.min(1,295/Math.max(ai,1)),40,8,C.info);RR(x,420,60,240,40,8,'#eef1f4');RR(x,420,60,240*util,40,8,C.org);
    T(x,mb?'손이 자재를 기다려요 → 나르는 양 줄이기 (양자화 · 배치)':'자재가 쌓여요 → 계산 줄이기 · 빠른 손 (FP8 GEMM · 커널)',40,150,C.text,16,'left',700);
    T(x,'LLM 디코드 · ASR 디코더 ← 왼쪽',40,200,C.info,14);T(x,'그림 · 영상 생성 ← 오른쪽',420,200,C.amber,14);T(x,'기준선 295 = H100 FP16 989 TFLOPS ÷ 3.35 TB/s (책 2장)',40,260,C.muted,12)}
  $('#rS').oninput=u;u()};

/* ① VLM */
MOD.vlm=function(s){var res=224,n=1,t=1,play=false;
  function u(){n=+$('#vN').value;$('#vNV').textContent=n+'장';var g=res/14,tok=g*g;kp($('#vK'),[[fmt(tok),'사진 한 장의 그림 토큰 ('+g+'×'+g+')',tok>900?'a':'g'],[fmt(tok*n+50),'입력 전체 (질문 50토큰 포함)',''],[Math.round(tok*n/(tok*n+50)*100)+'%','입력 중 그림 몫','i']]);draw()}
  function draw(){var x=ctx2($('#vC')),g=res/14,S=160,show=play?Math.min(1,t):1,G=Math.min(g,64),cs=S/G;PIX.draw(x,20,40,S,0,1);var nd=Math.floor(show*G*G);
    for(var i=0;i<nd;i++){x.strokeStyle='rgba(47,111,235,.35)';x.strokeRect(20+(i%G)*cs,40+Math.floor(i/G)*cs,cs,cs)}T(x,'사진 '+res+'×'+res+' → 조각 '+g+'×'+g,20,24,C.text,14,'left',700);
    RR(x,250,90,110,60,10,'#fff',C.info);T(x,'눈 (작음)',305,112,C.info,14,'center',700);T(x,'20억 (예)',305,132,C.muted,12,'center');AR(x,230,120,248,120,C.muted);AR(x,362,120,400,120,C.muted);
    RR(x,402,80,300,80,10,'#fff',C.robo);T(x,'머리 LLM (큼)',552,108,C.robo,15,'center',700);T(x,'6,730억 (Mistral Large 3, 책)',552,132,C.muted,12,'center');
    var tot=g*g*n+50,L0=20,W0=680,sc=W0/Math.max(tot,1100);T(x,'LLM이 읽는 입력 줄',20,212,C.text,14,'left',700);x.fillStyle=C.org;x.fillRect(L0,226,Math.min(W0,g*g*n*sc)*show,30);x.fillStyle=C.gfp;x.fillRect(L0+Math.min(W0,g*g*n*sc),226,show>=1?Math.max(3,50*sc):0,30);
    T(x,'주황 = 그림 토큰 '+fmt(g*g*n)+' · 초록 = 질문 50',20,276,C.muted,12);stamp(x,res===224?'LLaVA 224px':'해상도 예시')}
  seg('[data-v]','v',function(v){res=+v;u()});$('#vN').oninput=u;$('#vPlay').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt/1.8;if(t>=1){t=1;play=false}draw()}};u()};

/* ② 영상 */
MOD.vid=function(s){var lo=false,t=0;function u(){var f=+$('#dF').value,sec=+$('#dS').value,tk=lo?250:1000,tot=f*sec*tk;$('#dFV').textContent=f;$('#dSV').textContent=sec+'초';$('#dR').setAttribute('aria-pressed',lo);
    kp($('#dK'),[[fmt(tot),'영상 전체 토큰',tot>100000?'r':tot>32000?'a':'g'],[fmt(f*sec)+'장','프레임',''],[fmt(96000/tot,1)+'배','교재 예 96,000 대비 줄어듦','i']])}
  function draw(){var f=+$('#dF').value,sec=+$('#dS').value,tk=lo?250:1000,tot=f*sec*tk,n=f*sec,x=ctx2($('#dC')),per=Math.max(4,Math.min(26,660/Math.min(n,100)));
    for(var i=0;i<Math.min(n,100);i++){var X=20+(i%Math.floor(660/per))*per,Y=40+Math.floor(i/Math.floor(660/per))*(per*1.4),k=(i/f)%1;RR(x,X,Y,per-3,per*1.2,3,'hsl('+(205+20*Math.sin(i/f*3))+',50%,'+(lo?78:66)+'%)');x.fillStyle='#16212b';x.beginPath();x.arc(X+(per-3)*(.2+.6*((k+t)%1)),Y+per*.6,Math.max(1.5,per/7),0,7);x.fill()}
    if(n>100)T(x,'… 외 '+(n-100)+'장',680,30,C.muted,12,'right');var bw=660,mx=Math.max(140000,tot*1.05);T(x,'토큰',20,210,C.text,14,'left',700);RR(x,20,222,bw,30,6,'#eef1f4');RR(x,20,222,bw*Math.min(1,tot/mx),30,6,tot>100000?C.eye:tot>32000?C.org:C.gfp);
    [[32000,'32K (예)'],[128000,'128K (예)']].forEach(function(l){var X=20+bw*l[0]/mx;x.strokeStyle=C.muted;x.setLineDash([4,3]);x.beginPath();x.moveTo(X,216);x.lineTo(X,258);x.stroke();x.setLineDash([]);T(x,l[1],X+4,270,C.muted,12)});T(x,fmt(tot),26,237,'#fff',14,'left',700);stamp(x,lo?'예시값':'교재 어림')}
  ['dF','dS'].forEach(function(id){$('#'+id).oninput=function(){u();draw()}});$('#dR').onclick=function(){lo=!lo;u();draw()};u();TICK=function(dt){if(!REDUCE)t+=dt*.8;draw()};draw()};

/* ③ 임베딩 */
MOD.emb=function(s){var P=[['카페',3.2,4.1],['커피숍',3.6,3.8],['찻집',2.6,4.4],['철물점',-3.4,2.2],['망치',-3.9,1.2],['공구',-3.0,1.6],['고양이',1.2,-3.6],['강아지',2.0,-3.2]],sel=[0,1];
  function cos(a,b){return (a[1]*b[1]+a[2]*b[2])/Math.sqrt((a[1]*a[1]+a[2]*a[2])*(b[1]*b[1]+b[2]*b[2]))}
  function sx(v){return 360+v*68}function sy(v){return 170-v*32}
  function draw(){var x=ctx2($('#eC'));x.strokeStyle=C.rule;x.beginPath();x.moveTo(40,170);x.lineTo(690,170);x.moveTo(360,20);x.lineTo(360,320);x.stroke();
    var a=P[sel[0]],b=P[sel[1]];AR(x,360,170,sx(a[1]),sy(a[2]),C.info);AR(x,360,170,sx(b[1]),sy(b[2]),C.amber);
    P.forEach(function(p,i){var on=sel.indexOf(i)>=0;x.fillStyle=on?(i===sel[0]?C.info:C.amber):C.muted;x.beginPath();x.arc(sx(p[1]),sy(p[2]),on?8:6,0,7);x.fill();T(x,p[0],sx(p[1])+10,sy(p[2])-12,on?C.text:C.muted,14,'left',on?700:400)});
    var c=cos(a,b);kp($('#eK'),[[fmt(c,2),'코사인 유사도 ('+a[0]+' · '+b[0]+')',c>.9?'g':c>.3?'a':'r'],[c>.9?'가까운 뜻':c>.3?'조금 관련':'먼 뜻','해석',''],['99%','양자화 합격선 (책)','i']]);stamp(x,'설명용 2차원')}
  var pick=0;$('#eC').onclick=function(e){var r=this.getBoundingClientRect(),X=(e.clientX-r.left)/r.width*720,Y=(e.clientY-r.top)/r.height*330,best=-1,bd=1e9;P.forEach(function(p,i){var d=Math.hypot(sx(p[1])-X,sy(p[2])-Y);if(d<bd){bd=d;best=i}});if(bd<40){sel[pick]=best;pick=1-pick;draw()}};draw()};

/* ④ 두 줄 */
MOD.queue=function(s){var mode='two',t=0,play=false;
  function draw(){var x=ctx2($('#qC'));T(x,mode==='two'?'두 줄: 대량 작업 줄 · 손님 조회 줄':'한 줄: 대량 묶음과 손님이 섞임',20,22,C.text,15,'left',700);var p=play?t:3;
    function lane(Y,label,col){RR(x,20,Y,560,46,10,'#f2f4f7',C.rule);T(x,label,30,Y-10,col,13,'left',700);RR(x,600,Y-4,100,54,10,'#fff',col);T(x,'GPU',650,Y+23,col,14,'center',700)}
    if(mode==='two'){lane(80,'대량 작업 (문서 수백만 개)',C.info);lane(200,'손님 조회 (검색어 하나)',C.gfp);
      for(var i=0;i<8;i++){var X=560-((p*120+i*70)%560);RR(x,X,86,56,34,6,C.linfo,C.info);T(x,'1,000개',X+28,103,C.info,11,'center',700)}
      for(var j=0;j<5;j++){var X2=560-((p*260+j*110)%560);x.fillStyle=C.gfp;x.beginPath();x.arc(X2+10,223,10,0,7);x.fill()}}
    else{lane(140,'한 줄 (섞임)',C.amber);for(var k=0;k<10;k++){var big=k%3!==2,X3=560-((p*100+k*56)%560);if(big){RR(x,X3,146,50,34,6,C.linfo,C.info)}else{x.fillStyle=C.gfp;x.beginPath();x.arc(X3+12,163,10,0,7);x.fill();T(x,'기다림',X3+12,195,C.eye,11,'center',700)}}}
    T(x,'초록 점 = 손님 검색어 · 파란 상자 = 대량 묶음',20,300,C.muted,12);stamp(x,'설명용')}
  function u(){kp($('#qK'),mode==='two'?[['짧음','손님 대기','g'],['높음','대량 처리량','i']]:[['길어짐','손님 대기 (묶음 뒤)','r'],['비슷','대량 처리량','']])}
  seg('[data-q]','q',function(v){mode=v;u();draw()});$('#qPlay').onclick=function(){play=!play&&!REDUCE};u();TICK=function(dt){if(play){t+=dt;draw()}};draw()};

/* ⑤ ASR 실시간 */
MOD.stream=function(s){var t=0,play=false,WORD=['안녕하세요','주문하신','상품이','오늘','도착합니다'];
  function u(){var lt=+$('#sL').value;$('#sLV').textContent=lt+'ms';kp($('#sK'),[[lt+'ms','조각 하나 왕복',lt<=200?'g':lt<=350?'a':'r'],[lt<=200?'자연스러움':'답답함','체감 (목표 200ms)',''],['WebSocket','가장 큰 향상 = 스트리밍 (책)','i']])}
  function draw(){var x=ctx2($("#stC")),lt=+$('#sL').value/1000,p=play?t:6,L0=20,R=700,sc=(R-L0)/6;T(x,'말소리 (초록 = 말, 회색 = 쉼 · VAD가 쉼에서 자름)',20,22,C.text,14,'left',700);
    var segs=[[0.2,1.1],[1.4,2.2],[2.5,3.1],[3.5,4.0],[4.3,5.4]];for(var k=0;k<170;k++){var tt=k/170*6,inS=segs.some(function(g){return tt>=g[0]&&tt<=g[1]}),h=inS?8+30*Math.abs(Math.sin(k*.9)):3;x.fillStyle=tt<=p?(inS?C.gfp:'#c8d0d8'):'#e8ebef';x.fillRect(L0+tt*sc,80-h/2,3,h)}
    segs.forEach(function(g,i){if(p>=g[1]){x.strokeStyle=C.eye;x.setLineDash([3,3]);x.beginPath();x.moveTo(L0+g[1]*sc,40);x.lineTo(L0+g[1]*sc,120);x.stroke();x.setLineDash([])}
      if(p>=g[1]+lt){RR(x,L0+(g[1]+lt)*sc-40,150,96,34,8,'#e7f5ec',C.gfp);T(x,WORD[i],L0+(g[1]+lt)*sc+8,167,C.gfp,14,'center',700)}else if(p>=g[1]){T(x,'…',L0+g[1]*sc+12,167,C.muted,16)}});
    T(x,'받아 적은 글 (조각이 끝나고 왕복 시간 뒤 도착)',20,215,C.muted,13);x.strokeStyle=C.info;x.beginPath();x.moveTo(L0+p*sc,30);x.lineTo(L0+p*sc,130);x.stroke();T(x,'앞 조각 글을 다음 조각의 앞부분으로 → 품질 향상 (같은 GPU에서)',20,270,C.info,13);stamp(x,'예시')}
  $('#sL').oninput=function(){u();draw()};$('#sPlay').onclick=function(){t=0;play=!REDUCE;draw()};u();TICK=function(dt){if(play){t+=dt;if(t>=6.5){t=6.5;play=false}draw()}};draw()};

/* ⑥ ASR 긴 녹음 */
MOD.long=function(s){var t=1,play=false,PER=125,FIX=0.4;
  function c(){var g=+$('#lG').value,L=+$('#lL').value,sec=L*60,speech=sec*.8,proc=speech/(g*PER)+FIX;return {g:g,L:L,sec:sec,proc:proc,rtf:sec/proc,ch:Math.ceil(speech/30)}}
  function u(){var d=c();$('#lGV').textContent=d.g+'개';$('#lLV').textContent=d.L+'분';kp($('#lK'),[[fmt(d.proc,1)+'초','받아 적는 시간',d.proc<5?'g':'a'],['RTF '+fmt(d.rtf)+'배','실시간 배율',d.rtf>=800?'g':'a'],['2배','가장 빠른 타자수 (책)','m']]);draw()}
  function draw(){var d=c(),x=ctx2($('#lC')),lanes=Math.min(d.g,8),p=play?t:1;T(x,'① VAD로 자르기 → ② GPU '+d.g+'개가 동시에 → ③ 시간 표시로 잇기',20,22,C.text,14,'left',700);
    for(var k=0;k<140;k++){var sil=(k*37)%100<20,h=sil?3:6+20*Math.abs(Math.sin(k*.7));x.fillStyle=sil?'#c8d0d8':C.info;x.fillRect(20+k*4.8,60-h/2,3,h)}
    var nc=Math.min(d.ch,64),slots=Math.ceil(nc/lanes),cw=660/slots;for(var i=0;i<nc;i++){var ln=i%lanes,sl=Math.floor(i/lanes),q=clamp(p*slots-sl,0,1);if(q<=0)continue;x.fillStyle='hsl('+(150+ln*25)+',45%,55%)';x.fillRect(20+sl*cw+1,95+ln*20,(cw-2)*q,15)}
    T(x,'GPU 줄'+(d.g>8?' (8줄만 그림)':''),20,88,C.muted,11);if(p>=1){RR(x,20,270,660,26,6,'#e7f5ec',C.gfp);T(x,'받아 적은 글 (시간 순서로 이음) — RTF '+fmt(d.rtf)+'배',350,283,C.gfp,13,'center',700)}stamp(x,'예시값 · 1시간 4초 안 (책)')}
  ['lG','lL'].forEach(function(id){$('#'+id).oninput=u});$('#lPlay').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt/2;if(t>=1){t=1;play=false}draw()}};u()};

/* ⑦ TTS */
MOD.tts=function(s){var t=0;function u(){var g=+$('#tG').value,pp=+$('#tP').value,S=Math.floor(g/pp);$('#tGV').textContent=fmt(g);$('#tPV').textContent=pp;kp($('#tK'),[[S+'명','동시 실시간 사용자',S>=30?'g':'a'],[pp>100?'낭비':'적당','사람당 토큰 (실시간 80~100, 책)',pp>100?'r':'g'],['150ms','TTFB · Orpheus · H100 (책)','i']])}
  function draw(){var g=+$('#tG').value,pp=+$('#tP').value,S=Math.floor(g/pp),x=ctx2($('#tC')),cols=20,cs=33;T(x,'GPU 한 장 = 실시간 목소리 '+S+'명 (점 하나 = 한 사람)',20,22,C.text,15,'left',700);
    for(var i=0;i<Math.min(S,140);i++){var r=Math.floor(i/cols),c=i%cols,X=30+c*cs,Y=56+r*cs,ph=Math.sin(t*6+i*.7);x.fillStyle=C.stain;x.beginPath();x.arc(X,Y,9+(REDUCE?0:ph*2),0,7);x.fill()}
    T(x,pp>100?'한 사람에게 실시간보다 많이 주면 사람 수만 줄어요 — 들리는 속도는 같아요':'실시간만큼만 주고, 남는 힘은 더 많은 사람에게',20,300,pp>100?C.eye:C.gfp,14,'left',700);stamp(x,'예시값')}
  ['tG','tP'].forEach(function(id){$('#'+id).oninput=function(){u();draw()}});u();TICK=function(dt){t+=dt;draw()};draw()};

/* ⑧ 이어 달리기 */
MOD.cascade=function(s){var mode='seq',t=9,play=false,P=[['받아 적기 (ASR)',0.2,C.robo],['LLM 첫 토큰',0.3,C.info],['목소리 첫 소리 (TTS)',0.15,C.stain]];
  function first(){return mode==='seq'?0.9+0.5+0.4:0.2+0.3+0.15}
  function u(){kp($('#kK'),[[fmt(first()*1000)+'ms','손님이 느끼는 첫 반응 (예시)',mode==='seq'?'r':'g'],[mode==='seq'?'다 끝나야 넘김':'조각마다 넘김','넘기는 방식','']])}
  function draw(){var x=ctx2($('#kC')),p=play?t:9,L0=40,sc=200;T(x,mode==='seq'?'차례로: 앞 모델이 다 끝나야 다음 모델 시작':'겹쳐서: 조각이 나오는 대로 다음 모델로 (스트리밍)',20,22,C.text,15,'left',700);
    var st=mode==='seq'?[0,0.9,1.4]:[0,0.2,0.5],du=mode==='seq'?[0.9,0.5,0.4]:[1.1,1.0,1.2];
    P.forEach(function(q,i){var Y=60+i*62,X=L0+st[i]*sc,w=du[i]*sc,on=clamp((p-st[i])/du[i],0,1);RR(x,X,Y,w,40,8,'#f2f4f7',q[2]);RR(x,X,Y,w*on,40,8,q[2]);T(x,q[0],X+8,Y+20,on>.3?'#fff':q[2],13,'left',700)});
    var f=first(),Xf=L0+f*sc;x.strokeStyle=C.eye;x.setLineDash([4,3]);x.beginPath();x.moveTo(Xf,50);x.lineTo(Xf,260);x.stroke();x.setLineDash([]);T(x,'첫 소리 '+fmt(f*1000)+'ms',Xf+6,265,C.eye,13,'left',700);
    T(x,'목소리 대 목소리 모델은 셋을 하나로 — 아직 이어 달리기가 더 유능하고 쌈 (책)',20,292,C.muted,12);stamp(x,'예시값')}
  seg('[data-k]','k',function(v){mode=v;t=0;play=!REDUCE;u();draw()});$('#kPlay').onclick=function(){t=0;play=!REDUCE;draw()};u();TICK=function(dt){if(play){t+=dt;if(t>3.2){t=3.2;play=false}draw()}};draw()};

/* ⑨ 그림 생성 */
MOD.img=function(s){var t=1,play=false;function k(){return +$('#gK').value}
  function u(){var kk=k(),pass=2*(50-kk)+kk,adh=Math.min(1,(50-kk)/15);$('#gKV').textContent=kk;kp($('#gKp'),[[pass+'번','디노이저 통과 (100번 중)',pass<=80?'g':''],[(100-pass)+'%','줄어든 계산',''],[adh>=1?'유지':'흔들림','프롬프트 따르기 (모형)',adh>=1?'g':'r']]);draw()}
  function draw(){var kk=k(),adh=Math.min(1,(50-kk)/15),st=play?Math.floor(50*Math.min(1,t)):50,x=ctx2($('#gC'));PIX.draw(x,20,40,220,Math.pow(1-st/50,1.3),adh);T(x,'단계 '+st+' / 50',20,24,C.text,14,'left',700);
    var bx=280,cw=8.4;T(x,'단계별 통과 (파랑 = 켬 2번 · 초록 = 끔 1번)',bx,30,C.text,13,'left',700);for(var i=0;i<50;i++){var on=i<50-kk,h=on?80:40;x.fillStyle=i<st?(on?C.info:C.gfp):'#e3e7ec';x.fillRect(bx+i*cw,140-h,cw-1.5,h)}
    T(x,'앞 단계 = 윤곽 (주문서 필요)',bx,165,C.info,13);T(x,'뒤 단계 = 다듬기 (주문서 없어도 됨)',bx+220,165,C.gfp,13);
    T(x,'50단계 · 뒤 20단계 끄기 → 2×30 + 20 = 80번 (책)',bx,215,C.text,15,'left',700);T(x,'커널: FlashAttention 3 (Hopper) · 4 (Blackwell) · FP8 GEMM 2배 FLOPS',bx,250,C.muted,12);T(x,'Torch 컴파일은 돌릴 GPU에서 (B200이면 B200에서)',bx,272,C.muted,12);stamp(x,'설명용 그림')}
  $('#gK').oninput=u;$('#gPlay').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt/3;if(t>=1){t=1;play=false}draw()}};u()};

/* ⑩ 영상 생성 */
MOD.vgen=function(s){var cache=false,r=0,play=false;function sp(){var a=.75,s2=(+$('#wS').value/10)*(cache?1/0.65:1);return 1/((1-a)+a/s2)}
  function u(){var s2=+$('#wS').value/10;$('#wSV').textContent=s2.toFixed(1)+'배';$('#wCache').setAttribute('aria-pressed',cache);kp($('#wK'),[[sp().toFixed(2)+'배','영상 전체가 빨라진 배수',sp()>=1.8?'g':'a'],['4배','어텐션을 무한히 빨리 해도 상한 (75%일 때)',''],['배치 1','GPU 8장 노드 (책)','i']]);draw()}
  function draw(){var x=ctx2($('#wC')),a=.75,s2=(+$('#wS').value/10)*(cache?1/0.65:1),S=sp();T(x,'영상 한 편의 계산 시간 (어텐션 75%, 책 70~80%)',20,22,C.text,14,'left',700);
    [['지금',1,a],['기법 뒤',1/S,a/s2]].forEach(function(q,k){var Y=46+k*56;T(x,q[0],20,Y+16,C.muted,13);x.fillStyle=C.org;x.fillRect(80,Y,320*q[2],32);x.fillStyle='#c8d0d8';x.fillRect(80+320*q[2],Y,320*(1-a),32);T(x,Math.round(q[1]*100)+'%',84+320*q[1],Y+16,C.text,13,'left',700)});
    T(x,'주황 = 어텐션 · 회색 = 나머지 (VAE 3~5% 포함)',20,170,C.muted,12);T(x,'나머지가 상한을 정해요 → VAE도 GPU에 나눠',20,195,C.amber,13,'left',700);
    var cx=575,cy=160,R=100;T(x,'링 어텐션 · GPU 8장',cx,24,C.text,14,'center',700);for(var i=0;i<8;i++){var th=i/8*Math.PI*2-Math.PI/2;RR(x,cx+Math.cos(th)*R-18,cy+Math.sin(th)*R-13,36,26,6,'#fff',C.robo);T(x,'G'+(i+1),cx+Math.cos(th)*R,cy+Math.sin(th)*R,C.robo,12,'center',700);
      var t2=(i+r)/8*Math.PI*2-Math.PI/2;x.fillStyle='hsl('+(i*45)+',60%,55%)';x.beginPath();x.arc(cx+Math.cos(t2)*(R-36),cy+Math.sin(t2)*(R-36),7,0,7);x.fill()}
    T(x,'무게는 모두 복사 · 문맥 조각은 옆으로',cx,295,C.muted,12,'center');stamp(x,'예시 · 단순 모형')}
  $('#wS').oninput=u;$('#wCache').onclick=function(){cache=!cache;u()};$('#wPlay').onclick=function(){play=!play&&!REDUCE;if(REDUCE){r=(r+1)%8;draw()}};TICK=function(dt){if(play){r+=dt*1.2;draw()}};u()};

/* ⑨ 실제 사례 */
var RIMG={};function rimg(n){if(!RIMG[n]){var im=new Image();im.src='assets/real/'+n+'.webp';RIMG[n]=im}return RIMG[n]}
MOD.real1=function(s){var t=99,play=false,STEP=1.03,LOOP=25*STEP,OUT=43.44-LOOP;
  var ST=[['① 부탁 창','주문서'],['② ComfyUI','서버'],['③ 글 이해','요청문 → 숫자'],['④ 그림 모델','25단계 반복'],['⑤ 색 되살리기','VAE'],['⑥ 저장','그림 파일']];
  function draw(){var x=ctx2($('#r1C')),tt=Math.min(t,43.44),inLoop=tt>OUT*0.6&&tt<OUT*0.6+LOOP,stepNo=Math.max(0,Math.min(25,Math.floor((tt-OUT*0.6)/STEP)+1)),stage=tt<OUT*0.25?1:tt<OUT*0.6?2:inLoop?3:tt<43.44?4:5;if(tt>=43.44)stage=5;
    ST.forEach(function(q,i){var X=14+i*116,on=i<=stage,cur=i===stage&&t<43.44;RR(x,X,20,104,62,10,cur?'#e7f5ec':on?'#fff':'#f2f4f7',cur?C.gfp:on?C.info:C.rule);T(x,q[0],X+52,44,cur?C.gfp:on?C.text:C.muted,13,'center',700);T(x,q[1],X+52,66,C.muted,11,'center');if(i<5)AR(x,X+105,51,X+114,51,C.rule)});
    var L0=20,W0=500,sc=W0/43.44;T(x,'한 장 시간 (실측 43.44초)',L0,112,C.text,14,'left',700);
    RR(x,L0,124,OUT*0.6*sc,30,6,'#d8dde4');RR(x,L0+OUT*0.6*sc,124,LOOP*sc,30,6,C.linfo);RR(x,L0+(OUT*0.6+LOOP)*sc,124,OUT*0.4*sc,30,6,'#d8dde4');
    for(var k=1;k<25;k++){var X2=L0+(OUT*0.6+k*STEP)*sc;x.strokeStyle='#fff';x.beginPath();x.moveTo(X2,124);x.lineTo(X2,154);x.stroke()}
    x.fillStyle='rgba(23,138,80,.35)';x.fillRect(L0,124,tt*sc,30);x.strokeStyle=C.eye;x.lineWidth=2;x.beginPath();x.moveTo(L0+tt*sc,118);x.lineTo(L0+tt*sc,160);x.stroke();x.lineWidth=1;
    T(x,'회색 = 반복 밖 (글 이해 · 옮겨 싣기 · VAE · 저장) 약 '+OUT.toFixed(1)+'초',L0,176,C.muted,12);T(x,'파랑 = 잡음 걷어 내기 25단계 × 1.03초 ≈ '+LOOP.toFixed(1)+'초',L0,194,C.info,12,'left',700);
    T(x,inLoop?('단계 '+stepNo+' / 25'):tt>=43.44?'완성!':'준비 중…',L0,232,inLoop?C.info:tt>=43.44?C.gfp:C.muted,26,'left',700);T(x,'경과 '+tt.toFixed(1)+'초',L0,266,C.text,16,'left',700);
    var im=rimg('full_25'),p=tt>=43.44?1:inLoop?Math.min(1,(tt-OUT*0.6)/LOOP):0;if(im.complete&&im.naturalWidth){x.save();x.globalAlpha=0.15+0.85*p;x.drawImage(im,560,100,140,207);x.restore()}x.strokeStyle=C.rule;x.strokeRect(560,100,140,207);T(x,'결과 그림',630,320,C.muted,11,'center');stamp(x,'실측 기록')}
  kp($('#r1K'),[['43.44초','한 장 전체 (실측)','g'],['1.03초 × 25','잡음 걷어 내기 반복','i'],['약 17초','반복 밖 (거의 일정)','']]);
  $('#r1Play').onclick=function(){t=0;play=!REDUCE;if(REDUCE)t=99;draw()};TICK=function(dt){if(play){t+=dt*4;if(t>=43.44){t=99;play=false}}draw()};draw()};

MOD.real2=function(s){var K=['01','05','10','15','20','25'],BIG=[28.01,5.18,2.54,1.58,0.82,0],DET=[14.05,9.95,7.13,5.35,3.44,0],ALL=[29.57,10.86,7.29,5.42,3.48,0],SEC=[4.5,9.3,13.6,18.1,24.2,28.7],t=0,play=false;
  function u(){var i=+$('#r2S').value;$('#r2SV').textContent=(+K[i])+'단계';$('#r2N').src='assets/real/noise_'+K[i]+'.webp';$('#r2G').src='assets/real/guess_'+K[i]+'.webp';
    kp($('#r2K'),[[ALL[i].toFixed(2),'완성과의 차이 (전체)',i>=4?'g':i>=1?'a':'r'],[BIG[i].toFixed(2),'큰 모양 차이','i'],[SEC[i]+'초','여기까지 걸린 시간','']]);draw(i)}
  function draw(i){var x=ctx2($('#r2C')),L0=46,R=500,Tp=20,B=250,mx=30,xs=function(j){return L0+(R-L0)*(+K[j]-1)/24},ys=function(v){return B-(B-Tp)*v/mx};
    x.strokeStyle=C.rule;for(var g=0;g<=30;g+=10){x.beginPath();x.moveTo(L0,ys(g));x.lineTo(R,ys(g));x.stroke();T(x,String(g),L0-8,ys(g),C.muted,11,'right')}
    [[BIG,C.info,'큰 모양 (구도 · 색 덩어리)'],[DET,C.amber,'세부']].forEach(function(q,k){x.strokeStyle=q[1];x.lineWidth=3;x.beginPath();q[0].forEach(function(v,j){j?x.lineTo(xs(j),ys(v)):x.moveTo(xs(j),ys(v))});x.stroke();x.lineWidth=1;q[0].forEach(function(v,j){x.fillStyle=q[1];x.beginPath();x.arc(xs(j),ys(v),j===i?7:4,0,7);x.fill()});T(x,q[2],R-4,Tp+8+k*18,q[1],12,'right',700)});
    K.forEach(function(k,j){T(x,String(+k),xs(j),B+16,j===i?C.text:C.muted,12,'center',j===i?700:400)});T(x,'멈춘 단계',R,B+34,C.muted,11,'right');T(x,'25단계 그림과의 차이',L0,10,C.muted,11);
    if(i===1){T(x,'5단계: 큰 모양 82% 줄어듦',xs(1)+40,ys(BIG[1])+34,C.info,12,'left',700)}stamp(x,'실측')}
  $('#r2S').oninput=function(){play=false;u()};$('#r2Play').onclick=function(){t=0;play=!REDUCE};TICK=function(dt){if(play){t+=dt;var i=Math.min(5,Math.floor(t/0.9));if(+$('#r2S').value!==i){$('#r2S').value=i;u()}if(t>5.6)play=false}};u()};

MOD.real3=function(s){var D=[6.95,1.39,0.75,0.67,0.70],L=['1→5','5→10','10→15','15→20','20→25'];
  var x=ctx2($('#r3C')),L0=50,B=200,bw=60,mx=7.5;T(x,'단계 사이 변화량 (한 단계당, 실측)',14,16,C.text,13,'left',700);
  D.forEach(function(v,i){var X=L0+i*72,h=(B-40)*v/mx;RR(x,X,B-h,bw,h,5,i===0?C.info:C.lgfp);T(x,v.toFixed(2),X+bw/2,B-h-10,C.text,12,'center',700);T(x,L[i],X+bw/2,B+16,C.muted,11,'center')});
  T(x,'앞: 윤곽이 크게 바뀜',L0,B+38,C.info,12,'left',700);T(x,'뒤: 조금씩 다듬기',L0+200,B+38,C.gfp,12,'left',700);stamp(x,'실측');
  $$('#r3F figure,#r3T figure').forEach(function(f){f.onclick=function(){var k=f.dataset.k;$$('#r3F figure,#r3T figure').forEach(function(g){g.classList.toggle('on',g.dataset.k===k)})}})};

MOD.real4=function(s){var N=[10,15,20,25],TM=[10.6,15.1,18.2,22.7],DF=[25.40,16.89,12.50,0],FACE=[18.62,11.29,8.81,0],sel=3;
  function u(){$$('#r4F figure').forEach(function(f,i){f.classList.toggle('on',i===sel)});kp($('#r4K'),[[TM[sel]+'초','걸린 시간',sel===3?'':'g'],[DF[sel].toFixed(2),'25단계 그림과 차이',sel===3?'g':DF[sel]>20?'r':'a']]);draw()}
  function draw(){var x=ctx2($('#r4C')),L0=60,R=400;T(x,'시간 (초)',14,16,C.text,13,'left',700);N.forEach(function(n,i){var Y=30+i*28,w=(R-L0)*TM[i]/25;RR(x,L0,Y,w,20,5,i===sel?C.info:C.linfo);T(x,n+'단계',L0-8,Y+10,i===sel?C.text:C.muted,12,'right',i===sel?700:400);T(x,TM[i]+'초',L0+w+6,Y+10,C.text,12,'left')});
    T(x,'25단계 그림과 차이 (작을수록 같음)',14,160,C.text,13,'left',700);N.forEach(function(n,i){var Y=174+i*28,w=(R-L0)*DF[i]/28;RR(x,L0,Y,Math.max(3,w),20,5,i===sel?C.amber:'#f3d9b3');T(x,n+'단계',L0-8,Y+10,i===sel?C.text:C.muted,12,'right',i===sel?700:400);T(x,DF[i].toFixed(2),L0+Math.max(3,w)+6,Y+10,C.text,12,'left')});stamp(x,'실측')}
  $$('#r4F figure').forEach(function(f,i){f.style.cursor='pointer';f.onclick=function(){sel=i;u()}});u()};

MOD.real5=function(s){var G=__GPU__,m='pw',t=1,play=false;
  var x=ctx2($('#r5A'));T(x,'한 단계 1.03초 안에서',14,18,C.text,14,'left',700);T(x,'그림 모델 6,920MB를 한 번 읽기',14,58,C.info,13,'left',700);T(x,'6,920MB ÷ 448GB/s ≈ 0.015초',14,78,C.muted,12);RR(x,14,88,Math.max(4,420*0.015/1.03),26,4,C.info);T(x,'0.015초',30,101,C.info,12,'left',700);
  T(x,'계산 (행렬 곱셈 등)',14,148,C.amber,13,'left',700);RR(x,14,158,420,26,4,C.org);T(x,'1.03초',224,171,'#fff',13,'center',700);T(x,'→ 읽기의 약 70배 → 계산 병목',14,214,C.text,15,'left',700);T(x,'교재: 그림 생성은 계산이 막힌다',14,244,C.muted,12);T(x,'→ FP8 GEMM · 어텐션 커널 · Torch 컴파일',14,264,C.muted,12);stamp(x,'실측 + 계산');
  var M={pw:[2,'전력 (W)',0,200,180,'상한 180W',C.eye],tp:[1,'온도 (°C)',40,90,null,'',C.amber],ck:[5,'SM 클럭 (MHz)',2600,2900,null,'',C.robo],vr:[3,'VRAM 사용 (MiB)',8000,16500,16384,'16GB',C.info]};
  function draw(){var x2=ctx2($('#r5B')),q=M[m],L0=60,R=540,Tp=30,B=230,n=G.length,show=play?Math.max(1,Math.floor(n*t)):n,xs=function(i){return L0+(R-L0)*i/(n-1)},ys=function(v){return B-(B-Tp)*(v-q[2])/(q[3]-q[2])};
    T(x2,q[1]+' · nvidia-smi 2초 간격 22번 (실측)',14,14,C.text,13,'left',700);x2.strokeStyle=C.rule;for(var g=0;g<=4;g++){var v=q[2]+(q[3]-q[2])*g/4;x2.beginPath();x2.moveTo(L0,ys(v));x2.lineTo(R,ys(v));x2.stroke();T(x2,String(Math.round(v)),L0-6,ys(v),C.muted,11,'right')}
    if(q[4]){x2.strokeStyle=C.eye;x2.setLineDash([5,4]);x2.beginPath();x2.moveTo(L0,ys(q[4]));x2.lineTo(R,ys(q[4]));x2.stroke();x2.setLineDash([]);T(x2,q[5],R,ys(q[4])-8,C.eye,11,'right',700)}
    x2.strokeStyle=q[6];x2.lineWidth=2.5;x2.beginPath();for(var i=0;i<show;i++){var Y=ys(G[i][q[0]]);i?x2.lineTo(xs(i),Y):x2.moveTo(xs(i),Y)}x2.stroke();x2.lineWidth=1;
    var lst=G[show-1];T(x2,lst[0]+' · '+lst[q[0]]+(m==='pw'?'W':m==='tp'?'°C':m==='ck'?'MHz':'MiB')+' · 사용률 '+lst[4]+'%',L0,B+22,C.text,12,'left',700);stamp(x2,'실측')}
  seg('[data-r5]','r5',function(v){m=v;draw()});$('#r5Play').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt/6;if(t>=1){t=1;play=false}draw()}};draw()};

MOD.real6=function(s){var B=[['글 이해 모델',8916,C.info],['KVCacheModel (역할 확인 중)',8411,C.stain],['그림 모델',6920,C.gfp],['VAE',644,C.amber]],t=9,play=false,PH=[[0,1],[2],[3]];
  function u(){var r=+$('#r6R').value;$('#r6RV').textContent=r+'장';var over=r>5;kp($('#r6K'),[['24.9GB','네 묶음 합계 (실행 기록)','a'],['16GB','작업대 (VRAM)',''],['15.4GB 안팎','실제 사용 (nvidia-smi)','i']]);
    $('#r6T').innerHTML=over?'<b class="r">참고 그림 '+r+'장</b>: 실제로 6~7장 + 큰 원본에서 16GB를 넘어 <b>600초 시간 초과</b>가 났어요. 최대 5장, 긴 변 1024px로 줄여 해결 '+'<span class="chip real">실측</span>':'참고 그림을 붙일수록 글 이해 쪽 짐이 커져요. 2.1에서 1장 → 2장이면 장당 <b>14.4초 더</b> 걸렸어요 <span class="chip real">실측</span>';draw()}
  function draw(){var x=ctx2($('#r6C')),ph=play?Math.min(2,Math.floor(t)):-1,sc=300/16384;T(x,'선반 (시스템 메모리)',20,18,C.muted,13,'left',700);T(x,'작업대 VRAM 16GB',420,18,C.text,13,'left',700);
    RR(x,420,30,280,300*16384/16384,10,'#f7f9fb',C.text);
    var yL=34,yR=326;B.forEach(function(b,i){var h=Math.max(18,b[1]*sc*0.5),onBench=ph>=0&&PH[ph].indexOf(i)>=0;if(!onBench){RR(x,20,yL,300,h,8,'#fff',b[2]);T(x,b[0]+' '+fmt(b[1])+'MB',30,yL+h/2,b[2],12,'left',700);yL+=h+8}});
    if(ph>=0){PH[ph].forEach(function(i){var b=B[i],h=b[1]*sc;RR(x,426,yR-h,268,h-4,8,b[2]);T(x,b[0],560,yR-h/2-8,'#fff',12,'center',700);T(x,fmt(b[1])+'MB',560,yR-h/2+10,'#fff',12,'center');yR-=h})}
    var used=ph>=0?PH[ph].reduce(function(a,i){return a+B[i][1]},0):0;T(x,ph>=0?['① 글 이해 단계','② 25단계 반복','③ 색 되살리기'][ph]+' · 올라온 짐 '+fmt(used)+'MB':'▶를 누르면 묶음이 차례로 작업대에 올라와요',20,312,ph>=0?C.text:C.muted,13,'left',700);
    if(ph===0&&used>16384)T(x,'※ 둘 다 한꺼번에는 안 들어가 일부는 나눠 올림 (단순화한 그림)',20,328,C.eye,11);stamp(x,'실행 기록 · 단순화')}
  $('#r6R').oninput=u;$('#r6Play').onclick=function(){t=0;play=!REDUCE;if(REDUCE)t=0;draw()};TICK=function(dt){if(play){t+=dt/1.6;if(t>=3){t=2.99;play=false}draw()}};u()};

MOD.real7=function(s){var x=ctx2($('#r7C')),R=[['VAE (12분의 1로 접기)',1.91,176128,C.gfp],['4×4 평균 (16분의 1)',7.06,132096,C.org],['8×8 평균 (64분의 1)',9.81,33024,C.eye]];
  T(x,'접었다 편 뒤 원본과의 차이 (점마다 평균, 0~255)',14,18,C.text,13,'left',700);R.forEach(function(q,i){var Y=44+i*62,w=400*q[1]/10.5;RR(x,150,Y,w,30,6,q[3]);T(x,q[0],142,Y+15,C.text,12,'right',700);T(x,q[1].toFixed(2),150+w+8,Y+15,C.text,13,'left',700);T(x,'남긴 숫자 '+fmt(q[2])+'개',150,Y+44,C.muted,11)});
  T(x,'VAE는 숫자를 더 많이 남기면서도 차이가 훨씬 작아요 — 접는 법을 배운 덕분',14,250,C.text,12);T(x,'원본 그림 숫자 2,113,536개 → 176,128개',14,272,C.muted,12);stamp(x,'실측');
  kp($('#r7K'),[['12분의 1','접은 크기','i'],['1.91','평균 차이','g'],['38.3dB','PSNR (클수록 같음)','']]);
  $('#r7S').oninput=function(){$('#r7Top').style.width=(+this.value/100*280)+'px'}};

MOD.real8=function(s){var v='race',t=1,play=false,CNT=[['같은 인물 여러 번',24],['몸이 잘려 떠 있음',9],['소품 · 기호 빠짐',7],['얼굴색 이상',2],['색 견본까지 베낌',2],['위 문제 없음',83]];
  var NOTE={m1_1a:'쌍 1: 2511은 픽셀 계단 테두리, 2.1은 깨끗하지만 같은 인물이 두 번 나왔어요.',d1_1a:'쌍 2: 참고 설정 시트를 붙였더니 2.1이 시트처럼 두 번 그렸어요.',m2_1a:'쌍 3: 2.1은 선이 깨끗하지만 자세와 소품이 지시와 조금 달라졌어요.',m5_1a:'쌍 4: 둘 다 무난 — 이런 쌍은 사람 눈으로 골라야 해요.'};
  function pair(k){$('#r8A').src='assets/real/p2511_'+k+'.webp';$('#r8B').src='assets/real/p21_'+k+'.webp';$('#r8T').textContent=NOTE[k]}
  function draw(){var x=ctx2($('#r8C'));if(v==='race'){var L0=130,R=480,mx=50,p=play?t:1;T(x,'장당 시간 달리기 (실측 평균, 124장씩)',14,18,C.text,13,'left',700);
      [['2511 · 4단계',47.5,C.amber],['2.1 · 25단계',45.2,C.info]].forEach(function(q,i){var Y=50+i*70,cur=Math.min(q[1],p*50),w=(R-L0)*cur/mx;RR(x,L0,Y,R-L0,34,8,'#f2f4f7');RR(x,L0,Y,w,34,8,q[2]);T(x,q[0],L0-8,Y+17,C.text,13,'right',700);T(x,cur.toFixed(1)+'초',L0+w+6>R-40?R-44:L0+w+6,Y+17,C.text,13,'left',700)});
      T(x,'단계는 6배 넘게 많은데 시간은 비슷 — 한 단계의 무게가 달라요',14,212,C.text,13,'left',700);T(x,'(2511은 빠른 4단계 LoRA, 2.1은 압축 int8 모델)',14,234,C.muted,12);T(x,'124장 전체: 2511 98분 · 2.1 93분',14,262,C.muted,12)}
    else{T(x,'2.1의 문제 유형 (124쌍을 눈으로 셈)',14,18,C.text,13,'left',700);CNT.forEach(function(q,i){var Y=36+i*40,w=300*q[1]/83;RR(x,170,Y,w,26,6,i===5?C.gfp:C.org);T(x,q[0],162,Y+13,C.text,12,'right',700);T(x,q[1]+'쌍',170+w+6,Y+13,C.text,12,'left',700)});T(x,'색 견본 2쌍은 "여러 번"에도 함께 셈',14,288,C.muted,11)}
    stamp(x,'실측')}
  seg('[data-r8]','r8',function(k){pair(k)});seg('[data-r8v]','r8v',function(k){v=k;draw()});$('#r8S').oninput=function(){$('#r8Top').style.width=(+this.value/100*300)+'px'};
  $('#r8Play').onclick=function(){v='race';press($$('[data-r8v]'),$$('[data-r8v]')[0]);t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt/2.5;if(t>=1){t=1;play=false}draw()}};pair('m1_1a');draw()};

/* 어느 라인? */
MOD.place=function(s){var D=__LINES__,H=['원형','막히는 곳','눈금','먼저 돌릴 다이얼','배치','GPU 배치','엔진'],cur='vlm';
  function draw(){var x=ctx2($('#pC')),d=D[cur];T(x,d[0],20,24,C.gfp,20,'left',700);for(var i=1;i<8;i++){var Y=44+(i-1)*40;RR(x,20,Y,680,34,8,i%2?'#f4f6f9':'#fff',C.rule);T(x,H[i-1],34,Y+17,C.muted,13,'left',700);T(x,d[i],200,Y+17,C.text,15)}stamp(x,'교재 간추림')}
  seg('[data-p]','p',function(v){cur=v;draw()});draw()};

/* ===== 교재 세부 절 보강 ===== */
MOD.modtab=function(s){var rows=$$('#mT tr[data-g]');function u(g){rows.forEach(function(r){var on=g==='all'||r.dataset.g===g;r.classList.toggle('dim',!on);r.classList.toggle('hl',on&&g!=='all')});
  var n={ar:0,dn:0,x:0};rows.forEach(function(r){n[r.dataset.g]++});kp($('#mK'),[[n.ar+'종','토큰 이어 쓰기 (자기회귀)','i'],[n.dn+'종','판 여러 번 닦기 (디노이징)','a'],[n.x+'종','교재가 원형을 밝히지 않음','']])}
  seg('[data-mt]','mt',u);u('all')};

MOD.vlm2=function(s){var on={},lo=false,Q=40,Q2=30;
  function c(){var n=+$('#v2N').value,per=lo?250:1000,tk=n*per+Q,kv=tk*0.78*(on.kvq?0.5:1)/1024;return {n:n,per:per,tk:tk,kv:kv,re:on.pc?Q2:tk+Q2}}
  function u(){var d=c();$('#v2NV').textContent=d.n+'장';$('#v2Lo').setAttribute('aria-pressed',lo);kp($('#v2K'),[[fmt(d.tk)+'개','입력 토큰 (질문 '+Q+'개 포함)',d.tk>4000?'r':d.tk>1500?'a':'g'],[fmt(d.kv,2)+'GiB','KV 캐시 (LLaVA-13B 기준)',d.kv>3?'r':''],[fmt(d.re)+'개','두 번째 질문에 다시 읽을 토큰',on.pc?'g':'a']]);draw()}
  function draw(){var d=c(),x=ctx2($('#v2C')),L0=150,W=540,mx=8040;T(x,'프리필: 그림이 조각 → 그림 토큰이 되어 질문과 함께 들어가요',20,20,C.text,14,'left',700);
    T(x,'입력 토큰',L0-10,58,C.muted,13,'right',700);var wI=W*(d.n*d.per)/mx,wQ=Math.max(4,W*Q/mx);for(var i=0;i<d.n;i++){RR(x,L0+i*wI/d.n,44,wI/d.n-2,28,4,C.linfo,C.info)}RR(x,L0+wI,44,wQ,28,4,C.lgfp,C.gfp);T(x,'그림 '+d.n+'장 × '+fmt(d.per),L0+4,86,C.info,12);T(x,'질문',L0+wI+wQ+6,58,C.gfp,12,'left',700);
    T(x,'KV 캐시',L0-10,124,C.muted,13,'right',700);RR(x,L0,110,W,28,6,'#f2f4f7');RR(x,L0,110,W*Math.min(1,d.kv/6.2),28,6,on.kvq?C.robo:C.org);T(x,fmt(d.kv,2)+'GiB'+(on.kvq?' (8비트로 반)':''),L0+W*Math.min(1,d.kv/6.2)+6>L0+W-90?L0+W-90:L0+W*Math.min(1,d.kv/6.2)+6,124,C.text,12,'left',700);
    T(x,'두 번째 질문',L0-10,170,C.muted,13,'right',700);RR(x,L0,156,W,28,6,'#f2f4f7');RR(x,L0,156,Math.max(4,W*d.re/mx),28,6,on.pc?C.gfp:C.amber);T(x,on.pc?'같은 그림은 캐시에서 → 새 질문만':'그림까지 처음부터 다시 읽기',L0+Math.max(4,W*d.re/mx)+6>L0+W-200?L0+8:L0+Math.max(4,W*d.re/mx)+6,170,on.pc?C.gfp:'#fff',12,'left',700);
    var L=[['kvq','KV 양자화','긴 문맥의 메모리 · 통로 부담을 줄여요'],['pc','접두사 캐싱','같은 그림으로 여러 번 물을 때 다시 안 읽어요'],['spec','추측 디코딩 (EAGLE)','디코드는 LLM과 같아 그대로 빨라져요'],['tp','텐서 병렬','GPU를 묶어 빠르게 + 메모리를 더 써요'],['dis','프리필 분리','긴 입력 읽기를 전담 일꾼에게 맡겨요']];
    L.forEach(function(q,i){var Y=208+i*20,o=!!on[q[0]];T(x,(o?'✓ ':'· ')+q[1],20,Y,o?C.gfp:C.muted,13,'left',o?700:400);T(x,q[2],200,Y,o?C.text:C.muted,12)});stamp(x,'토큰 수 책 · KV 일반 계산')}
  $$('[data-v2]').forEach(function(b){b.onclick=function(){var k=b.dataset.v2;on[k]=!on[k];b.setAttribute('aria-pressed',!!on[k]);u()}});$('#v2N').oninput=u;$('#v2Lo').onclick=function(){lo=!lo;u()};u()};

MOD.omni=function(s){var ST=[['PDF에서 글 뽑기',60],['OCR 글자 읽기',30],['소리 받아 적기',20],['VLM 대답',25]],W=[1,1,1,1],mode='pipe',t=0;
  function cap(i){return ST[i][1]*W[i]}function thr(){return mode==='omni'?18:Math.min.apply(null,ST.map(function(q,i){return cap(i)}))}function slow(){var m=1e9,k=0;ST.forEach(function(q,i){if(cap(i)<m){m=cap(i);k=i}});return k}
  function u(){var k=slow();kp($('#oK'),mode==='omni'?[['18건/분','처리량 (예시)','a'],['한 덩어리','늘릴 때 통째로',''],['낮음','글자 읽기 정확도 (전용 OCR 대비)','r']]:[[thr()+'건/분','줄 전체 처리량 (예시)','g'],[ST[k][0],'가장 느린 단계 = 줄의 속도','r'],[W.reduce(function(a,b){return a+b})+'명','일꾼 합계','']]);$$('[data-om]').forEach(function(b){b.disabled=mode==='omni'})}
  function draw(){var x=ctx2($('#oC')),k=slow();if(mode==='omni'){T(x,'옴니 모델 한 덩어리: 글 · 그림 · 소리를 모두 받아 한 번에',20,22,C.text,14,'left',700);RR(x,200,70,320,150,18,'#fff',C.stain);T(x,'옴니 모델',360,120,C.stain,22,'center',700);T(x,'PDF · 그림 · 소리 → 대답',360,152,C.muted,13,'center');T(x,'한 부분만 늘릴 수 없어요',360,182,C.eye,13,'center',700);
      for(var j=0;j<6;j++){var X=40+((t*60+j*60)%160);x.fillStyle=C.stain;x.beginPath();x.arc(X,145,6,0,7);x.fill()}}
    else{T(x,'전문 모델 줄: 단계마다 따로 빠르게, 따로 늘리기',20,22,C.text,14,'left',700);ST.forEach(function(q,i){var X=20+i*176,bad=i===k;RR(x,X,60,150,110,12,'#fff',bad?C.eye:C.info);T(x,q[0],X+75,80,bad?C.eye:C.info,13,'center',700);
        for(var w=0;w<W[i];w++){x.fillStyle=bad?C.eye:C.gfp;x.beginPath();x.arc(X+20+w*28,112,9,0,7);x.fill()}T(x,'처리 '+cap(i)+'건/분',X+75,148,C.text,12,'center',700);if(i<3)AR(x,X+152,115,X+174,115,C.rule);
        var qn=Math.max(0,Math.round((i===0?thr()*1.6:cap(i-1))-cap(i))/8);for(var m=0;m<Math.min(6,qn);m++){RR(x,X+10+m*22,182,16,16,3,C.org)}if(qn>0)T(x,'쌓임',X+10,212,C.amber,11)});
      var tp=thr();for(var j2=0;j2<10;j2++){var X2=20+((t*tp*2+j2*70)%700);x.fillStyle=C.gfp;x.beginPath();x.arc(X2,250,6,0,7);x.fill()}T(x,'나가는 대답 '+tp+'건/분 — 가장 느린 단계와 같아요',20,282,C.gfp,13,'left',700)}stamp(x,'예시값')}
  seg('[data-ov]','ov',function(v){mode=v;u();draw()});$$('[data-om]').forEach(function(b){b.onclick=function(){var i=+b.dataset.om;W[i]=Math.min(4,W[i]+1);u();draw()}});$('#oR').onclick=function(){W=[1,1,1,1];u();draw()};
  u();TICK=function(dt){if(!REDUCE)t+=dt;draw()};draw()};

MOD.emb2=function(s){var D=[64,128,256,512,768,1024,1536,2048,3072,4096],cmp=false;
  function u(){var d=D[+$('#e2D').value],n=+$('#e2N').value*1e6,gb=n*d*4/1e9;$('#e2DV').textContent=fmt(d);$('#e2NV').textContent=$('#e2N').value+'백만 개';$('#e2X').setAttribute('aria-pressed',cmp);
    kp($('#e2K'),[[fmt(gb,gb<10?1:0)+'GB','저장 공간 (문서 × 차원 × 4바이트)',gb>200?'r':gb>40?'a':'g'],['거의 그대로','모델이 좌표를 만드는 시간 (책)','i'],['× '+fmt(d/768,2),'검색 · 유사도 계산 (768 대비)',d>1536?'a':'']]);draw()}
  function draw(){var d=D[+$('#e2D').value],x=ctx2($('#e2C')),L0=20,W=680,sc=W/4096;T(x,'좌표 하나 = 숫자 '+fmt(d)+'개 · 마트료시카는 앞부분만 잘라도 뜻이 많이 남아요',20,20,C.text,14,'left',700);
    [4096,1024,256,64].forEach(function(n,k){RR(x,L0,44+k*6,n*sc,46-k*12,6,['#eef2f8','#dfe8f7',C.linfo,'#9db9f2'][k],C.rule)});RR(x,L0,44,d*sc,46,6,'rgba(23,138,80,.18)',C.gfp);T(x,'지금 쓰는 길이 '+fmt(d),L0+d*sc+6>L0+W-130?L0+W-130:L0+d*sc+6,67,C.gfp,13,'left',700);
    [64,256,1024,4096].forEach(function(n){T(x,fmt(n),L0+n*sc,106,C.muted,11,n===4096?'right':'center')});
    if(!cmp){var cx=200,cy=205;T(x,'같은 모델 안: 비슷한 뜻 = 가까운 방향',20,140,C.text,13,'left',700);[[30,C.gfp,'카페'],[42,C.gfp,'커피숍'],[150,C.eye,'망치']].forEach(function(q){var a=-q[0]*Math.PI/180;AR(x,cx,cy+40,cx+Math.cos(a)*110,cy+40+Math.sin(a)*110,q[1]);T(x,q[2],cx+Math.cos(a)*124,cy+40+Math.sin(a)*124,q[1],13,'center',700)});T(x,'차원은 모델 추론 시간엔 거의 영향 없음 (책)',380,200,C.info,13,'left',700);T(x,'저장 · 검색 · 유사도 계산 시간에 영향 (책)',380,226,C.amber,13,'left',700)}
    else{T(x,'모델 A 좌표 vs 모델 B 좌표 — 길이가 같아도 뜻 공간이 달라요',20,140,C.text,13,'left',700);var cx2=180,cy2=245;AR(x,cx2,cy2,cx2+120,cy2-70,C.info);T(x,'A의 "카페"',cx2+140,cy2-80,C.info,13,'left',700);AR(x,cx2,cy2,cx2-40,cy2-110,C.stain);T(x,'B의 "카페"',cx2-40,cy2-124,C.stain,13,'center',700);RR(x,380,170,320,80,10,'#fdecea',C.eye);T(x,'코사인을 재도 뜻이 없어요',540,198,C.eye,15,'center',700);T(x,'모델을 바꾸면 문서를 다시 임베딩 (책)',540,224,C.eye,12,'center')}
    stamp(x,'저장 공간 일반 계산')}
  $('#e2D').oninput=u;$('#e2N').oninput=u;$('#e2X').onclick=function(){cmp=!cmp;u()};u()};

MOD.embsrv=function(s){var fp8=false,t=10,play=false,PER=600;
  function cp(){return +$('#q2G').value*PER*(fp8?1.4:1)}function qAt(tt){var inR=+$('#q2I').value;return Math.max(0,(inR-cp())*tt)}
  function u(){var inR=+$('#q2I').value,c=cp(),q10=qAt(10);$('#q2IV').textContent=fmt(inR);$('#q2GV').textContent=$('#q2G').value+'장';$('#q2F').setAttribute('aria-pressed',fp8);
    kp($('#q2K'),[[fmt(c)+'/초','처리 능력 (예시: GPU당 600'+(fp8?' × FP8 1.4':'')+')',c>=inR?'g':'r'],[fmt(q10)+'개','10초 뒤 줄에서 기다리는 요청',q10>0?'r':'g'],[q10>0?fmt(q10/c,1)+'초':'없음','마지막 요청이 더 기다리는 시간',q10>0?'a':'g']]);draw()}
  function draw(){var x=ctx2($('#q2C')),inR=+$('#q2I').value,c=cp(),g=+$('#q2G').value,p=play?t:10,L0=60,R=700,B=270,Tp=150,mx=Math.max(2000,qAt(10)*1.1);
    T(x,'요청 → 줄 세우기(큐) → GPU 복제본 '+g+'장 (각자 같은 모델 · 따로 일함)',20,20,C.text,14,'left',700);
    var n=Math.min(40,Math.round(qAt(p)/200));for(var i=0;i<n;i++){RR(x,20+(i%20)*14,40+Math.floor(i/20)*16,11,12,2,C.org)}T(x,n?'줄에서 기다리는 묶음':'줄이 비어 있어요',20,84+(n>20?16:0),n?C.amber:C.gfp,12,'left',700);
    for(var k=0;k<g;k++){var X=320+k*48;RR(x,X,36,40,52,8,'#fff',C.robo);T(x,'G'+(k+1),X+20,62,C.robo,12,'center',700)}
    T(x,'대기열 길이',L0-8,Tp-10,C.muted,11,'right');x.strokeStyle=C.rule;x.beginPath();x.moveTo(L0,B);x.lineTo(R,B);x.moveTo(L0,Tp);x.lineTo(L0,B);x.stroke();
    x.strokeStyle=c>=inR?C.gfp:C.eye;x.lineWidth=2.5;x.beginPath();for(var j=0;j<=100;j++){var tt=p*j/100,X2=L0+(R-L0)*tt/10,Y=B-(B-Tp)*qAt(tt)/mx;j?x.lineTo(X2,Y):x.moveTo(X2,Y)}x.stroke();x.lineWidth=1;
    T(x,'0초',L0,B+14,C.muted,11,'center');T(x,'10초',R,B+14,C.muted,11,'center');T(x,c>=inR?'처리 능력이 넉넉 — 줄이 쌓이지 않아요':'들어오는 양 > 처리 능력 → 줄이 계속 길어져요. GPU를 늘리거나 큐로 버티기',L0+10,Tp-10,c>=inR?C.gfp:C.eye,13,'left',700);stamp(x,'예시값')}
  ['q2I','q2G'].forEach(function(id){$('#'+id).oninput=u});$('#q2F').onclick=function(){fp8=!fp8;u()};$('#q2P').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt*3;if(t>=10){t=10;play=false}draw()}};u()};

MOD.whisper=function(s){var t=9,play=false,TX=['안녕','하세요',',','오늘','회의를','시작','합니다'];
  function u(){var m=+$('#awM').value;$('#awMV').textContent=m+'조각';kp($('#awK'),[['15.5억','가장 큰 Whisper 파라미터 (책)','i'],[m+'개','H100 한 장에서 동시에 도는 Whisper',m>=7?'g':''],['30초','한 번에 받는 소리 길이 (책)','']]);draw()}
  function draw(){var x=ctx2($('#aw')),p=play?t:9,m=+$('#awM').value;T(x,'소리 → 로그 멜 그림 → 인코더 → 디코더가 글을 한 토큰씩',20,20,C.text,14,'left',700);
    for(var k=0;k<60;k++){var h=4+26*Math.abs(Math.sin(k*.6)*Math.cos(k*.17));x.fillStyle=p>0.3?C.robo:'#c8d0d8';x.fillRect(20+k*2.2,70-h/2,1.6,h)}T(x,'소리',20,98,C.muted,11);
    if(p>0.8){for(var a=0;a<14;a++)for(var b=0;b<8;b++){var v=Math.abs(Math.sin(a*.7+b*1.3)*Math.cos(a*.3-b*.5));x.fillStyle='hsl('+(260-v*200)+',70%,'+(35+v*35)+'%)';x.fillRect(170+a*7,42+b*7,7,7)}T(x,'로그 멜 그림',170,108,C.muted,11)}
    AR(x,272,70,292,70,C.rule);RR(x,296,44,90,52,10,p>1.4?'#e7f5ec':'#f2f4f7',C.gfp);T(x,'인코더',341,70,C.gfp,14,'center',700);AR(x,388,70,408,70,C.rule);RR(x,412,44,90,52,10,p>2?'#eef4ff':'#f2f4f7',C.info);T(x,'디코더',457,70,C.info,14,'center',700);
    var nt=clamp(Math.floor((p-2)/0.5),0,TX.length);for(var i=0;i<nt;i++){RR(x,520+i*28-(i>3?112:0),40+(i>3?30:0),26,24,4,C.linfo,C.info)}T(x,TX.slice(0,nt).join(' ').replace(' ,',','),520,110,C.info,13,'left',700);
    T(x,'시간 나눔',20,148,C.muted,12,'left',700);RR(x,20,158,680,22,5,'#f2f4f7');x.fillStyle=C.gfp;x.fillRect(20,158,60,22);x.fillStyle=C.info;x.fillRect(80,158,620,22);T(x,'인코더',50,169,'#fff',11,'center',700);T(x,'디코더 — 시간 대부분 (책) → TensorRT-LLM · 진행 중 배치',390,169,'#fff',12,'center',700);
    T(x,'H100 한 장을 MIG '+m+'조각으로',20,214,C.text,13,'left',700);var w=680/m;for(var j=0;j<m;j++){RR(x,20+j*w+2,226,w-4,56,8,'#fff',C.robo);T(x,'Whisper',20+j*w+w/2,246,C.robo,m>5?11:13,'center',700);T(x,'조각 '+(j+1),20+j*w+w/2,266,C.muted,11,'center')}stamp(x,'시간 나눔 비율은 예시')}
  $('#awM').oninput=u;$('#awP').onclick=function(){t=0;play=!REDUCE;draw()};TICK=function(dt){if(play){t+=dt*1.4;if(t>=6){t=9;play=false}draw()}};u()};

MOD.halluc=function(s){var CH=[['오늘은 추론 엔지니어링 6장을 함께 읽어 보겠습니다 먼저 그림을 읽는 모델부터 볼게요',6],['그림 한 장은 토큰 약 천 개가 됩니다 질문보다 훨씬 길지요',5.5],['네'+' 감사합니다'.repeat(15),3,'네 감사합니다',['네','감사합니다']],['다음은 임베딩입니다 뜻을 숫자 좌표로 바꾸는 모델이에요',3.5],['그래서'+' 영상은'.repeat(12)+' 어텐션이 무거워요',4,'그래서 영상은 어텐션이 무거워요',['그래서 영상은','어텐션이 무거워요']],['마지막으로 오늘 내용을 한 장으로 정리해 보겠습니다',3.5]],ST=CH.map(function(){return 'raw'});
  function m(txt,dur){var w=txt.trim().split(/\s+/),u={};w.forEach(function(z){u[z]=1});return {n:w.length,r:w.length/Object.keys(u).length,wpm:w.length/dur*60}}
  function bad(q){return q.r>2.4||q.wpm>250}
  function u(){var rows='',sus=0,fix=0;CH.forEach(function(c,i){var st=ST[i],parts=st==='split'?c[3].map(function(z){return [z,c[1]/2]}):[[st==='temp'?c[2]:c[0],c[1]]];
      parts.forEach(function(pp,j){var q=m(pp[0],pp[1]),b=bad(q);if(b)sus++;rows+='<tr'+(b?' class="bad"':st!=='raw'?' class="fixd"':'')+'><td>'+(i+1)+(parts.length>1?'-'+(j+1):'')+'</td><td>'+pp[0].replace(/(감사합니다 ){3,}/,'감사합니다 감사합니다 … ').replace(/(영상은 ){3,}/,'영상은 영상은 … ')+'</td><td>'+q.r.toFixed(2)+'</td><td>'+Math.round(q.wpm)+'</td><td>'+(b?'<b class="r">의심</b>':st!=='raw'?'<b class="g">고침 · '+(st==='temp'?'온도↑':'잘게')+'</b>':'정상')+'</td></tr>'})
      if(st!=='raw')fix++});
    $('#hT').innerHTML='<table class="tb small"><tr><th>조각</th><th>받아 적은 글 (예시)</th><th>압축률</th><th>분당 낱말</th><th>판정</th></tr>'+rows+'</table><p class="tiny" style="margin:6px 0 0">압축률 = 전체 낱말 ÷ 서로 다른 낱말 (간단히 본 값) · 기준 2.4 / 분당 250 넘으면 의심 — 예시값</p>';
    kp($('#hK'),[[sus+'개','의심 조각',sus?'r':'g'],[fix+'개','다시 돌려 고친 조각',fix?'g':'']])}
  $$('[data-hf]').forEach(function(b){b.onclick=function(){CH.forEach(function(c,i){if(c[2]&&ST[i]==='raw')ST[i]=b.dataset.hf});u()}});$('#hR').onclick=function(){ST=CH.map(function(){return 'raw'});u()};u()};

MOD.diar=function(s){var t=4,play=false,SEG=[[0,1.6,0],[1.7,2.9,1],[3.0,3.6,0],[3.7,5.4,2],[5.5,6.3,1],[6.4,7.8,0],[7.9,8.8,2],[8.9,10,1]],CEN=[[470,90],[620,120],[540,210]],COL=[C.info,C.stain,C.amber],NM=['A','B','C'],r=rng(11),JIT=SEG.map(function(){return [(r()-.5)*50,(r()-.5)*40]});
  var LB=['① 소리 전체','② 말 구간 나누기','③ 구간마다 목소리 좌표','④ 가까운 것끼리 묶기','⑤ 화자 붙이기'];
  function u(){var k=Math.floor(play?t:+$('#dzS').value);$('#dzSV').textContent=LB[Math.min(4,k)];kp($('#dzK'),[['3명','찾아낸 화자 (예시)','i'],['2배 이상','받아 적기 대비 걸리는 시간 (책)','r'],['pyannote','고전 ML 줄 · Torch 컴파일 (책)','']])}
  function draw(){var k=play?t:+$('#dzS').value,x=ctx2($('#dzC')),L0=20,W=380,sc=W/10;T(x,LB[Math.min(4,Math.floor(k))],20,20,C.text,15,'left',700);
    for(var i=0;i<150;i++){var tt=i/15,sg=SEG.filter(function(g){return tt>=g[0]&&tt<=g[1]})[0],h=sg?6+22*Math.abs(Math.sin(i*(.5+sg[2]*.3))):2;x.fillStyle=k>=4&&sg?COL[sg[2]]:k>=1&&sg?'#7a8696':'#c8d0d8';x.fillRect(L0+tt*sc,70-h/2,2,h)}
    if(k>=1)SEG.forEach(function(g,i){RR(x,L0+g[0]*sc,96,(g[1]-g[0])*sc-2,16,4,k>=4?COL[g[2]]:'#dfe3e8');if(k>=4)T(x,NM[g[2]],L0+(g[0]+g[1])/2*sc,104,'#fff',11,'center',700)});
    T(x,'시간 →',L0+W,124,C.muted,11,'right');
    RR(x,430,40,270,220,10,'#fff',C.rule);T(x,'목소리 좌표 (임베딩)',565,54,C.muted,12,'center',700);
    if(k>=2){var q=clamp(k-2,0,1);SEG.forEach(function(g,i){var c=CEN[g[2]],X=c[0]+JIT[i][0],Y=c[1]+JIT[i][1];x.fillStyle=k>=3?COL[g[2]]:'#7a8696';x.globalAlpha=k>=2.0?Math.max(.3,q):1;x.beginPath();x.arc(X,Y,8,0,7);x.fill();x.globalAlpha=1;
      if(k<3){x.strokeStyle=C.rule;x.setLineDash([2,3]);x.beginPath();x.moveTo(L0+(g[0]+g[1])/2*sc,112);x.lineTo(X,Y);x.stroke();x.setLineDash([])}})}
    if(k>=3)CEN.forEach(function(c,j){x.strokeStyle=COL[j];x.lineWidth=2;x.beginPath();x.arc(c[0],c[1],40,0,7);x.stroke();x.lineWidth=1;T(x,'화자 '+NM[j],c[0],c[1]-50,COL[j],12,'center',700)});
    T(x,'걸리는 시간',20,170,C.muted,12,'left',700);RR(x,20,182,130,22,5,C.robo);T(x,'받아 적기 1',85,193,'#fff',12,'center',700);RR(x,20,212,280,22,5,C.eye);T(x,'화자 분리 2 이상 (최적화해도)',160,223,'#fff',12,'center',700);T(x,'구간 나누기 · 임베딩 · 묶기 — 모델 셋을 각각 빠르게 + 줄 전체를 잘 잇기 (책)',20,290,C.muted,12);stamp(x,'소리 · 점 위치는 예시')}
  $('#dzS').oninput=function(){play=false;u();draw()};$('#dzP').onclick=function(){t=0;play=!REDUCE;if(REDUCE){$('#dzS').value=4}u();draw()};TICK=function(dt){if(play){t+=dt*.8;if(t>=4){t=4;play=false;$('#dzS').value=4}u();draw()}};u();draw()};

MOD.tts2=function(s){var t=0,GAP=1000/85;
  function c(){var w=+$('#t2W').value,n=+$('#t2S').value,b=Math.max(1,Math.round(n*w/GAP)),dec=3+0.35*b;return {w:w,n:n,b:b,dec:dec,add:w/2+dec}}
  function u(){var d=c();$('#t2WV').textContent=d.w+'ms';$('#t2SV').textContent=d.n+'개';kp($('#t2K'),[['약 '+d.b+'개','디코더가 한 번에 묶는 토큰 (예시)',d.b>=8?'g':'a'],['+'+fmt(d.add,1)+'ms','첫 소리에 더해지는 평균 지연 (예시)',d.add<=20?'g':d.add<=40?'a':'r'],[d.n+'개','배치 크기 = 열어 둘 WebSocket 수 (책)','i']]);}
  function draw(){var d=c(),x=ctx2($('#t2C'));T(x,'낱말 사전 = 원래 글 토큰 + 새로 붙인 소리 토큰 수만 개 (책)',20,20,C.text,14,'left',700);RR(x,20,34,300,22,5,C.linfo);T(x,'글 토큰',170,45,C.info,12,'center',700);RR(x,322,34,380,22,5,'rgba(162,63,176,.25)');T(x,'소리 토큰 (수만 개)',512,45,C.stain,12,'center',700);
    RR(x,20,80,150,70,12,'#fff',C.info);T(x,'LLM (Orpheus)',95,104,C.info,13,'center',700);T(x,'소리 토큰을 이어 씀',95,126,C.muted,11,'center');
    var win=d.w,L=190,R=520,ph=(t*1000)%Math.max(win,1)/Math.max(win,1);for(var i=0;i<Math.min(d.n,24);i++){var X=L+((t*90+i*37)%(R-L-40));RR(x,X,82+(i%6)*11,12,9,2,C.stain)}
    RR(x,530,74,170,82,12,'#fff',C.stain);T(x,'오디오 디코더 (SNAC)',615,96,C.stain,13,'center',700);T(x,'기다림 '+d.w+'ms 뒤 한 번에',615,118,C.muted,11,'center');RR(x,550,132,130,10,4,'#f2f4f7');RR(x,550,132,130*(REDUCE?1:ph),10,4,C.stain);
    for(var k=0;k<90;k++){var h=4+18*Math.abs(Math.sin(k*.45+t*4)*Math.sin(k*.07));x.fillStyle=C.stain;x.fillRect(530+k*1.9,190-h/2,1.2,h)}T(x,'파형 → 스피커',615,214,C.muted,11,'center');
    T(x,'진행 중 배치는 디코더에선 안 돼요 → 아주 잠깐 기다렸다 모인 것끼리 (동적 배치 · 예: 15ms, 책)',20,250,C.text,13,'left',700);T(x,'짧게 기다리면 첫 소리가 빠르지만 한 번에 적게 묶고, 길게 기다리면 반대예요',20,276,C.muted,12);T(x,'디코더는 PyTorch로 짜서 그 GPU에 맞게 컴파일 (책)',20,300,C.muted,12);stamp(x,'디코더 시간 예시')}
  ['t2W','t2S'].forEach(function(id){$('#'+id).oninput=u});u();TICK=function(dt){t+=dt;draw()};draw()};

MOD.img0=function(s){var m='img',t=0;
  function draw(){var x=ctx2($('#i0C'));if(m==='llm'){T(x,'LLM 공장: 큰 디코더 하나가 토큰을 하나씩 이어 씀',20,20,C.text,14,'left',700);RR(x,260,46,200,190,14,'#fff',C.info);for(var i=0;i<8;i++)RR(x,275,58+i*21,170,16,4,C.linfo);T(x,'디코더 층 (같은 모양 반복)',360,248,C.info,12,'center',700);
      var nt=Math.floor(t*3)%12;for(var j=0;j<nt;j++)RR(x,480+(j%6)*34,90+Math.floor(j/6)*30,28,22,4,C.lgfp,C.gfp);T(x,'토큰 하나 → 다시 넣기',560,160,C.gfp,12,'center',700);AR(x,560,170,470,200,C.gfp);T(x,'막히는 곳: 무게를 읽는 통로 (디코드)',20,290,C.info,14,'left',700)}
    else{T(x,'그림 공장: 작은 부품 셋이 잠재 공간에서 함께 (우리 서버 실측 크기)',20,20,C.text,14,'left',700);var P=[['글 이해 모델',8916,C.info,'주문서 → 숫자'],['디노이저 (그림 모델)',6920,C.gfp,'잠재 판을 25번 닦기'],['VAE',644,C.amber,'작은 판 → 그림']];
      P.forEach(function(q,i){var X=20+i*236,h=56+q[1]/9000*84;RR(x,X,180-h,200,h,12,'#fff',q[2]);T(x,q[0],X+100,180-h+20,q[2],13,'center',700);T(x,fmt(q[1])+'MB',X+100,180-h+40,C.text,12,'center',700);T(x,q[3],X+100,198,C.muted,12,'center');if(i<2)AR(x,X+204,120,X+232,120,C.rule)});
      var ph=(t*0.8)%1,sz=10;for(var a=0;a<6;a++)for(var b=0;b<6;b++){var v=(Math.sin(a*1.7+b*2.3+t*2)+1)/2*(1-ph)+((a+b)%5)/5*ph;x.fillStyle='hsl('+(150-v*80)+',45%,'+(40+v*30)+'%)';x.fillRect(300+a*sz,220+b*sz,sz-1,sz-1)}T(x,'잠재 판 (작게 접힌 숫자)',370,240,C.gfp,12,'left',700);T(x,'막히는 곳: 계산 (반복할 때마다 판 전체)',20,295,C.amber,14,'left',700)}
    stamp(x,m==='img'?'크기는 실측':'설명용')}
  seg('[data-i0]','i0',function(v){m=v;draw()});TICK=function(dt){if(!REDUCE)t+=dt;draw()};draw()};

MOD.kern=function(s){var on={},lib='pt',t=1,from=null,to=null;var LIB={sgl:'<b>SGLang Diffusion</b>: 인기 그림 · 영상 구조에 맞춘 빠른 엔진. 지금 바로 잘 돌리고 싶을 때 (책)',trt:'<b>TensorRT</b>: NVIDIA 자체 커널로 만든 완성품. 속은 못 보지만 품질이 좋다 (책)',pt:'<b>PyTorch</b>: 커널을 직접 고르고 합쳐 가장 깊게 손댈 수 있다 — 아래 단추가 이 길 (책)'};
  function parts(){var a=40*(on.fa?0.75:1),g=40*(on.fp8?0.55:1),sm=20*(on.fuse?0.5:1)*(on.comp?0.8:1);return [a,g,sm]}
  function u(){var p=parts(),tot=p[0]+p[1]+p[2];kp($('#knK'),[[Math.round(tot)+'%','한 장 시간 (diffusers 예제 = 100%, 예시)',tot<70?'g':tot<90?'a':''],[on.comp?'몇 분':'없음','처음 준비 시간 (컴파일 · 저장해 재사용, 책)',on.comp?'a':''],[on.fp8?'2배':'1배','GEMM이 쓰는 Tensor Core FLOPS (책)',on.fp8?'g':'']]);$('#knT').innerHTML=LIB[lib]+(on.comp?'<br>컴파일은 <b>돌릴 GPU에서</b> — B200에서 돌릴 거면 B200에서 (책)':'');from=to||p;to=p;t=0}
  function draw(){var x=ctx2($('#kn')),p=to||parts(),q=from||p,e=REDUCE?1:Math.min(1,t),cur=[0,1,2].map(function(i){return q[i]+(p[i]-q[i])*e}),L0=20,W=680,sc=W/100;
    T(x,'한 장 시간을 셋으로 나누면 (예시 나눔)',20,20,C.text,14,'left',700);T(x,'예제 그대로',L0,52,C.muted,12,'left',700);var X=L0;[[40,C.org,'어텐션 40'],[40,C.info,'GEMM 40'],[20,'#9aa5b4','작은 커널 · 메모리 왕복 20']].forEach(function(z){RR(x,X,62,z[0]*sc-2,30,5,z[1]);T(x,z[2],X+z[0]*sc/2,77,'#fff',12,'center',700);X+=z[0]*sc});
    T(x,'지금 설정',L0,118,C.text,12,'left',700);X=L0;[[cur[0],C.org,'어텐션'],[cur[1],C.info,'GEMM'],[cur[2],'#9aa5b4','작은']].forEach(function(z){RR(x,X,128,Math.max(2,z[0]*sc-2),30,5,z[1]);if(z[0]>9)T(x,z[2]+' '+Math.round(z[0]),X+z[0]*sc/2,143,'#fff',12,'center',700);X+=z[0]*sc});T(x,'합계 '+Math.round(cur[0]+cur[1]+cur[2])+'%',700,118,C.text,14,'right',700);
    var L=[['fa','어텐션 커널: 기본 FlashAttention 2 → Hopper는 3, Blackwell은 4 (책)'],['fuse','RMSNorm 같은 작은 커널은 합치기 좋은 후보 (책)'],['fp8','선형 층 GEMM을 8비트로 → Tensor Core FLOPS 2배 (책)'],['comp','Torch 컴파일: 자동 합치기 + 직접 고른 커널 끼우기 (책)']];
    L.forEach(function(z,i){var o=!!on[z[0]];T(x,(o?'✓ ':'· ')+z[1],20,190+i*26,o?C.gfp:C.muted,13,'left',o?700:400)});stamp(x,'나눔 · 줄어드는 비율 예시')}
  $$('[data-kn]').forEach(function(b){b.onclick=function(){var k=b.dataset.kn;on[k]=!on[k];b.setAttribute('aria-pressed',!!on[k]);u()}});seg('[data-kl]','kl',function(v){lib=v;u()});u();TICK=function(dt){if(t<1){t+=dt*2.5;draw()}};draw()};

MOD.vq=function(s){var pol='fp16',tc=false,lc=false,NS=50,NL=12,EA=10;
  function q8(st,ly){if(pol==='fp16')return false;if(pol==='all')return true;var keepS=st<EA,keepL=ly===0||ly===NL-1;if(pol==='step')return !keepS;if(pol==='layer')return !keepL;return !keepS&&!keepL}
  function sk(st,ly){if(tc&&st>=EA&&st%3===2)return 'step';if(lc&&st>=EA&&ly>0&&ly<NL-1&&(st+ly)%3===0)return 'layer';return ''}
  function stat(){var tot=0,imp=0,impq=0,cnt=0;for(var a=0;a<NS;a++)for(var b=0;b<NL;b++){var I=a<EA||b===0||b===NL-1,s2=sk(a,b),q=q8(a,b);if(I){imp++;if(q)impq++}if(s2)continue;cnt++;tot+=q?0.5:1}return {time:tot/(NS*NL),risk:impq/imp,skip:1-cnt/(NS*NL)}}
  function u(){var d=stat();$('#vqT').setAttribute('aria-pressed',tc);$('#vqL').setAttribute('aria-pressed',lc);kp($('#vqK'),[[Math.round(d.time*100)+'%','어텐션 계산 시간 (전부 FP16 = 100%)',d.time<0.6?'g':d.time<0.9?'a':''],[Math.round(d.skip*100)+'%','재사용으로 건너뛴 몫 (책: 30~40% 빨라짐)',d.skip>0?'i':''],[d.risk===0?'낮음':d.risk<=0.5?'중간':'높음','품질 위험 (중요한 곳을 8비트로 바꾼 몫 '+Math.round(d.risk*100)+'%, 모형)',d.risk===0?'g':d.risk<=0.5?'a':'r']]);draw()}
  function draw(){var x=ctx2($('#vqC')),L0=60,Tp=40,cw=12.6,ch=16;T(x,'어텐션 50단계 × 12층 (예시) — 파랑 FP16 · 주황 8비트 · 빗금 재사용(건너뜀)',20,20,C.text,13,'left',700);
    for(var a=0;a<NS;a++)for(var b=0;b<NL;b++){var X=L0+a*cw,Y=Tp+b*ch,s2=sk(a,b);x.fillStyle=s2?'#eceff3':q8(a,b)?C.org:C.linfo;x.fillRect(X,Y,cw-1,ch-1);if(s2){x.strokeStyle='#9aa5b4';x.beginPath();x.moveTo(X,Y+ch-1);x.lineTo(X+cw-1,Y);x.stroke()}}
    T(x,'첫 층',L0-6,Tp+ch/2,C.muted,11,'right');T(x,'끝 층',L0-6,Tp+(NL-.5)*ch,C.muted,11,'right');T(x,'단계 1',L0,Tp+NL*ch+12,C.muted,11);T(x,'50',L0+NS*cw,Tp+NL*ch+12,C.muted,11,'right');
    x.strokeStyle=C.gfp;x.lineWidth=2;x.strokeRect(L0-1,Tp-1,EA*cw+1,NL*ch+1);x.lineWidth=1;T(x,'앞 단계 = 윤곽 · 프롬프트 따르기 (⑨-3과 같은 원리)',L0,Tp+NL*ch+34,C.gfp,12,'left',700);
    T(x,'첫 · 끝 층은 입력을 받고 결과를 내서 중요, 가운데 층은 근사에 덜 민감 (책)',L0,Tp+NL*ch+56,C.muted,12);stamp(x,'층 수 · 가중치 예시')}
  seg('[data-vq]','vq',function(v){pol=v;u()});$('#vqT').onclick=function(){tc=!tc;u()};$('#vqL').onclick=function(){lc=!lc;u()};u()};

MOD.cp=function(s){var m='cp',r=0,play=false;
  function u(){kp($('#cpK'),m==='cp'?[['8장 모두 전체','GPU마다 무게 (복사)','a'],['⅛씩','GPU마다 영상 덩어리',''],['링으로 넘김','중간 결과 주고받기','i']]:[['⅛씩','GPU마다 무게 (나눔)',''],['전체','영상 덩어리 (모두 필요)','r'],['매 층마다','무게 조각 결과를 모아야 함','a']]);draw()}
  function draw(){var x=ctx2($('#cpC'));T(x,m==='cp'?'컨텍스트 병렬: 무게는 8장 모두 복사, 영상 덩어리(가로 × 세로 × 시간)를 시간 방향으로 8조각':'텐서 병렬: 무게를 8조각, 영상 덩어리는 모두가 통째로',20,20,C.text,13,'left',700);
    for(var i=0;i<8;i++){var X=20+i*86,Y=46;RR(x,X,Y,78,150,10,'#fff',C.robo);T(x,'GPU '+(i+1),X+39,Y+14,C.robo,12,'center',700);
      RR(x,X+8,Y+26,62,46,5,'#f2f4f7');if(m==='cp')RR(x,X+8,Y+26,62,46,5,C.info);else{x.fillStyle=C.info;x.fillRect(X+8+62/8*i,Y+26,62/8,46)}T(x,'무게',X+39,Y+82,C.info,11,'center',700);
      var cx=X+16,cy=Y+96;for(var k=0;k<8;k++){var mine=m==='tp'||k===i;x.fillStyle=mine?'hsl('+(k*45)+',60%,'+(mine?58:90)+'%)':'#eef0f3';x.fillRect(cx+k*6,cy+(7-k)*0,6,34);}x.strokeStyle=C.rule;x.strokeRect(cx,cy,48,34);T(x,'영상 덩어리',X+39,Y+140,C.muted,10,'center')}
    if(m==='cp'){var Yr=232;x.strokeStyle=C.robo;x.setLineDash([4,3]);x.beginPath();x.moveTo(59,Yr);x.lineTo(661,Yr);x.stroke();x.setLineDash([]);var pos=(r%8)/8;for(var j=0;j<8;j++){var p2=((j/8+pos)%1),X2=59+p2*602;x.fillStyle='hsl('+(j*45)+',60%,55%)';x.beginPath();x.arc(X2,Yr,7,0,7);x.fill()}T(x,'링 어텐션: 중간 결과가 옆 GPU로 돌아요 (끝 → 처음으로 이어짐)',20,256,C.robo,12,'left',700)}
    else{T(x,'층마다 GPU 8장이 서로의 결과를 모아야 해요 → 영상의 큰 덩어리에는 부담',20,240,C.eye,12,'left',700)}
    T(x,'어텐션 머리(보통 8개 이상)는 서로 독립 → 따로 계산해 합치기 · VAE 잠재 풀기(3~5%)도 나눔 (책)',20,282,C.muted,12);T(x,'그림 = 가로 × 세로 · 영상 = 가로 × 세로 × 시간을 한꺼번에 닦기 (예전엔 한 프레임씩 → 흐름이 끊김, 책)',20,304,C.muted,12);stamp(x,'크기 예시')}
  seg('[data-cp]','cp',function(v){m=v;u()});$('#cpP').onclick=function(){if(m!=='cp'){m='cp';press($$('[data-cp]'),$$('[data-cp]')[1])}play=!play&&!REDUCE;if(REDUCE)r+=1;u()};TICK=function(dt){if(play){r+=dt*2;draw()}};u()};

/* ===== 슬라이드 엔진 ===== */
var SL=$$('.slide'),cur=0,noteOn=false;
(function(){var part=0;SL.forEach(function(sl,i){if(sl.classList.contains('divider')){var n=sl.querySelector('.bignum');part=n?+n.textContent:part;return}var k=sl.querySelector('.kicker');if(!k)return;var no=('0'+(i+1)).slice(-2);k.insertAdjacentHTML('afterbegin','<span class="pn">'+(part&&part<5?'PART '+part+' · ':'')+no+' ·</span>')})})();
SL.forEach(function(s,i){var keys=(s.dataset.terms||'').split(',').filter(function(k){return TERM[k]});
  if(keys.length){s.classList.add('hasterms');var d=document.createElement('div');d.className='terms';d.innerHTML=keys.map(function(k){var t=TERM[k];return '<span class="term"><b>'+t[0]+'</b> <i>'+t[1]+'</i> · '+t[2]+'</span>'}).join('');s.appendChild(d)}
  var f=document.createElement('div');f.className='foot';f.innerHTML='<span>'+(s.dataset.sec?s.dataset.sec+' · ':'')+'『Inference Engineering』 6장 · 인퍼런스러닝 8주차</span><span>'+(i+1)+' / '+SL.length+'</span>';s.appendChild(f)});
function fit(){var vw=window.innerWidth,vh=window.innerHeight-(window.innerWidth<700?52:0);SCALE=Math.min(vw/1280,vh/720)*0.98;$('#stage').style.transform='scale('+SCALE+')';show(cur,true)}
function show(i,keep){cur=clamp(i,0,SL.length-1);var s=SL[cur];SL.forEach(function(x,j){x.classList.toggle('on',j===cur)});TICK=null;
  (s.dataset.mod||'').split(',').forEach(function(m){if(m&&MOD[m]){try{MOD[m](s)}catch(e){console.error(e)}}});
  $('#num').textContent=(cur+1)+' / '+SL.length;$('#bar').style.width=((cur+1)/SL.length*100)+'%';$('#notes').innerHTML='<b>노트 · '+(cur+1)+'. '+s.dataset.title+'</b><br>'+(s.dataset.note||'');
  if(!keep){try{history.replaceState(null,'','#s'+(cur+1))}catch(e){}}}
function go(d){show(cur+d)}function goId(id){var el=document.getElementById(id);if(el)show(SL.indexOf(el))}
$('#prev').onclick=function(){go(-1)};$('#next').onclick=function(){go(1)};
$('#noteBtn').onclick=function(){noteOn=!noteOn;$('#notes').hidden=!noteOn;this.setAttribute('aria-pressed',noteOn)};
$('#tocGrid').innerHTML=SL.map(function(s,i){return '<button data-i="'+i+'"><span>'+(i+1)+'</span>'+s.dataset.title+'</button>'}).join('');
$('#tocGrid').onclick=function(e){var b=e.target.closest('[data-i]');if(b){show(+b.dataset.i);$('#toc').hidden=true}};$('#tocBtn').onclick=function(){$('#toc').hidden=!$('#toc').hidden};
$('#glList').innerHTML=Object.keys(TERM).map(function(k){var t=TERM[k];return '<div><b>'+t[0]+'</b><i>'+t[1]+'</i><span>'+t[2]+'</span></div>'}).join('');
$('#glBtn').onclick=function(){$('#gloss').hidden=!$('#gloss').hidden};$('#glClose').onclick=function(){$('#gloss').hidden=true};
$('#fsBtn').onclick=function(){var el=document.documentElement;try{if(document.fullscreenElement)document.exitFullscreen();else if(el.requestFullscreen)el.requestFullscreen().catch(function(){})}catch(e){}};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-go]');if(!a)return;e.preventDefault();goId(a.dataset.go)});
document.addEventListener('keydown',function(e){if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')return;var k=e.key;
  if(k==='ArrowRight'||k==='PageDown'||(k===' '&&e.target.tagName!=='BUTTON')){e.preventDefault();go(1)}else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();go(-1)}
  else if(k==='Home')show(0);else if(k==='End')show(SL.length-1);else if(k==='n'||k==='N')$('#noteBtn').click();else if(k==='t'||k==='T')$('#tocBtn').click();else if(k==='g'||k==='G')$('#glBtn').click();else if(k==='f'||k==='F')$('#fsBtn').click();else if(k==='Escape'){$('#toc').hidden=true;$('#gloss').hidden=true}});
var tx=null;$('#viewport').addEventListener('touchstart',function(e){tx=e.touches[0].clientX},{passive:true});$('#viewport').addEventListener('touchend',function(e){if(tx===null)return;var dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>60&&!(e.target.closest&&e.target.closest('input,canvas')))go(dx<0?1:-1);tx=null},{passive:true});
window.addEventListener('resize',fit);window.addEventListener('hashchange',function(){var m=/^#s(\d+)$/.exec(location.hash);if(m)show(+m[1]-1,true)});
var LT=0;function loop(ts){var dt=LT?Math.min(.05,(ts-LT)/1000):.016;LT=ts;if(TICK)TICK(dt);requestAnimationFrame(loop)}
fillCast();var h=/^#s(\d+)$/.exec(location.hash);cur=h?+h[1]-1:0;fit();requestAnimationFrame(loop);
'''

LINES = {
 'vlm': ['사진 읽기 · VLM (6.1)', '자기회귀', '긴 입력 · 큰 KV 캐시', 'TTFT · 그림 토큰 수', '다운샘플링 · KV 양자화 · 접두사 캐싱', 'LLM과 같음 (연속 배치)', '텐서 병렬 · 프리필 분리', 'vLLM · SGLang'],
 'emb': ['검색 · 추천 · 임베딩 (6.2)', '자기회귀 계열 (한 번에 처리)', '트래픽 섞임 (대량 vs 조회)', '처리량 / 지연 · 코사인 99%', '두 줄 · FP8 무게 · 큰 배치 · 큐', '아주 크게 + 줄 세우기', 'GPU마다 복제본 (옆으로)', 'TensorRT-LLM'],
 'asr': ['받아 적기 · ASR (6.3)', '자기회귀 (인코더-디코더)', '디코더 (메모리)', '왕복 200ms · 긴 녹음 RTF', '스트리밍 · VAD · 조각 병렬', '진행 중 배치', 'MIG · 여러 GPU에 조각', 'TensorRT-LLM'],
 'tts': ['목소리 · TTS (6.4)', '자기회귀 + 오디오 디코더', '실시간 흐름 수 · 오디오 디코더', 'TTFB · 첫 문장 · 동시 사용자', 'FP8 무게 · KV · 스트리밍', '진행 중 배치 (디코더는 동적 15ms)', 'MIG', 'TensorRT-LLM + PyTorch 컴파일'],
 'img': ['그림 생성 (6.5)', '반복 디노이징', '계산', '한 장 시간 · 사람 눈 품질', '어텐션 커널 · FP8 GEMM · 가이던스 끄기', '작게', '한 장 GPU', 'SGLang Diffusion · TensorRT · PyTorch'],
 'vid': ['영상 생성 (6.6)', '반복 디노이징 (3차원)', '계산 (어텐션 70~80%)', '한 편 시간 · 품질', '캐싱 · MXFP8 골라서 · 컨텍스트 병렬', '배치 1', '8장 컨텍스트 병렬', 'PyTorch · TensorRT (Blackwell)'],
}


def build(root):
    body = '\n'.join(SLIDES)
    keys = ['doc_board', 'doc_judge', 'asst_smile', 'fly_point', 'robo_coin', 'robo_happy', 'sia_explain', 'moa_report', 'moa_ok']
    Sp, A, _ = sprites(body, keys)
    js = JS.replace('__LINES__', json.dumps(LINES, ensure_ascii=False))
    js = js.replace('__GPU__', open(os.path.join(root, SLUG, 'assets', 'real', 'gpu_log.json'), encoding='utf-8').read())
    J = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    px = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pxfix.html'), encoding='utf-8').read()
    html = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            '<title>다품종 라인 · 쉬운 슬라이드 (6장 Modalities)</title><meta name="description" content="인퍼런스 스터디 북 8주차 교재편 초보자 슬라이드: VLM · 임베딩 · ASR · TTS · 그림 · 영상 생성을 움직이는 계기판으로. ahnboat.xyz 연구실 콘텐츠 활용(출처 표기).">'
            '<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6"><meta name="author" content="안상선">'
            '<meta property="og:type" content="article"><meta property="og:title" content="다품종 라인 · 쉬운 슬라이드"><meta property="og:url" content="%s"><meta property="og:image" content="%s">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@700;900&display=swap" rel="stylesheet"><style>%s</style>%s</head><body>'
            '<div id="viewport"><div id="stage">%s<div id="bar"></div></div></div>'
            '<div id="nav"><button class="bt" id="prev" aria-label="이전 슬라이드">←</button><span id="num"></span><button class="bt" id="next" aria-label="다음 슬라이드">→</button><button class="bt" id="tocBtn">목차</button><button class="bt" id="glBtn">용어</button><button class="bt" id="noteBtn" aria-pressed="false">노트</button><button class="bt" id="fsBtn">전체 화면</button><a class="bt" href="index.html" style="text-decoration:none">해설 페이지</a></div>'
            '<div id="notes" hidden></div><div id="toc" hidden><h2>목차 — 슬라이드를 고르세요</h2><div class="grid" id="tocGrid"></div></div>'
            '<div id="gloss" hidden><h2>용어 모아 보기 <button class="bt" id="glClose" style="float:right">닫기</button></h2><div class="gl" id="glList"></div></div>'
            '<script>/* 캐릭터 팩 adminmrobo/ahnboat_lab_explainer (96px) */var SPRITE=%s;var SPRITE_ALIAS=%s;var TERM=%s;%s</script></body></html>') % (
        'https://adminmrobo.github.io/inference_engineering_study/%s/slides.html' % SLUG, 'https://adminmrobo.github.io/inference_engineering_study/%s/thumb.jpg' % SLUG,
        CSS, px, body, J(Sp), J(A), J(TERM), js)
    out = os.path.join(root, SLUG, 'slides.html')
    open(out, 'w', encoding='utf-8').write(html)
    return out, len(html.encode('utf-8'))

if __name__ == '__main__':
    print(build(sys.argv[1]))
