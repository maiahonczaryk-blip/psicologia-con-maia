/* Escenario de Maia: círculo de apartados, su foto flotando al centro y un avatar muy pequeño sobre el apartado elegido. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var stage = $('#stage'), av = $('#av'), body = $('#avBody'), me = $('#me'), orbit = $('#orbit'), deco = $('#deco');
  var API = window.World = { ready: false, layout: null, onPick: null };
  if (!stage || !av) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- apartados ---------- */
  var I = function (p) { return '<svg viewBox="0 0 40 40" aria-hidden="true">' + p + '</svg>'; };
  var ST = [
    { id: 'hacer', num: '01', name: 'Qué aporto', sub: 'Talento, datos e IA', c: 'var(--pink)', pose: 'present',
      ico: I('<path d="M20 5a9 9 0 0 0-5 16.5V26h10v-4.5A9 9 0 0 0 20 5z"/><path d="M16 31h8M17.5 35h5"/>') },
    { id: 'habilidades', num: '02', name: 'Habilidades', sub: 'Psicología, HR Tech e IA', c: '#fff', pose: 'celebrate',
      ico: I('<path d="M20 4l3.6 9.4L33 17l-9.4 3.6L20 30l-3.6-9.4L7 17l9.4-3.6z"/><path d="M31 27l1.3 3.2L35.5 31.5l-3.2 1.3L31 36l-1.3-3.2-3.2-1.3 3.2-1.3z"/>') },
    { id: 'ruta', num: '03', name: 'Trayectoria', sub: 'De la selección al HRBP', c: 'var(--pink)', pose: 'point',
      ico: I('<path d="M20 5v31"/><path d="M20 9h11l3 4-3 4H20M20 20H9l-3 4 3 4h11"/>') },
    { id: 'xilema', num: '04', name: 'Xilema', sub: 'Consultoría internacional', c: 'var(--blue)', dark: 1, pose: 'tablet',
      ico: I('<circle cx="20" cy="20" r="14"/><path d="M6 20h28M20 6c5 5 5 23 0 28M20 6c-5 5-5 23 0 28"/>') },
    { id: 'proyectos', num: '05', name: 'Proyectos', sub: 'People Analytics, apps e IA', c: 'var(--sun)', pose: 'thumbs',
      ico: I('<path d="M6 34h28"/><rect x="9" y="20" width="6" height="14" rx="1.5"/><rect x="17" y="10" width="6" height="24" rx="1.5"/><rect x="25" y="16" width="6" height="18" rx="1.5"/>') },
    { id: 'speaker', num: '06', name: 'Speaker', sub: 'Ponencias y eventos', c: 'var(--sun)', pose: 'present',
      ico: I('<rect x="14" y="4" width="12" height="20" rx="6"/><path d="M9 20a11 11 0 0 0 22 0M20 31v5M14 36h12"/>') },
    { id: 'formacion', num: '07', name: 'Formación', sub: 'Máster y tesis publicada', c: '#fff', pose: 'think',
      ico: I('<path d="M3 15l17-8 17 8-17 8z"/><path d="M10 19v8c0 3 20 3 20 0v-8M37 15v10"/>') },
    { id: 'contacto', num: '08', name: 'Contacto', sub: 'Hablemos', c: 'var(--pink)', pose: 'wave',
      ico: I('<rect x="5" y="9" width="30" height="22" rx="3"/><path d="M5 12l15 11 15-11"/>') }
  ];
  var N = ST.length, byId = {};
  ST.forEach(function (s, i) {
    var b = document.createElement('button');
    b.className = 'stn' + (s.dark ? ' dark' : ''); b.dataset.go = s.id; b.style.setProperty('--i', i); b.style.setProperty('--c', s.c);
    b.setAttribute('aria-label', s.name);
    b.innerHTML = '<span class="stn-in"><span class="stn-ico">' + s.ico + '</span><span class="stn-lbl"><i>' + s.num + '</i>' + s.name + '</span><span class="stn-sub">' + s.sub + '</span></span>';
    stage.insertBefore(b, av); s.el = b; s.idx = i; byId[s.id] = s;
  });

  /* ---------- poses ---------- */
  var POSES = ['idle', 'wave', 'point', 'tablet', 'thumbs', 'present', 'think', 'celebrate', 'coffee'], bad = {};
  POSES.forEach(function (p) {
    var im = new Image(); im.className = 'pose'; im.dataset.pose = p; im.alt = ''; im.draggable = false;
    im.onerror = function () { bad[p] = 1; im.remove(); };
    im.src = p === 'idle' ? 'assets/avatar/bust.png' : 'assets/avatar/' + p + '.png';
    body.appendChild(im);
  });
  var pose = null;
  function setPose(p) {
    if (bad[p]) p = 'idle'; if (p === pose) return; pose = p;
    $$('.pose', body).forEach(function (i) { i.classList.toggle('on', i.dataset.pose === p); });
    body.classList.remove('pop'); void body.offsetWidth; body.classList.add('pop');
  }
  setPose('wave');

  /* ---------- geometría ---------- */
  var G = null, state = { id: null }, walking = false, curA = 0, shown = false, mv = 0;
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ang(i) { return -Math.PI / 2 + i * 2 * Math.PI / N; }
  function geometry() {
    var W = innerWidth, f = API.layout ? API.layout() : { x0: 0, y0: 0, x1: innerWidth, y1: innerHeight };
    var fw = Math.max(200, f.x1 - f.x0), fh = Math.max(200, f.y1 - f.y0), mobile = W <= 1100, small = W <= 600;
    var g = { f: f, fw: fw, fh: fh, mobile: mobile };
    g.cx = (f.x0 + f.x1) / 2; g.cy = (f.y0 + f.y1) / 2;
    var hs = small ? 38 : (mobile ? 64 : 71), hw = small ? 46 : (mobile ? 64 : 74);
    g.rx = Math.max(90, fw / 2 - hw - 10); g.ry = Math.max(90, fh / 2 - hs - 12);
    g.ph = Math.max(110, Math.min(g.ry * 1.42, (g.rx * 0.86) / 0.687, 2 * (g.ry - hs - 8), 520)); g.pw = g.ph * 0.687;
    g.avH = clamp(Math.min(g.rx, g.ry) * 0.3, small ? 54 : 62, small ? 66 : 80);
    g.tile = small ? 50 : (mobile ? 72 : 84); g.small = small;
    return g;
  }
  function ringPt(a) { return { x: G.cx + G.rx * Math.cos(a), y: G.cy + G.ry * Math.sin(a) + 4 }; }
  function put(a, h) {
    var p = ringPt(a), iconTop = p.y - (G.tile + (G.small ? 28 : 52)) / 2, feetY = Math.max(iconTop + 9, 80 + h);
    av.style.left = p.x.toFixed(1) + 'px'; av.style.top = feetY.toFixed(1) + 'px'; av.style.height = h.toFixed(1) + 'px'; av.style.width = (h * 0.72).toFixed(1) + 'px';
  }
  function place(instant) {
    G = geometry();
    orbit.style.left = G.cx + 'px'; orbit.style.top = G.cy + 'px'; orbit.style.width = G.rx * 2 + 'px'; orbit.style.height = G.ry * 2 + 'px';
    ST.forEach(function (s, i) { var p = ringPt(ang(i)); s.el.style.left = p.x.toFixed(1) + 'px'; s.el.style.top = p.y.toFixed(1) + 'px'; });
    if (me) { me.style.left = (G.cx - G.pw / 2).toFixed(1) + 'px'; me.style.top = (G.cy - G.ph / 2).toFixed(1) + 'px'; me.style.width = G.pw.toFixed(1) + 'px'; me.style.height = G.ph.toFixed(1) + 'px'; }
    if (deco) {
      var L = $$('.dleaf', deco), spots = [[G.cx - G.pw * 0.78, G.cy + G.ph * 0.18, 100, -28], [G.cx + G.pw * 0.42, G.cy - G.ph * 0.5, 80, 38], [G.cx + G.pw * 0.5, G.cy + G.ph * 0.28, 90, 190]];
      L.forEach(function (l, i) { var sp = spots[i]; l.style.left = sp[0] + 'px'; l.style.top = sp[1] + 'px'; l.style.width = sp[2] + 'px'; l.style.rotate = sp[3] + 'deg'; l.style.opacity = G.mobile && i ? 0 : ''; });
    }
    if (!walking) { if (state.id) { curA = ang(byId[state.id].idx); put(curA, G.avH); showAv(true); } else showAv(false); }
  }
  API.place = place;
  function showAv(on) { shown = on; av.classList.toggle('hide', !on); }
  var rs; addEventListener('resize', function () { clearTimeout(rs); rs = setTimeout(function () { place(false); }, 80); });
  if (window.ResizeObserver) { var ro = new ResizeObserver(function () { place(false); }); var hb = $('#hub'); if (hb) ro.observe(hb); }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { place(true); });
  addEventListener('load', function () { place(true); });

  /* ---------- movimiento sobre el círculo ---------- */
  function hop() { av.classList.remove('hopnow'); void av.offsetWidth; av.classList.add('hopnow'); }
  function markCur(id) { $$('.stn').forEach(function (b) { b.classList.toggle('on-av', b.dataset.go === id); }); }
  function travel(id, cb) {
    var s = byId[id]; if (!G) place(true);
    var a1 = ang(s.idx), my = ++mv;
    if (!shown) { curA = a1; put(a1, G.avH); showAv(true); state.id = id; markCur(id); setPose(s.pose); hop(); if (cb) cb(); return; }
    var a0 = curA, d = a1 - a0; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
    walking = true; state.id = id; markCur(id); setPose('point'); av.classList.add('walk');
    var dur = reduce ? 40 : clamp(Math.abs(d) * 520, 450, 2200), t0 = performance.now(), lastX = parseFloat(av.style.left) || 0;
    (function step(now) {
      if (my !== mv) { walking = false; av.classList.remove('walk'); return; }
      var p = Math.min(1, (now - t0) / dur), e = p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2; curA = a0 + d * e; put(curA, G.avH);
      var x = parseFloat(av.style.left); if (Math.abs(x - lastX) > 0.4) av.classList.toggle('flip', x < lastX); lastX = x;
      if (p < 1) requestAnimationFrame(step);
      else { walking = false; av.classList.remove('walk', 'flip'); curA = a1; hop(); setPose(s.pose); place(false); if (cb) cb(); }
    })(t0);
  }
  API.goTo = function (id, cb) { if (!byId[id]) { if (cb) cb(); return; } travel(id, cb); };
  API.home = function (cb) { ++mv; walking = false; av.classList.remove('walk', 'flip'); state.id = null; markCur(null); showAv(false); setTimeout(function () { if (cb) cb(); }, 250); };
  API.cover = function () { place(false); };
  API.state = state;

  /* ---------- vida propia (suave) ---------- */
  var rnd = ['wave', 'think', 'thumbs', 'tablet', 'celebrate', 'point'], ri = 0;
  setInterval(function () { if (document.hidden || walking || !state.id) return; var p = rnd[ri++ % rnd.length]; setPose(p); hop(); setTimeout(function () { if (!walking && state.id) setPose(byId[state.id].pose); }, 3600); }, 7000);

  /* ---------- interacción ---------- */
  var ci = 0, celeb = ['celebrate', 'thumbs', 'wave'];
  av.addEventListener('click', function (e) { if (walking) return; setPose(celeb[ci++ % celeb.length]); hop(); window.dispatchEvent(new CustomEvent('avatar-click', { detail: { x: e.clientX, y: e.clientY } })); });
  if (me) me.addEventListener('click', function (e) { me.classList.remove('wig'); void me.offsetWidth; me.classList.add('wig'); window.dispatchEvent(new CustomEvent('avatar-click', { detail: { x: e.clientX, y: e.clientY } })); });

  place(true);
  API.ready = true; document.documentElement.classList.add('has-stage');
})();
