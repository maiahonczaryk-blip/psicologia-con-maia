import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()

def rep(old, new):
    global h
    assert old in h, 'NOT FOUND: ' + old[:90]
    h = h.replace(old, new, 1)

def swap_between(start, end, new):
    global h
    i = h.index(start); j = h.index(end, i)
    h = h[:i] + new + h[j:]

# ---------- HUB: estrella tipo Gemini en "IA", pie ----------
h = re.sub(r'<span class="hl s">IA<svg.*?</svg></span>',
  '<span class="hl s">IA<svg class="gem" viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="gemG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#4285F4"/><stop offset=".55" stop-color="#9B72CB"/><stop offset="1" stop-color="#D96570"/></linearGradient></defs><path d="M20 0C21.6 11.5 28.5 18.4 40 20C28.5 21.6 21.6 28.5 20 40C18.4 28.5 11.5 21.6 0 20C11.5 18.4 18.4 11.5 20 0Z" fill="url(#gemG)"/></svg></span>', h, count=1, flags=re.S)
h = re.sub(r'<footer class="foot">.*?</footer>', '<footer class="foot">© 2026 Maia B. Honczaryk · Hecho con cariño en Alicante y con Antigravity ✦</footer>', h, count=1)
rep('<span>📄 Tesis publicada · Revista Iberoamericana de Psicología</span>', '<span>📄 Tesis publicada · Revista Iberoamericana de Psicología</span>') if '<span>📄 Tesis' in h else None

# ---------- QUÉ APORTO ----------
HACER = '''<div class="panel" id="p-hacer" role="dialog" aria-label="Qué aporto" hidden>
  <button class="p-close" aria-label="Cerrar">×</button>
  <div class="p-head" data-fly><span class="eyebrow">01 · Qué aporto a tu empresa</span><h2>Cuatro cosas que cambian <em>cuando trabajamos juntos</em></h2></div>
  <div class="notes4">
    <article class="sticky s1" data-fly><span class="num">01</span><h3>Fichas mejor</h3><p>Headhunting E2E, LinkedIn Recruiter, evaluaciones psicotécnicas y culture fit para acertar con los perfiles estratégicos y reducir la rotación temprana.</p><div class="tags"><span>Talent Acquisition</span><span>LinkedIn Recruiter</span><span>Culture Fit</span></div></article>
    <article class="sticky s2" data-fly><span class="num">02</span><h3>Retienes y haces crecer</h3><p>Onboarding a medida, desarrollo, coaching y Employee Experience con OKRs y KPIs claros para que el talento de alto rendimiento se quede.</p><div class="tags"><span>Onboarding 360</span><span>L&amp;D</span><span>EX</span></div></article>
    <figure class="polaroid pol-eq" data-fly><img src="assets/img/equipo.jpg" alt="Equipo colaborando" loading="lazy"><figcaption>Las personas, siempre en el centro</figcaption><i class="tape"></i></figure>
    <article class="sticky s3" data-fly><span class="num">03</span><h3>Decides con datos</h3><p>Ecosistemas de People Analytics y cuadros de mando en Monday.com y Power BI para que la dirección vea qué pasa con su gente.</p><div class="tags"><span>People Analytics</span><span>Dashboards</span></div></article>
    <article class="sticky s4" data-fly><span class="num">04</span><h3>Automatizas con IA</h3><p>Apps internas, documentos personalizados, traducciones y formación creados con IA (Claude, Gemini, Antigravity…) para quitar carga administrativa al equipo.</p><div class="tags"><span>IA aplicada</span><span>Antigravity</span><span>Automatización</span></div></article>
  </div>
  <section class="nums" data-fly>
    <span class="hand nums-k">Mis aportos en números</span>
    <h3>Un cambio puntual, un indicador que se mueve</h3>
    <p class="nums-l">Cada mejora que implanto apunta a un KPI concreto. Esto es lo que muevo y el alcance real de cada cambio.</p>
    <div class="nrows">
      <article class="nrow" style="--c:var(--pink)"><h4>Onboarding a medida por perfil</h4><div class="tags"><span>Tiempo hasta la productividad plena</span><span>Retención temprana</span></div><p class="al">Acompañé la incorporación de muchísimos más de <b>130</b> agentes inmobiliarios</p></article>
      <article class="nrow" style="--c:var(--sun)"><h4>Coaching de negocios para emprendedores</h4><div class="tags"><span>Propósito y «para qué»</span><span>Hábitos y disciplina</span><span>Metas hechas realidad</span></div><p class="al"><b>+130</b> personas en procesos de coaching, hoy</p></article>
      <article class="nrow" style="--c:var(--rose)"><h4>Selección con psicotécnicos y culture fit</h4><div class="tags"><span>Calidad de contratación</span><span>Rotación temprana</span></div><p class="al"><b>+15</b> empresas con procesos de selección</p></article>
      <article class="nrow" style="--c:var(--blue)"><h4>Herramientas propias que centralizan la información</h4><div class="tags"><span>Velocidad de decisión</span><span>Seguimiento de KPIs</span></div><p class="al">Desarrollé un cuadro de mandos y un ecosistema de People Analytics que reúnen los datos de diferentes empresas</p></article>
      <article class="nrow" style="--c:var(--pink)"><h4>Automatización de tareas con IA</h4><div class="tags"><span>Horas administrativas</span><span>Tiempo de respuesta</span></div><p class="al">Apps internas, documentos y traducciones que se generan solos</p></article>
      <article class="nrow" style="--c:var(--sun)"><h4>HUB, la app interna del equipo</h4><div class="tags"><span>Cumplimiento del business plan</span><span>Constancia comercial</span></div><p class="al">Cada persona ve y carga sus indicadores desde el móvil</p></article>
    </div>
  </section>
</div>

'''
swap_between('<div class="panel" id="p-hacer"', '<!-- ================= PANEL · HABILIDADES', HACER)

# ---------- HAB -> HUB ----------
h = h.replace('HAB, la app del equipo', 'HUB, la app interna del equipo').replace('Diseñé HAB para mejorar', 'Diseñé HUB, la app interna, para mejorar').replace('<strong>HAB</strong>, la app de Employee Experience', '<strong>HUB</strong>, la app interna de Employee Experience')
assert 'HAB' not in h.replace('HABILIDADES', '')

# ---------- TRAYECTORIA ----------
rep('<div class="hito" style="--c:var(--pink)"><b data-count="130" data-prefix="+">+130</b><span>Agentes inmobiliarios autónomos acompañados en RE/MAX Inmomás</span></div>',
    '<div class="hito" style="--c:var(--pink)"><b data-count="130" data-prefix="+">+130</b><span>Personas en procesos de coaching de negocios, hoy, en RE/MAX Inmomás</span></div>')
rep('<strong>Strategic Partner</strong> de la dirección y de <strong>+130 agentes inmobiliarios autónomos</strong>: alineo su desarrollo con los objetivos comerciales, con foco en productividad, desempeño y retención.',
    '<strong>Strategic Partner</strong> de la dirección y <strong>coach de negocios</strong> de más de <strong>130 agentes inmobiliarios autónomos</strong>: alineo su desarrollo con los objetivos comerciales, con foco en productividad, desempeño y retención.')
rep('<li><strong>Onboardings a medida</strong> por perfil, formación del máster inmobiliario, evaluación de perfiles e informes psicotécnicos.</li>',
    '<li><strong>Onboardings a medida</strong> por perfil para muchísimos agentes, formación del máster inmobiliario, evaluación de perfiles e informes psicotécnicos.</li>\n          <li><strong>Workshops</strong> para agentes y equipos de agentes: DISC y técnicas de neuroventa para darles más herramientas y potenciar sus resultados.</li>')
rep('<li>Fundé mi consultoría:', '<li>Más de <strong>200 emprendedores y pymes</strong> asesorados en diferentes partes del mundo y en más de 5 sectores.</li>\n          <li>Fundé mi consultoría:')
# paradas
rep('<button class="stop on" data-i="2" data-tone="red">', '<button class="stop" data-i="2"><i></i><b>2023</b><span>Docencia UCA</span></button>\n    <button class="stop on" data-i="3" data-tone="red">')
DOC = '''    <article class="rcard solo" id="rc3">
      <div>
        <img class="co-logo uca" src="assets/logos/uca.png" alt="Universidad Católica Argentina">
        <span class="when">Durante 2023 · Buenos Aires, Argentina</span>
        <h3>Universidad Católica Argentina <span class="role">Profesora universitaria</span></h3>
        <ul>
          <li><strong>Trabajo de Integración Final:</strong> acompañaba y asistía a estudiantes en la elaboración de su tesis y les enseñaba cómo hacerla.</li>
          <li><strong>Metodología de la Investigación 1 y 2:</strong> daba tutoriales de métodos y de programas de análisis.</li>
          <li>Enseñar a investigar reforzó mi mirada basada en evidencia, la misma que hoy aplico a los datos de personas. Mi tesis se publicó en 2025 en la <a class="inl" href="https://reviberopsicologia.ibero.edu.co/index.php/ripsicologia/article/view/3061" target="_blank" rel="noopener">Revista Iberoamericana de Psicología</a>.</li>
        </ul>
        <div class="tags"><span>Docencia</span><span>Tutoría de tesis</span><span>Metodología de la Investigación</span><span>Investigación</span></div>
      </div>
    </article>
'''
rep('    <article class="rcard dual on" id="rc2">', DOC + '    <article class="rcard dual on" id="rc2">')

# ---------- XILEMA ----------
XIL = '''<div class="panel blue" id="p-xilema" role="dialog" aria-label="Xilema" hidden>
  <button class="p-close" aria-label="Cerrar">×</button>
  <div class="leaf" style="width:230px;top:-40px;right:-60px;transform:rotate(30deg);opacity:.18"><svg viewBox="0 0 100 114"><use href="#monstera"/></svg></div>
  <div class="p-head" data-fly>
    <span class="xl"><svg viewBox="0 0 100 114"><use href="#monstera"/></svg>Xilema <small>by Maia</small></span>
    <span class="eyebrow">04 · Mi consultora internacional, por proyectos</span>
    <h2>Primero tú, después tu equipo, <em>después tu empresa</em></h2>
    <p class="lead">Xilema es mi forma de trabajar: llevar a cada persona y a cada empresa lo que necesita para crecer, como el xilema nutre a toda la planta. Empecé en la psicología clínica y hoy aplico esa mirada a la empresa, con emprendedores, pymes y equipos de distintos países.</p>
    <div class="xchips"><span>🌍 Proyectos en todo el mundo</span><span>💬 Castellano e inglés</span><span>🧩 Objetivos y entregables claros</span></div>
  </div>
  <div class="steps">
    <div class="step" data-fly><b>Raíz</b><strong>Propósito</strong><span>Empezamos por ti: qué quieres construir y para qué.</span></div>
    <div class="step" data-fly><b>Savia</b><strong>Talento</strong><span>Después, tu gente: a quién elegir, desarrollar y retener.</span></div>
    <div class="step" data-fly><b>Estructura</b><strong>Ejecución</strong><span>Roles claros, procesos que devuelven tiempo e indicadores que se entienden.</span></div>
  </div>
  <div class="hitos xn" data-fly>
    <div class="hito" style="--c:var(--sun)"><b data-count="200" data-prefix="+">+200</b><span>Emprendedores y pymes asesorados en diferentes partes del mundo</span></div>
    <div class="hito" style="--c:var(--pink)"><b data-count="5" data-prefix="+">+5</b><span>Sectores acompañados: inmobiliario, publicidad, administrativo, financiero…</span></div>
  </div>
  <h3 class="sub-h" data-fly>Lo que hacemos juntos</h3>
  <div class="svcs mini">
    <div class="svc" data-fly><b>01</b><h3>Headhunting ejecutivo</h3><span>Búsqueda directa de perfiles estratégicos, del brief al cierre.</span></div>
    <div class="svc" data-fly><b>02</b><h3>Evaluaciones psicotécnicas</h3><span>Datos objetivos para decidir con criterio y asegurar el culture fit.</span></div>
    <div class="svc" data-fly><b>03</b><h3>Organigramas y reestructuración</h3><span>Roles claros y estructuras que acompañan el crecimiento.</span></div>
    <div class="svc" data-fly><b>04</b><h3>People Ops con IA</h3><span>Procesos de personas automatizados y cuadros de mando.</span></div>
    <div class="svc" data-fly><b>05</b><h3>Coaching de negocios y de vida</h3><span>Sesiones 1 a 1 con emprendedores y líderes. Más abajo, cómo trabajo.</span></div>
    <div class="svc" data-fly><b>06</b><h3>Ponencias y workshops</h3><span>Charlas y talleres para equipos sobre personas, productividad y liderazgo.</span></div>
  </div>
  <div class="coach" data-fly>
    <h3 class="sub-h">Y además, coaching de negocios y de vida</h3>
    <p class="sub-l">Mi base es la psicología; el coaching es una herramienta más para acompañar a emprendedores y líderes en sesiones 1 a 1, con un «para qué» bien sostenido.</p>
  </div>
  <div class="notes cc">
    <article class="sticky" data-fly><span class="num">01</span><h3>Propósito, hábitos y disciplina</h3><p>Sesiones personales para definir qué quieren hacer con su vida, construir hábitos y disciplina y ser consecuentes con ello.</p><div class="tags"><span>Propósito</span><span>Hábitos</span><span>Disciplina</span></div></article>
    <article class="sticky" data-fly><span class="num">02</span><h3>Indicadores y plan de negocios</h3><p>Potenciamos los resultados siguiendo indicadores clave de negocio y construyendo un plan de negocios claro.</p><div class="tags"><span>KPIs</span><span>Business plan</span></div></article>
    <article class="sticky wide" data-fly><span class="num">03</span><h3>La montaña rusa de emprender</h3><p>Acompaño a emprendedores a desarrollar su potencial y a atravesar la incertidumbre de tener un negocio, con estrategias pensadas para cada momento.</p><div class="tags"><span>Emprendedores</span><span>Estrategia</span><span>Incertidumbre</span></div></article>
  </div>
  <blockquote class="xquote" data-fly>«Quien tiene un porqué para vivir, puede soportar casi cualquier cómo.»</blockquote>
  <div class="xbtns" data-fly><a href="https://xilema.net" target="_blank" rel="noopener" class="btn light">Visitar Xilema</a><a href="#contacto" data-go="contacto" class="btn ghost-l">Hablemos</a></div>
</div>

'''
swap_between('<div class="panel blue" id="p-xilema"', '<!-- ================= PANEL · PROYECTOS', XIL)

# ---------- SPEAKER ----------
rep('<figcaption>En plena ponencia</figcaption>', '<figcaption>En una reunión extraordinaria anterior</figcaption>')
rep('<figcaption>Con el equipo de RE/MAX en un evento</figcaption>', '<figcaption>Con el equipo de RE/MAX en la Convención Nacional</figcaption>')
rep('alt="Maia con el equipo de RE/MAX en un evento"', 'alt="Maia con el equipo de RE/MAX en la Convención Nacional"')
rep('alt="Maia en una ponencia con micrófono"', 'alt="Maia presentando en una reunión extraordinaria anterior"')
WK = '''  <h3 class="sub-h2" data-fly>Workshops para equipos de agentes</h3>
  <div class="wk" data-fly>
    <figure class="vid"><video muted loop playsinline preload="none" poster="assets/multi/workshop-poster.jpg" src="assets/multi/workshop-disc.mp4" data-auto></video><figcaption>Explicando DISC en un workshop</figcaption></figure>
    <div class="wk-txt">
      <p>Además de las ponencias, presento <b>workshops</b> a los agentes y equipos de agentes con los que trabajo, para darles más herramientas y potenciar sus resultados.</p>
      <p>Trabajo con <b>DISC</b> y con técnicas de <b>neuroventa</b>, de las que tengo formación.</p>
      <div class="tags"><span>Workshops</span><span>DISC</span><span>Neuroventa</span><span>Resultados</span></div>
    </div>
  </div>
'''
rep('  <div class="spk-cta" data-fly>', WK + '  <div class="spk-cta" data-fly>')
rep('<span>Hablo de <b>personas, productividad y liderazgo</b>, con herramientas como DISC para que cada equipo se entienda mejor. ¿Una ponencia para tu equipo o tu evento?</span>',
    '<span>Hablo de <b>personas, productividad y liderazgo</b>. ¿Una ponencia o un workshop para tu equipo o tu evento?</span>')

# ---------- FORMACIÓN ----------
i0 = h.index('<article class="ecard" data-fly><img class="uca-l" src="assets/logos/uca.png" alt="UCA"><span class="yr">3 · Docencia')
i1 = h.index('<article class="ecard" data-fly><span class="yr">5 · 2024')
# se quitan: docencia (pasa a Trayectoria), speaker, y se rehacen las tarjetas finales
j0 = h.index('<article class="ecard" data-fly><img class="uca-l"', h.index('Ver mis ponencias') - 900) if False else None
k0 = h.index('<article class="ecard" data-fly><img class="uca-l" src="assets/logos/uca.png" alt="UCA"><span class="yr">3 · Docencia')
k1 = h.index('</div>\n</div>', k0)
FIN = '''<article class="ecard" data-fly><span class="yr">3 · 2024</span><h3>Certificación en Life Coaching</h3><p class="ins">Escuela de Coaching · enero – agosto 2024.</p><p>Certificación para acompañar procesos de cambio: propósito, hábitos, disciplina y metas con un «para qué» bien sostenido. Es la base de mis sesiones 1 a 1 con emprendedores.</p></article>
    <article class="ecard" data-fly><span class="yr">4 · 2023 – 2024</span><h3>Instructorado en Mindfulness</h3><p class="ins">Mindfulness Argentina · diciembre 2023 – julio 2024.</p><p>Formación para enseñar atención plena: herramientas de bienestar y gestión del estrés para personas, líderes y equipos.</p></article>
    <article class="ecard" data-fly><span class="yr">5 · Idiomas</span><h3>Inglés C1</h3><p class="ins">Certificado por EF · castellano nativo.</p><p>Trabajo en inglés con empresas y equipos de distintos países a través de Xilema.</p></article>
    <article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span><h3>Neuroventa y DISC</h3><p class="ins">Técnicas de neuroventa y perfiles de comportamiento.</p><p>Las aplico en mis workshops con agentes y equipos de agentes para potenciar sus resultados.</p></article>
  '''
h = h[:k0] + FIN + h[k1:]

# ---------- CONTACTO ----------
rep('Si buscas a alguien que una psicología, negocio y tecnología en tu equipo de personas, o un proyecto con Xilema, me encantará conocerte.',
    'Cuéntame qué necesita tu equipo. Si buscas a una psicóloga que conecte personas, negocio y tecnología, o un proyecto con Xilema, me encantará conocerte.')
open(P, 'w', encoding='utf-8').write(h)

# ---------- app.js ----------
a = open('app.js', encoding='utf-8').read()
def arep(o, n):
    global a
    assert o in a, o[:80]
    a = a.replace(o, n, 1)
arep("const fr = [.03, .5, .985]", "const fr = [.03, .34, .66, .985]")
arep("let curF = fr[2], anim = 0;", "let curF = fr[3], anim = 0;")
arep("mkPoses = ['think', 'present', 'tablet']", "mkPoses = ['think', 'present', 'point', 'tablet']")
arep("if (id === 'ruta' || id === 'speaker') counters(p);", "if (id === 'ruta' || id === 'speaker' || id === 'xilema') counters(p);\n    $$('video[data-auto]', p).forEach(v => { const pr = v.play(); if (pr && pr.catch) pr.catch(() => { }); });")
arep("    { n: 'Speaker y ponencias', g: 1,", "    { n: 'Workshops y neuroventa', g: 1, d: 'Presento workshops a agentes y equipos de agentes con los que trabajo para darles más herramientas y potenciar sus resultados: DISC y técnicas de neuroventa, de las que tengo formación.', t: ['Workshops', 'DISC', 'Neuroventa'] },\n    { n: 'Speaker y ponencias', g: 1,")
arep("con herramientas como DISC para que los equipos se entiendan mejor.", "y dirijo y presento las reuniones extraordinarias del equipo junto al director.")
arep("Sesiones personales de propósito, hábitos y disciplina, con indicadores clave de negocio y plan de negocios.", "Sesiones personales de propósito, hábitos y disciplina, con indicadores clave de negocio y plan de negocios. Hoy acompaño a más de 130 personas en procesos de coaching.")
# ajuste automático del texto de inicio
FIT = '''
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
'''
arep("  setActive('inicio');\n", "  setActive('inicio');\n" + FIT)
open('app.js', 'w', encoding='utf-8').write(a)

# ---------- cv ----------
c = open('dev/cv.html', encoding='utf-8').read()
def crep(o, n):
    global c
    assert o in c, o[:80]
    c = c.replace(o, n, 1)
crep('<b>Strategic Partner</b> de la dirección y de <b>+130 agentes inmobiliarios autónomos</b>:', '<b>Strategic Partner</b> de la dirección y <b>coach de negocios</b> de <b>+130 agentes inmobiliarios autónomos</b>:')
crep('Diseño de <b>HAB</b>, app de <b>Employee Experience</b>', 'Diseño de <b>HUB</b>, app interna de <b>Employee Experience</b>')
crep('Dirijo y presento las reuniones extraordinarias del equipo junto al director.', 'Workshops de DISC y neuroventa para equipos de agentes. Dirijo y presento las reuniones extraordinarias junto al director.')
crep('Proyectos de <b>productividad, People Analytics, executive search y diseño organizacional</b> para empresas y emprendedores de distintos países.', 'Proyectos de <b>productividad, People Analytics, executive search y diseño organizacional</b> para empresas y emprendedores de distintos países (+200 asesorados, +5 sectores).')
c = re.sub(r'<div class="it"><div class="d">Speaker</div>.*?</div></div>\n\s*', '', c, count=1, flags=re.S)
open('dev/cv.html', 'w', encoding='utf-8').write(c)
print('ok')
