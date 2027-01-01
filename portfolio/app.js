(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const body = document.body;

  /* ---------- Confeti ---------- */
  const fx = $('#fx');
  function burst(x, y) {
    const em = ['✦', '💙', '✨', '🌿', '💗', '⭐', '🧱'];
    for (let i = 0; i < 16; i++) {
      const p = document.createElement('i'); p.textContent = em[i % em.length];
      p.style.left = x + 'px'; p.style.top = y + 'px';
      const a = Math.random() * Math.PI * 2, d = 60 + Math.random() * 120;
      p.style.setProperty('--dx', Math.cos(a) * d + 'px'); p.style.setProperty('--dy', Math.sin(a) * d - 40 + 'px'); p.style.setProperty('--rot', (Math.random() * 360 - 180) + 'deg');
      fx.appendChild(p); setTimeout(() => p.remove(), 1400);
    }
  }
  if (!reduce) addEventListener('avatar-click', (e) => burst(e.detail.x, e.detail.y));

  /* ---------- Cursor ---------- */
  const cur = $('#cursor');
  if (fine && cur && !reduce) {
    let cx = -100, cy = -100, tx = -100, ty = -100;
    addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') { cur.classList.remove('show'); return; } tx = e.clientX; ty = e.clientY; cur.classList.add('show'); cur.classList.toggle('big', !!e.target.closest('a,button,[role=button],.polaroid,.sticky,canvas,.stamp,.pi,.stn,.av')); });
    document.documentElement.addEventListener('mouseleave', () => cur.classList.remove('show'));
    const mv = () => { cx += (tx - cx) * .2; cy += (ty - cy) * .2; cur.style.transform = `translate(${cx - cur.offsetWidth / 2}px,${cy - cur.offsetHeight / 2}px)`; requestAnimationFrame(mv); };
    mv();
  }

  /* ---------- Post-its arrastrables ---------- */
  $$('[data-drag]').forEach(el => {
    let sx, sy, ox = 0, oy = 0, on = false;
    el.addEventListener('pointerdown', (e) => { on = true; sx = e.clientX; sy = e.clientY; el.setPointerCapture(e.pointerId); el.classList.add('drag'); });
    el.addEventListener('pointermove', (e) => { if (!on) return; el.style.translate = `${ox + e.clientX - sx}px ${oy + e.clientY - sy}px`; });
    const up = (e) => { if (!on) return; on = false; ox += e.clientX - sx; oy += e.clientY - sy; el.classList.remove('drag'); };
    el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  });

  /* ---------- Navegación: la minifigura camina y se abre el panel ---------- */
  const order = ['hacer', 'habilidades', 'ruta', 'xilema', 'proyectos', 'speaker', 'formacion', 'contacto'];
  const names = { hacer: 'Qué aporto', habilidades: 'Habilidades', ruta: 'Trayectoria', xilema: 'Xilema', proyectos: 'Proyectos', speaker: 'Speaker', formacion: 'Formación', contacto: 'Contacto' };
  const panels = {}; order.forEach(id => panels[id] = $('#p-' + id));
  order.forEach((id, i) => {
    const nav = document.createElement('div'); nav.className = 'p-nav';
    const pv = order[(i + order.length - 1) % order.length], nx = order[(i + 1) % order.length];
    nav.innerHTML = `<button data-go="${pv}">← ${names[pv]}</button><button data-go="inicio">🏠 Al mundo</button><button data-go="${nx}">${names[nx]} →</button>`;
    panels[id].appendChild(nav);
  });
  const figs = { hacer: ['present', 'thumbs'], habilidades: ['celebrate', 'tablet'], ruta: ['point', 'wave'], xilema: ['tablet', 'point'], proyectos: ['thumbs', 'present'], speaker: ['present', 'celebrate'], formacion: ['think', 'celebrate'], contacto: ['wave', 'coffee'] };
  order.forEach(id => {
    const w = document.createElement('div'); w.className = 'pose-fig'; w.setAttribute('aria-hidden', 'true');
    const tg = document.createElement('span'); tg.className = 'figtag'; tg.textContent = 'La MaIA'; w.appendChild(tg);
    figs[id].forEach((p, k) => { const im = new Image(); im.alt = ''; im.className = k ? 'b' : 'a'; im.src = 'assets/avatar/' + p + '.png'; im.onerror = () => im.remove(); w.appendChild(im); });
    panels[id].prepend(w);
  });
  let current = 'inicio', token = 0, openId = null;

  function setActive(id) {
    current = id;
    $$('.pill-nav a[data-go],.tabbar a[data-go]').forEach(a => a.classList.toggle('on', a.dataset.go === id));
    $$('.stn').forEach(b => b.classList.toggle('cur', b.dataset.go === id));
  }
  function fly(panel) {
    $$('[data-fly]', panel).forEach((el, i) => {
      el.style.setProperty('--fx', ((Math.random() * 2 - 1) * 520).toFixed(0) + 'px'); el.style.setProperty('--fy', ((Math.random() * 2 - 1) * 380).toFixed(0) + 'px');
      el.style.setProperty('--fr', ((Math.random() * 2 - 1) * 40).toFixed(0) + 'deg'); el.style.setProperty('--fd', (i * 0.06).toFixed(2) + 's');
      el.classList.remove('flyin'); void el.offsetWidth; if (!reduce) el.classList.add('flyin');
    });
  }
  function counters(panel) {
    $$('[data-count]', panel).forEach(el => {
      const to = +el.dataset.count, pre = el.dataset.prefix || '';
      if (reduce) { el.textContent = pre + to; return; }
      const t0 = performance.now(), dur = 1500;
      const step = (t) => { const p = Math.min(1, (t - t0) / dur); el.textContent = pre + Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    });
  }
  const hideT = {};
  function hidePanel(id) {
    const p = panels[id]; if (!p) return;
    p.classList.remove('open'); p.classList.add('closing'); clearTimeout(hideT[id]);
    $$('video', p).forEach(v => v.pause());
    hideT[id] = setTimeout(() => { p.hidden = true; p.classList.remove('closing'); }, 320);
  }
  function openPanel(id) {
    const p = panels[id]; if (!p) return;
    if (openId && openId !== id) hidePanel(openId);
    clearTimeout(hideT[id]);
    p.hidden = false; p.classList.remove('closing'); p.classList.add('open'); p.scrollTop = 0; openId = id;
    body.classList.add('has-panel'); fly(p); if (id === 'ruta' || id === 'speaker' || id === 'xilema') counters(p);
    $$('video[data-auto]', p).forEach(v => { const pr = v.play(); if (pr && pr.catch) pr.catch(() => { }); });
    if (window.World && World.cover) { World.cover(true); World.place(false); }
    setActive(id);
    try { history.replaceState(null, '', '#' + id); } catch (e) { }
    const c = $('.p-close', p); if (c) setTimeout(() => c.focus({ preventScroll: true }), 650);
  }
  function closePanel() {
    if (!openId) return; hidePanel(openId); openId = null; body.classList.remove('has-panel');
    if (window.World && World.cover) World.cover(false);
  }
  function go(id) {
    if (!id) id = 'inicio';
    if (id === current && (id === 'inicio' || openId === id)) return;
    ++token;
    if (!window.World || !World.ready) { if (id === 'inicio') { closePanel(); setActive('inicio'); } else openPanel(id); return; }
    if (id === 'inicio') {
      closePanel(); setActive('inicio');
      World.home(() => { try { history.replaceState(null, '', location.pathname); } catch (e) { } });
      return;
    }
    /* El panel se abre (o se cambia) al instante; el avatar camina por el círculo mientras tanto. */
    openPanel(id);
    World.goTo(id);
  }
  function leave() { token++; closePanel(); setActive('inicio'); try { history.replaceState(null, '', location.pathname); } catch (e) { } }
  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-go]'); if (!t) return;
    e.preventDefault(); go(t.dataset.go);
  });
  $$('.p-close').forEach(b => b.addEventListener('click', leave));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && openId) leave(); });
  if (window.World) {
    World.onPick = (id) => go(id);
    World.layout = () => {
      const W = innerWidth, H = innerHeight, mobile = W <= 1100;
      const op = $('.panel.open');
      if (op) { return mobile ? { x0: 0, y0: 56, x1: W, y1: op.offsetTop - 4 } : { x0: 0, y0: 142, x1: op.offsetLeft - 10, y1: H - 24 }; }
      const hub = $('#hub').getBoundingClientRect();
      if (mobile) { const tb = $('.tabbar').getBoundingClientRect(); return { x0: 0, y0: hub.bottom + 10, x1: W, y1: tb.top - 8 }; }
      return { x0: hub.right + 10, y0: 142, x1: W - 24, y1: H - 26 };
    };
  }
  addEventListener('load', () => {
    const h = location.hash.replace('#', '');
    if (order.includes(h)) setTimeout(() => go(h), 2800);
  });
  setActive('inicio');

  /* Inicio: si el texto no cabe en pantallas bajas, se reduce un poco para que no se corte nada. */
  function fitHub() {
    const hub = $('#hub'); if (!hub) return;
    hub.style.scale = ''; hub.style.maxHeight = ''; hub.style.overflow = '';
    if (innerWidth <= 1100) return;
    const avail = innerHeight - 100 - 30, sh = hub.scrollHeight;
    if (sh > avail) { hub.style.maxHeight = 'none'; hub.style.overflow = 'visible'; hub.style.scale = Math.max(.6, avail / sh).toFixed(3); }
    if (window.World && World.place) World.place(false);
  }
  let fhT; const fitSoon = () => { clearTimeout(fhT); fhT = setTimeout(fitHub, 120); };
  addEventListener('resize', fitSoon); addEventListener('load', () => { fitSoon(); setTimeout(fitHub, 900); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitSoon);

  /* ---------- Copiar email ---------- */
  const toast = $('#toast');
  $$('[data-copy]').forEach(b => b.addEventListener('click', async (e) => {
    try { await navigator.clipboard.writeText(b.dataset.copy); toast.textContent = '¡Email copiado! 💌'; }
    catch { location.href = 'mailto:' + b.dataset.copy; return; }
    toast.classList.add('show'); setTimeout(() => toast.classList.remove('show'), 2000);
    if (!reduce) burst(e.clientX, e.clientY);
  }));

  /* ---------- Tarjetas que giran ---------- */
  $$('.flip').forEach(f => {
    const toggle = () => { const on = f.classList.toggle('on'); f.setAttribute('aria-pressed', on); };
    f.addEventListener('click', toggle);
    f.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
  });

  /* ---------- Carretera de la trayectoria ---------- */
  const road = $('#roadPath'), mk = $('#marker');
  const stops = $$('.stop'), rcards = $$('.rcard');
  const fr = [.03, .34, .66, .985], len = road.getTotalLength(), VB = [1000, 260];
  const ptAt = (f) => road.getPointAtLength(len * f);
  stops.forEach((s, i) => { const p = ptAt(fr[i]); s.style.setProperty('--x', (p.x / VB[0] * 100) + '%'); s.style.setProperty('--y', (p.y / VB[1] * 100) + '%'); });
  let curF = fr[3], anim = 0;
  const placeMk = (f) => { const p = ptAt(f); mk.style.left = (p.x / VB[0] * 100) + '%'; mk.style.top = (p.y / VB[1] * 100) + '%'; };
  placeMk(curF);
  const mkImg = $('#mkImg'), mkPoses = ['think', 'present', 'point', 'tablet'];
  function goStop(i) {
    if (mkImg) { mkImg.src = 'assets/avatar/' + mkPoses[i] + '.png'; mk.classList.remove('swap'); void mk.offsetWidth; mk.classList.add('swap'); }
    stops.forEach((s, k) => s.classList.toggle('on', k === i));
    rcards.forEach((c, k) => c.classList.toggle('on', k === i));
    const from = curF, to = fr[i], t0 = performance.now(), dur = reduce ? 1 : 1100 + Math.abs(to - from) * 900;
    cancelAnimationFrame(anim); mk.classList.add('go');
    const step = (t) => {
      const p = Math.min(1, (t - t0) / dur), e = p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
      curF = from + (to - from) * e; placeMk(curF);
      if (p < 1) anim = requestAnimationFrame(step); else mk.classList.remove('go');
    };
    anim = requestAnimationFrame(step);
  }
  stops.forEach((s, i) => s.addEventListener('click', () => goStop(i)));

  /* ---------- Vista móvil (escritorio) ---------- */
  const pb = $('#phoneBtn'), pm = $('#phoneModal'), pf = $('#phoneFrame');
  const closePhone = () => { pm.hidden = true; pf.removeAttribute('src'); };
  pb.addEventListener('click', () => { pf.src = location.pathname; pm.hidden = false; });
  $('#pmClose').addEventListener('click', closePhone);
  pm.addEventListener('click', (e) => { if (e.target === pm) closePhone(); });

  /* ---------- Habilidades desbloqueables ---------- */
  const groups = [
    { n: 'Personas y productividad', c: '#09318D' },
    { n: 'Psicología y coaching', c: '#C4559A' },
    { n: 'Datos y HR Tech', c: '#DC1C2E' },
    { n: 'IA aplicada', c: '#E0A800' },
  ];
  const skills = [
    { n: 'Productividad y KPIs', g: 0, d: 'Hoy me dedico a la productividad: medir lo que importa, seguir indicadores clave (KPIs y OKRs) y convertirlos en mejoras reales para personas y equipos.', t: ['Productividad', 'KPIs', 'OKRs'] },
    { n: 'Optimización y diseño de procesos', g: 0, d: 'Reviso cómo se hacen las cosas, optimizo los procesos que ya existen y diseño los que hacen falta, con responsables, pasos claros e indicadores, y los automatizo cuando tiene sentido.', t: ['Procesos', 'Mejora continua', 'Automatización'] },
    { n: 'Adaptabilidad y gestión del cambio', g: 0, d: 'Creo que la forma de ser competitivos hoy es adaptarse: ayudo a personas y equipos a incorporar nuevas herramientas y hábitos con naturalidad.', t: ['Cambio', 'Hábitos', 'Competitividad'] },
    { n: 'HR Business Partnering', g: 0, d: 'Socia estratégica de la dirección: alineo el desarrollo de las personas con los objetivos de negocio (P&L).', t: ['Estrategia', 'P&L'] },
    { n: 'Talent Acquisition E2E', g: 0, d: 'Headhunting de perfiles estratégicos, de la búsqueda al cierre, con evaluación psicotécnica y culture fit.', t: ['Headhunting', 'Sourcing'] },
    { n: 'LinkedIn Recruiter', g: 0, d: 'Búsqueda activa de perfiles y gestión de candidatos con LinkedIn Recruiter: del sourcing al primer contacto y el cierre.', t: ['Sourcing', 'Headhunting', 'Pipeline'] },
    { n: 'Onboarding 360', g: 0, d: 'Planes de incorporación con tareas, responsables y seguimiento claros para que cada persona arranque con fuerza.', t: ['Onboarding', 'Retención'] },
    { n: 'Employee Experience', g: 0, d: 'Planes de EX que cuidan todo el ciclo del empleado y fidelizan al talento de alto rendimiento.', t: ['EX', 'Retención'] },
    { n: 'Learning & Development', g: 0, d: 'Diseño de itinerarios formativos, módulos, guías del formador y materiales para equipos comerciales.', t: ['Formación', 'Diseño instruccional'] },
    { n: 'OKRs y KPIs', g: 0, d: 'Seguimiento del desempeño para que el desarrollo individual se vea en resultados.', t: ['Desempeño'] },
    { n: 'Asesoría a dirección (C-Level)', g: 0, d: 'Consultoría a directivos y fundadores: traduzco datos y personas en decisiones de negocio.', t: ['Stakeholders', 'Consultoría'] },
    { n: 'Culture Fit', g: 0, d: 'Evaluación rigurosa del encaje cultural para reducir el riesgo de rotación temprana.', t: ['Rotación', 'Selección'] },
    { n: 'Coordinación de PRL', g: 0, d: 'Coordinación de prevención de riesgos laborales.', t: ['PRL'] },
    { n: 'Evaluaciones psicométricas', g: 1, d: 'Pruebas psicotécnicas para decidir con criterio y no solo con intuición.', t: ['Psicotécnicos'] },
    { n: 'Neuroventa y workshops', g: 1, d: 'Doy workshops prácticos a agentes y equipos de agentes: cómo decide una persona, cómo comunicarse mejor con cada cliente y cómo vender con más confianza. Combino neuroventa, psicología del comportamiento y coaching de negocios, con herramientas como los perfiles de comportamiento.', t: ['Neuroventa', 'Workshops', 'Comunicación comercial'] },
    { n: 'Speaker y ponencias', g: 1, d: 'Soy speaker y me invitan a eventos internacionales. En la Convención Nacional de RE/MAX en Costa Rica hablé ante más de 200 personas. Me gusta hablar de personas, productividad y liderazgo de forma cercana y práctica, y también dirijo y presento las reuniones extraordinarias del equipo junto al director.', t: ['Speaker', 'Ponencias', 'Costa Rica'] },
    { n: 'Coaching de negocios y de vida', g: 1, d: 'Sesiones personales de propósito, hábitos y disciplina, con indicadores clave de negocio y plan de negocios. He acompañado a más de 300 personas y empresas y hoy hay 100 en proceso. Me gusta acompañar a emprendedores en la montaña rusa de tener un negocio. Certificada en Life Coaching y psicóloga.', t: ['Propósito', 'Hábitos', 'Plan de negocios'] },
    { n: 'Resolución de conflictos', g: 1, d: 'Conversaciones difíciles y mediación para recuperar la colaboración dentro del equipo.', t: ['Mediación'] },
    { n: 'Clima laboral', g: 1, d: 'Diagnóstico y planes de mejora del clima, con consultoría de diseño organizacional.', t: ['Clima', 'Organización'] },
    { n: 'Entrevistas por competencias', g: 1, d: 'Entrevistas estructuradas para evaluar lo que de verdad predice el desempeño.', t: ['Selección'] },
    { n: 'Mindfulness', g: 1, d: 'Instructora de Mindfulness: herramientas de atención plena para equipos y líderes.', t: ['Bienestar'] },
    { n: 'Docencia universitaria', g: 1, d: 'En 2023, profesora en la UCA: Trabajo de Integración Final (acompañaba a estudiantes en su tesis y les enseñaba cómo hacerla) y Metodología de la Investigación 1 y 2 (tutoriales de métodos y programas).', t: ['Tutoría de tesis', 'Metodología de la Investigación', 'Docencia'] },
    { n: 'Investigación científica', g: 1, d: 'Artículo de revisión sistemática publicado en la Revista Iberoamericana de Psicología (2025) sobre estimulación cognitiva con tecnología.', t: ['Revisión sistemática', 'Publicación'] },
    { n: 'Data-driven HR', g: 2, d: 'Decisiones de personas basadas en evidencia: datos, correlaciones y variables que de verdad explican el comportamiento.', t: ['HR Analytics', 'Evidencia'] },
    { n: 'People Analytics', g: 2, d: 'Cuadros de mando que convierten los datos de personas en decisiones ejecutivas.', t: ['KPIs', 'Dashboards'] },
    { n: 'Monday.com', g: 2, d: 'Arquitectura y dashboards: diseñé ecosistemas de People Analytics para todos los departamentos en RE/MAX Inmomás, centralizando la información de cada uno.', t: ['Arquitectura', 'Automatizaciones'] },
    { n: 'Microsoft Power BI', g: 2, d: 'Visualización de datos de personas y de negocio.', t: ['Visualización'] },
    { n: 'Lovable', g: 2, d: 'Creo herramientas internas y prototipos con Lovable para que los equipos tengan lo que necesitan, rápido.', t: ['Lovable', 'Prototipos', 'Apps'] },
    { n: 'GitHub', g: 2, d: 'Control de versiones y colaboración en GitHub para las plataformas que construyo con IA.', t: ['Versiones', 'Colaboración'] },
    { n: 'Claude y Gemini', g: 3, d: 'Uso Claude y Gemini a diario para redactar, analizar, resumir y automatizar; elijo la herramienta según la tarea.', t: ['Claude', 'Gemini', 'Prompting'] },
    { n: 'IA generativa en RR.HH.', g: 3, d: 'La integro en los procesos de personas: resúmenes, borradores, análisis y comunicación interna, con criterio humano.', t: ['Prompting', 'Productividad'] },
    { n: 'Apps internas con IA', g: 3, d: 'Aplicaciones asistidas por IA que centralizan la información y mejoran la comunicación interna.', t: ['Apps', 'Comunicación interna'] },
    { n: 'Creación no-code con IA', g: 3, d: 'Construyo plataformas web completas hablando con la IA (Antigravity), sin escribir código: roles y permisos, paneles, métricas y despliegue en Vercel.', t: ['Antigravity', 'Vercel', 'No-code'] },
    { n: 'Documentos automatizados', g: 3, d: 'Dossieres, guías, contratos y diplomas que se personalizan solos con variables dinámicas y se exportan a PDF.', t: ['PDF', 'Plantillas', 'Variables'] },
    { n: 'Localización multilingüe', g: 3, d: 'Contratos, web, paneles y vídeos traducidos y adaptados a varios idiomas con IA.', t: ['ES · EN · FR'] },
    { n: 'Formación creada con IA', g: 3, d: 'Módulos, presentaciones, guías y materiales de alumno diseñados y mantenidos con IA.', t: ['Presentaciones', 'Material formativo'] },
    { n: 'Contenido y comunicación con IA', g: 3, d: 'Newsletters, guiones de podcast y ponencias, scripts de vídeo y piezas de marketing.', t: ['Newsletter', 'Podcast', 'Ponencias'] },
    { n: 'QA y mejora continua', g: 3, d: 'Detecto y corrijo errores de producto (permisos, registros, firmas) iterando con la IA hasta que funciona.', t: ['Depuración', 'UX'] },
  ];
  const gbox = $('#skGroups'), cnt = $('#ulCount'), tot = $('#ulTotal'), fill = $('#ulFill'), done = $('#ulDone');
  if (!gbox) return;
  const unlocked = new Set(), openBy = {};
  tot.textContent = skills.length;
  const lockSvg = '<svg viewBox="0 0 20 20" aria-hidden="true"><rect x="4" y="9" width="12" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9"/></svg>';
  const okSvg = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>';
  groups.forEach((g, gi) => {
    const box = document.createElement('div'); box.className = 'skg'; box.style.setProperty('--c', g.c);
    box.innerHTML = `<h4><i></i>${g.n}</h4><div class="skchips"></div><div class="skd" hidden aria-live="polite"></div>`;
    const wrap = $('.skchips', box);
    skills.forEach((s, i) => {
      if (s.g !== gi) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'skc locked'; b.dataset.i = i;
      b.innerHTML = `<span class="ic">${lockSvg}</span>${s.n}`; b.setAttribute('aria-label', s.n + ' (bloqueada, toca para desbloquear)');
      b.addEventListener('click', () => pick(i)); wrap.appendChild(b);
    });
    gbox.appendChild(box);
  });
  function refresh() {
    cnt.textContent = unlocked.size; fill.style.width = (unlocked.size / skills.length * 100) + '%';
    $('#ulAll').disabled = unlocked.size === skills.length;
    done.hidden = unlocked.size < skills.length;
  }
  function closeFicha(gi) {
    const box = gbox.children[gi], d = $('.skd', box);
    d.hidden = true; d.innerHTML = ''; openBy[gi] = null;
    $$('.skc', box).forEach(x => { x.classList.remove('sel'); x.setAttribute('aria-expanded', 'false'); });
  }
  function openFicha(i) {
    const s = skills[i], gi = s.g, box = gbox.children[gi], d = $('.skd', box);
    d.hidden = false; d.classList.remove('swap'); void d.offsetWidth; d.classList.add('swap');
    d.innerHTML = `<button class="skd-x" type="button" aria-label="Cerrar ficha">×</button><b>${s.n}</b><p>${s.d}</p><div class="tags">${s.t.map(t => `<span>${t}</span>`).join('')}</div><span class="skd-h">Toca la habilidad otra vez, o la ×, para cerrar la ficha.</span>`;
    $('.skd-x', d).addEventListener('click', () => closeFicha(gi));
    $$('.skc', box).forEach(x => { const on = +x.dataset.i === i; x.classList.toggle('sel', on); x.setAttribute('aria-expanded', on); });
    openBy[gi] = i;
    setTimeout(() => d.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }), 60);
  }
  function unlock(i, quiet) {
    if (unlocked.has(i)) return; unlocked.add(i);
    const b = $(`.skc[data-i="${i}"]`, gbox); b.classList.remove('locked'); b.classList.add('open');
    if (!quiet) { b.classList.add('pop'); setTimeout(() => b.classList.remove('pop'), 700); }
    b.querySelector('.ic').innerHTML = okSvg; b.setAttribute('aria-label', skills[i].n);
  }
  function pick(i) {
    const gi = skills[i].g;
    if (openBy[gi] === i) { closeFicha(gi); return; }
    const was = unlocked.has(i); unlock(i); openFicha(i); refresh();
    if (!was && !reduce) { const r = $(`.skc[data-i="${i}"]`, gbox).getBoundingClientRect(); burst(r.left + r.width / 2, r.top); }
  }
  $('#ulAll').addEventListener('click', () => { skills.forEach((s, i) => unlock(i, true)); refresh(); });
  /* Tarjetas de proyectos: pista para volver */
  $$('.face.back').forEach(f => { const h = document.createElement('span'); h.className = 'back-hint'; h.textContent = '↺ Toca para volver'; f.appendChild(h); });
  refresh();
})();
