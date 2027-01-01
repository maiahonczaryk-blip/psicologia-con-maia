#!/usr/bin/env python3
"""Genera cv.html (ES) y cv-en.html (EN) a partir de una sola plantilla."""
import pathlib
here = pathlib.Path(__file__).parent

CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#25304F;--blue:#09318D;--rose:#C4559A;--soft:#F8EAF2;--line:rgba(9,49,141,.18);--mut:#6A7392}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Instrument Sans',Helvetica,Arial,sans-serif;font-weight:400;color:var(--ink);font-size:8.4pt;line-height:1.42;background:#fff}
a{color:inherit;text-decoration:none;border-bottom:.2mm solid rgba(9,49,141,.35)}
.page{width:210mm;height:297mm;overflow:hidden;position:relative;display:flex;flex-direction:column}
.head{background:var(--soft);height:36mm;padding:6.5mm 14mm 0 14mm;position:relative;flex:none}
.head .txt{width:150mm}
h1{font-size:28pt;font-weight:400;color:var(--blue);line-height:1;letter-spacing:-.01em}
.role{font-size:9.2pt;color:var(--rose);margin:2mm 0 3mm;font-weight:600;line-height:1.35}
.ct{font-size:8pt;line-height:1.6;color:var(--ink)}
.ct span+span::before{content:"  |  ";color:var(--mut)}
.ct b{font-weight:600;color:var(--blue)}
.photo{position:absolute;right:13mm;bottom:0;height:32.5mm}
.photo img{display:block;height:100%;width:auto}
.body{padding:4.5mm 14mm 0 14mm;flex:1;display:flex;flex-direction:column}
.bot{flex:none;height:13mm;background:var(--soft);padding:0 14mm;display:flex;align-items:center;justify-content:space-between;gap:6mm}
.bot .tx{font-size:8.4pt;color:var(--ink);line-height:1.35}
.bot .tx b{display:block;font-size:9.4pt;color:var(--blue);font-weight:600}
.bot a.btn{border:0;background:var(--blue);color:#fff;font-weight:600;font-size:9.2pt;padding:3mm 6.5mm;border-radius:99mm;box-shadow:.9mm .9mm 0 var(--rose);white-space:nowrap}
.sec{display:flex;align-items:center;gap:3.2mm;margin:.6mm 0 2.4mm}
.sec h2{font-size:10pt;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)}
.sec::after{content:"";flex:1;height:.35mm;background:var(--line)}
.sum{font-size:8.9pt;line-height:1.54;margin-bottom:3.4mm}
.sum b{font-weight:600;color:var(--blue)}
.kw{margin-bottom:3.4mm}
.kw p{display:grid;grid-template-columns:36mm 1fr;gap:0 3mm;font-size:8.35pt;line-height:1.44;margin-bottom:1mm}
.kw b{font-weight:600;color:var(--blue)}
.job{margin-bottom:2.3mm}
.job .t{display:flex;justify-content:space-between;align-items:baseline;gap:4mm}
.job h3{font-size:10pt;font-weight:600;color:var(--blue);line-height:1.3}
.job h3 span{font-size:9pt;font-weight:400;color:var(--ink)}
.job .m{font-size:8.2pt;color:var(--rose);font-weight:600;white-space:nowrap}
.job .m small{font-weight:400;color:var(--mut);font-size:8pt}
.job ul{list-style:none;margin-top:.9mm}
.job li{position:relative;padding-left:3.2mm;font-size:8.3pt;line-height:1.42;margin-bottom:.65mm}
.job li::before{content:"";position:absolute;left:.2mm;top:1.4mm;width:1mm;height:1mm;border-radius:50%;background:var(--rose)}
.job li b{font-weight:600;color:var(--blue)}
.two{display:grid;grid-template-columns:1.15fr 1fr;gap:0 9mm;margin-top:1.2mm}
.ed{margin-bottom:1.7mm;font-size:8.3pt;line-height:1.42}
.ed b{font-weight:600;color:var(--blue);font-size:8.7pt}
.ed .m{color:var(--rose);font-weight:600;font-size:8pt}
.pfx{margin-top:auto;margin-bottom:6mm;display:flex;align-items:center;gap:4mm;border:.3mm dashed rgba(196,85,154,.7);border-radius:3mm;padding:2mm 4mm;background:#fff}
.pf img{height:15mm;width:auto;display:block;margin:-4mm 0 -2.4mm}
.pf .l{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:var(--rose);font-weight:600}
.pf .u{font-size:9.4pt;color:var(--blue);font-weight:600}
.pf .d{font-size:7.8pt;color:var(--mut)}
'''

TPL = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div class="page">
  <header class="head">
    <div class="txt">
      <h1>Maia B. Honczaryk</h1>
      <div class="role">{role}</div>
      <div class="ct">
        <div><span>{loc}</span><span><a href="tel:+34603683971">+34 603 683 971</a></span><span><a href="mailto:maia.honczaryk@gmail.com">maia.honczaryk@gmail.com</a></span></div>
        <div><span>LinkedIn: <a href="https://www.linkedin.com/in/maia-hzk/">linkedin.com/in/maia-hzk</a></span><span><b>{pf_h}:</b> <a href="https://www.xilema.net/maia">www.xilema.net/maia</a></span></div>
      </div>
    </div>
    <div class="photo"><img src="cvimg/maia.png" alt="Maia B. Honczaryk"></div>
  </header>
  <div class="body">
    <div class="sec"><h2>{h_sum}</h2></div>
    <p class="sum">{sum}</p>
    <div class="sec"><h2>{h_kw}</h2></div>
    <div class="kw">
{kw}
    </div>
    <div class="sec"><h2>{h_exp}</h2></div>
{jobs}
    <div class="two">
      <div>
        <div class="sec"><h2>{h_edu}</h2></div>
{edu}
      </div>
      <div>
        <div class="sec"><h2>{h_cert}</h2></div>
{cert}
      </div>
    </div>
  </div>
  <footer class="bot">
    <div class="tx"><b>{pf_l}</b>{pf_d}</div>
    <a class="btn" href="https://www.xilema.net/maia">{pf_b} →</a>
  </footer>
</div>
</body>
</html>
'''

def job(role, org, date, loc, bullets):
    lis = '\n'.join('        <li>%s</li>' % b for b in bullets)
    return ('    <div class="job">\n      <div class="t"><h3>%s <span>· %s</span></h3><div class="m">%s <small>· %s</small></div></div>\n      <ul>\n%s\n      </ul>\n    </div>' % (role, org, date, loc, lis))

def kw(rows):
    return '\n'.join('      <p><b>%s</b><span>%s</span></p>' % r for r in rows)

PUB = '<a href="https://reviberopsicologia.ibero.edu.co/index.php/ripsicologia/article/view/3061">Revista Iberoamericana de Psicología</a>'

ES = dict(
  lang='es', title='CV · Maia B. Honczaryk · HR Business Partner',
  role='HR Business Partner | Coach de negocios | Psicóloga Organizacional | People Operations | People Analytics &amp; Procesos',
  loc='Alicante, España · Remoto (mundial)',
  h_sum='Perfil profesional', h_kw='Competencias clave', h_exp='Experiencia profesional', h_edu='Formación académica', h_cert='Certificaciones e idiomas',
  sum='<b>HR Business Partner, coach de negocios y Psicóloga Organizacional</b> (Máster en Psicología General Sanitaria) con +5 años de experiencia en RR.HH. entre Argentina y España. Visión <b>360º</b> enfocada en ser el puente entre negocio y personas: diseño y optimizo procesos, acompaño a la dirección y cuido el clima laboral. Conecto por API los sistemas existentes (Monday.com) y creo cuadros de mando y apps <b>no-code con IA</b> para liberar tiempo y acompañar mejor a los equipos.',
  kw=kw([('People &amp; Desempeño', 'HRBP, People Operations, Performance Management, KPIs, OKRs, optimización y diseño de procesos.'),
         ('Talento &amp; Cultura', 'Talent Acquisition, Headhunting E2E, Onboarding, Employee Experience, clima laboral, fidelización, L&amp;D.'),
         ('People Analytics &amp; IA', 'People Analytics, Data-driven HR, dashboards, automatización por API, HR Tech, herramientas no-code con IA.'),
         ('Psicología &amp; Coaching', 'Evaluación psicotécnica, Culture Fit, coaching ejecutivo y de negocios, resolución de conflictos, neuroventa.')]),
  jobs='\n'.join([
    job('HR Business Partner &amp; People Operations', 'RE/MAX Inmomás', '01/2025 – Actualidad', 'Alicante, España', [
      '<b>Strategic Partner:</b> acompaño a la dirección y a +100 agentes autónomos hoy (+200 personas en mi recorrido), alineando su desarrollo y planes de negocio con los KPIs de la compañía.',
      '<b>People Analytics &amp; APIs:</b> diseñé el ecosistema de datos en Monday.com para todos los departamentos, conectando plataformas por API para crear cuadros de mando que facilitan las decisiones de dirección.',
      '<b>Employee Experience &amp; Procesos:</b> optimizo y diseño procesos transversales; creé <b>HUB</b> (app interna no-code con IA) que centraliza recursos, KPIs y seguimiento diario del equipo.',
      '<b>Coaching de negocios &amp; L&amp;D:</b> coaching 1 a 1 (propósito, hábitos, disciplina y plan de acción), onboarding y workshops de neuroventa; <b>speaker</b> en la Convención Nacional de RE/MAX (Costa Rica, +200 personas y sesión para brokers).']),
    job('Consultora', '<a href="https://www.xilema.net">Xilema by Maia</a>', '2026 – Actualidad', 'Mundial, remoto', [
      'Consultoría por proyectos: <b>productividad, People Analytics, executive search, evaluaciones psicotécnicas y diseño organizacional</b> (+50 personas y empresas en +5 sectores); <b>coaching de negocios y vida</b> 1 a 1.']),
    job('HR Business Consultant', 'Unitea', '12/2022 – 09/2025', 'Buenos Aires, Argentina', [
      'Consultoría B2B con asesoramiento <b>C-Level</b> a 5 empresas cliente (+60 personas y empresas acompañadas).',
      '<b>Talent Acquisition (Headhunting E2E)</b> con evaluaciones psicotécnicas para asegurar Culture Fit y reducir rotación temprana; diseño organizacional, clima laboral y planes de desarrollo.']),
    job('Profesora universitaria', 'Universidad Católica Argentina (UCA)', '2023', 'Buenos Aires, Argentina', [
      'Tutoría de tesis (Trabajo de Integración Final) y Metodología de la Investigación 1 y 2.']),
    job('Talent Acquisition Specialist', 'Freelance', '12/2021 – 12/2022', 'Buenos Aires, Argentina', [
      'Selección integral (LinkedIn Recruiter, screening, entrevistas por competencias y cierre) para perfiles administrativos, creativos y comerciales.']),
  ]),
  edu='''        <p class="ed"><b>Máster en Psicología General Sanitaria</b><br>Universidad Católica Argentina (UCA) · <span class="m">2018 – 2022</span><br>Licenciatura en Psicología homologada en España.</p>
        <p class="ed"><b>Publicación científica</b> · <span class="m">2025</span><br>''' + PUB + '''<br>Estimulación cognitiva con tecnología en adultos mayores.</p>''',
  cert='''        <p class="ed"><b>Life Coaching</b> · Escuela de Coaching Transpersonal · <span class="m">2024</span><br><b>Instructor de Mindfulness</b> · Mindfulness Argentina · <span class="m">2024</span><br><b>Coaching de Negocios y Neuroventa</b> · Selección por Competencias · Scrum</p>
        <p class="ed"><b>Idiomas:</b> castellano (nativo), inglés C1 (EF).<br><b>Herramientas:</b> LinkedIn Recruiter, Monday.com, Power BI, Claude, Gemini, Antigravity, Lovable, GitHub.</p>''',
  pf_h='Portfolio interactivo', pf_l='Portfolio interactivo', pf_d='Proyectos, vídeos de ponencias y más sobre cómo trabajo.', pf_b='Ver mi portfolio')

EN = dict(
  lang='en', title='Resume · Maia B. Honczaryk · HR Business Partner',
  role='HR Business Partner | Business Coach | Organizational Psychologist | People Operations | People Analytics &amp; Processes',
  loc='Alicante, Spain · Remote (worldwide)',
  h_sum='Professional summary', h_kw='Key skills', h_exp='Professional experience', h_edu='Education', h_cert='Certifications &amp; languages',
  sum='<b>HR Business Partner, business coach and Organizational Psychologist</b> (Master’s in General Health Psychology) with 5+ years of HR experience across Argentina and Spain. <b>360º HR</b> perspective bridging business goals and people: I design and optimize processes, advise leadership and look after workplace climate. I connect existing systems via API (Monday.com) and build <b>no-code AI dashboards and apps</b> to free up time for talent development.',
  kw=kw([('People &amp; Performance', 'HRBP, People Operations, Performance Management, KPIs, OKRs, process optimization and design.'),
         ('Talent &amp; Culture', 'Talent Acquisition, E2E Headhunting, Onboarding, Employee Experience, climate, retention, L&amp;D.'),
         ('People Analytics &amp; AI', 'People Analytics, Data-driven HR, dashboards, API automation, HR Tech, no-code AI tools.'),
         ('Psychology &amp; Coaching', 'Psychometric assessment, Culture Fit, executive &amp; business coaching, conflict resolution, neuro-selling.')]),
  jobs='\n'.join([
    job('HR Business Partner &amp; People Operations', 'RE/MAX Inmomás', '01/2025 – Present', 'Alicante, Spain', [
      '<b>Strategic Partner:</b> support leadership and 100+ independent agents today (200+ people overall), aligning individual growth and business plans with company KPIs.',
      '<b>People Analytics &amp; APIs:</b> built the Monday.com data ecosystem across all departments, connecting platforms via API to create leadership dashboards for data-driven decisions.',
      '<b>Employee Experience &amp; Processes:</b> optimize and design cross-functional processes; built <b>HUB</b> (internal no-code AI app) centralizing resources, KPIs and daily team tracking.',
      '<b>Business Coaching &amp; L&amp;D:</b> 1:1 coaching (purpose, habits, discipline, action plan), onboarding and neuro-selling workshops; <b>speaker</b> at the RE/MAX National Convention (Costa Rica, 200+ attendees and broker session).']),
    job('Consultant', '<a href="https://www.xilema.net">Xilema by Maia</a>', '2026 – Present', 'Worldwide, remote', [
      'Project-based consulting: <b>productivity, People Analytics, executive search, psychometric assessments and organizational design</b> (50+ people and companies across 5+ sectors); 1:1 <b>business &amp; life coaching</b>.']),
    job('HR Business Consultant', 'Unitea', '12/2022 – 09/2025', 'Buenos Aires, Argentina', [
      'B2B consulting with <b>C-level</b> advisory to 5 client companies (60+ people and companies supported).',
      '<b>Talent Acquisition (E2E Headhunting)</b> with psychotechnical assessments to ensure Culture Fit and reduce early turnover; organizational design, workplace climate and development plans.']),
    job('University Lecturer', 'Catholic University of Argentina (UCA)', '2023', 'Buenos Aires, Argentina', [
      'Thesis mentoring (Final Integration Project) and Research Methodology 1 and 2.']),
    job('Talent Acquisition Specialist', 'Freelance', '12/2021 – 12/2022', 'Buenos Aires, Argentina', [
      'End-to-end recruitment (LinkedIn Recruiter, screening, competency-based interviews and closing) for administrative, creative and sales profiles.']),
  ]),
  edu='''        <p class="ed"><b>Master’s in General Health Psychology</b><br>(Máster en Psicología General Sanitaria)<br>Catholic University of Argentina (UCA) · <span class="m">2018 – 2022</span><br>Bachelor’s in Psychology, officially recognized in Spain.</p>
        <p class="ed"><b>Scientific publication</b> · <span class="m">2025</span><br>''' + PUB + '''<br>Cognitive stimulation with technology in older adults.</p>''',
  cert='''        <p class="ed"><b>Life Coach</b> · Escuela de Coaching Transpersonal · <span class="m">2024</span><br><b>Mindfulness Instructor</b> · Mindfulness Argentina · <span class="m">2024</span><br><b>Business Coaching &amp; Neuro-selling</b> · Competency-Based Selection · Scrum</p>
        <p class="ed"><b>Languages:</b> Spanish (native), English C1 (EF certified).<br><b>Tools:</b> LinkedIn Recruiter, Monday.com, Power BI, Claude, Gemini, Antigravity, Lovable, GitHub.</p>''',
  pf_h='Interactive portfolio', pf_l='Interactive portfolio', pf_d='Projects, speaking videos and more about how I work.', pf_b='View my portfolio')

for name, d in (('cv.html', ES), ('cv-en.html', EN)):
    (here / name).write_text(TPL.format(css=CSS, **d), encoding='utf-8')
print('ok')
