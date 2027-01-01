import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()
def rep(o, n):
    global h
    assert o in h, 'NOT FOUND: ' + o[:80]
    h = h.replace(o, n, 1)
def rx(pat, new):
    global h
    h, k = re.subn(pat, lambda m: new, h, count=1, flags=re.S)
    assert k == 1, pat[:60]

rep('a ser más productivos, con datos, KPIs e IA.', 'a ser más productivos, con procesos claros, datos, KPIs e IA.')
# Qué aporto, tarjeta 04
rx(r'<article class="sticky s4".*?</article>', '<article class="sticky s4" data-fly><span class="num">04</span><h3>Ordenas y automatizas</h3><p>Optimizo los procesos que ya tienes y diseño los que hacen falta, y los automatizo con IA para quitar carga administrativa al equipo.</p><div class="tags"><span>Procesos</span><span>Automatización</span><span>IA aplicada</span></div></article>')
# Trayectoria
rep('<li>Employee Experience, coaching ejecutivo y resolución de conflictos para fidelizar al talento de alto rendimiento.</li>',
    '<li><strong>Optimización y diseño de procesos</strong>: reviso los que existen, creo los que hacen falta, con responsables, pasos e indicadores claros, y los automatizo cuando tiene sentido.</li>\n          <li>Employee Experience, coaching ejecutivo y resolución de conflictos para fidelizar al talento de alto rendimiento.</li>')
rep('<li>Consultoría en <strong>diseño organizacional</strong>: optimización de estructuras, roles y procesos.</li>', '<li>Consultoría en <strong>diseño organizacional</strong>: optimización y diseño de estructuras, roles y <strong>procesos</strong>.</li>')
rep('<li><strong>People Ops con IA</strong>: procesos de personas automatizados y cuadros de mando a medida.</li>', '<li><strong>Optimización y creación de procesos</strong> de personas, con IA y cuadros de mando a medida.</li>')
# Xilema servicio 04
rep('<h3>People Ops con IA</h3><span>Procesos de personas automatizados y cuadros de mando.</span>', '<h3>Procesos y People Ops con IA</h3><span>Optimizo los procesos que tienes y creo los que faltan, con automatización y cuadros de mando.</span>')
# Proyectos: tarjeta 07
FLOW = '''<span class="pic bl"><svg class="pi-art" viewBox="0 0 220 84" aria-hidden="true">
        <rect x="12" y="26" width="48" height="32" rx="6" fill="#fff" stroke="#FFE58F" stroke-width="2.5"/><path d="M22 38h28M22 46h18" stroke="#09318D" stroke-width="2.4" stroke-linecap="round"/>
        <path d="M64 42h20m-6-6 6 6-6 6" fill="none" stroke="#FFE58F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="88" y="26" width="48" height="32" rx="6" fill="#EED2E2" stroke="#09318D" stroke-width="2.5"/><circle cx="112" cy="42" r="8" fill="#fff" stroke="#09318D" stroke-width="2.2"/><path d="M112 36v12M106 42h12" stroke="#C4559A" stroke-width="2.4" stroke-linecap="round"/>
        <path d="M140 42h20m-6-6 6 6-6 6" fill="none" stroke="#FFE58F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="164" y="26" width="44" height="32" rx="6" fill="#FFE58F" stroke="#09318D" stroke-width="2.5"/><path d="M175 42l6 6 12-13" fill="none" stroke="#09318D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      </svg></span>'''
CARD = '''    <article class="pcard c1" data-fly>
      %s
      <span class="yr">07 · Procesos</span>
      <h3>Optimización y creación de procesos</h3>
      <p>Reviso cómo se hacen las cosas, optimizo los procesos que ya existen y diseño los que hacen falta: pasos claros, responsables, plazos e indicadores. Cuando tiene sentido, los automatizo con IA y los conecto con cuadros de mando para que el equipo gane tiempo y la dirección vea qué funciona.</p>
      <div class="tags"><span>Procesos</span><span>Mejora continua</span><span>Automatización</span><span>Diseño de procesos</span></div><i class="tape"></i>
    </article>
''' % FLOW
i = h.index('<i class="tape"></i>\n    </article>\n  </div>\n</div>\n\n<!-- ================= PANEL · SPEAKER')
j = i + len('<i class="tape"></i>\n    </article>\n')
h = h[:j] + CARD + h[j:]
open(P, 'w', encoding='utf-8').write(h)

a = open('app.js', encoding='utf-8').read()
o = "    { n: 'Adaptabilidad y gestión del cambio', g: 0,"
assert o in a
a = a.replace(o, "    { n: 'Optimización y diseño de procesos', g: 0, d: 'Reviso cómo se hacen las cosas, optimizo los procesos que ya existen y diseño los que hacen falta, con responsables, pasos claros e indicadores, y los automatizo cuando tiene sentido.', t: ['Procesos', 'Mejora continua', 'Automatización'] },\n" + o, 1)
open('app.js', 'w', encoding='utf-8').write(a)

c = open('styles.css', encoding='utf-8').read()
c += '''
.pgrid .pcard:last-child:nth-child(odd){grid-column:1/-1;translate:0 0}
.pgrid .pcard:last-child:nth-child(odd) .pic{height:130px}
'''
open('styles.css', 'w', encoding='utf-8').write(c)

g = open('dev/gen_cv.py', encoding='utf-8').read()
def r(o, n):
    global g
    assert o in g, o[:70]
    g = g.replace(o, n, 1)
r("'Productividad, Performance Management, KPIs, OKRs, gestión del cambio, diseño organizacional.'", "'Productividad, Performance Management, KPIs, OKRs, optimización y diseño de procesos, gestión del cambio.'")
r("'Productivity, Performance Management, KPIs, OKRs, change management, organizational design.'", "'Productivity, Performance Management, KPIs, OKRs, process optimization and design, change management.'")
r("People Analytics, KPIs y OKRs, Employee Experience y automatización con IA", "People Analytics, KPIs y OKRs, optimización de procesos, Employee Experience y automatización con IA")
r("People Analytics, KPIs and OKRs, Employee Experience and AI-driven automation", "People Analytics, KPIs and OKRs, process optimization, Employee Experience and AI-driven automation")
r("'Onboarding a medida, informes psicotécnicos y workshops", "'Optimización y diseño de procesos de personas; onboarding a medida, informes psicotécnicos y workshops")
r("'Tailored onboarding, psychotechnical reports", "'People process optimization and design; tailored onboarding, psychotechnical reports")
r("'Diseño organizacional, planes de desarrollo y clima laboral.'", "'Diseño organizacional, optimización de procesos, planes de desarrollo y clima laboral.'")
r("'Organizational design, development plans and workplace climate.'", "'Organizational design, process optimization, development plans and workplace climate.'")
open('dev/gen_cv.py', 'w', encoding='utf-8').write(g)
print('ok')
