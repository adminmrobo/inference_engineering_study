# -*- coding: utf-8 -*-
"""8주차 슬라이드 ⑨ 실제 사례 그림 준비 — ai_series_03 · drawing_lab_local_qwen21 저장소의 실제 결과를 작은 WebP로 복사.
사용: python3 s_ch06_assets.py <ai_series_03 경로> <drawing_lab_local_qwen21 경로> <스터디 북 루트>"""
import os, sys, json, csv
from PIL import Image
A, D, ROOT = sys.argv[1:4]
OUT = os.path.join(ROOT, 'week_08_textbook_ch06', 'assets', 'real'); os.makedirs(OUT, exist_ok=True)
def save(src, name, box):
    im = Image.open(src).convert('RGB'); im.thumbnail(box, Image.LANCZOS)
    im.save(os.path.join(OUT, name), 'WEBP', quality=82, method=6); return im.size
log = {}
for k in ['01', '05', '10', '15', '20', '25']:
    for kind, box in [('guess', (300, 440)), ('noise', (300, 440)), ('face', (260, 210)), ('turn', (130, 260))]:
        log[f'{kind}_{k}'] = save(os.path.join(A, 'assets/img/steps', f'{kind}_{k}.webp'), f'{kind}_{k}.webp', box)
strip = Image.open(os.path.join(A, 'data/run_2026-12-17_1510/steps_strip_full.png')).convert('RGB')
W = strip.width // 4
for i, n in enumerate([10, 15, 20, 25]):
    c = strip.crop((i * W + 2, 34, (i + 1) * W - 8, strip.height)); c.save(os.path.join(OUT, f'full_{n}.webp'), 'WEBP', quality=85, method=6); log[f'full_{n}'] = c.size
for n in ['haru_full_local', 'haru_roundtrip']:
    log[n] = save(os.path.join(A, 'assets/img/ex', n + '.webp'), n + '.webp', (300, 440))
for k in ['m1_1a', 'm2_1a', 'd1_1a', 'm5_1a']:
    log['p2511_' + k] = save(os.path.join(D, 'assets/img/ref2511', k + '.webp'), 'p2511_' + k + '.webp', (320, 470))
    log['p21_' + k] = save(os.path.join(D, 'assets/img/qwen21_same', k + '.webp'), 'p21_' + k + '.webp', (320, 470))
g = []
with open(os.path.join(A, 'data/gpu_log_2026-12-17_0134.csv'), encoding='utf-8') as f:
    r = csv.reader(f); next(r)
    for row in r:
        g.append([row[0].split(' ')[1][:8], int(row[1]), float(row[2].split()[0]), int(row[3].split()[0]), int(row[4].split()[0]), int(row[5].split()[0])])
json.dump(g, open(os.path.join(OUT, 'gpu_log.json'), 'w'), ensure_ascii=False)
print(len(log), 'images,', len(g), 'gpu rows')
