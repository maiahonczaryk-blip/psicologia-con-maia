import re
def edit(path, pairs, root=False):
    s = open(path, encoding='utf-8', newline='' if root else None).read()
    for o, n in pairs:
        assert o in s, (path, o[:80])
        s = s.replace(o, n)
    open(path, 'w', encoding='utf-8', newline='' if root else None).write(s)

# ---------- web (fuente) ----------
h = open('dev/index.src.html', encoding='utf-8').read()
m = re.search(r'<div class="hitos" data-fly>\n    <div class="hito" style="--c:var\(--pink\)"><b data-count="250".*?</div>\n', h, re.S)
assert m
h = h.replace(m.group(0), '<div class="hitos four" data-fly>\n', 1)
CIF = '''  <div class="cifras" data-fly>
    <div class="big"><b data-count="300" data-prefix="+">+300</b><span>Personas y empresas acompañadas</span></div>
    <ul>
      <li><b data-count="200" data-prefix="+">+200</b><span>RE/MAX Inmomás</span><small>100 en proceso hoy</small></li>
      <li><b data-count="60" data-prefix="+">+60</b><span>Unitea</span></li>
      <li><b data-count="50" data-prefix="+">+50</b><span>Xilema</span></li>
    </ul>
  </div>
'''
h = h.replace('<div class="hitos four" data-fly>', CIF + '  <div class="hitos four" data-fly>', 1)
for o, n in [
 ('coaching 1 a 1 (130 personas en proceso hoy)', 'coaching 1 a 1 (más de 200 personas acompañadas, 100 en proceso hoy)'),
 ('<li>Dirigí operaciones de <strong>consultoría B2B</strong> de talento y asesoré a nivel <strong>C-Level a 5 empresas cliente</strong>.</li>', '<li>Dirigí operaciones de <strong>consultoría B2B</strong> de talento y asesoré a nivel <strong>C-Level a 5 empresas cliente</strong>.</li>\n          <li>Acompañé a más de <strong>60 personas y empresas</strong> en sus procesos.</li>'),
 ('Más de <strong>200 emprendedores y pymes</strong> asesorados en diferentes partes del mundo y en más de 5 sectores.', 'Más de <strong>50 personas y empresas</strong> acompañadas en diferentes partes del mundo y en más de 5 sectores.'),
 (' Más de 50 personas acompañadas.', ''),
 ('<b data-count="200" data-prefix="+">+200</b><span>Emprendedores y pymes asesorados en diferentes partes del mundo</span>', '<b data-count="50" data-prefix="+">+50</b><span>Personas y empresas acompañadas en diferentes partes del mundo</span>'),
]:
    assert o in h, o[:70]
    h = h.replace(o, n, 1)
open('dev/index.src.html', 'w', encoding='utf-8').write(h)

edit('app.js', [('He acompañado a más de 250 personas y hoy hay 130 en proceso.', 'He acompañado a más de 300 personas y empresas y hoy hay 100 en proceso.')])

# ---------- variante Xilema ----------
edit('dev/build_xilema.py', [
 ("('Personas acompañadas en procesos de coaching de negocios; 130 en proceso hoy', 'Personas acompañadas en procesos de coaching de negocios')", "('<small>100 en proceso hoy</small>', '')"),
 ('coaching 1 a 1 (130 personas en proceso hoy), onboarding', 'coaching 1 a 1 (más de 200 personas acompañadas), onboarding'),
 ('Más de <strong>200 emprendedores y pymes</strong> asesorados en diferentes partes del mundo y en más de 5 sectores.', 'Más de <strong>50 personas y empresas</strong> acompañadas en diferentes partes del mundo y en más de 5 sectores.'),
 (' Más de 50 personas acompañadas.', ''),
 ("arep('He acompañado a más de 250 personas y hoy hay 130 en proceso.', 'He acompañado a más de 250 personas.')", "arep('He acompañado a más de 300 personas y empresas y hoy hay 100 en proceso.', 'He acompañado a más de 300 personas y empresas.')"),
])
s = open('dev/build_xilema.py', encoding='utf-8').read()
print([l for l in s.splitlines() if "130 en proceso" in l or "250 personas" in l])

# ---------- CV ----------
g = open('dev/gen_cv.py', encoding='utf-8').read()
def r(o, n):
    global g
    assert o in g, o[:70]
    g = g.replace(o, n, 1)
r("(+250 personas acompañadas) acompaño", "acompaño")
r("(250+ people coached) I support", "I support")
r("coaching 1 a 1 (130 personas en proceso hoy)", "coaching 1 a 1 (+200 personas acompañadas, 100 en proceso hoy)")
r("1:1 coaching (130 people in progress today)", "1:1 coaching (200+ people supported, 100 in progress today)")
r("'Consultoría B2B: asesoré a nivel <b>C-Level</b> a 5 empresas cliente.'", "'Consultoría B2B: asesoré a nivel <b>C-Level</b> a 5 empresas cliente y acompañé a +60 personas y empresas.'")
r("'B2B consulting: advised 5 client companies at <b>C-level</b>.'", "'B2B consulting: advised 5 client companies at <b>C-level</b> and supported 60+ people and companies.'")
r("+200 emprendedores y pymes en +5 sectores", "+50 personas y empresas acompañadas en +5 sectores")
r("200+ entrepreneurs and SMEs across 5+ sectors", "50+ people and companies supported across 5+ sectors")
r("1 a 1 (+50 personas):", "1 a 1:")
r("1:1 (50+ people):", "1:1:")
# franja de cifras
STRIP_CSS = ".strip{display:flex;align-items:center;gap:5mm;margin:0 0 4mm;padding:2.2mm 4.5mm;background:var(--soft);border-radius:2mm}\n.strip .big{display:flex;align-items:center;gap:2.4mm;padding-right:5mm;border-right:.3mm solid var(--line)}\n.strip .big b{font-size:21pt;font-weight:400;color:var(--blue);line-height:1}\n.strip .big span{font-size:7.6pt;line-height:1.2;color:var(--ink);max-width:24mm}\n.strip .it2{font-size:7.6pt;color:var(--mut);line-height:1.2}\n.strip .it2 b{display:block;font-size:12pt;font-weight:600;color:var(--blue)}\n"
r(".kw{margin-bottom:4.4mm}", STRIP_CSS + ".kw{margin-bottom:4.4mm}")
r("    <p class=\"sum\">{sum}</p>", "    <p class=\"sum\">{sum}</p>\n    <div class=\"strip\"><div class=\"big\"><b>+300</b><span>{st_big}</span></div><div class=\"it2\"><b>+200</b>RE/MAX Inmomás</div><div class=\"it2\"><b>+60</b>Unitea</div><div class=\"it2\"><b>+50</b>Xilema</div></div>")
g = g.replace("pf_h='Portfolio interactivo',", "st_big='personas y empresas acompañadas', pf_h='Portfolio interactivo',", 1)
g = g.replace("pf_h='Interactive portfolio',", "st_big='people and companies supported', pf_h='Interactive portfolio',", 1)
open('dev/gen_cv.py', 'w', encoding='utf-8').write(g)

# ---------- LinkedIn ----------
edit('linkedin/perfil-linkedin-ES.md', [
 ("Más de 250 personas acompañadas en procesos de coaching a lo largo de mi trayectoria (propósito, hábitos, disciplina y plan de negocios); hoy hay 130 en proceso.", "Más de 200 personas acompañadas en procesos de coaching (propósito, hábitos, disciplina y plan de negocios); hoy hay 100 en proceso."),
 ("Y además:\n✔️ Optimización", "📊 En cifras: más de 300 personas y empresas acompañadas\n• RE/MAX Inmomás: +200 (100 en proceso hoy)\n• Unitea: +60\n• Xilema: +50\n\nY además:\n✔️ Optimización"),
 ("130 personas en proceso hoy.", "Más de 200 personas acompañadas; 100 en proceso hoy."),
 ("• Dirigí operaciones de consultoría B2B y asesoré a nivel C-Level a 5 empresas cliente.", "• Dirigí operaciones de consultoría B2B y asesoré a nivel C-Level a 5 empresas cliente.\n• Acompañé a más de 60 personas y empresas en sus procesos."),
])
s = open('linkedin/perfil-linkedin-ES.md', encoding='utf-8').read()
i = s.index('4. **Coaching, cifras por lugar:**'); j = s.index('5. **Certificaciones añadidas**')
s = s[:i] + "4. **Cifras por lugar:** RE/MAX Inmomás = **+200 personas acompañadas (100 en proceso hoy)**; Unitea = **+60 personas y empresas**; Xilema = **+50 personas y empresas**; total = **más de 300**. En LinkedIn, la experiencia de RE/MAX lleva la suya, la de Unitea la suya y el total desglosado va en el Extracto. Xilema no es experiencia: su cifra va solo en el Extracto.\n" + s[j:]
open('linkedin/perfil-linkedin-ES.md', 'w', encoding='utf-8').write(s)
edit('linkedin/perfil-linkedin-EN.md', [
 ("250+ people coached over my career (purpose, habits, discipline and business plan); 130 in progress today.", "200+ people coached (purpose, habits, discipline and business plan); 100 in progress today."),
 ("Also:\n✔️ Process", "📊 In numbers: 300+ people and companies supported\n• RE/MAX Inmomás: 200+ (100 in progress today)\n• Unitea: 60+\n• Xilema: 50+\n\nAlso:\n✔️ Process"),
 ("130 people in progress today.", "200+ people supported; 100 in progress today."),
 ("• Led B2B consulting operations and advised 5 client companies at C-level.", "• Led B2B consulting operations and advised 5 client companies at C-level.\n• Supported 60+ people and companies in their processes."),
])

# ---------- web de Xilema (portada) ----------
edit('/Users/maiahonczaryk/Desktop/Psicología con Maia /index.html', [
 ('<div><b>+200</b><span>Emprendedores y pymes asesorados en sus negocios, en diferentes partes del mundo</span></div>', '<div><b>+50</b><span>Personas y empresas acompañadas en sus negocios, en diferentes partes del mundo</span></div>'),
], root=True)
print('ok')
