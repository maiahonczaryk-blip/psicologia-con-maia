import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()
def rep(old, new):
    global h
    assert old in h, 'NOT FOUND: ' + old[:90]
    h = h.replace(old, new, 1)
def rx(pat, new, flags=re.S):
    global h
    h, n = re.subn(pat, lambda m: new if isinstance(new, str) else new(m), h, count=1, flags=flags)
    assert n == 1, 'RX NOT FOUND: ' + pat[:80]

# ---- inicio ----
rx(r'<p class="lead">HR Business Partner, psicóloga.*?</p>', '<p class="lead">Soy HR Business Partner, psicóloga (Máster en Psicología General Sanitaria) y coach de negocios y de vida. Hoy me dedico a ayudar a personas y equipos a ser más productivos, con datos, KPIs e IA.</p>')
rx(r'<p class="mission">.*?</p>', '<p class="mission">Me gusta potenciar a las personas para que lleguen a donde se proponen. La tecnología es una de mis herramientas, junto a la psicología, los datos y el coaching, y creo que <em>ser competitivos hoy es adaptarse</em>.</p>')
rep('<div class="av" id="av" role="img" aria-label="Maia, avatar 3D. Haz clic para que haga cosas."><div class="av-hop">', '<div class="av" id="av" role="img" aria-label="Maia, avatar 3D. Haz clic para que haga cosas."><span class="av-tag" aria-hidden="true">La MaIA</span><div class="av-hop">')

# ---- qué aporto ----
rx(r'  <section class="nums" data-fly>.*?</section>\n', '')
NOTES = '''<div class="notes4">
    <figure class="polaroid pol-eq" data-fly><img src="assets/img/equipo.jpg" alt="Equipo colaborando" loading="lazy"><figcaption>Las personas, siempre en el centro</figcaption><i class="tape"></i></figure>
    <article class="sticky s1" data-fly><span class="num">01</span><h3>Fichas mejor</h3><p>Me encanta encontrar a la persona adecuada. Con headhunting, LinkedIn Recruiter, evaluaciones psicotécnicas y culture fit buscamos perfiles que encajen de verdad y se queden.</p><div class="tags"><span>Talent Acquisition</span><span>LinkedIn Recruiter</span><span>Culture Fit</span></div></article>
    <article class="sticky s2" data-fly><span class="num">02</span><h3>Retienes y haces crecer</h3><p>Acompaño a cada persona desde el primer día: onboarding a medida, desarrollo, coaching y Employee Experience, con OKRs y KPIs claros para que el talento se sienta bien y se quede.</p><div class="tags"><span>Onboarding 360</span><span>L&amp;D</span><span>EX</span></div></article>
    <article class="sticky s3" data-fly><span class="num">03</span><h3>Decides con datos</h3><p>Armo ecosistemas de People Analytics y cuadros de mando en Monday.com y Power BI para que la dirección vea qué pasa con su gente y decida con calma.</p><div class="tags"><span>People Analytics</span><span>Dashboards</span></div></article>
    <article class="sticky s4" data-fly><span class="num">04</span><h3>Automatizas con IA</h3><p>Creo apps internas, documentos personalizados, traducciones y formación con IA (Claude, Gemini, Antigravity…) para quitarle carga administrativa al equipo y que dedique su tiempo a lo importante.</p><div class="tags"><span>IA aplicada</span><span>Antigravity</span><span>Automatización</span></div></article>
  </div>
'''
rx(r'<div class="notes4">.*?</div>\n(?=</div>|\s*</div>)', NOTES.rstrip('\n') + '\n')

# ---- habilidades ----
rep('Uso la tecnología como un recurso para desarrollar personas.', 'La tecnología es una de mis herramientas para desarrollar personas, pero no la única.')

# ---- trayectoria ----
rx(r'(<span class="eyebrow">03 · Trayectoria</span>.*?<p class="lead">).*?(</p>)', lambda m: m.group(1) + 'Toca cada parada: de Buenos Aires a Alicante y al mundo.' + m.group(2))
rep('<b data-count="130" data-prefix="+">+130</b><span>Personas en procesos de coaching de negocios, hoy, en RE/MAX Inmomás</span>',
    '<b data-count="250" data-prefix="+">+250</b><span>Personas acompañadas en procesos de coaching de negocios; 130 en proceso hoy</span>')
rep('<strong>Strategic Partner</strong> de la dirección y <strong>coach de negocios</strong> de más de <strong>130 agentes inmobiliarios autónomos</strong>: alineo su desarrollo con los objetivos comerciales, con foco en productividad, desempeño y retención.',
    '<strong>Strategic Partner</strong> de la dirección y <strong>coach de negocios</strong>: más de <strong>250 personas</strong> acompañadas en procesos de coaching, <strong>130</strong> de ellas en proceso hoy. Alineo su desarrollo con los objetivos comerciales, con foco en productividad, desempeño y retención.')
rep('<strong>Workshops</strong> para agentes y equipos de agentes: DISC y técnicas de neuroventa para darles más herramientas y potenciar sus resultados.',
    '<strong>Workshops</strong> para agentes y equipos de agentes: neuroventa, comunicación comercial y comportamiento, para darles más herramientas y potenciar sus resultados.')
rep('<li><strong>Speaker</strong> en la Convención Nacional de RE/MAX en Costa Rica, ante más de 200 personas, con una ponencia general y otra para brokers.</li>',
    '<li><strong>Speaker</strong> invitada a eventos internacionales, como la Convención Nacional de RE/MAX en Costa Rica: ante más de 200 personas, con una ponencia general y otra para brokers.</li>')
rep('Evaluaciones <strong>psicotécnicas</strong> rigurosas e informes para la dirección, para asegurar el culture fit y reducir el riesgo de rotación temprana.', 'Evaluaciones <strong>psicotécnicas</strong> e informes claros para la dirección, para asegurar el culture fit y reducir el riesgo de rotación temprana.')
rep('Interlocución directa con fundadores y directivos: traducía necesidades de negocio en decisiones de personas.', 'Trabajaba cerca de fundadores y directivos: traducía necesidades de negocio en decisiones sobre las personas.')

# ---- proyectos (textos de las caras traseras) ----
BACK = {
 'Datos de personas, listos para decidir': 'Me gusta que los números cuenten la historia de las personas. Con Monday.com, IA y cualquier fuente de datos armo ecosistemas y cuadros de mando para todos los departamentos, y la dirección ve qué pasa con su gente y decide con calma.',
 'Todo el negocio en una pantalla': 'Una plataforma que reúne los indicadores clave de cada departamento, cruza los datos entre áreas e incluso sugiere mejoras a partir de ellos.',
 'Todo en la palma de la mano': 'Diseñé HUB, la app interna, pensando en el día a día: cada persona tiene en su móvil lo que necesita para trabajar. Sigue su business plan, carga sus KPIs, guarda los QR de reseñas de Google, consulta su facturación y el directorio de toda la empresa, usa herramientas de IA jurídicas y financieras para sus clientes y conecta su calendario.',
 'Un negocio, muchos países': 'Conecta a brokers, agentes, colaboradores y embajadores de distintos países en un mismo espacio: enlaces de referido con logo propio, paneles por rol, métricas por región, asignación de clientes y un laboratorio de marketing con dossieres y guías personalizables. La creé con IA, sin escribir código, y está publicada en Vercel.',
 'Aprender sin fricción': 'Rediseño los onboardings de cada empresa para adaptarlos al perfil de cada persona, y que arranque con ganas y rinda desde el primer día. Incluye el Plan Onboarding 360 y el rediseño del máster inmobiliario, con módulos, guías del formador y calendarios claros.',
 'De la evaluación a la decisión': 'Evalúo perfiles y preparo informes psicotécnicos que se entienden: encaje cultural, competencias y plan de desarrollo, tanto para la dirección como para cada persona.',
}
for t, txt in BACK.items():
    h, n = re.subn(r'(<span class="t">' + re.escape(t) + r'</span><p>).*?(</p>)', lambda m: m.group(1) + txt + m.group(2), h, count=1, flags=re.S)
    assert n == 1, t

# ---- speaker ----
rx(r'(<span class="eyebrow">06 · Speaker</span>.*?<p class="lead">).*?(</p>)', lambda m: m.group(1) + 'Soy speaker y me invitan a eventos internacionales. En la Convención Nacional de RE/MAX en Costa Rica hablé ante más de 200 personas y, además de la ponencia general, di otra para brokers. Me encanta hablar de personas, productividad y liderazgo de forma cercana y práctica.' + m.group(2))
rep('<h3 class="sub-h2" data-fly>Workshops para equipos de agentes</h3>', '<h3 class="sub-h2" data-fly>Workshops para equipos de agentes</h3>')
rx(r'<div class="wk-txt">.*?</div>\n  </div>\n', '''<div class="wk-txt">
      <p>Los equipos que salen de mis workshops <b>se entienden mejor y venden con más confianza</b>. Son sesiones prácticas para los agentes y equipos con los que trabajo: entender cómo decide una persona, comunicarse bien con cada cliente y llevarse técnicas que pueden aplicar al día siguiente.</p>
      <p>Combino <b>neuroventa</b>, <b>psicología del comportamiento</b> y <b>coaching de negocios</b>, con herramientas como los perfiles de comportamiento, que son una más de mi caja.</p>
      <div class="tags"><span>Workshops</span><span>Neuroventa</span><span>Comunicación comercial</span><span>Coaching de negocios</span></div>
    </div>
  </div>
''')
rep('<figcaption>Explicando DISC en un workshop</figcaption>', '<figcaption>En pleno workshop con un equipo de agentes</figcaption>')
rep('<span>Hablo de <b>personas, productividad y liderazgo</b>. ¿Una ponencia o un workshop para tu equipo o tu evento?</span>', '<span>Hablo de <b>personas, productividad y liderazgo</b>. ¿Una ponencia o un workshop para tu equipo o tu evento? Lo preparamos juntos.</span>')

# ---- formación ----
rep('Ya desde la universidad me atraía unir tecnología y bienestar. ', 'Desde la universidad me atrajo la tecnología como herramienta para potenciar a las personas y mejorar su calidad de vida y su bienestar. ')
rep('<strong class="lnk">Leer el artículo ↗</strong>', '<strong class="lnk btn-read">Leer el artículo ↗</strong>')
rx(r'<article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span>.*?</article>', '<article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span><h3>Neuroventa y coaching de empresas y negocios</h3><p class="ins">Comportamiento, comunicación y ventas.</p><p>Me formé en neuroventa y en coaching para empresas y negocios. Con esas bases, y con herramientas como los perfiles de comportamiento, preparo mis workshops con equipos de agentes.</p></article>')
open(P, 'w', encoding='utf-8').write(h)

# ---- app.js ----
a = open('app.js', encoding='utf-8').read()
def arep(o, n):
    global a
    assert o in a, o[:80]
    a = a.replace(o, n, 1)
a = re.sub(r"    \{ n: 'Workshops y neuroventa'.*?\n", "    { n: 'Neuroventa y workshops', g: 1, d: 'Doy workshops prácticos a agentes y equipos de agentes: cómo decide una persona, cómo comunicarse mejor con cada cliente y cómo vender con más confianza. Combino neuroventa, psicología del comportamiento y coaching de negocios, con herramientas como los perfiles de comportamiento.', t: ['Neuroventa', 'Workshops', 'Comunicación comercial'] },\n", a, count=1)
a = re.sub(r"    \{ n: 'Speaker y ponencias'.*?\n", "    { n: 'Speaker y ponencias', g: 1, d: 'Soy speaker y me invitan a eventos internacionales. En la Convención Nacional de RE/MAX en Costa Rica hablé ante más de 200 personas. Me gusta hablar de personas, productividad y liderazgo de forma cercana y práctica, y también dirijo y presento las reuniones extraordinarias del equipo junto al director.', t: ['Speaker', 'Ponencias', 'Costa Rica'] },\n", a, count=1)
arep("Hoy acompaño a más de 130 personas en procesos de coaching. Acompaño a emprendedores a atravesar la montaña rusa de tener un negocio.", "He acompañado a más de 250 personas y hoy hay 130 en proceso. Me gusta acompañar a emprendedores en la montaña rusa de tener un negocio.")
arep("w.className = 'pose-fig'; w.setAttribute('aria-hidden', 'true');", "w.className = 'pose-fig'; w.setAttribute('aria-hidden', 'true');\n    const tg = document.createElement('span'); tg.className = 'figtag'; tg.textContent = 'La MaIA'; w.appendChild(tg);")
open('app.js', 'w', encoding='utf-8').write(a)

# ---- cv ----
c = open('dev/cv.html', encoding='utf-8').read()
def crep(o, n):
    global c
    assert o in c, o[:80]
    c = c.replace(o, n, 1)
crep('<b>Strategic Partner</b> de la dirección y <b>coach de negocios</b> de <b>+130 agentes inmobiliarios autónomos</b>:', '<b>Strategic Partner</b> de la dirección y <b>coach de negocios</b> (<b>+250 personas</b> acompañadas, 130 en proceso hoy):')
crep('Workshops de DISC y neuroventa para equipos de agentes.', 'Workshops de neuroventa y comunicación comercial para equipos de agentes.')
crep('<b>Speaker</b> invitada a la <b>Convención Nacional de RE/MAX en Costa Rica</b>:', '<b>Speaker</b> invitada a eventos internacionales, como la <b>Convención Nacional de RE/MAX en Costa Rica</b>:')
crep('Desde el principio me atrajo usar la tecnología para potenciar a las personas y mejorar su calidad de vida y su bienestar; creo que ser competitivos hoy es adaptarse, y las personas son el centro de la organización.', 'La tecnología es una de mis herramientas para potenciar a las personas; creo que ser competitivos hoy es adaptarse, y que las personas son el centro de la organización.')
crep('(revisión sistemática).', '(revisión sistemática): tecnología al servicio del bienestar.')
open('dev/cv.html', 'w', encoding='utf-8').write(c)
print('ok')
