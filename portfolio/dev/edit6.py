import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()
def rep(old, new):
    global h
    assert old in h, 'NOT FOUND: ' + old[:90]
    h = h.replace(old, new, 1)
def rx(pat, new):
    global h
    h, n = re.subn(pat, lambda m: new, h, count=1, flags=re.S)
    assert n == 1, 'RX NOT FOUND: ' + pat[:80]

# no indexar (el portfolio vivirá en una subpágina oculta de Xilema)
rep('<meta name="author" content="Maia B. Honczaryk">', '<meta name="author" content="Maia B. Honczaryk">\n<meta name="robots" content="noindex,nofollow,noarchive">')

# Qué aporto: post-its más compactos y con el texto dentro
rx(r'<article class="sticky s1".*?</article>', '<article class="sticky s1" data-fly><span class="num">01</span><h3>Fichas mejor</h3><p>Headhunting, LinkedIn Recruiter, psicotécnicos y culture fit para encontrar a quien encaja de verdad y se queda.</p><div class="tags"><span>Talent Acquisition</span><span>Culture Fit</span></div></article>')
rx(r'<article class="sticky s2".*?</article>', '<article class="sticky s2" data-fly><span class="num">02</span><h3>Retienes y haces crecer</h3><p>Onboarding a medida, desarrollo y coaching, con OKRs y KPIs claros para que el talento se sienta bien y se quede.</p><div class="tags"><span>Onboarding 360</span><span>EX</span></div></article>')
rx(r'<article class="sticky s3".*?</article>', '<article class="sticky s3" data-fly><span class="num">03</span><h3>Decides con datos</h3><p>Ecosistemas de People Analytics para todos los departamentos, centralizando su información en Monday.com y Power BI.</p><div class="tags"><span>People Analytics</span><span>Dashboards</span></div></article>')
rx(r'<article class="sticky s4".*?</article>', '<article class="sticky s4" data-fly><span class="num">04</span><h3>Automatizas con IA</h3><p>Apps internas, documentos, traducciones y formación creados con IA para quitar carga administrativa al equipo.</p><div class="tags"><span>IA aplicada</span><span>Antigravity</span></div></article>')

# People Analytics: plural y centralizando
rep('<div class="hito" style="--c:var(--blue)"><b data-count="1">1</b><span>Ecosistema de People Analytics para todos los departamentos</span></div>',
    '<div class="hito" style="--c:var(--blue)"><b>Todos</b><span>Ecosistemas de People Analytics para todos los departamentos, centralizando la información de cada uno</span></div>')
rep('Diseñé e implementé el <strong>ecosistema de People Analytics en Monday.com</strong> para todos los departamentos: tableros, automatizaciones y visibilidad de datos para decidir.',
    'Diseñé e implementé <strong>ecosistemas de People Analytics en Monday.com</strong> para todos los departamentos, centralizando la información de cada uno: tableros, automatizaciones y visibilidad de datos para decidir.')

# Proyectos: textos de las caras traseras más cortos
BACK = {
 'Datos de personas, listos para decidir': 'Ecosistemas y cuadros de mando para todos los departamentos, con Monday.com, IA y cualquier fuente de datos, para que la dirección decida con calma.',
 'Todo el negocio en una pantalla': 'Reúne los indicadores clave de cada departamento, cruza datos entre áreas y sugiere mejoras.',
 'Todo en la palma de la mano': 'Diseñé HUB, la app interna del equipo: en su móvil cada persona tiene su business plan, KPIs, QR de reseñas de Google, facturación, directorio, IA jurídica y financiera y calendario.',
 'Un negocio, muchos países': 'Conecta a brokers, agentes y embajadores de distintos países: referidos con logo propio, paneles por rol, métricas por región y un laboratorio de marketing personalizable. Creada con IA, sin código, en Vercel.',
 'Aprender sin fricción': 'Rediseño el onboarding de cada empresa según el perfil de cada persona, para que arranque con ganas. Incluye el Plan Onboarding 360 y el máster inmobiliario.',
 'De la evaluación a la decisión': 'Evalúo perfiles y preparo informes psicotécnicos claros: encaje cultural, competencias y plan de desarrollo, para la dirección y para cada persona.',
}
for t, txt in BACK.items():
    h, n = re.subn(r'(<span class="t">' + re.escape(t) + r'</span><p>).*?(</p>)', lambda m: m.group(1) + txt + m.group(2), h, count=1, flags=re.S)
    assert n == 1, t

# Perfiles e informes: dibujito
SVG = '''<span class="pic bl"><svg class="pi-art" viewBox="0 0 220 84" aria-hidden="true">
        <g transform="translate(18,9)"><rect width="84" height="66" rx="8" fill="#fff" stroke="#FFE58F" stroke-width="2.5"/><circle cx="26" cy="26" r="10" fill="#EED2E2" stroke="#09318D" stroke-width="2.2"/><path d="M9 54c2-13 34-13 36 0z" fill="#C4559A" stroke="#09318D" stroke-width="2.2" stroke-linejoin="round"/><path d="M54 20h22M54 31h22M54 42h14M12 60h60" stroke="#09318D" stroke-width="2.4" stroke-linecap="round"/></g>
        <path d="M110 42h18m-6-6 6 6-6 6" fill="none" stroke="#FFE58F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        <g transform="translate(138,5)"><rect width="68" height="74" rx="6" fill="#fff" stroke="#FFE58F" stroke-width="2.5"/><path d="M10 12h30M10 20h20" stroke="#09318D" stroke-width="2.4" stroke-linecap="round"/><rect x="11" y="42" width="11" height="22" rx="2" fill="#FFE58F" stroke="#09318D" stroke-width="2"/><rect x="28" y="32" width="11" height="32" rx="2" fill="#EED2E2" stroke="#09318D" stroke-width="2"/><rect x="45" y="24" width="11" height="40" rx="2" fill="#C4559A" stroke="#09318D" stroke-width="2"/><circle cx="54" cy="14" r="7" fill="#FFE58F" stroke="#09318D" stroke-width="2"/><path d="M50.5 14l2.5 2.5 4.5-5" fill="none" stroke="#09318D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>
      </svg></span>'''
rx(r'<span class="pic bl"><big>Perfiles<br>e informes</big></span>', SVG)
open(P, 'w', encoding='utf-8').write(h)

# app.js
a = open('app.js', encoding='utf-8').read()
o = "diseñé el ecosistema de People Analytics de todos los departamentos en RE/MAX Inmomás."
assert o in a
a = a.replace(o, "diseñé ecosistemas de People Analytics para todos los departamentos en RE/MAX Inmomás, centralizando la información de cada uno.")
o2 = "w.className = 'pose-fig'; w.setAttribute('aria-hidden', 'true');"
assert o2 in a
a = a.replace(o2, o2 + "\n    const tg = document.createElement('span'); tg.className = 'figtag'; tg.textContent = 'La MaIA'; w.appendChild(tg);", 1)
open('app.js', 'w', encoding='utf-8').write(a)

# CSS
c = open('styles.css', encoding='utf-8').read()
c += '''

/* ---------- v9 ---------- */
/* Etiqueta de la figura de los paneles: no se invierte cuando el dibujo se da la vuelta */
.pose-fig .figtag{position:absolute;left:50%;bottom:56%;z-index:3;font-family:var(--hand);font-size:17px;line-height:1.05;color:#fff;background:var(--rose);padding:1px 9px 2px;border-radius:99px;border:1.5px solid var(--blue);box-shadow:2px 2px 0 var(--blue);white-space:nowrap;rotate:-6deg;animation:figTag 9s ease-in-out 1.4s infinite}
@keyframes figTag{0%{transform:scaleX(1)}47%{transform:scaleX(1)}50%{transform:scaleX(-1)}97%{transform:scaleX(-1)}100%{transform:scaleX(1)}}
@media(max-width:1100px){.pose-fig .figtag{font-size:14px;padding:0 7px 1px}}
/* Qué aporto: post-its pequeños, texto dentro */
.notes4{gap:22px 24px;margin:6px 0 24px}
.notes4 .pol-eq{width:190px;margin:0 0 -34px}
.notes4 .s1,.notes4 .s2{padding-top:44px}
.notes4 .sticky{padding:20px 18px 16px;overflow:hidden;min-width:0}
.notes4 .sticky::before{top:6px;margin-left:-8px;width:13px;height:13px}
.notes4 .sticky h3{font-size:19px;margin:0 22px 5px 0;line-height:1.1}
.notes4 .sticky p{font-size:13px;line-height:1.42;margin:0}
.notes4 .sticky .tags{margin-top:8px}
.notes4 .sticky .num{font-size:22px;top:6px;right:12px}
@media(max-width:1100px){
  .notes4 .pol-eq{width:min(170px,56%);margin-bottom:-26px}
  .notes4 .s1{padding-top:40px}.notes4 .s2{padding-top:20px}
}
/* Proyectos: tarjetas aún más pequeñas (3 por fila) */
.flips{grid-template-columns:repeat(3,1fr);gap:16px 12px;padding-top:4px}
.flip,.flip:nth-child(2n){height:250px!important;margin-top:0}
.face.front{padding:7px 7px 9px}
.face.front .pic{height:84px}
.face.front .pic big{font-size:23px}
.face.front .k{margin:8px 4px 2px;font-size:9px;letter-spacing:.14em}
.face .t{font-size:17px;padding:0 4px;line-height:1.08}
.face .hint{font-size:16px;margin:auto 4px 0}
.face .hint::before{font-size:15px}
.face.back{padding:12px 13px!important}
.face.back .t{font-size:16.5px!important;margin-bottom:5px!important}
.face.back p{font-size:11.6px!important;line-height:1.38!important}
.face.back .tags{margin-top:6px}
.face.back .tags span{font-size:10px;padding:1px 7px}
.back-hint{margin-top:6px;font-size:15px}
.pic .pi-art{position:absolute;inset:0;width:100%;height:100%}
@media(max-width:1100px){
  .flips{display:flex;grid-template-columns:none}
  .flip,.flip:nth-child(2n){flex:0 0 62%;height:250px!important}
}
'''
open('styles.css', 'w', encoding='utf-8').write(c)
print('ok')
