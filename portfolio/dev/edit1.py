import re, io
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global h
    assert old in h, 'NOT FOUND: ' + old[:70]
    h = h.replace(old, new, count)

# ---- NAV ----
rep('''  <a href="#coaching" data-go="coaching">Coaching</a>
  <a href="#habilidades" data-go="habilidades">Habilidades</a>
  <a href="#ruta" data-go="ruta">Trayectoria</a>
  <a href="#xilema" data-go="xilema">Xilema</a>
  <a href="#proyectos" data-go="proyectos">Proyectos</a>
  <a href="#contacto" data-go="contacto">Contacto</a>''',
'''  <a href="#habilidades" data-go="habilidades">Habilidades</a>
  <a href="#ruta" data-go="ruta">Trayectoria</a>
  <a href="#xilema" data-go="xilema">Xilema</a>
  <a href="#proyectos" data-go="proyectos">Proyectos</a>
  <a href="#formacion" data-go="formacion">Formación</a>
  <a href="#contacto" data-go="contacto">Contacto</a>''')
rep('''  <a href="#coaching" data-go="coaching"><svg viewBox="0 0 24 24"><path d="M2 20l7-11 4 6 3-4 6 9z"/></svg>Coaching</a>
''', '')
rep('''Ruta</a>
''', '''Ruta</a>
  <a href="#xilema" data-go="xilema"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c3 3 3 14 0 17M12 3.5c-3 3-3 14 0 17"/></svg>Xilema</a>
''')

# ---- HUB ----
rep('<span>🎓 Profesora universitaria</span>', '<span>🎓 Profesora universitaria</span><span>🎤 Speaker</span>')
rep('Hecho con personas, ladrillos y un poco de IA', 'Hecho con personas, datos y un poco de IA')

# ---- QUÉ APORTO: sin sellos, con "aportos en números" ----
h = re.sub(r'  <div class="stamps">.*?</div>\n  <div class="notes">', '  <div class="notes">', h, count=1, flags=re.S)
rep('<span class="eyebrow">01 · Qué aporto a tu empresa</span>', '<span class="eyebrow">01 · Qué aporto a tu empresa</span>')
rep('<span>No-code</span><span>Automatización</span>', '<span>Antigravity</span><span>Automatización</span>')
rep('''Onboarding, desarrollo, coaching de negocios y de vida y Employee Experience con OKRs y KPIs claros para que el talento de alto rendimiento se quede.''',
    '''Onboarding a medida, desarrollo, coaching y Employee Experience con OKRs y KPIs claros para que el talento de alto rendimiento se quede.''')
NUMS = '''  <section class="nums" data-fly>
    <span class="hand nums-k">Mis aportos en números</span>
    <h3>Un cambio puntual, un indicador que se mueve</h3>
    <p class="nums-l">Cada mejora que implanto apunta a un KPI concreto. Esto es lo que muevo y el alcance real de cada cambio.</p>
    <div class="nrows">
      <article class="nrow" style="--c:var(--pink)"><h4>Onboarding a medida por perfil</h4><div class="tags"><span>Tiempo hasta la productividad plena</span><span>Retención temprana</span></div><p class="al"><b>+130</b> agentes inmobiliarios autónomos acompañados</p></article>
      <article class="nrow" style="--c:var(--sun)"><h4>Selección con psicotécnicos y culture fit</h4><div class="tags"><span>Calidad de contratación</span><span>Rotación temprana</span></div><p class="al"><b>5</b> empresas cliente asesoradas a nivel C-Level</p></article>
      <article class="nrow" style="--c:var(--rose)"><h4>Cuadro de mandos y People Analytics</h4><div class="tags"><span>Velocidad de decisión</span><span>Seguimiento de KPIs</span></div><p class="al"><b>1</b> ecosistema para todos los departamentos</p></article>
      <article class="nrow" style="--c:var(--blue)"><h4>Automatización de tareas con IA</h4><div class="tags"><span>Horas administrativas</span><span>Tiempo de respuesta</span></div><p class="al">Apps internas, documentos y traducciones que se generan solos</p></article>
      <article class="nrow" style="--c:var(--pink)"><h4>Hábitos y seguimiento de KPIs con HAB</h4><div class="tags"><span>Cumplimiento del business plan</span><span>Constancia comercial</span></div><p class="al">Cada persona ve y carga sus indicadores desde el móvil</p></article>
    </div>
  </section>
'''
rep('  <figure class="polaroid pol-eq" data-fly><img src="assets/img/equipo.jpg"', NUMS + '  <figure class="polaroid pol-eq" data-fly><img src="assets/img/equipo.jpg"')

# ---- COACHING: se elimina el panel ----
h = re.sub(r'<!-- =+ PANEL · COACHING =+ -->.*?(?=<!-- =+ PANEL · HABILIDADES)', '', h, count=1, flags=re.S)

# ---- HABILIDADES ----
rep('<span class="eyebrow">03 · Habilidades</span>', '<span class="eyebrow">02 · Habilidades</span>')
rep('''Toca cada una para desbloquearla y ver cómo la aplico. Uso la tecnología como un recurso para desarrollar personas, y todo lo tecnológico lo hago <strong>sin escribir código</strong>.''',
    '''Toca una habilidad: se desbloquea y se abre su ficha, que se queda abierta hasta que la cierres. Uso la tecnología como un recurso para desarrollar personas.''')
h = re.sub(r'  <div class="sk-panel" id="skPanel".*?</div>\n  <div class="skgroups"', '  <div class="skgroups"', h, count=1, flags=re.S)
rep('<button class="btn sm ghost" id="ulAll" type="button">Desbloquear todas</button></div>',
    '<button class="btn sm ghost" id="ulAll" type="button">Desbloquear todas</button><span class="ul-done" id="ulDone" hidden>🎉 ¡Todas desbloqueadas! Ahora ya sabes todo lo que hago. Si algo te interesa, hablemos.</span></div>')

# ---- TRAYECTORIA ----
rep('<span class="eyebrow">04 · Trayectoria</span>', '<span class="eyebrow">03 · Trayectoria</span>')
HITOS = '''  <div class="hitos" data-fly>
    <div class="hito" style="--c:var(--pink)"><b data-count="130" data-prefix="+">+130</b><span>Agentes inmobiliarios autónomos acompañados en RE/MAX Inmomás</span></div>
    <div class="hito" style="--c:var(--sun)"><b data-count="5">5</b><span>Empresas cliente asesoradas a nivel C-Level en Unitea</span></div>
    <div class="hito" style="--c:var(--rose)"><b data-count="5" data-prefix="+">+5</b><span>Años en Recursos Humanos, del reclutamiento a la productividad</span></div>
    <div class="hito" style="--c:var(--blue)"><b data-count="1">1</b><span>Ecosistema de People Analytics para todos los departamentos</span></div>
    <div class="hito" style="--c:var(--sun)"><b data-count="200" data-prefix="+">+200</b><span>Personas de audiencia como speaker en la Convención Nacional de RE/MAX en Costa Rica</span></div>
  </div>
'''
rep('  <div class="roadwrap" id="roadwrap" data-fly>', HITOS + '  <div class="roadwrap" id="roadwrap" data-fly>')

CARDS = '''<div class="rcards" data-fly>
    <article class="rcard" id="rc0">
      <div>
        <span class="when">Diciembre 2021 – Diciembre 2022 · Buenos Aires, Argentina</span>
        <h3>Freelance <span class="role">Técnica en Selección de Personal</span></h3>
        <ul>
          <li>Procesos de selección integrales de principio a fin: <strong>sourcing, criba de CV, entrevistas por competencias y cierre</strong> con cada empresa cliente.</li>
          <li>Cobertura ágil de perfiles <strong>administrativos, creativos y comerciales</strong>, también en picos de demanda.</li>
          <li>Búsqueda activa de candidatos en LinkedIn y otras plataformas, y gestión del pipeline hasta la incorporación.</li>
          <li>Feedback cuidado a cada persona candidata, porque una buena experiencia de selección también cuida la marca empleadora.</li>
          <li>Base de mi forma de trabajar hoy: entender a la persona antes que al puesto.</li>
        </ul>
        <div class="tags"><span>Sourcing</span><span>Entrevistas por competencias</span><span>Reclutamiento</span><span>Employer branding</span></div>
      </div>
      <figure class="polaroid"><img src="assets/img/ponencia.jpg" alt="Selección y entrevistas" loading="lazy"><span>Mis inicios</span><i class="tape"></i></figure>
    </article>
    <article class="rcard" id="rc1">
      <div>
        <img class="co-logo" src="assets/logos/unitea.png" alt="Unitea">
        <span class="when">Diciembre 2022 – Diciembre 2025 · Buenos Aires, Argentina</span>
        <h3>Unitea <span class="role">HR Business Consultant</span></h3>
        <ul>
          <li>Dirigí operaciones de <strong>consultoría B2B</strong> de talento y asesoré a nivel <strong>C-Level a 5 empresas cliente</strong>.</li>
          <li>Lideré <strong>Talent Acquisition (headhunting E2E)</strong> de perfiles estratégicos: definición del perfil, búsqueda directa, entrevistas y cierre.</li>
          <li>Evaluaciones <strong>psicotécnicas</strong> rigurosas e informes para la dirección, para asegurar el culture fit y reducir el riesgo de rotación temprana.</li>
          <li>Consultoría en <strong>diseño organizacional</strong>: optimización de estructuras, roles y procesos.</li>
          <li>Planes de desarrollo y mejora del <strong>clima laboral</strong> adaptados a cada cliente.</li>
          <li>Interlocución directa con fundadores y directivos: traducía necesidades de negocio en decisiones de personas.</li>
        </ul>
        <div class="tags"><span>Headhunting</span><span>Culture Fit</span><span>Psicotécnicos</span><span>Diseño organizacional</span><span>Clima laboral</span><span>C-Level</span></div>
      </div>
      <figure class="polaroid"><img src="assets/img/coaching.jpg" alt="Sesión de consultoría" loading="lazy"><span>Consultoría B2B</span><i class="tape"></i></figure>
    </article>
    <article class="rcard dual on" id="rc2">
      <span class="par-badge">En paralelo · Mi actualidad</span>
      <div class="co">
        <img class="co-logo" src="assets/logos/remax.png" alt="RE/MAX Inmomás">
        <span class="when">Desde enero de 2025 · Alicante, España <span class="now">Ahora</span></span>
        <h3>RE/MAX Inmomás <span class="role">HR Business Partner &amp; People Operations</span></h3>
        <ul>
          <li><strong>Strategic Partner</strong> de la dirección y de <strong>+130 agentes inmobiliarios autónomos</strong>: alineo su desarrollo con los objetivos comerciales, con foco en productividad, desempeño y retención.</li>
          <li>Diseñé e implementé el <strong>ecosistema de People Analytics en Monday.com</strong> para todos los departamentos: tableros, automatizaciones y visibilidad de datos para decidir.</li>
          <li>Creé el <strong>cuadro de mandos inteligente</strong>: centraliza los KPIs de cada área, correlaciona datos y sugiere mejoras.</li>
          <li>Diseñé <strong>HAB</strong>, la app de Employee Experience: business plan, KPIs, reseñas de Google, facturación, directorio de contactos, calendario y herramientas de IA jurídicas y financieras.</li>
          <li>Construí con IA una <strong>plataforma multiusuario</strong> para negocios inmobiliarios internacionales, sin escribir código.</li>
          <li><strong>Onboardings a medida</strong> por perfil, formación del máster inmobiliario, evaluación de perfiles e informes psicotécnicos.</li>
          <li>Employee Experience, coaching ejecutivo y resolución de conflictos para fidelizar al talento de alto rendimiento.</li>
          <li><strong>Speaker</strong> en la Convención Nacional de RE/MAX en Costa Rica, ante más de 200 personas.</li>
        </ul>
        <div class="tags"><span>People Analytics</span><span>KPIs</span><span>Employee Experience</span><span>Onboarding</span><span>IA</span><span>Speaker</span></div>
      </div>
      <div class="co">
        <span class="xl2"><svg viewBox="0 0 100 114"><use href="#monstera"/></svg>Xilema</span>
        <span class="when">Desde 2025 · Mundial, en remoto <span class="now">Ahora</span></span>
        <h3>Xilema by Maia <span class="role">Consultoría internacional de personas por proyectos</span></h3>
        <ul>
          <li>Fundé mi consultoría: proyectos con <strong>objetivo claro, entregables definidos y acompañamiento de principio a fin</strong>, en castellano o inglés.</li>
          <li>Proyectos de <strong>productividad, People Analytics, selección ejecutiva, evaluaciones psicotécnicas y diseño organizacional</strong> para empresas de distintos países.</li>
          <li><strong>People Ops con IA</strong>: procesos de personas automatizados y cuadros de mando a medida.</li>
          <li><strong>Coaching de negocios y de vida</strong> 1 a 1: propósito, hábitos y disciplina, indicadores clave y plan de negocios para emprendedores y líderes.</li>
          <li><strong>Speaker y ponencias</strong> para equipos y eventos sobre personas, productividad y liderazgo.</li>
        </ul>
        <div class="tags"><span>Consultoría</span><span>Executive search</span><span>Coaching</span><span>Internacional</span></div>
        <a class="link" href="#xilema" data-go="xilema">Ver Xilema →</a>
      </div>
    </article>
  </div>
</div>

'''
h = re.sub(r'<div class="rcards" data-fly>.*?(?=<!-- =+ PANEL · XILEMA)', CARDS, h, count=1, flags=re.S)

# ---- XILEMA ----
rep('<span class="eyebrow">05 · Mi consultora · internacional · por proyectos</span>', '<span class="eyebrow">04 · Mi consultora · internacional · por proyectos</span>')
rep('<h3>Ponencias y talleres</h3><span>Sesiones para equipos sobre personas, liderazgo y tecnología.</span>',
    '<h3>Speaker y ponencias</h3><span>Charlas para equipos y eventos sobre personas, productividad y liderazgo.</span>')
COACH = '''  <div class="coach" data-fly>
    <h3 class="sub-h">Y además, coaching de negocios y de vida</h3>
    <p class="sub-l">Mi base es la psicología; el coaching es una herramienta más para acompañar a emprendedores y líderes en sesiones 1 a 1.</p>
  </div>
  <div class="notes cc">
    <article class="sticky" data-fly><span class="num">01</span><h3>Propósito, hábitos y disciplina</h3><p>Sesiones personales para definir qué quieren hacer con su vida, construir hábitos y disciplina y ser consecuentes con ello.</p><div class="tags"><span>Propósito</span><span>Hábitos</span><span>Disciplina</span></div></article>
    <article class="sticky" data-fly><span class="num">02</span><h3>Indicadores y plan de negocios</h3><p>Potenciamos los resultados siguiendo indicadores clave de negocio y construyendo un plan de negocios claro.</p><div class="tags"><span>KPIs</span><span>Business plan</span></div></article>
    <article class="sticky wide" data-fly><span class="num">03</span><h3>La montaña rusa de emprender</h3><p>Acompaño a emprendedores a desarrollar su potencial y a atravesar la incertidumbre de tener un negocio, con estrategias pensadas para cada momento.</p><div class="tags"><span>Emprendedores</span><span>Estrategia</span><span>Incertidumbre</span></div></article>
  </div>
'''
rep('  <a href="https://xilema.net" target="_blank" rel="noopener" class="btn light" data-fly>Visitar Xilema</a>', COACH + '  <a href="https://xilema.net" target="_blank" rel="noopener" class="btn light" data-fly>Visitar Xilema</a>')

# ---- PROYECTOS ----
rep('<span class="eyebrow">06 · Proyectos</span>', '<span class="eyebrow">05 · Proyectos</span>')
rep('Toca cada foto para darle la vuelta.', 'Toca cada tarjeta para darle la vuelta; vuelve a tocarla para regresar.')
rep('<span class="k">07 · Personas</span><span class="t">Coaching, DISC y ponencias</span>', '<span class="k">07 · Personas</span><span class="t">Speaker y ponencias</span>')
rep('''<span class="t">Equipos que se entienden</span><p>Sesiones de coaching preparadas y resumidas con IA, talleres de perfiles DISC para equipos comerciales, ponencias, resolución de conflictos y planes de Employee Experience que fidelizan al talento.</p><span class="tags"><span>Coaching</span><span>DISC</span><span>Ponencias</span></span>''',
    '''<span class="t">Hablar para que las personas actúen</span><p>Tengo formación como speaker y me han invitado a eventos como la Convención Nacional de RE/MAX en Costa Rica, donde hablé ante más de 200 personas. Mis ponencias hablan de personas, productividad y liderazgo, y uso herramientas como DISC para que cada equipo se entienda mejor.</p><span class="tags"><span>Speaker</span><span>Ponencias</span><span>Liderazgo</span><span>Costa Rica</span></span>''')
rep('<span>Psicotécnicos</span><span>Culture Fit</span><span>DISC</span>', '<span>Psicotécnicos</span><span>Culture Fit</span><span>Perfiles de personalidad</span>')
rep('Con IA, sin código', 'Con IA, sin escribir código')

# ---- FORMACIÓN ----
rep('<span class="eyebrow">07 · Formación, docencia e investigación</span>', '<span class="eyebrow">06 · Formación, docencia e investigación</span>')
SPK = '''    <article class="ecard" data-fly><span class="yr">4 · Speaker</span><h3>Formación como speaker</h3><p>Invitada a eventos como la <b>Convención Nacional de RE/MAX en Costa Rica</b>, donde hablé ante <b>más de 200 personas</b>.</p></article>
'''
rep('    <article class="ecard" data-fly><span class="yr">4 · 2024</span>', SPK + '    <article class="ecard" data-fly><span class="yr">5 · 2024</span>')
rep('<span class="yr">5 · 2023 – 2024</span>', '<span class="yr">6 · 2023 – 2024</span>')
rep('<span class="yr">6 · Idiomas</span>', '<span class="yr">7 · Idiomas</span>')

# ---- CONTACTO ----
rep('<span class="eyebrow">08 · Contacto</span>', '<span class="eyebrow">07 · Contacto</span>')

open(P, 'w', encoding='utf-8').write(h)
print('ok')
