# -*- coding: utf-8 -*-
"""별관 · 발표장 카드(#talks)와 옆 안내 링크 글자를 표지 7개(index*.html)에 다시 그린다. 몇 번 돌려도 같은 결과.
사용: 저장소 루트에서 python3 tools/lab_build/hall_patch.py && python3 tools/lab_build/annex_patch.py
새 발표 · 별지를 더할 땐 factory.TALKS 와 talks_i18n.py 의 t 목록(같은 순서)을 함께 늘린다."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory
from annex_patch import I18N

HALL = re.compile(r'<div class="gf-hallw"><div class="gf-hall" id="talks".*?</div></div>(?:</div>)?(?=<div class="gf-ctl")', re.S)
LINK = re.compile(r'(<a class="gf-hall-link" href="#talks"><b>[^<]*</b><span>)[^<]*(</span>)')

def hall(lang):
    T = factory.TALKS
    if lang == 'ko':
        return factory.talks_hall(), '실제 스터디 발표 자료 %d편' % len(T)
    d = I18N[lang]; cards = ''
    for t, x in zip(T, d['t']):
        rg, ti, de = x[:3]; op = x[3] if len(x) > 3 else d['open']
        rd = t['read'] + ('index.%s.html' % lang if os.path.exists(t['read'] + 'index.%s.html' % lang) else '')
        links = ''.join('<a class="%s" href="%s">%s</a>' % ('main' if k == 0 else 'sub', u, op if k == 0 else d['sim']) for k, (lb, u) in enumerate(t['links']))
        cards += ('<article class="gf-talk" style="--c:%s"><p class="gf-talk-tag"><b>%s</b> %s · %s</p><h4>%s</h4><p>%s</p>'
                  '<div class="gf-talk-go">%s<a class="sub" href="%s">%s</a></div></article>'
                  % (t['col'], d['wk'] % t['week'], d['kind'][t['kind']], rg, ti, de, links, rd, d['read']))
    h = ('<div class="gf-hallw"><div class="gf-hall" id="talks" aria-label="%s"><div class="gf-hall-head"><p class="gf-eye">%s</p><h3>%s</h3><p>%s</p></div>'
         '<div class="gf-hall-row">%s</div></div></div>' % (d['lt'], d['eye'], d['h'], d['p'], cards))
    return h, d['ls'] % len(T)

if __name__ == '__main__':
    assert len(factory.TALKS) == len(next(iter(I18N.values()))['t'])
    for lang in ['ko', 'en', 'zh', 'ja', 'uz', 'ru', 'vi']:
        path = 'index.html' if lang == 'ko' else 'index.%s.html' % lang
        s = open(path, encoding='utf-8').read(); h, ls = hall(lang)
        assert len(HALL.findall(s)) == 1 and len(LINK.findall(s)) == 1, path
        s = HALL.sub(lambda m: h, s); s = LINK.sub(lambda m: m.group(1) + ls + m.group(2), s)
        open(path, 'w', encoding='utf-8').write(s); print(path, 'ok')
