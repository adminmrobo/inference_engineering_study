
  // ---- 별관 · 발표장 (건물 전체 화면에만) — 공장 왼쪽 옆 낮은 건물. 누르면 아래 발표장 카드로 내려간다 ----
  const AN = MODE === 'building' && D.annex ? (() => {
    const A = D.annex, TK = A.talks || [];
    const S = 1.3, AW = 10, AD = 7.4, AH = 4.6, AXc = -FW / 2 - 2.6 - AW / 2 * S, AZc = .8;
    const g = new THREE.Group(); g.position.set(AXc, 0, AZc); g.scale.setScalar(S); scene.add(g);
    const parts = [];
    const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .7, metalness: .08, ...o });
    const G = (c, k = .8, o = {}) => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: k, roughness: .4, ...o });
    const box = (w, h, d, m, x, y, z, p = g) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof m === 'string' ? M(m) : m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); parts.push(o); return o; };
    // 바닥판 · 뒤벽 · 왼벽 (앞과 오른쪽은 유리)
    box(AW + .6, .3, AD + .6, '#2a2d42', 0, -.15, 0);
    const wm = M('#23263a', { transparent: true, opacity: .94 });
    box(AW, AH, .16, wm, 0, AH / 2, -AD / 2 + .08);
    box(.16, AH, AD, wm, -AW / 2 + .08, AH / 2, 0);
    const glass = M('#82b8ff', { transparent: true, opacity: .12, depthWrite: false });
    box(AW, AH - .5, .05, glass, 0, (AH - .5) / 2 + .5, AD / 2 - .05);
    box(.05, AH - .5, AD, glass, AW / 2 - .05, (AH - .5) / 2 + .5, 0);
    [[AW / 2 - .15, AD / 2 - .15], [-AW / 2 + .15, AD / 2 - .15], [AW / 2 - .15, -AD / 2 + .15]].forEach(([x, z]) => box(.3, AH, .3, '#4a4f6e', x, AH / 2, z));
    // 둥근 지붕 (반원통, 앞뒤로 길게)
    const rf = new THREE.Mesh(new THREE.CylinderGeometry(AW / 2 + .3, AW / 2 + .3, AD + .5, 28, 1, true, -PI / 2, PI), M('#9fc4ff', { side: THREE.DoubleSide, transparent: true, opacity: .16, depthWrite: false }));
    rf.rotation.x = -PI / 2; rf.scale.set(1, 1, .32); rf.position.set(0, AH, 0); g.add(rf); parts.push(rf);
    for (let k = 0; k < 5; k++) { const rib = new THREE.Mesh(new THREE.TorusGeometry(AW / 2 + .3, .07, 6, 28, PI), M('#6c7192')); rib.scale.set(1, .32, 1); rib.position.set(0, AH, -AD / 2 - .2 + k * (AD + .4) / 4); rib.castShadow = true; g.add(rib); parts.push(rib); }
    // 지붕 처마 불빛 · 앞 간판
    box(AW + .5, .1, .1, G('#f1b646', .9), 0, AH + .02, AD / 2 + .2);
    box(4.6, .7, .14, '#1b1d2b', 0, AH + .55, AD / 2 + .15);
    box(4.3, .46, .04, G('#f1b646', .55), 0, AH + .55, AD / 2 + .24);
    // 무대 · 큰 화면
    box(7.2, .45, 2.2, '#5d6386', 0, .22, -AD / 2 + 1.35);
    box(7.2, .06, .06, G('#f1b646', 1), 0, .47, -AD / 2 + 2.45);
    box(6.2, 2.9, .14, '#1b1d2b', 0, 2.55, -AD / 2 + .25);
    const scrM = G(TK[0] ? TK[0].col : '#82b8ff', .7); const scr = box(5.8, 2.55, .04, scrM, 0, 2.55, -AD / 2 + .34);
    const bars = [0, 1, 2, 3].map(k => box(.42, .3 + k * .28, .03, G('#ffffff', .35, { transparent: true, opacity: .8 }), -1.6 + k * .6, 1.55 + (.3 + k * .28) / 2, -AD / 2 + .37));
    const pBar = box(5.8, .08, .04, G('#ffffff', .9), 0, 1.34, -AD / 2 + .37);
    // 연단 · 발표자
    box(.8, 1.0, .6, '#8a6f55', 2.4, .95, -AD / 2 + 1.6);
    box(.6, .04, .4, G('#82b8ff', .5), 2.4, 1.47, -AD / 2 + 1.55);
    box(.38, .8, .3, '#b07cff', 1.75, .85, -AD / 2 + 1.5);
    { const h = new THREE.Mesh(new THREE.SphereGeometry(.2, 14, 10), M('#f1d9c2')); h.position.set(1.75, 1.47, -AD / 2 + 1.5); h.castShadow = true; g.add(h); parts.push(h); }
    // 객석 (발표 수만큼 줄 색을 바꿔 칠함)
    const seats = [];
    for (let r = 0; r < 4; r++) for (let c = 0; c < 8; c++) {
      const s = box(.5, .45, .45, M('#4a4f6e'), -3.15 + c * .9, .23, -.2 + r * 1.05);
      box(.5, .5, .1, '#3d425e', -3.15 + c * .9, .6, -.2 + r * 1.05 + .2);
      seats.push(s);
    }
    // 앞 깃발: 발표 하나에 하나
    const flags = TK.map((t, k) => {
      const x = AW / 2 - 1.2 - k * 1.3;
      box(.06, 2.6, .06, '#a7abc4', x, 1.3, AD / 2 + .75);
      return box(.7, 1.0, .04, G(t.col, .55), x + .38, 2.05, AD / 2 + .75);
    });
    // 이음 통로 (별관 → 공장 1층)
    const gap = (-FW / 2) - (AXc + AW / 2 * S);
    const br = new THREE.Group(); br.position.set(AXc + AW / 2 * S + gap / 2, 0, -1.2); scene.add(br);
    box(gap, .2, 1.6, '#2a2d42', 0, 1.6, 0, br); box(gap, .9, .06, glass, 0, 2.15, .78, br); box(gap, .9, .06, glass, 0, 2.15, -.78, br); box(gap, .12, 1.6, '#3d425e', 0, 2.65, 0, br);
    box(gap, .05, .05, G('#f1b646', .8), 0, 1.72, .8, br);
    parts.forEach(o => { o.userData.annex = true; pick.push(o); });
    // 바깥선 (가리키면 켜짐)
    const ol = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(AW + .7, AH + 1.8, AD + .7)), new THREE.LineBasicMaterial({ color: '#f1b646', transparent: true, opacity: 0 }));
    ol.position.y = (AH + 1.8) / 2 - .3; g.add(ol);
    // 라벨
    if (!document.getElementById('gf-ax-css')) { const st = document.createElement('style'); st.id = 'gf-ax-css';
      st.textContent = '.gf-lb.ax{transform:translate(-50%,-100%);background:rgba(37,30,14,.9);border:1px solid #f1b646;border-radius:9px;padding:4px 10px;color:#ffe3a8;text-align:center;box-shadow:0 0 14px rgba(241,182,70,.25)}.gf-lb.ax b{display:block;font-size:13px;color:#ffd060}.gf-lb.ax small{color:#e8d3a8;font-size:11.5px}.gf-lb.ax .now{display:block;font-size:11.5px;color:#fff;margin-top:2px}.gf-lb.ax.dim{opacity:.45}@media (max-width:600px){.gf-lb.ax small,.gf-lb.ax .now{display:none}}';
      document.head.appendChild(st); }
    const lb = document.createElement('div'); lb.className = 'gf-lb ax';
    lb.innerHTML = '<b>' + esc(A.name) + '</b><small>' + esc(A.sub) + '</small>';
    lb.addEventListener('click', () => go()); lb.addEventListener('mouseenter', () => hov(true)); lb.addEventListener('mouseleave', () => hov(false)); LBL.appendChild(lb);
    const sl = document.createElement('span'); sl.className = 'now'; lb.appendChild(sl);
    let on = false, cur = -1;
    function hov(v) { on = v; }
    function go() { const e = document.getElementById(A.href ? A.href.slice(1) : 'talks'); if (e) e.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); }
    function tick(T, k, place) {
      ol.material.opacity += ((on ? .95 : 0) - ol.material.opacity) * k;
      const n = TK.length, i = n ? Math.floor(T / 4) % n : -1, ph = (T % 4) / 4;
      if (i !== cur && i >= 0) { cur = i; scrM.color.set(TK[i].col); scrM.emissive.set(TK[i].col); sl.innerHTML = '▶ ' + esc(TK[i].wk) + ' · ' + esc(TK[i].title.split(/ [—·] /)[0]);
        seats.forEach((s, j) => s.material.color.set(j % 3 === i % 3 ? TK[i].col : '#4a4f6e')); flags.forEach((f, j) => f.material.emissiveIntensity = j === i ? 1.1 : .35); }
      pBar.scale.x = Math.max(.02, ph); pBar.position.x = -2.9 * (1 - ph);
      bars.forEach((b, j) => b.scale.y = .55 + .45 * Math.abs(Math.sin(T * 1.3 + j)));
      const dim = sel >= 0;
      place(lb, AXc, AH * S + 4.2, AZc); lb.classList.toggle('dim', dim);
    }
    return { tick, go, hov, x0: AXc - AW / 2 * S - 2.5, z0: AZc - AD / 2 * S, z1: AZc + (AD / 2 + 1) * S };
  })() : null;
