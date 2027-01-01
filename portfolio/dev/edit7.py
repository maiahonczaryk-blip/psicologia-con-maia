import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()
svg = re.search(r'<span class="pic bl"><svg class="pi-art".*?</svg></span>', h, re.S).group(0)
def card(pic, k, t, p, tags, i):
    return ('    <article class="pcard c%d" data-fly>\n      %s\n      <span class="yr">%s</span>\n      <h3>%s</h3>\n      <p>%s</p>\n      <div class="tags">%s</div><i class="tape"></i>\n    </article>' %
            (i % 3, pic, k, t, p, ''.join('<span>%s</span>' % x for x in tags)))
CARDS = [
 ('<span class="pic"><img src="assets/img/analytics.jpg" alt="" loading="lazy"></span>', '01 · Datos + personas', 'People Analytics', 'Me gusta que los números cuenten la historia de las personas. Con Monday.com, IA y cualquier fuente de datos armo ecosistemas y cuadros de mando para todos los departamentos, y la dirección decide con calma.', ['Monday.com', 'IA', 'Dashboards', 'KPIs']),
 ('<span class="pic sun"><big>Cuadro<br>de mandos</big></span>', '02 · RE/MAX Inmomás', 'Cuadro de mandos inteligente', 'Una plataforma que reúne los indicadores clave de cada departamento, cruza los datos entre áreas e incluso sugiere mejoras a partir de ellos. Todo el negocio, en una sola pantalla.', ['KPIs', 'Correlaciones', 'Mejora continua', 'IA']),
 ('<span class="pic"><img src="assets/img/ia.jpg" alt="" loading="lazy"></span>', '03 · Employee Experience', 'HUB, la app interna del equipo', 'Diseñé HUB pensando en el día a día: cada persona tiene en su móvil lo que necesita para trabajar. Sigue su business plan, carga sus KPIs, guarda los QR de reseñas de Google, consulta su facturación y el directorio de la empresa, usa herramientas de IA jurídicas y financieras y conecta su calendario.', ['App móvil', 'Employee Experience', 'IA', 'KPIs']),
 ('<span class="pic"><img src="assets/img/inmobiliaria.jpg" alt="" loading="lazy"></span>', '04 · Con IA, sin escribir código', 'Plataforma multiusuario para negocios inmobiliarios sin fronteras', 'Conecta a brokers, agentes, colaboradores y embajadores de distintos países en un mismo espacio: enlaces de referido con logo propio, paneles por rol, métricas por región, asignación de clientes y un laboratorio de marketing con dossieres y guías personalizables. La creé con IA, sin escribir código, y está publicada en Vercel.', ['Multiusuario', 'Inmobiliario internacional', 'Antigravity', 'Vercel']),
 ('<span class="pic"><img src="assets/img/equipo.jpg" alt="" loading="lazy"></span>', '05 · Onboarding', 'Onboarding a medida para cada empresa', 'Rediseño los onboardings de cada empresa para adaptarlos al perfil de cada persona, y que arranque con ganas y rinda desde el primer día. Incluye el Plan Onboarding 360 y el rediseño del máster inmobiliario, con módulos, guías del formador y calendarios claros.', ['Onboarding 360', 'L&amp;D', 'Diseño instruccional']),
 (svg, '06 · Psicología aplicada', 'Evaluación de perfiles e informes psicotécnicos', 'Evalúo perfiles y preparo informes psicotécnicos que se entienden: encaje cultural, competencias y plan de desarrollo, tanto para la dirección como para cada persona.', ['Psicotécnicos', 'Culture Fit', 'Perfiles de personalidad']),
]
grid = '<div class="pgrid">\n' + '\n'.join(card(*c, i) for i, c in enumerate(CARDS)) + '\n  </div>\n'
i0 = h.index('<div class="flips">'); i1 = h.index('<!-- ================= PANEL · SPEAKER')
h = h[:i0] + grid + '</div>\n\n' + h[i1:]
o = 'Toca cada tarjeta para darle la vuelta; vuelve a tocarla para regresar.'
assert o in h
h = h.replace(o, 'Lo que he construido con personas, datos e IA.')
open(P, 'w', encoding='utf-8').write(h)

c = open('styles.css', encoding='utf-8').read()
c += '''

/* ---------- v10: tarjetas más grandes y legibles ---------- */
.notes4{gap:30px 26px;margin:10px 0 28px}
.notes4 .pol-eq{order:9;grid-column:1/-1;justify-self:center;width:250px;margin:16px 0 0;rotate:-2deg}
.notes4 .s1,.notes4 .s2{padding-top:30px}
.notes4 .sticky{padding:30px 24px 24px}
.notes4 .sticky h3{font-size:25px;margin:0 30px 8px 0;line-height:1.1}
.notes4 .sticky p{font-size:15.5px;line-height:1.5}
.notes4 .sticky .tags{margin-top:12px}
.notes4 .sticky .tags span{font-size:12.5px;padding:3px 11px}
.notes4 .sticky .num{font-size:30px;top:8px;right:14px}
.notes4 .sticky::before{top:-9px;width:17px;height:17px;margin-left:-8px}
@media(max-width:1100px){
  .notes4 .pol-eq{width:min(220px,70%);margin-top:8px}
  .notes4 .s1,.notes4 .s2{padding-top:30px}
  .notes4 .sticky h3{font-size:22px}.notes4 .sticky p{font-size:15px}
}
/* Proyectos como tarjetas de Formación */
.pgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:38px 26px;padding-top:28px}
.pcard{position:relative;display:flex;flex-direction:column;background:#fff;border:1.5px solid var(--blue);box-shadow:5px 6px 0 var(--blue);border-radius:4px;padding:18px 18px 20px;transition:transform .4s var(--ease)}
.pcard.c0{background:var(--sun);rotate:-1.4deg}.pcard.c1{background:var(--pink);rotate:1.2deg}.pcard.c2{background:#fff;rotate:-.8deg}
.pcard:nth-child(even){translate:0 14px}
.pcard:hover{rotate:0deg;translate:0 -6px}
.pcard::before{content:"";position:absolute;top:-10px;left:50%;width:70px;height:24px;margin-left:-35px;background:rgba(238,210,226,.95);border:1px solid rgba(9,49,141,.12);transform:rotate(-3deg)}
.pcard.c1::before,.pcard.c0::before{background:rgba(255,255,255,.85)}
.pcard .tape{display:none}
.pcard .pic{display:block;height:150px;border-radius:3px;overflow:hidden;background:var(--pink);flex:none;position:relative;margin-bottom:14px;border:1.5px solid rgba(9,49,141,.18)}
.pcard .pic img{width:100%;height:100%;object-fit:cover}
.pcard .pic.sun{background:#fff}.pcard .pic.bl{background:var(--blue)}
.pcard .pic big{position:absolute;inset:0;display:grid;place-items:center;font-family:var(--serif);font-size:40px;line-height:1;color:var(--blue);text-align:center}
.pcard .yr{font-family:var(--hand);font-size:26px;color:var(--rose);line-height:1;margin-bottom:6px}
.pcard h3{font-size:26px;line-height:1.08;color:var(--blue);margin-bottom:10px}
.pcard p{font-size:15px;line-height:1.55;color:var(--ink);margin:0 0 12px}
.pcard .tags{margin-top:auto}
.pcard .tags span{font-size:12.5px;padding:3px 11px}
@media(max-width:1100px){
  .pgrid{grid-template-columns:1fr;gap:34px}
  .pcard:nth-child(even){translate:0 0}
  .pcard h3{font-size:24px}.pcard p{font-size:15px}
}
'''
open('styles.css', 'w', encoding='utf-8').write(c)

# ---- CV ----
g = open('dev/gen_cv.py', encoding='utf-8').read()
def r(o, n):
    global g
    assert o in g, o[:70]
    g = g.replace(o, n)
# palabras clave más sobrias (una línea por grupo)
r("'Productividad, Performance Management, KPIs, OKRs, alineación con negocio (P&amp;L), gestión del cambio, diseño organizacional.'", "'Productividad, Performance Management, KPIs, OKRs, gestión del cambio, diseño organizacional.'")
r("'Talent Acquisition, Full-cycle Recruiting, Executive Search, Onboarding, Employee Experience, retención, Learning &amp; Development.'", "'Talent Acquisition, Executive Search, Onboarding, Employee Experience, retención, Learning &amp; Development.'")
r("'People Analytics, HR Analytics, Data-driven HR, dashboards, IA generativa, automatización de procesos, HR Tech.'", "'People Analytics, Data-driven HR, dashboards, IA generativa, automatización de procesos, HR Tech.'")
r("'Evaluación psicométrica, culture fit, coaching ejecutivo y de negocios, resolución de conflictos, gestión de stakeholders, neuroventa.'", "'Evaluación psicométrica, culture fit, coaching ejecutivo y de negocios, resolución de conflictos, neuroventa.'")
r("'Productivity, Performance Management, KPIs, OKRs, business alignment (P&amp;L), change management, organizational design.'", "'Productivity, Performance Management, KPIs, OKRs, change management, organizational design.'")
r("'Talent Acquisition, Full-cycle Recruiting, Executive Search, Onboarding, Employee Experience, retention, Learning &amp; Development.'", "'Talent Acquisition, Executive Search, Onboarding, Employee Experience, retention, Learning &amp; Development.'")
r("'People Analytics, HR Analytics, Data-driven HR, dashboards, generative AI, process automation, HR Tech.'", "'People Analytics, Data-driven HR, dashboards, generative AI, process automation, HR Tech.'")
r("'Psychometric assessment, culture fit, executive and business coaching, conflict resolution, stakeholder management, neuro-selling.'", "'Psychometric assessment, culture fit, executive and business coaching, conflict resolution, neuro-selling.'")
# pie de página con botón
r(".pf{margin-top:auto", ".pfx{margin-top:auto") if ".pf{margin-top:auto" in g else None
g = g.replace('.body{padding:4.4mm 14mm 0 14mm;flex:1;display:flex;flex-direction:column}', '.body{padding:4.4mm 14mm 0 14mm;flex:1;display:flex;flex-direction:column}\n.bot{flex:none;height:17mm;background:var(--soft);padding:0 14mm;display:flex;align-items:center;justify-content:space-between;gap:6mm}\n.bot .tx{font-size:8.4pt;color:var(--ink);line-height:1.35}\n.bot .tx b{display:block;font-size:9.4pt;color:var(--blue);font-weight:600}\n.bot a.btn{border:0;background:var(--blue);color:#fff;font-weight:600;font-size:9.2pt;padding:3mm 6.5mm;border-radius:99mm;box-shadow:.9mm .9mm 0 var(--rose);white-space:nowrap}')
r("    </div>\n  </div>\n</div>\n</body>", "    </div>\n  </div>\n  <footer class=\"bot\">\n    <div class=\"tx\"><b>{pf_l}</b>{pf_d}</div>\n    <a class=\"btn\" href=\"https://www.xilema.net/maia\">{pf_b} →</a>\n  </footer>\n</div>\n</body>")
g = g.replace("pf_l='Portfolio interactivo', pf_d='Proyectos, vídeos de ponencias y más sobre cómo trabajo.'", "pf_l='Portfolio interactivo', pf_d='Proyectos, vídeos de ponencias y más sobre cómo trabajo.', pf_b='Ver mi portfolio'")
g = g.replace("pf_l='Interactive portfolio', pf_d='Projects, speaking videos and more about how I work.'", "pf_l='Interactive portfolio', pf_d='Projects, speaking videos and more about how I work.', pf_b='View my portfolio'")
open('dev/gen_cv.py', 'w', encoding='utf-8').write(g)
print('ok')
