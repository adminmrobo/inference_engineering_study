# -*- coding: utf-8 -*-
"""인퍼런스 공장 — 스터디 북을 GPU 추론 공장 건물 하나로 보여 준다.

- 목차(index.html) 첫 화면: 건물 전체 3D (층 = 주차, 층 묶음 = 책의 장)
- 각 해설 페이지 첫 화면: 그 페이지가 맡은 층(공정)을 3D로 보여 주고 기계 번호 = 페이지 칸으로 안내

사용:
  python3 factory.py <스터디 북 루트>     # 모든 해설 페이지 첫 화면에 층 안내를 넣거나 새로 고친다 (몇 번 돌려도 같은 결과)
  build_index.py 는 index_section()으로 목차 첫 화면을 만든다.
3D는 three.js(CDN)를 쓰고, 불러오지 못하면 층 목록·기계 목록만으로도 안내가 된다.
"""
import base64, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from series import WEEKS, SPECIALS, STATUS_KO, FLOW, DIALS, CARDS

HERE = os.path.dirname(os.path.abspath(__file__))
THREE_VER = '0.170.0'
START, END = '<!-- gf:floor -->', '<!-- /gf:floor -->'

# 장 색 (건물 오른쪽 띠)
CHAP = {
    'c01': ('서문 · 0장 · 1장', '#b07cff'), 'c2': ('2장 모델', '#5ee39c'), 'c3': ('3장 하드웨어', '#82b8ff'),
    'c4': ('4장 소프트웨어', '#57d0dc'), 'c5': ('5장 최적화 기법', '#f1b646'), 'c6': ('6장 입출력 유형', '#ff86b8'),
    'c7': ('7장 운영', '#ef5b5b'), 'ap': ('부록', '#9d9bb8'),
}

# 층 = 주차. stations: (기계 모양, 이름, 설명, 페이지 폴더, 칸 id)
# 칸 id는 그 페이지의 <section id>. 준비 중인 주차는 폴더만 있고 칸 id는 None.
P = {'pre': 'week_01_textbook_preface', 'c0': 'week_01_textbook_ch00', 'c1': 'week_01_textbook_ch01', 'lb': 'week_01_article_01',
     'm1': 'week_02_textbook_ch02_p1_p2', 'tf': 'week_02_article_01', 'm2': 'week_03_textbook_ch02_p3_to_end', 'fa': 'week_03_article_01'}
FLOORS = [
    {'week': 1, 'fl': '1F', 'name': '정문 · 설계실', 'chap': 'c01',
     'process': '주문 접수와 설계 — 무엇을, 누구에게, 어떤 눈금으로 만들지 정한다',
     'desc': '주문(요청)이 들어오는 정문입니다. 추론이 왜 모두의 일이 됐는지 보고, 학습과 추론을 나누고, 공유냐 전용이냐 · 어떤 모델이냐 · 무엇으로 재느냐를 먼저 정합니다.',
     'st': [('door', '정문 — 쏟아지는 모델', '해마다 늘어나는 모델이 정문으로 밀려 들어옵니다. 추론이 왜 모두의 일이 됐는지 여기서 시작해요.', P['pre'], 'lv1'),
            ('scale', '세 개의 저울', '지연시간 · 가용성 · 비용. 이 공장이 끝까지 지켜야 할 세 눈금입니다.', P['pre'], 'lv3'),
            ('twin', '학습동과 추론동', '모델은 한 번 만들고(학습), 주문마다 돌립니다(추론). 이 건물은 돌리는 쪽 공장이에요.', P['c0'], 'lv1'),
            ('board', '세 층 안내판', '런타임 · 인프라 · 도구. 책 전체가 이 세 층 위에 지어집니다.', P['c0'], 'big'),
            ('desk', '설계 책상', '공유 추론을 빌려 쓸까, 전용으로 띄울까. 우리 앱이 어떤 앱인지부터 정합니다.', P['c1'], 'lv2'),
            ('gauge', '계량대 — 지연·처리량', '평균만 보면 속습니다. 지연시간과 처리량을 재는 법, P99까지 봅니다.', P['c1'], 'lv5'),
            ('screen', '성적 게시판', '매달 문제를 바꾸는 시험지로 모델 성적을 잽니다. 모델 고르기와 짝을 이루는 논문이에요.', P['lb'], 'method')]},
    {'week': 2, 'fl': '2F', 'name': '모델 조립 라인', 'chap': 'c2',
     'process': '모델이라는 기계를 뜯어 본다 — 토큰 하나가 층을 지나 다음 토큰이 되기까지',
     'desc': '신경망의 기본 동작(행렬곱)부터 어텐션과 KV 캐시, 전문가 혼합까지 모델 내부 공정을 따라갑니다. 짝 논문은 트랜스포머입니다.',
     'st': [('conveyor', '주문 → 다음 토큰 컨베이어', '주문 한 줄이 토큰으로 쪼개져 모델을 지나 다음 토큰 하나로 나오는 큰 그림입니다.', P['m1'], 'big'),
            ('press', '행렬곱 프레스', '신경망이 하는 일의 대부분은 숫자 표끼리 곱하기입니다.', P['m1'], 'lv1'),
            ('layers', '어텐션 · KV 캐시 선반', '앞 토큰을 매번 다시 계산하지 않도록 키·값을 선반에 쌓아 둡니다.', P['m1'], 'lv4'),
            ('split', '전문가 작업대 (MoE)', '거대한 기계 하나 대신 작은 전문가 여럿 중 몇 명만 일을 맡깁니다.', P['m1'], 'lv5'),
            ('lamp', '형광펜 작업대', '질문 · 색인표 · 내용으로 문장의 어디를 볼지 칠합니다 (셀프 어텐션).', P['tf'], 'r1'),
            ('heads', '여러 색 형광펜', '머리 여러 개가 서로 다른 관계를 동시에 봅니다 (멀티헤드).', P['tf'], 'r2')]},
    {'week': 3, 'fl': '3F', 'name': '병목 진단실', 'chap': 'c2',
     'process': '느린 곳을 찾는다 — 계산이 막혔나, 메모리 통로가 막혔나',
     'desc': 'GPU를 주방에 빗대어 요리사(연산)와 재료 통로(메모리)를 나누고, 그림·영상 생성 공정과 루프라인으로 병목을 짚습니다. 짝 논문은 FlashAttention입니다.',
     'st': [('kitchen', 'GPU 주방', '요리사(연산)와 재료 통로(메모리 대역폭) — 두 자원 중 무엇이 모자란지 봅니다.', P['m2'], 'lv1'),
            ('denoise', '그림 닦기 라인', '그림 생성은 잡음을 서른 번 넘게 닦아 내는 공정입니다.', P['m2'], 'lv2'),
            ('roofline', '루프라인 게시판', '어디가 막혔나 — 지붕선 그래프 하나로 판정합니다.', P['m2'], 'lv6'),
            ('pipe', '동선 줄이기', '결과는 그대로 두고 오가는 길만 줄여 빨라지게 합니다.', P['m2'], 'lv8'),
            ('warehouse', '작은 창고 · 큰 창고', '작고 빠른 창고(SRAM)와 크고 느린 창고(HBM) 사이 왕복을 줄입니다.', P['fa'], 'method'),
            ('tiles', '타일 계산대', '쪼개서 계산해도 답은 똑같습니다 — 그래서 한 번에 다 올리지 않아도 돼요.', P['fa'], 'r2')]},
    {'week': 4, 'fl': '4F', 'name': 'GPU 기계실', 'chap': 'c3',
     'process': '공장의 엔진룸 — GPU의 구조와 세대, 빌려 쓰는 단위',
     'desc': 'GPU 내부 구조와 메모리, 세대별 차이, 클라우드 인스턴스, 다른 가속기와 로컬 추론까지 하드웨어를 둘러봅니다. 짝 논문은 루프라인 모델입니다.',
     'st': [('rack', 'GPU 랙', '3.1 GPU 구조 — 연산 장치가 어떻게 모여 있나.', 'week_04_textbook_ch03', 'lv2'),
            ('tower', '메모리 탑 (HBM)', '3.1 — 모델 무게를 담는 고대역폭 메모리.', 'week_04_textbook_ch03', 'lv3'),
            ('shelf', '세대별 진열장', '3.2 GPU 세대 — 세대가 바뀌면 무엇이 달라지나.', 'week_04_textbook_ch03', 'lv5'),
            ('cells', '인스턴스 구획', '3.3 인스턴스 — 빌려 쓰는 단위와 묶음.', 'week_04_textbook_ch03', 'lv7'),
            ('chip', '다른 가속기 코너', '3.4 GPU 말고 다른 데이터센터 가속기.', 'week_04_textbook_ch03', 'lv9'),
            ('laptop', '로컬 추론 책상', '3.5 내 컴퓨터에서 돌리는 추론.', 'week_04_textbook_ch03', 'lv10'),
            ('roofline', '루프라인 측정대', '논문 — 계산과 메모리 통로, 두 지붕 중 낮은 쪽이 성능의 상한입니다.', 'week_04_article_01', 'method'),
            ('layers', '천장 겹겹', '논문 — 최적화 하나를 할 때마다 한 겹씩 뚫리는 천장.', 'week_04_article_01', 'r2')]},
    {'week': 5, 'fl': '5F', 'name': '엔진 제어실', 'chap': 'c4',
     'process': '기계를 움직이는 소프트웨어 — CUDA부터 추론 엔진, 부하 시험까지',
     'desc': 'GPU를 부리는 CUDA, 딥러닝 프레임워크, 추론 엔진과 Dynamo, 성능 측정과 부하 시험을 다룹니다. 짝 논문은 페이지드 어텐션 · vLLM입니다.',
     'st': [('panel', 'CUDA 배전반', '4.1 — GPU에 일을 시키는 가장 아래 층.', 'week_05_textbook_ch04', 'cuda'),
            ('wall', '프레임워크 공구벽', '4.2 딥러닝 프레임워크와 라이브러리.', 'week_05_textbook_ch04', 'torch'),
            ('turbine', '추론 엔진', '4.3 요청을 받아 모델을 돌리는 엔진.', 'week_05_textbook_ch04', 'engines'),
            ('hub', '분배기 (Dynamo)', '4.4 여러 GPU에 일을 나눠 주는 분배기.', 'week_05_textbook_ch04', 'dynamo'),
            ('load', '부하 시험대', '4.5 성능 측정과 부하 시험.', 'week_05_textbook_ch04', 'bench'),
            ('drawers', '페이지 서랍장', '논문 — KV 캐시를 서랍(블록)처럼 나눠 담아 낭비를 줄입니다.', 'week_05_article_01', 'idea')]},
    {'week': 6, 'fl': '6F', 'name': '튜닝 공방 ①', 'chap': 'c5',
     'process': '같은 기계로 더 빨리 — 숫자를 줄이고, 초안을 먼저 쓰고 검수한다',
     'desc': '양자화로 숫자 크기를 줄이고, 작은 모델이 초안을 쓰면 큰 모델이 검수하는 추측 디코딩을 봅니다. 짝 논문은 DFlash(블록 디퓨전 추측 디코딩)입니다.',
     'st': [('press', '양자화 압축기', '5.1 숫자를 작게 눌러 담아 더 빨리, 더 싸게.', 'week_06_textbook_ch05_01', 'quant'),
            ('shelf', '숫자 형식 진열장', '5.1.1 FP16 · FP8 · FP4 — 부호 · 지수 · 가수와 세밀함.', 'week_06_textbook_ch05_01', 'fmt'),
            ('gauge', '품질 계량대', '5.1.3 줄여도 품질이 버티는지 세 가지 시험으로 잽니다.', 'week_06_textbook_ch05_01', 'qual'),
            ('draft', '초안 · 검수 쌍둥이 라인', '5.2 작은 모델이 먼저 쓰고 큰 모델이 한 번에 검수.', 'week_06_textbook_ch05_01', 'spec'),
            ('heads', '추측 방법 네 갈래', '5.2.1–5.2.4 초안 모델 · Medusa · EAGLE · n-gram.', 'week_06_textbook_ch05_01', 'algo'),
            ('tiles', '빈자리 도장 작업대', '논문 — DFlash: 초안 16토큰을 빈자리 채우기로 한 번에.', 'week_06_article_01', 'diff'),
            ('layers', '편집장 메모 꽂이', '논문 — 큰 모델의 속 메모를 초안 작가 모든 층에 꽂아 줍니다.', 'week_06_article_01', 'kv')]},
    {'week': 7, 'fl': '7F', 'name': '튜닝 공방 ②', 'chap': 'c5',
     'process': '다시 쓰고, 나눠 싣고, 갈라 세운다 — 캐시 · 병렬화 · 분리',
     'desc': '이미 한 계산을 다시 쓰는 캐시, 모델을 여러 GPU에 나눠 싣는 병렬화, 프리필과 디코드를 다른 방으로 나누는 분리를 다룹니다. 짝 논문은 SGLang(RadixAttention)입니다.',
     'st': [('cache', 'KV 캐시 창고', '5.3.1 앞부분이 같은 요청의 KV 캐시를 다시 꺼내 씁니다.', 'week_07_textbook_ch05_02', 'prefix'),
            ('tower', '메모리 층 탑 (G1~G4)', '5.3.2 KV 캐시를 VRAM · CPU 메모리 · SSD에 나눠 둡니다.', 'week_07_textbook_ch05_02', 'store'),
            ('hub', '캐시를 아는 분배기', '5.3.3 같은 손님은 캐시가 있는 복제본으로 보냅니다.', 'week_07_textbook_ch05_02', 'routing'),
            ('rack', 'GPU 개수 저울', '5.4 무게에 KV 자리까지 더해 GPU 수를 정합니다.', 'week_07_textbook_ch05_02', 'par'),
            ('parallel', '병렬 분할 라인', '5.4.1–5.4.3 TP · EP · PP로 큰 모델을 나눠 싣기.', 'week_07_textbook_ch05_02', 'tpep'),
            ('rooms', '프리필 · 디코드 분리실', '5.5 성격이 다른 두 공정을 다른 방에서.', 'week_07_textbook_ch05_02', 'disagg'),
            ('layers', '메모 나무 보관대', '논문 — RadixAttention: KV 캐시를 기수 트리에 보관해 다시 씁니다.', 'week_07_article_01', 'radix'),
            ('router', '같은 동네 배차기', '논문 — 앞부분이 긴 요청부터 받아 적중률을 올립니다.', 'week_07_article_01', 'sched'),
            ('tiles', '양식 도장대', '논문 — 정해진 양식 글자를 한 번에 건너뛰어 씁니다(압축 FSM).', 'week_07_article_01', 'fsm')]},
    {'week': 8, 'fl': '8F', 'name': '다품종 라인', 'chap': 'c6',
     'process': '글만이 아니다 — 그림 · 소리 · 영상을 받고 내보내는 라인',
     'desc': '그림을 읽는 언어 모델, 임베딩, 음성 인식과 합성, 그림·영상 생성까지 입출력 유형별 추론을 봅니다. 짝 논문은 LLaVA입니다.',
     'st': [('eye', '그림 읽는 라인 (VLM)', '6.1 그림 한 장이 토큰 약 1,000개 — 긴 입력과 큰 KV 캐시를 다룹니다.', 'week_08_textbook_ch06', 'vlm'),
            ('sorter', '임베딩 분류대', '6.2 글을 숫자 좌표로 — 대량 처리와 빠른 검색, 두 줄을 따로 세웁니다.', 'week_08_textbook_ch06', 'emb'),
            ('booth', '듣기 · 말하기 부스', '6.3–6.4 음성 인식(ASR)과 음성 합성(TTS) — 스트리밍과 동시 사용자 수.', 'week_08_textbook_ch06', 'asr'),
            ('canvas', '그림 · 영상 라인', '6.5–6.6 그림과 영상 생성 — 계산이 막히는 반복 디노이징.', 'week_08_textbook_ch06', 'img'),
            ('screen', '그림 통역 부스', '논문 — LLaVA: 그림 조각을 얇은 표 하나로 글 토큰 자리에 옮깁니다.', 'week_08_article_01', 'arch'),
            ('press', '지시 데이터 인쇄기', '논문 — 글만 읽는 GPT-4가 그림 설명문으로 지시 데이터 15만 8천 개를 찍어 냅니다.', 'week_08_article_01', 'data')]},
    {'week': 9, 'fl': '9F', 'name': '출하 준비 · 운영 관제실', 'chap': 'c7',
     'process': '포장하고, 늘렸다 줄였다, 멈추지 않게 내보낸다 — 7장 운영 전체',
     'desc': '모델을 컨테이너로 포장하고, 손님 수에 따라 복제본을 늘리고 줄이고, 여러 클라우드로 안 멈추게 하고, 카나리로 배포하고 손님 쪽 코드까지 다듬습니다. 짝 논문 AgentDojo는 에이전트가 남의 글 속 숨은 명령에 속는지 재는 보안 시험장입니다.',
     'st': [('container', '컨테이너 포장대', '7.1 어디서나 똑같이 돌게 포장하고 버전을 고정합니다.', 'week_09_textbook_ch07', 'pack'),
            ('servers', '자동 확장 서버 줄', '7.2 손님 수에 맞춰 복제본을 늘리고 줄이는 다섯 설정.', 'week_09_textbook_ch07', 'scale'),
            ('gauge', '배치 계량기', '7.2.1 정적 · 동적 · 연속 배치 — 동시 처리 목표 = 배치 크기.', 'week_09_textbook_ch07', 'batch'),
            ('load', '예열 · 적재대 (콜드 스타트)', '7.2.2 GPU 확보 → 이미지 → 가중치 → 엔진 시작.', 'week_09_textbook_ch07', 'cold'),
            ('router', '길 안내 · 대기열', '7.2.3–7.2.5 라우터 · 부하 분산기 · 대기열 · 0까지 줄이기.', 'week_09_textbook_ch07', 'route'),
            ('crane', '멀티 클라우드 크레인', '7.3 여러 클라우드의 GPU · 지역 지연 · 고장 대비 · 보안.', 'week_09_textbook_ch07', 'cloud'),
            ('gate', '시험 · 배포 관문', '7.4 카나리 배포 · 비용 어림 · 계기판.', 'week_09_textbook_ch07', 'deploy'),
            ('window', '클라이언트 창구', '7.5 세션 다시 쓰기 · 비동기 · 양방향 통로.', 'week_09_textbook_ch07', 'client'),
            ('shield', '보안 시험장 (수련장)', '논문 — AgentDojo: 과제 97 · 보안 시험 629로 숨은 명령을 잰다.', 'week_09_article_01', 'dojo'),
            ('sorter', '도구 열쇠 분류대', '논문 — 필요한 도구만 열어 주는 도구 필터(공격 성공률 6.84%).', 'week_09_article_01', 'defense')]},
    {'week': 10, 'fl': '10F', 'name': '종합 점검실', 'chap': 'c7',
     'process': '처음부터 끝까지 다시 돌려 본다 — 전체 복습',
     'desc': '1층 정문부터 9층 출하장까지 다시 돌아보며, 다섯 다이얼과 운영 점검표를 하나로 묶는 복습 층입니다. (주제 준비 중)',
     'st': [('panel', '종합 관제석', '전체 복습 (예정).', 'week_10_review', None),
            ('screen', '논문 부스', '논문 (예정).', 'week_10_article_01', None)]},
    {'week': 0, 'fl': 'RF', 'name': '옥상 연구 전망대', 'chap': 'ap',
     'process': '공장 밖을 내다본다 — 부록 · 특별편',
     'desc': '본편 10층을 다 오른 뒤 공장 밖을 내다보는 특별편 자리입니다. 부록 A는 CPU와 GPU가 일하는 방식을 움직이는 계기판으로 봅니다.',
     'st': [('dome', '전망대', '부록 A — CPU와 GPU는 실제로 어떻게 일할까. 일꾼 수 · 일의 종류 · 옮기는 비용을 계기판으로.', 'appendix/a01_cpu_gpu_process', 'race1'),
            ('antenna', '안테나', '부록 B — 특별편 2 (주제 준비 중).', 'special_02', None),
            ('board', '특별편 게시판', '부록 C — 특별편 3 (선택, 준비 중).', 'special_03', None)]},
]


def _status(root, folder, declared):
    f = os.path.join(root, folder, 'index.html')
    if declared == 'plan' or not os.path.exists(f):
        return 'plan'
    if declared == 'kept':
        return 'kept'
    return 'done' if 'ai-lab-explainer v1.12' in open(f, encoding='utf-8').read() else 'wip'


def pages_by_folder(root):
    out = {}
    for w in WEEKS:
        for it in w['items']:
            out[it['folder']] = {'folder': it['folder'], 'kind': it['kind'], 'label': it['label'], 'title': it['title'],
                                 'range': it['range'], 'week': w['no'], 'st': _status(root, it['folder'], it['status'])}
    for s in SPECIALS:
        out[s['folder']] = {'folder': s['folder'], 'kind': 'special', 'label': s['label'], 'title': s['title'], 'range': '', 'week': 0,
                            'st': 'done' if s['status'] == 'done' and os.path.exists(os.path.join(root, s['folder'], 'index.html')) else 'plan'}
    return out


def world(root):
    """3D와 안내판이 함께 읽는 데이터."""
    pg = pages_by_folder(root)
    floors = []
    for i, f in enumerate(FLOORS):
        folders = []
        for s in f['st']:
            if s[3] not in folders:
                folders.append(s[3])
        if f['week']:
            for w in WEEKS:
                if w['no'] == f['week']:
                    for it in w['items']:
                        if it['folder'] not in folders:
                            folders.append(it['folder'])
        pages = [pg[x] for x in folders if x in pg]
        sts = [p['st'] for p in pages]
        fst = 'done' if 'done' in sts else 'kept' if 'kept' in sts else 'wip' if 'wip' in sts else 'plan'
        cname, ccol = CHAP[f['chap']]
        floors.append({'i': i, 'fl': f['fl'], 'week': f['week'], 'name': f['name'], 'chap': cname, 'col': ccol, 'process': f['process'], 'desc': f['desc'], 'st': fst,
                       'pages': pages,
                       'stations': [{'type': s[0], 'name': s[1], 'desc': s[2], 'page': s[3], 'sec': s[4], 'st': pg.get(s[3], {}).get('st', 'plan')} for s in f['st']]})
    return {'floors': floors, 'statusKo': STATUS_KO}


def floor_of(folder):
    for i, f in enumerate(FLOORS):
        if any(s[3] == folder for s in f['st']):
            return i
    return None


def control_box(folder=None):
    """추론 공정 제어판. folder가 있으면 그 편이 맡은 단계·다이얼에 불을 켠다."""
    c = CARDS.get(folder) if folder else None
    nums = '①②③④⑤'
    flow = ''.join('<li class="%s"><b>%s %s</b>%s</li>' % ('on' if (c is None or k in c['flow']) else '', nums[i], n, d)
                   for i, (k, n, d) in enumerate(FLOW))
    dl = []
    for k, n, what, eff in DIALS:
        why = (c or {}).get('dials', {}).get(k)
        on = c is None or bool(why)
        dl.append('<li class="%s"><b>%s</b>%s<span class="w">%s</span></li>'
                  % ('on' if on else '', n, '<span class="k">이 편</span>' if why else '', why or (what + ' — ' + eff)))
    if c:
        head = '<h3>그래서 이 편에서 돌리는 다이얼은?</h3><p class="so">%s</p>' % c['so']
        note = '불이 켜진 단계와 다이얼이 이 편이 맡은 자리입니다. 회색은 다른 편에서 다룹니다.'
    else:
        head = ('<h3>그래서, GPU로 LLM을 어떻게 돌리나 — 추론 공정 제어판</h3>'
                '<p class="so">책 한 권을 한 장으로 줄이면 이 순서입니다. 목표를 정하고, 모델의 성질을 보고, 기계를 맞춘 뒤, '
                '다섯 개의 다이얼을 돌리고, 재서 막힌 곳을 찾아 다시 돌립니다. 다이얼마다 <b>모델이 어떻게 일하는지</b> 알아야 '
                '어느 쪽으로 돌릴지 정할 수 있어요. 해설 페이지마다 첫 화면에 이 제어판이 다시 나와, 그 편이 맡은 단계와 다이얼에 불이 켜집니다.</p>')
        note = '업계 말로는 추론 최적화 · 서빙 최적화(inference optimization)라고 부릅니다. 다이얼 다섯은 설명을 위해 묶은 것이며 책의 공식 분류는 아닙니다.'
    return ('<div class="gf-ctl" id="ctl"><div class="box">%s<ol class="flow" aria-label="추론 공정 다섯 단계">%s</ol>'
            '<ul class="dials" aria-label="다섯 다이얼">%s</ul><p class="note">%s</p></div></div>' % (head, flow, ''.join(dl), note))


def _guide_img():
    try:
        import lab
        real = lab.resolve('sia_guide')
        return lab._b64('sia', real, 96) or ''
    except Exception:
        return ''


def _asset(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()


def _scripts(cfg):
    J = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    return ('<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@%s/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@%s/examples/jsm/"}}</script>'
            '<script type="application/json" id="gf-data">%s</script><script type="module">%s</script>') % (THREE_VER, THREE_VER, J, _asset('factory3d.js'))


# 별관 · 발표장 — 안상선이 실제 스터디 날 발표한 슬라이드와 함께 띄운 별지 · 연습 페이지 (해설 페이지와 따로 묶음). 새 발표는 여기에 한 줄 추가.
TALK3 = 'https://adminmrobo.github.io/inference_engineering_study_week_02_textbook_ch02_p3_to_end_slide/'
TALKS = [
    {'week': 3, 'kind': '교재', 'range': '2장 2.3–2.5', 'col': '#5ee39c',
     'title': '병목을 찾아라 — AI 공장은 어디서 막히는가',
     'desc': '속도 · 품질 · 비용의 균형으로 본 병목 찾기. 본편 46장 + 부록 17장, 2.1–2.2 복습 포함.',
     'links': [('슬라이드 열기', TALK3), ('“캐릭터 춤춰” GPU 시뮬레이터', TALK3 + 'gpu_dance_simulator.html')],
     'read': 'week_03_textbook_ch02_p3_to_end/'},
    {'week': 8, 'kind': '교재', 'range': '6장 입출력 유형', 'col': '#ff86b8',
     'title': '다품종 라인 · 쉬운 슬라이드',
     'desc': '그림 읽기(VLM) · 임베딩 · 음성 인식 · 음성 합성 · 그림 · 영상 생성을 움직이는 계기판으로.',
     'links': [('슬라이드 열기', 'week_08_textbook_ch06/slides.html')],
     'read': 'week_08_textbook_ch06/'},
    {'week': 8, 'kind': '교재', 'range': '6장 별지 · 임베딩', 'col': '#ffb3d1',
     'title': '별지 · 하루 마트료시카로 보는 임베딩 줄이기',
     'desc': '하루 그림을 점 1,024 → 256 → 64 → 16개로 줄이며 보는 마트료시카 임베딩 — 인형 열기 · 열지도 · 좌표평면 · 실제 워드벡터.',
     'links': [('별지 열기', 'week_08_textbook_ch06/matryoshka.html')],
     'read': 'week_08_textbook_ch06/'},
    {'week': 9, 'kind': '논문', 'range': 'AgentDojo (NeurIPS 2024)', 'col': '#ef5b5b',
     'title': 'AgentDojo · 쉬운 슬라이드 — 남이 쓴 글은 명령이 아니다',
     'desc': '도구를 쓰는 AI가 남이 쓴 글 속 숨은 명령에 속는지, 세 점수와 방어 넷을 계기판으로.',
     'links': [('슬라이드 열기', 'week_09_article_01/slide/')],
     'read': 'week_09_article_01/'},
    {'week': 9, 'kind': '논문', 'range': 'AgentDojo 연습 도장', 'col': '#f59a6b',
     'title': 'AgentDojo 연습 도장 — 숨은 명령으로 AI 속여 보고, 막아 보기',
     'desc': '레포트 흰 글씨 · 과제 함정 문구 · 시험지 특수 잉크 · 서명한 메일로 AI 비서를 100번 돌려 보고, 방어를 켜 봅니다.',
     'links': [('연습 도장 열기', 'week_09_article_01/dojo/')],
     'read': 'week_09_article_01/'},
]


def talks_hall():
    """건물 바로 옆 별관 — 실제 발표 슬라이드만 모은 곳."""
    cards = ''.join(
        '<article class="gf-talk" style="--c:%s"><p class="gf-talk-tag"><b>%d주차</b> %s · %s</p><h4>%s</h4><p>%s</p>'
        '<div class="gf-talk-go">%s<a class="sub" href="%s">해설 페이지 ↗</a></div></article>'
        % (t['col'], t['week'], t['kind'], t['range'], t['title'], t['desc'],
           ''.join('<a class="%s" href="%s">%s</a>' % ('main' if k == 0 else 'sub', u, lb) for k, (lb, u) in enumerate(t['links'])), t['read'])
        for t in TALKS)
    return ('<div class="gf-hallw"><div class="gf-hall" id="talks" aria-label="별관 · 발표장"><div class="gf-hall-head"><p class="gf-eye">ANNEX · 별관 발표장</p>'
            '<h3>실제 스터디 발표 자료</h3><p>공장 옆 별관입니다. 읽는 해설 페이지와 따로, <b>안상선이 스터디 날 화면에 띄워 직접 발표한 슬라이드</b>와 함께 띄운 별지 · 연습 페이지를 발표 순서대로 모았습니다. '
            '슬라이드는 ← → 로 넘깁니다.</p></div><div class="gf-hall-row">%s</div></div>' % cards)


def index_section(root):
    """목차 첫 화면 — 건물 전체."""
    W = world(root)
    cfg = {'mode': 'building', 'focus': -1, 'page': None, 'base': '', **W}
    from annex_patch import annex_data  # 별관 · 발표장 3D 건물 (annex3d.js)
    cfg['annex'] = annex_data('ko')
    img = _guide_img()
    return ('<style>' + _asset('factory.css') + '</style>'
            '<section class="gf gf-building" id="factory" aria-label="인퍼런스 공장 — 건물 전체">'
            '<div class="gf-head"><p class="gf-eye">INFERENCE FACTORY · 표지</p><h2 class="gf-h">인퍼런스 공장</h2>'
            '<p class="gf-lead">GPU로 답(토큰)을 만들어 내는 공장 하나를 지었습니다. <b>한 층이 한 주차</b>, 같은 색 띠로 묶인 층이 <b>책의 한 장</b>입니다. '
            '아래층부터 올라가면 주문 접수 → 모델 조립 → 병목 진단 → GPU 기계실 → … → 출하장 순서로 책을 다 읽게 됩니다.</p></div>'
            '<div class="gf-grid"><div class="gf-stage"><div class="gf-cv" id="gf-cv" role="img" aria-label="인퍼런스 공장 3D 건물. 층을 누르면 그 층의 공정이 열립니다."></div><div class="gf-labels" id="gf-labels" aria-hidden="true"></div>'
            '<div class="gf-err" id="gf-err">3D 건물을 불러오지 못했습니다 (three.js 연결이나 WebGL 지원 확인). 오른쪽 층 목록으로 그대로 둘러볼 수 있어요.</div>'
            '<div class="gf-tools"><button type="button" class="gf-bt" id="gf-all">건물 전체</button><a class="gf-bt gf-bt-hall" href="#talks">별관 · 발표장 →</a><span class="gf-hint" id="gf-hint">끌어서 돌리기 · 휠로 확대 · 층을 누르면 열림</span></div></div>'
            '<aside class="gf-side"><div class="gf-guide"><img alt="" aria-hidden="true" src="%s"><div><b>인턴 시아 · 층 안내</b><p id="gf-say">어서 오세요. 엘리베이터 버튼으로 층을 고르면 그 층에서 일어나는 공정과 해설을 안내해 드려요. 불이 켜진 층은 지금 읽을 수 있는 층이고, 회색 층은 공사 중이에요.</p></div></div>'
            '<a class="gf-hall-link" href="#talks"><b>별관 · 발표장</b><span>실제 스터디 발표 자료 %d편</span><i>→</i></a>'
            '<div class="gf-lift" id="gf-lift" role="group" aria-label="층 고르기 (엘리베이터)"></div><div class="gf-info" id="gf-info" aria-live="polite"></div>'
            '<div class="gf-legend"><span><i style="background:#5ee39c"></i>연구실판 완성</span><span><i style="background:#82b8ff"></i>원본 그대로</span><span><i style="background:#f1b646"></i>다시 만드는 중</span><span><i style="background:#4a4e6a"></i>공사 중(준비 중)</span></div>'
            '</aside></div>%s%s'
            '<p class="gf-note">설명용 가상 공장입니다. 층과 기계는 책의 장·절과 해설 단계를 공정에 빗댄 것이며 실제 설비 배치가 아닙니다.</p>'
            '</section>' % (img, len(TALKS), talks_hall(), control_box())) + _scripts(cfg)


def floor_block(root, folder):
    """해설 페이지 첫 화면 — 이 페이지가 맡은 층."""
    i = floor_of(folder)
    if i is None:
        return ''
    W = world(root)
    f = W['floors'][i]
    cfg = {'mode': 'floor', 'focus': i, 'page': folder, 'base': '../', **W}
    me = [s for s in f['stations'] if s['page'] == folder]
    img = _guide_img()
    lead = ('여기는 <b>%s %s</b>이에요. %s. 이 해설은 이 층의 기계 %d대를 맡았어요. 번호를 누르면 그 단계로 내려갑니다.'
            % (f['fl'], f['name'], f['process'].split(' — ')[-1].rstrip('.'), len(me)))
    return (START + '<style>' + _asset('factory.css') + '</style>'
            '<section class="gf gf-floor" id="factory" aria-label="인퍼런스 공장 — 이 페이지의 층">'
            '<div class="gf-grid"><div class="gf-stage"><div class="gf-cv" id="gf-cv" role="img" aria-label="%s %s 3D. 번호 붙은 기계가 이 페이지의 단계입니다."></div><div class="gf-labels" id="gf-labels" aria-hidden="true"></div>'
            '<div class="gf-err" id="gf-err">3D 층을 불러오지 못했습니다. 오른쪽 기계 목록으로 그대로 안내받을 수 있어요.</div>'
            '<div class="gf-tools"><a class="gf-bt" href="../index.html#f%d">건물 전체 보기 ↗</a><span class="gf-hint" id="gf-hint">끌어서 돌리기 · 휠로 확대</span></div></div>'
            '<aside class="gf-side"><p class="gf-eye">INFERENCE FACTORY · %s · %s</p><h2 class="gf-h2">%s %s</h2><p class="gf-proc">%s</p>'
            '<div class="gf-guide"><img alt="" aria-hidden="true" src="%s"><div><b>인턴 시아 · 공정 안내</b><p id="gf-say">%s</p></div></div>'
            '<ol class="gf-st" id="gf-st"></ol><div class="gf-mini" id="gf-mini" aria-label="건물 속 위치"></div></aside></div>%s'
            '</section>'
            % (f['fl'], f['name'], i, ('%d주차' % f['week']) if f['week'] else '부록', f['chap'], f['fl'], f['name'], f['process'], img, lead, control_box(folder) if folder in CARDS else '')) + _scripts(cfg) + END


def apply(page_html, root, folder):
    """페이지 HTML에 층 안내를 넣거나 바꾼다. 첫 </nav> 바로 뒤."""
    block = floor_block(root, folder)
    s = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda m: '', page_html, flags=re.S)
    if not block:
        return s
    k = s.find('</nav>')
    if k < 0:
        k = s.find('<body>')
        k = k + len('<body>') if k >= 0 else 0
    else:
        k += len('</nav>')
    return s[:k] + block + s[k:]


def korean_pages(root, folder):
    d = os.path.join(root, folder)
    out = []
    if not os.path.isdir(d):
        return out
    for n in sorted(os.listdir(d)):
        if not n.endswith('.html'):
            continue
        if n == 'index.html' or re.fullmatch(r'\d\d_[a-z_]+\.html', n):  # 언어판(.en.html 등)은 건드리지 않는다
            out.append(os.path.join(d, n))
    return out


if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '../..'
    n = 0
    for f in FLOORS:
        for folder in dict.fromkeys(s[3] for s in f['st']):
            for path in korean_pages(root, folder):
                src = open(path, encoding='utf-8').read()
                new = apply(src, root, folder)
                if new != src:
                    open(path, 'w', encoding='utf-8').write(new)
                n += 1
                print('층 안내', os.path.relpath(path, root), f['fl'], f['name'])
    print(n, '페이지')
