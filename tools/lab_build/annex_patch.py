# -*- coding: utf-8 -*-
"""별관 · 발표장 3D 건물을 factory3d.js 와 표지(index*.html) 7개에 넣는다. 몇 번 돌려도 같은 결과.
사용: 저장소 루트에서 python3 tools/lab_build/annex_patch.py
새 발표를 더할 땐 factory.TALKS(와 talks_i18n.py 의 번역)만 늘리고 다시 돌리면 3D 별관 화면·깃발도 따라 늘어난다."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory

MARK0, MARK1 = '// <annex3d>', '// </annex3d>'
CODE = MARK0 + open(os.path.join(HERE, 'annex3d.js'), encoding='utf-8').read() + '  ' + MARK1 + '\n'

def patch_js(js):
    js = re.sub(re.escape(MARK0) + '.*?' + re.escape(MARK1) + '\n', '', js, flags=re.S)
    rep = [
        ("if (MODE === 'floor') { shaft.material.opacity = .05; }\n", "if (MODE === 'floor') { shaft.material.opacity = .05; }\n" + CODE),
        ("for (const x of [-FW / 2 - .4, FW / 2 + xr]) for (const y of [y0, y1]) for (const z of [-FD / 2, FD / 2 + .4]) {",
         "for (const x of [AN && sel < 0 ? AN.x0 : -FW / 2 - .4, FW / 2 + xr]) for (const y of [y0, y1]) for (const z of [AN && sel < 0 ? Math.min(-FD / 2, AN.z0) : -FD / 2, AN && sel < 0 ? Math.max(FD / 2 + .4, AN.z1) : FD / 2 + .4]) {"),
        ("const u = hit(e); if (!u) { if (MODE === 'building' && sel >= 0) select(-1); return; }",
         "const u = hit(e); if (!u) { if (MODE === 'building' && sel >= 0) select(-1); return; }\n    if (u.annex) { AN && AN.go(); return; }"),
        ("renderer.domElement.style.cursor = u ? 'pointer' : 'grab';", "renderer.domElement.style.cursor = u ? 'pointer' : 'grab'; AN && AN.hov(!!(u && u.annex));"),
        ("renderer.domElement.addEventListener('pointerleave', () => setHot(-1));", "renderer.domElement.addEventListener('pointerleave', () => { setHot(-1); AN && AN.hov(false); });"),
        ("    });\n  }\n  let dragging = false;", "    });\n    AN && AN.tick(T, k, place);\n  }\n  let dragging = false;"),
    ]
    for a, b in rep:
        if b in js:
            continue
        assert js.count(a) == 1, a[:60]
        js = js.replace(a, b)
    return js

def annex_data(lang):
    T = factory.TALKS
    if lang == 'ko':
        return {'name': '별관 · 발표장', 'sub': '실제 발표 슬라이드 %d편 · 누르면 이동' % len(T), 'href': '#talks',
                'talks': [{'wk': '%d주차' % t['week'], 'col': t['col'], 'title': t['title']} for t in T]}
    d = I18N[lang]
    return {'name': d['lt'], 'sub': d['ls'] % len(T), 'href': '#talks',
            'talks': [{'wk': d['wk'] % t['week'], 'col': t['col'], 'title': x[1]} for t, x in zip(T, d['t'])]}

def load_i18n():
    src = open(os.path.join(HERE, 'talks_i18n.py'), encoding='utf-8').read()
    src = src[:src.index('\ncss=')]  # 번역 표만 읽는다 (아래쪽 1회용 쓰기 부분은 실행하지 않음)
    ns = {}; exec(src.replace("sys.path.insert(0,'tools/lab_build')", 'pass'), ns); return ns['T']
I18N = load_i18n()

if __name__ == '__main__':
    p = os.path.join(HERE, 'factory3d.js'); s = open(p, encoding='utf-8').read(); n = patch_js(s)
    if n != s: open(p, 'w', encoding='utf-8').write(n)
    print('factory3d.js ok')
    for lang in ['ko', 'en', 'zh', 'ja', 'uz', 'ru', 'vi']:
        path = 'index.html' if lang == 'ko' else 'index.%s.html' % lang
        s = open(path, encoding='utf-8').read()
        i = s.index('<script type="module">') + len('<script type="module">'); j = s.index('</script>', i)
        s = s[:i] + patch_js(s[i:j]) + s[j:]
        m = re.search(r'(<script type="application/json" id="gf-data">)(.*?)(</script>)', s, re.S)
        cfg = json.loads(m.group(2)); cfg['annex'] = annex_data(lang)
        s = s[:m.start(2)] + json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
        open(path, 'w', encoding='utf-8').write(s); print(path, 'ok')
