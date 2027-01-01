#!/usr/bin/env python3
"""Versión del portfolio centrada en Xilema → ../proyectos/ (visible, enlazada desde la web de Xilema)."""
import re, shutil, pathlib, sys
here = pathlib.Path(__file__).parent
src = here.parent
root = src.parent
slug = 'proyectos'
dst = root / slug
BOOK = 'https://cal.com/xilemabymaia/30min'

h = (src / 'index.html').read_text(encoding='utf-8')
a = (src / 'app.js').read_text(encoding='utf-8')

def rep(o, n, cnt=1):
    global h
    assert o in h, 'HTML NOT FOUND: ' + o[:90]
    h = h.replace(o, n, cnt)
def arep(o, n):
    global a
    assert o in a, 'JS NOT FOUND: ' + o[:90]
    a = a.replace(o, n)
def rx(pat, new, flags=re.S):
    global h
    h, k = re.subn(pat, lambda m: new, h, count=1, flags=flags)
    assert k == 1, 'RX NOT FOUND: ' + pat[:80]

# ---------- cabecera / SEO (esta versión sí se indexa) ----------
rx(r'<meta name="robots"[^>]*>\n?', '')
rx(r'<title>.*?</title>', '<title>Xilema by Maia · Conóceme más · Trayectoria, proyectos y cómo trabajo</title>')
rx(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Conóceme más: trayectoria, proyectos y forma de trabajar de Xilema by Maia, consultoría internacional de personas por proyectos. Productividad, People Analytics, selección ejecutiva, optimización de procesos, coaching de negocios e IA aplicada, con la mirada de una psicóloga.">')
rx(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Xilema by Maia · Conóceme más">')
h, k = re.subn(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Consultoría internacional de personas por proyectos: productividad, People Analytics, procesos, coaching de negocios e IA aplicada.">', h, count=1)
rx(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Xilema by Maia","url":"https://www.xilema.net/proyectos","description":"Consultoría internacional de personas por proyectos: productividad, People Analytics, selección ejecutiva, optimización de procesos, coaching de negocios e IA aplicada.","founder":{"@type":"Person","name":"Maia B. Honczaryk","jobTitle":"Psicóloga, HR Business Partner y coach de negocios","sameAs":["https://www.linkedin.com/in/maia-hzk/"]},"email":"maia@xilema.net","telephone":"+34603683971","address":{"@type":"PostalAddress","addressLocality":"Alicante","addressCountry":"ES"},"areaServed":"Worldwide"}</script>')
rep('<meta name="author" content="Maia B. Honczaryk">', '<meta name="author" content="Maia B. Honczaryk">\n<link rel="canonical" href="https://www.xilema.net/proyectos">\n<meta property="og:image" content="https://www.xilema.net/og-image.png">\n<meta name="twitter:card" content="summary_large_image">')
rep('<link rel="stylesheet" href="styles.css">', '<link rel="stylesheet" href="styles.css">\n<link rel="stylesheet" href="xilema.css">')
rep('<head>', '<head>\n<base href="/%s/">' % slug)
xlogo = re.search(r'<symbol id="xlogo".*?</symbol>', (root / 'index.html').read_text(encoding='utf-8'), re.S).group(0)
rep('<body class="hub">', '<body class="hub xv">\n<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + xlogo + '</svg>')

# ---------- navegación ----------
rx(r'<a href="#inicio" data-go="inicio" class="pn-brand"[^>]*>Maia</a>', '<a href="/" class="pn-brand" aria-label="Xilema by Maia, volver a la web"><svg class="pn-logo" viewBox="0 0 400 150" aria-hidden="true"><use href="#xlogo"/></svg></a>\n  <a href="#inicio" data-go="inicio">Inicio</a>')
rx(r'<a href="assets/CV-Maia-Honczaryk.pdf" class="pn-cv" download>CV ↓</a>', '<a href="%s" class="pn-cv" target="_blank" rel="noopener">Primera sesión</a>' % BOOK)
rep('<a href="#xilema" data-go="xilema"><svg viewBox="0 0 24 24"><circle', '<a href="#xilema" data-go="xilema"><svg viewBox="0 0 24 24"><circle')  # tabbar ya tiene Xilema

# ---------- inicio ----------
rx(r'<span class="badge"><i></i> Ahora en RE/MAX Inmomás</span>', '<span class="badge"><i></i> Xilema by Maia · consultoría internacional por proyectos</span>')
rx(r'<p class="lead">.*?</p>', '<p class="lead">Soy la fundadora de Xilema, mi consultoría internacional de personas por proyectos. Psicóloga organizacional (Máster en Psicología General Sanitaria) y coach de negocios y de vida, ayudo a empresas y emprendedores a ser más productivos, con procesos claros, datos, KPIs e IA.</p>')
rx(r'<a href="#contacto" data-go="contacto" class="btn ghost">Hablemos</a>', '<a href="%s" class="btn ghost" target="_blank" rel="noopener">Reserva tu primera sesión</a>' % BOOK)
rx(r'<div class="cv-sticky">.*?</div>\n', '<div class="cv-sticky"><span>¿Hablamos de tu empresa? Cuéntame qué necesitas 💙</span><a href="%s" class="btn solid sm" target="_blank" rel="noopener">Primera sesión</a></div>\n' % BOOK)
rx(r'\s*<figure class="lg"><img src="assets/logos/remax.png".*?</figure>', '')

# ---------- trayectoria ----------
rep('<small>100 en proceso hoy</small>', '')
rep('Personas de audiencia como speaker en la Convención Nacional de RE/MAX en Costa Rica', 'Personas de audiencia como speaker en una convención nacional inmobiliaria en Costa Rica')
rep('<b>Hoy</b><span>RE/MAX + Xilema</span>', '<b>Hoy</b><span>Xilema</span>')
REMAX = '''<article class="rcard solo" id="rc4">
      <div>
        <img class="co-logo" src="assets/logos/remax.png" alt="RE/MAX Inmomás">
        <span class="when">Desde enero de 2025 · Alicante, España <span class="prev">Experiencia anterior</span></span>
        <h3>RE/MAX Inmomás <span class="role">HR Business Partner &amp; People Operations</span></h3>
        <ul>
          <li><strong>Strategic Partner de la dirección:</strong> identifiqué, mediante coaching ejecutivo, las acciones estratégicas que optimizaron procesos y potenciaron resultados (productividad, desempeño, retención).</li>
          <li><strong>Centralización de datos:</strong> conecté por API (Monday.com con API REST y API key, entre otras plataformas) los datos de cada departamento y creé con IA aplicaciones y cuadros de mando inteligentes que los centralizan y sugieren mejoras: <strong>ecosistemas de People Analytics</strong> para todos los departamentos.</li>
          <li><strong>Procesos y Employee Experience:</strong> optimicé y diseñé procesos de personas; creé <strong>HUB</strong>, la app interna del equipo, y una plataforma multiusuario para negocios inmobiliarios internacionales, sin escribir código.</li>
          <li><strong>Coach de negocios de los agentes inmobiliarios:</strong> el mismo enfoque, a menor escala, en el negocio de cada agente: coaching 1 a 1 (más de 200 personas acompañadas), onboarding a medida y workshops de neuroventa, comunicación comercial y comportamiento.</li>
          <li><strong>Speaker</strong> en la Convención Nacional de RE/MAX en Costa Rica, ante más de 200 personas. Dirigí y presenté las reuniones extraordinarias del equipo junto al director.</li>
        </ul>
        <div class="tags"><span>Strategic Partner</span><span>People Analytics</span><span>IA aplicada</span><span>Coaching de negocios</span><span>Inmobiliario</span></div>
      </div>
    </article>
'''
XIL = '''<article class="rcard solo on" id="rc2">
      <div>
        <span class="xl2"><svg viewBox="0 0 100 114"><use href="#monstera"/></svg>Xilema</span>
        <span class="when">Desde 2026 · Mundial, en remoto <span class="now">Ahora</span></span>
        <h3>Xilema by Maia <span class="role">Consultoría internacional de personas por proyectos</span></h3>
        <ul>
          <li>Fundé mi consultoría: proyectos con <strong>objetivo claro, entregables definidos y acompañamiento de principio a fin</strong>, en castellano o inglés.</li>
          <li>Más de <strong>50 personas y empresas</strong> acompañadas en diferentes partes del mundo y en más de 5 sectores.</li>
          <li><strong>Productividad, People Analytics, selección ejecutiva, evaluaciones psicotécnicas y diseño organizacional</strong> para empresas de distintos países.</li>
          <li><strong>Optimización y creación de procesos</strong> de personas, con IA y cuadros de mando a medida, centralizando la información de cada área.</li>
          <li><strong>Coaching de negocios y de vida</strong> 1 a 1: propósito, hábitos y disciplina, indicadores clave y plan de negocios.</li>
          <li>Apps y plataformas creadas con IA, sin escribir código, y workshops de neuroventa para equipos comerciales.</li>
          <li><strong>Speaker</strong> invitada a eventos internacionales, con ponencias sobre personas, productividad y liderazgo.</li>
        </ul>
        <div class="tags"><span>Consultoría</span><span>People Analytics</span><span>Procesos</span><span>Coaching</span><span>Internacional</span></div>
        <a class="link" href="#xilema" data-go="xilema">Ver Xilema →</a>
      </div>
    </article>
'''
rx(r'<article class="rcard dual on" id="rc2">.*?</article>\n', REMAX + XIL)
rep('<button class="stop on" data-i="3" data-tone="red">', '<button class="stop" data-i="3"><i></i><b>2025</b><span>RE/MAX</span></button>\n    <button class="stop on" data-i="4" data-tone="red">')

# ---------- proyectos / speaker ----------
rep('<span class="yr">02 · RE/MAX Inmomás</span>', '<span class="yr">02 · Red inmobiliaria internacional</span>')
rep('Convención Nacional de RE/MAX · Costa Rica', 'Convención Nacional inmobiliaria · Costa Rica')
rep('En la Convención Nacional de RE/MAX en Costa Rica hablé', 'En la Convención Nacional de una red inmobiliaria en Costa Rica hablé')
rep('alt="Maia presentando la reunión extraordinaria de RE/MAX Inmomás junto al director de la compañía"', 'alt="Maia presentando una reunión extraordinaria junto al director de la compañía"')
rep('alt="Maia con el equipo de RE/MAX en la Convención Nacional"', 'alt="Maia con el equipo en la Convención Nacional"')
rep('<figcaption>Con el equipo de RE/MAX en la Convención Nacional</figcaption>', '<figcaption>Con el equipo en la Convención Nacional</figcaption>')
rep('<h3>Ponencias y workshops</h3><span>Charlas y talleres para equipos sobre personas, productividad y liderazgo.</span>', '<h3>Speaker, ponencias y team building</h3><span>Conferencias para convenciones y eventos, y workshops a medida para tu equipo.</span>')

# ---------- contacto ----------
rep('data-copy="maia.honczaryk@gmail.com"', 'data-copy="maia@xilema.net"')
rep('<b>maia.honczaryk@gmail.com</b>', '<b>maia@xilema.net</b>')
rx(r'<div class="cv-note" data-fly>.*?</div>\n', '<div class="cv-note" data-fly>\n    <b>¿Empezamos?</b>\n    Reserva una primera sesión y me cuentas qué necesita tu empresa o tu proyecto.\n    <a href="%s" class="btn solid" target="_blank" rel="noopener">Reserva tu primera sesión</a>\n  </div>\n' % BOOK)
rx(r'<footer class="foot">.*?</footer>', '<footer class="foot">© 2026 Xilema by Maia · Hecho con cariño en Alicante y con Antigravity ✦ · <a href="/">Volver a xilema.net</a></footer>')

# ---------- versión simple: sin Xilema ni Contacto (la web ya los tiene) ----------
rx(r'<a href="#xilema" data-go="xilema">Xilema</a>\s*', '')
rx(r'<a href="#contacto" data-go="contacto">Contacto</a>\s*', '')
rx(r'<a href="#xilema" data-go="xilema"><svg viewBox="0 0 24 24"><circle.*?</svg>Xilema</a>\s*', '<a href="#proyectos" data-go="proyectos"><svg viewBox="0 0 24 24"><path d="M5 20V10M12 20V4M19 20v-7"/></svg>Proyectos</a>\n  ')
rx(r'<a href="#contacto" data-go="contacto"><svg viewBox="0 0 24 24">(<path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/>)</svg>Hablemos</a>', '<a href="/#agenda"><svg viewBox="0 0 24 24"><path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/></svg>Contacto</a>')
rx(r'\s*<a class="link" href="#xilema" data-go="xilema">Ver Xilema →</a>', '')
rep('<a href="#contacto" data-go="contacto" class="btn solid sm">Hablemos</a>', '<a href="/#agenda" class="btn solid sm">Hablemos</a>')
rx(r'<!-- =+ PANEL · XILEMA =+ -->.*?(?=<!-- =+ PANEL · PROYECTOS)', '')
rx(r'<!-- =+ PANEL · CONTACTO =+ -->.*?(?=</main>)', '')
rep('<span class="eyebrow">05 · Proyectos</span>', '<span class="eyebrow">04 · Proyectos</span>')
rep('<span class="eyebrow">06 · Speaker</span>', '<span class="eyebrow">05 · Speaker</span>')
rep('<span class="eyebrow">07 · Formación, docencia e investigación</span>', '<span class="eyebrow">06 · Formación, docencia e investigación</span>')
# inicio más limpio
h1 = re.search(r'<h1>.*?</h1>', h, re.S).group(0)
rx(r'<section class="hubtext".*?</section>', '<section class="hubtext" id="hub" aria-label="Presentación">\n  ' + h1 + '\n  <p class="lead">Psicóloga, coach de negocios y consultora de personas. Te cuento cómo trabajo.</p>\n  <div class="btns">\n    <a href="#habilidades" data-go="habilidades" class="btn solid">Mis superpoderes</a>\n    <a href="#proyectos" data-go="proyectos" class="btn ghost">Ver proyectos</a>\n  </div>\n</section>')
for bad in ('data-go="contacto"', 'data-go="xilema"', 'id="p-xilema"', 'id="p-contacto"'):
    assert bad not in h, bad

# sin menciones a RE/MAX ni a las cifras "hoy" de la red
for bad in ('CV-Maia', ' 130 '):
    assert bad not in h, 'quedó: ' + bad + ' → ' + h[h.index(bad) - 80: h.index(bad) + 80]

# ---------- app.js ----------
arep('const fr = [.03, .34, .66, .985]', 'const fr = [.03, .26, .5, .74, .985]')
arep('let curF = fr[3], anim = 0;', 'let curF = fr[4], anim = 0;')
arep("mkPoses = ['think', 'present', 'point', 'tablet']", "mkPoses = ['think', 'present', 'point', 'coffee', 'tablet']")
arep('En la Convención Nacional de RE/MAX en Costa Rica hablé', 'En la Convención Nacional de una red inmobiliaria en Costa Rica hablé')
arep('para todos los departamentos en RE/MAX Inmomás, centralizando', 'para todos los departamentos de una red inmobiliaria internacional, centralizando')
arep('He acompañado a más de 300 personas y empresas y hoy hay 100 en proceso.', 'He acompañado a más de 300 personas y empresas.')
for bad in ('RE/MAX', 'Inmomás', '130'):
    assert bad not in a, 'JS quedó: ' + bad

arep("const order = ['hacer', 'habilidades', 'ruta', 'xilema', 'proyectos', 'speaker', 'formacion', 'contacto'];", "const order = ['hacer', 'habilidades', 'ruta', 'proyectos', 'speaker', 'formacion'];")
arep(" xilema: 'Xilema',", "")
arep(", contacto: 'Contacto' };", " };")
arep(" xilema: ['tablet', 'point'],", "")
a = re.sub(r", contacto: \['wave', 'coffee'\]", "", a)
assert "contacto" not in a.split("const figs")[1].split("\n")[0]
st = (src / 'stage.js').read_text(encoding='utf-8')
st, k1 = re.subn(r"    \{ id: 'xilema'.*?\n.*?\n", "", st, count=1)
st, k2 = re.subn(r",\n    \{ id: 'contacto'.*?\n.*?\n", "\n", st, count=1)
assert k1 == 1 and k2 == 1
for o, n in [("num: '05', name: 'Proyectos'", "num: '04', name: 'Proyectos'"), ("num: '06', name: 'Speaker'", "num: '05', name: 'Speaker'"), ("num: '07', name: 'Formación'", "num: '06', name: 'Formación'")]:
    assert o in st, o
    st = st.replace(o, n)
assert "xilema'" not in st and "contacto'" not in st

# ---------- salida ----------
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir()
(dst / 'index.html').write_text(h, encoding='utf-8')
(dst / 'app.js').write_text(a, encoding='utf-8')
(dst / 'stage.js').write_text(st, encoding='utf-8')
shutil.copy2(src / 'styles.css', dst / 'styles.css')
shutil.copy2(here / 'xilema.css', dst / 'xilema.css')
shutil.copytree(src / 'assets', dst / 'assets', ignore=shutil.ignore_patterns('.DS_Store', 'CV-*', 'revista ibero.png'))
print('ok ->', dst)
