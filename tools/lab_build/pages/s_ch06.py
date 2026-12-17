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
def say(who, mood, text, flip=False):
    return '<div class="say" data-w="%s"><img %sdata-who="%s" data-mood="%s" alt=""><div>%s</div></div>' % (who, 'class="flip" ' if flip else '', who, mood, text)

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
S('s0', '표지', '', '오늘 30분: 도입 4장 → 복습 1장 → ①~⑩ 품종별 계기판 → 어느 라인인가 → 한 장 정리 → 출처. ← → 넘기기, N 노트, T 목차, G 용어, F 전체 화면.', '''
<div class="kicker">인퍼런스러닝 · 8주차 <span class="sec">『Inference Engineering』 6장 Modalities · 6.1–6.6</span></div>
<div class="row" style="align-items:center">
 <div class="col w2"><h1>다품종 라인</h1><p class="lead">그림 · 숫자 좌표 · 소리 · 영상 — 글 공장 요령은 어디까지 통할까?</p>
  <p class="small muted" style="margin-top:22px">글 · 안상선 ((주)M-Robo 대표) · 처음 오신 분을 위한 쉬운 슬라이드<br>원전 Philip Kiely, 『Inference Engineering』(Baseten Books, 2026)</p>
  <p class="tiny" style="margin-top:14px">← → 넘기기 · N 발표자 노트 · T 목차 · G 용어 모음 · F 전체 화면 · 그림을 누르고 끌어 보세요</p></div>
 <div class="col" style="display:grid;grid-template-columns:1fr 1fr;gap:10px">''' + say('doc', 'board', '<b>박사</b><br><span class="tiny">품종마다 질문 하나, 한 줄 정리</span>') + say('asst', 'smile', '<b>조수 하루</b><br><span class="tiny">교재 용어를 쉬운 말로</span>')
 + say('fly', 'point', '<b>초파리 연구원</b><br><span class="tiny">"글 공장 요령이면 되지?"</span>', True) + say('robo', 'coin', '<b>주판봇</b><br><span class="tiny">속도 · 비용 숫자 담당</span>') + say('sia', 'explain', '<b>인턴 시아</b><br><span class="tiny">순서 안내</span>') + say('moa', 'report', '<b>인턴 모아</b><br><span class="tiny">기록장 · 용어 카드</span>') + '''</div></div>''' + src('home', 'ch06'))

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
<div class="kicker">오늘의 지도 <span class="sec">누르면 그 장으로</span></div><h2>교재 6.1 → 6.6, 계기판 열 개</h2>
<div class="agenda"><a href="#sRev" data-go="sRev"><b>복습</b><span>프리필 · 디코드 · 병목</span></a><a href="#s1" data-go="s1"><b>① VLM</b><span>그림 한 장 = 토큰 1,000개</span></a><a href="#s2" data-go="s2"><b>② 영상 이해</b><span>4초에 토큰 10만</span></a><a href="#s3" data-go="s3"><b>③ 임베딩</b><span>뜻을 좌표로</span></a>
<a href="#s4" data-go="s4"><b>④ 두 줄</b><span>대량 작업 vs 빠른 조회</span></a><a href="#s5" data-go="s5"><b>⑤ ASR 실시간</b><span>200ms 왕복</span></a><a href="#s6" data-go="s6"><b>⑥ ASR 긴 녹음</b><span>1시간을 4초에</span></a><a href="#s7" data-go="s7"><b>⑦ TTS</b><span>더 빨리 말고 더 많이</span></a>
<a href="#s8" data-go="s8"><b>⑧ 이어 달리기</b><span>받아 적기 → LLM → 목소리</span></a><a href="#s9" data-go="s9"><b>⑨ 그림 생성</b><span>가이던스 끄기 요령</span></a><a href="#sR1" data-go="sR1"><b>⑨-1~9 실제 사례</b><span>우리 서버로 그려 보기</span></a><a href="#s10" data-go="s10"><b>⑩ 영상 생성</b><span>어텐션이 70~80%</span></a><a href="#sLine" data-go="sLine"><b>어느 라인?</b><span>내 일 고르기</span></a></div>''' + src('ch06'))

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
<div class="col">''' + say('doc', 'judge', '같은 GPU라도 <b>막힌 곳이 다르면 다이얼도 반대로</b> 돌려요.') + say('fly', 'point', '임베딩은 배치를 크게, 영상은 배치 1. 같은 풀에 섞지 말자.', True) + '</div></div>' + src('ch06'), 'place', 'comp,mem,mig')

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
<div class="row" style="margin-top:12px;flex:none">''' + say('moa', 'ok', '원형은 둘 · 눈금은 품종마다 · 막힌 곳에 맞는 다이얼. 기록 완료!') + say('robo', 'happy', '목소리는 초당 1,000토큰이 쓸모없다는 건 인정할게…') + '</div>' + src('ch06'))

# 19 출처
rows = ''.join('<tr><td>%s</td><td><a href="%s" target="_blank" rel="noopener">%s</a></td><td>%s</td></tr>' % (v[0], v[1], v[1].replace('https://', ''), v[2]) for k, v in SRC.items())
S('sSrc', '출처 — 활용한 ahnboat.xyz 콘텐츠', '출처', '이 슬라이드에서 활용한 ahnboat.xyz 연구실 콘텐츠와 주소. 교재 숫자는 Kiely (2026) 6장 원문, 예시값은 슬라이드에 "예시" 도장으로 표시.', '''
<div class="kicker">출처 <span class="sec">활용한 콘텐츠 · 교재</span></div><h2>이 슬라이드가 빌려 온 연구실 콘텐츠</h2>
<div style="overflow:auto;max-height:470px"><table class="tb small"><tr><th>콘텐츠</th><th>주소</th><th>쓴 곳</th></tr>''' + rows + '''</table></div>
<p class="tiny" style="margin-top:8px">교재: Kiely, P. (2026). <i>Inference Engineering</i>, Chapter 6 Modalities. Baseten Books. · 노란 "예시" 도장이 찍힌 그래프 숫자는 설명용 예시값이고, <span class="chip book">책</span> 칩은 교재 원문 값입니다. · 글 · 안상선 ((주)M-Robo 대표) · 캐릭터 설정 · 그림 저작권 안상선</p>''')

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
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
'''

JS = r'''
var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function fmt(x,n){return Number(x).toLocaleString('ko-KR',{minimumFractionDigits:n||0,maximumFractionDigits:n||0})}
var FONT='"IBM Plex Sans KR",system-ui,sans-serif',SCALE=1;
var C={bg:'#FAFBFC',panel:'#F4F6F9',rule:'#D5DAE2',text:'#1F2533',muted:'#5B6474',gfp:'#178A50',eye:'#D33F2A',amber:'#B86E0A',info:'#2F6FEB',stain:'#A23FB0',robo:'#1C8C99',org:'#F0A64A',lgfp:'#A8D5B5',linfo:'#BFD3FA'};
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

/* ===== 슬라이드 엔진 ===== */
var SL=$$('.slide'),cur=0,noteOn=false;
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
            '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><style>%s</style>%s</head><body>'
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
