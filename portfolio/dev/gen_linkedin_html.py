#!/usr/bin/env python3
"""Genera cv/LinkedIn - copiar y pegar.html y copia los dos CV a la carpeta cv/."""
import re, html, json, shutil, pathlib
here = pathlib.Path(__file__).parent
portfolio = here.parent
root = portfolio.parent
out = root / 'cv'
out.mkdir(exist_ok=True)

PF = 'https://www.xilema.net/proyectos'
PFP = 'https://www.xilema.net/maia'
XI = 'https://www.xilema.net'
TXT = {
'es': [
# titular
"HR Business Partner | Coach de negocios | Psicóloga Organizacional | People Operations | Optimización de procesos | Employee Experience con IA y People Analytics",
# acerca de
f"""Soy HR Business Partner (HRBP), coach de negocios y Psicóloga Organizacional (Máster en Psicología General Sanitaria). Me gusta ser el puente entre los objetivos del negocio y las personas que los hacen posibles. Tengo una visión integral de los Recursos Humanos (360º) y lo que más disfruto es la parte que ayuda a crecer: ordenar y optimizar procesos, acompañar a la dirección y cuidar el clima laboral y la cultura organizacional.

Disfruto tanto cuidando el Culture Fit con evaluaciones psicotécnicas y onboarding, como diseñando flujos de trabajo internos y estrategias de fidelización de talento. Uso la tecnología como mi "copiloto" para automatizar la burocracia: conecto por API los sistemas que ya usa una empresa (como Monday.com) y creo cuadros de mando y aplicaciones con IA (no-code), integrando People Analytics sin perder el foco humano. Así tengo más tiempo para escuchar, desarrollar talento y acompañar a los líderes en sus decisiones.

Mi base es la psicología y creo que las personas son el centro de cualquier organización. Una parte central de mi trabajo es el coaching ejecutivo y de negocios: acompaño a agentes inmobiliarios y emprendedores en su propósito, sus hábitos, su disciplina y su plan de negocios, para que lleguen a donde se proponen. Me formé como Coach de Negocios y de Vida y en Mindfulness, fui profesora universitaria en la UCA y trabajo en inglés (C1) y español.

Mi recorrido profesional:
✔️ HR Business Partner & People & Culture: acompañamiento y evaluación de desempeño de +100 profesionales, conectando su desarrollo con KPIs y objetivos del negocio (OKRs).
✔️ Coaching de negocios: procesos 1 a 1 de propósito, hábitos, disciplina y plan de negocios; más de 200 personas acompañadas.
✔️ People Operations, Procesos & HR Tech: diseño y automatización de procesos de personas, tableros de People Analytics para todos los departamentos y herramientas internas con IA (como HUB, una app de Employee Experience).
✔️ Talent Acquisition: consultoría B2B, headhunting end-to-end y evaluaciones por competencias.
✔️ Learning & Development: onboarding, diseño instruccional, contenido formativo y mentoring.
✔️ Ponencias: speaker ante más de 200 personas en la Convención Nacional de RE/MAX (Costa Rica).

Busco sumarme a una startup o empresa en crecimiento donde pueda diseñar procesos de personas, impulsar el desarrollo organizacional y crecer en equipo con flexibilidad. Personas, datos e IA del mismo lado.

Si quieres conversar: maia.honczaryk@gmail.com
Portfolio: {PFP} · Xilema: {XI}""",
# RE/MAX
"""- Actúo como Strategic Partner de la dirección y de una red de +100 agentes autónomos hoy (+200 personas acompañadas en mi recorrido), alineando su desarrollo y planes de negocio con los KPIs de la compañía.
- Llevo adelante procesos de coaching de negocios 1 a 1 (propósito, hábitos, disciplina y plan de acción), además de diseñar e impartir programas de onboarding y workshops de neuroventa.
- Diseñé e implementé el ecosistema de People Analytics en Monday.com para todos los departamentos, conectando por API las plataformas de la empresa para centralizar datos y construir cuadros de mando para dirección.
- Lidero iniciativas de Employee Experience, clima laboral, comunicación interna y resolución de conflictos para fidelizar talento; creé HUB, una app interna no-code con IA (Lovable y Antigravity) que centraliza recursos, KPIs y seguimiento diario del equipo.
- Diseño, estandarizo y optimizo procesos transversales de personas y operación, con responsables, flujos e indicadores claros.
- Fui speaker en la Convención Nacional de RE/MAX en Costa Rica (ante más de 200 personas y en sesión para brokers), y co-presento las reuniones extraordinarias del equipo junto al director.""",
# Unitea
"""- Dirigí operaciones de consultoría B2B, gestionando el ciclo completo de talento y brindando asesoramiento C-Level a 5 empresas cliente. Acompañé a más de 60 personas y empresas en sus procesos.
- Lideré procesos de Talent Acquisition (Headhunting E2E) para perfiles estratégicos, aplicando evaluaciones psicotécnicas rigurosas para asegurar un Culture Fit óptimo y reducir el riesgo de rotación temprana.
- Proporcioné consultoría en diseño organizacional, planes de desarrollo, clima laboral y optimización de estructuras y procesos.""",
# UCA
"""- Acompañé y asesoré a los estudiantes de psicología en las asignaturas de Trabajo de Final de Grado y Metodología de la Investigación I y II, enseñándoles cómo hacer su tesis y dando tutoriales de métodos y programas.
- Dirigí Trabajos Finales de Grado, supervisando su desarrollo y presentación.
- Creé contenido digital, incluyendo vídeos y material para el campus virtual, enriqueciendo la experiencia de aprendizaje.""",
# freelance
"""Ejecuté procesos de selección integrales (sourcing con LinkedIn Recruiter, criba, entrevistas por competencias, cierre) garantizando coberturas ágiles de perfiles administrativos, creativos y comerciales en picos de demanda.""",
],
'en': [
"HR Business Partner | Business Coach | Organizational Psychologist | People Operations | Process Optimization | Employee Experience with AI and People Analytics",
f"""I'm an HR Business Partner (HRBP), business coach and Organizational Psychologist (Master's in General Health Psychology). I like being the bridge between business goals and the people who make them possible. I have a holistic (360º) view of Human Resources, and what I enjoy most is the part that helps a company grow: organizing and optimizing processes, supporting leadership and looking after workplace climate and organizational culture.

I enjoy both looking after Culture Fit with psychotechnical assessments and onboarding, and designing internal workflows and talent retention strategies. I use technology as my "copilot" to automate bureaucracy: I connect the systems a company already uses (such as Monday.com) via API and build no-code AI dashboards and apps, bringing People Analytics in without losing the human focus. That gives me more time to listen, develop talent and support leaders in their decisions.

My foundation is psychology, and I believe people are at the center of any organization. A core part of my work is executive and business coaching: I support real estate agents and entrepreneurs with their purpose, habits, discipline and business plan, so they reach what they set out to do. I trained as a Business and Life Coach and in Mindfulness, taught at UCA university, and work in English (C1) and Spanish.

My professional path:
✔️ HR Business Partner & People & Culture: performance tracking and support for 100+ professionals, connecting their growth with KPIs and business goals (OKRs).
✔️ Business coaching: 1:1 processes on purpose, habits, discipline and business plan; 200+ people supported.
✔️ People Operations, Processes & HR Tech: design and automation of people processes, People Analytics dashboards for every department and internal AI tools (such as HUB, an Employee Experience app).
✔️ Talent Acquisition: B2B consulting, end-to-end headhunting and competency-based assessments.
✔️ Learning & Development: onboarding, instructional design, training content and mentoring.
✔️ Talks: speaker to 200+ people at the RE/MAX National Convention (Costa Rica).

I'm looking to join a team —at a startup or growing company— that is building something big, where I can design people processes, drive organizational development and grow with the team with flexibility. People, data and AI playing on the same side.

If you'd like to talk: maia.honczaryk@gmail.com
Portfolio: {PFP} · Consultancy: {XI}""",
"""- I act as Strategic Partner to leadership and a network of 100+ independent agents today (200+ people supported overall), aligning their development and business plans with company KPIs.
- I run 1:1 business coaching (purpose, habits, discipline and action plan), and design and deliver onboarding programs and neuro-selling workshops.
- I designed and implemented the People Analytics ecosystem in Monday.com for every department, connecting company platforms via API to centralize data and build leadership dashboards.
- I lead Employee Experience, workplace climate, internal communication and conflict resolution initiatives to retain talent; I built HUB, an internal no-code AI app (Lovable & Antigravity) centralizing team resources, KPIs and daily tracking.
- I design, standardize and optimize cross-functional people and operations processes with clear owners, workflows and metrics.
- I spoke at the RE/MAX National Convention in Costa Rica (200+ attendees and a dedicated broker session), and co-host extraordinary team meetings alongside the director.""",
"""- Led B2B consulting operations, managing the full talent cycle and providing C-level advisory to 5 client companies. Supported 60+ people and companies in their processes.
- Led Talent Acquisition (end-to-end headhunting) for strategic profiles, applying rigorous psychotechnical assessments to ensure optimal Culture Fit and reduce early-turnover risk.
- Provided consulting in organizational design, development plans, workplace climate and optimization of structures and processes.""",
"""- Mentored and advised psychology students in Final Degree Project and Research Methodology I and II, teaching them how to do their thesis and running tutorials on methods and software.
- Directed Final Degree Projects, supervising their development and presentation.
- Created digital content, including videos and virtual campus material, enriching the learning experience.""",
"""Ran end-to-end recruitment processes (sourcing with LinkedIn Recruiter, screening, competency-based interviews, closing), ensuring fast coverage of administrative, creative and sales profiles during demand peaks.""",
],
}
bes, ben = TXT['es'], TXT['en']

URL_ART = 'https://reviberopsicologia.ibero.edu.co/index.php/ripsicologia/article/view/3061'

# cada campo: (etiqueta, texto, límite opcional)
def F(label, text, limit=None, big=False):
    return {'label': label, 'text': text, 'limit': limit, 'big': big}

def data(lang):
    es = lang == 'es'
    B = bes if es else ben
    s = []
    s.append({'id': 'contacto', 'title': 'Información de contacto' if es else 'Contact info',
      'where': 'Tu perfil → icono del lápiz junto a "Información de contacto"' if es else 'Your profile → pencil icon next to "Contact info"',
      'fields': [
        F('Correo' if es else 'Email', 'maia.honczaryk@gmail.com'),
        F('Teléfono' if es else 'Phone', '+34 603 68 39 71'),
        F('Sitio web 1 · nombre: Portfolio · tipo: Portfolio' if es else 'Website 1 · label: Portfolio · type: Portfolio', PFP),
        F('Sitio web 2 · nombre: Xilema · tipo: Empresa' if es else 'Website 2 · label: Xilema · type: Company', 'https://www.xilema.net'),
      ]})
    s.append({'id': 'titular', 'title': 'Titular' if es else 'Headline',
      'where': 'Tu perfil → lápiz de la tarjeta principal → "Titular"' if es else 'Your profile → pencil on the main card → "Headline"',
      'fields': [F('Titular (máx. 220)' if es else 'Headline (max 220)', B[0], 220),
                 F('Opción más corta' if es else 'Shorter option', 'HR Business Partner · Coach de negocios · Psicóloga organizacional · People Operations · Procesos' if es else 'HR Business Partner · Business Coach · Organizational Psychologist · People Operations · Processes', 220)]})
    s.append({'id': 'acerca', 'title': 'Acerca de (Extracto)' if es else 'About',
      'where': 'Tu perfil → sección "Acerca de" → lápiz' if es else 'Your profile → "About" section → pencil',
      'fields': [F('Texto (máx. 2.600)' if es else 'Text (max 2,600)', B[1], 2600, True)]})
    exps = [
      ('Grupo RE/MAX Inmomás', 'HR Business Partner & People Operations', 'Enero 2025 – actualidad' if es else 'January 2025 – present', 'Alicante, Comunidad Valenciana, España' if es else 'Alicante, Valencian Community, Spain', B[2]),
      ('Unitea', 'HR Business Consultant', 'Diciembre 2022 – septiembre 2025' if es else 'December 2022 – September 2025', 'Buenos Aires, Argentina', B[3]),
      ('Pontificia Universidad Católica Argentina', 'Profesora universitaria' if es else 'University Lecturer', 'Marzo 2023 – diciembre 2023' if es else 'March 2023 – December 2023', 'Buenos Aires, Argentina', B[4]),
      ('Autónomo' if es else 'Self-employed', 'Freelance Talent Acquisition Specialist', 'Diciembre 2021 – diciembre 2022' if es else 'December 2021 – December 2022', 'Buenos Aires, Argentina', B[5]),
    ]
    f = []
    for comp, role, dates, loc, desc in exps:
        f += [F(('Empresa' if es else 'Company') + ' · ' + comp, comp), F('   ' + ('Cargo' if es else 'Title'), role), F('   ' + ('Fechas' if es else 'Dates'), dates), F('   ' + ('Ubicación' if es else 'Location'), loc), F('   ' + ('Descripción (máx. 2.000)' if es else 'Description (max 2,000)'), desc, 2000, True)]
    s.append({'id': 'exp', 'title': 'Experiencia' if es else 'Experience',
      'where': 'Tu perfil → sección "Experiencia" → lápiz de cada puesto. Xilema NO va aquí.' if es else 'Your profile → "Experience" → pencil on each role. Xilema does NOT go here.',
      'fields': f})
    s.append({'id': 'edu', 'title': 'Educación' if es else 'Education',
      'where': 'Tu perfil → sección "Educación"' if es else 'Your profile → "Education"',
      'fields': [
        F('Centro' if es else 'School', 'Pontificia Universidad Católica Argentina'), F('   ' + ('Titulación' if es else 'Degree'), 'Máster en Psicología General Sanitaria (Licenciatura en Psicología homologada en España)' if es else "Master's in General Health Psychology (Bachelor's in Psychology recognized in Spain)"), F('   ' + ('Fechas' if es else 'Dates'), '2018 – 2022'),
        F('Centro' if es else 'School', 'Escuela de Coaching Transpersonal'), F('   ' + ('Titulación' if es else 'Degree'), 'Coach de Vida' if es else 'Life Coach'), F('   ' + ('Fechas' if es else 'Dates'), 'Enero 2024 – agosto 2024' if es else 'January 2024 – August 2024'),
        F('Centro' if es else 'School', 'Mindfulness Argentina'), F('   ' + ('Titulación' if es else 'Degree'), 'Instructorado en Mindfulness' if es else 'Mindfulness Instructor'), F('   ' + ('Fechas' if es else 'Dates'), 'Diciembre 2023 – julio 2024' if es else 'December 2023 – July 2024'),
      ]})
    certs = ['Coach de Negocios', 'Selección por Competencias', 'Gestión de Recursos Humanos / Administración de personal', 'LinkedIn para recursos humanos', 'Scrum: Advanced', 'Diseño UI/UX', 'Neuroventa y coaching de empresas y negocios (añadir)'] if es else \
            ['Business Coach', 'Competency-Based Selection', 'Human Resources Management / Personnel Administration', 'LinkedIn for Human Resources', 'Scrum: Advanced', 'UI/UX Design', 'Neuro-selling and business & corporate coaching (add)']
    s.append({'id': 'cert', 'title': 'Licencias y certificaciones' if es else 'Licenses & certifications',
      'where': 'Tu perfil → "Añadir sección del perfil" → Recomendado → "Añadir licencias y certificaciones". Las seis primeras ya las tienes; añade la última.' if es else 'Your profile → "Add profile section" → Recommended → "Add licenses & certifications". You already have the first six; add the last one.',
      'fields': [F(('Nombre' if es else 'Name') + f' {i+1}', c) for i, c in enumerate(certs)]})
    s.append({'id': 'pub', 'title': 'Publicación' if es else 'Publication',
      'where': 'Tu perfil → "Añadir sección del perfil" → Recomendado → "Añadir publicaciones"' if es else 'Your profile → "Add profile section" → Recommended → "Add publications"',
      'fields': [
        F('Título' if es else 'Title', 'Estimulación cognitiva con tecnología en adultos mayores (revisión sistemática)' if es else 'Cognitive stimulation with technology in older adults (systematic review)'),
        F('Editorial / publicación' if es else 'Publisher', 'Revista Iberoamericana de Psicología'),
        F('Fecha' if es else 'Date', '2025'),
        F('Autores' if es else 'Authors', 'Maia Honczaryk, Aschiero y Grasso' if es else 'Maia Honczaryk, Aschiero & Grasso'),
        F('Enlace' if es else 'URL', URL_ART),
        F('Descripción' if es else 'Description', 'Revisión sistemática de 13 estudios sobre cómo la tecnología ayuda a mantener la mente activa y a mejorar la calidad de vida y el bienestar de las personas mayores.' if es else 'Systematic review of 13 studies on how technology helps older adults keep their minds active and improve their quality of life and well-being.', 2000, True),
      ]})
    top3 = ['Partnering empresarial de Recursos Humanos', 'Coaching de negocios', 'People Operations'] if es else ['HR Business Partnering', 'Business Coaching', 'People Operations']
    rest = 'Diseño de procesos, People Analytics, Employee Experience, Clima laboral, Cultura organizacional, Onboarding, Startups, Trabajo en remoto, Inteligencia artificial generativa, Automatización de procesos, Gestión del desempeño, OKRs, KPIs, Gestión del cambio, Talent Acquisition, Selección por competencias, Evaluaciones psicotécnicas, Culture Fit, Learning & Development, Diseño instruccional, Coaching ejecutivo, Coaching de negocios, Resolución de conflictos, HR Tech, Monday.com, Power BI, Scrum, Diseño UI/UX, Claude, Gemini, Antigravity, GitHub, LinkedIn Recruiter, Oratoria' if es else \
           'Process Design, People Analytics, Employee Experience, Workplace Climate, Organizational Culture, Onboarding, Startups, Remote Work, Generative AI, Process Automation, Performance Management, OKRs, KPIs, Change Management, Talent Acquisition, Competency-Based Selection, Psychometric Assessment, Culture Fit, Learning & Development, Instructional Design, Executive Coaching, Business Coaching, Conflict Resolution, HR Tech, Monday.com, Power BI, Scrum, UI/UX Design, Claude, Gemini, Antigravity, GitHub, LinkedIn Recruiter, Public Speaking'
    s.append({'id': 'apt', 'title': 'Aptitudes' if es else 'Skills',
      'where': 'Tu perfil → sección "Aptitudes" → lápiz → "Reordenar" (fija las 3 primeras) y "Añadir aptitud" (una a una)' if es else 'Your profile → "Skills" → pencil → "Reorder" (pin the top 3) and "Add skill" (one by one)',
      'fields': [F(('Fijada ' if es else 'Pinned ') + str(i+1), t) for i, t in enumerate(top3)] + [F('Resto, separadas por comas (añádelas una a una)' if es else 'Others, comma-separated (add them one by one)', rest, None, True)]})
    feat = [
      ('Mi portfolio interactivo' if es else 'My interactive portfolio', PFP, 'Trayectoria, proyectos y cómo trabajo' if es else 'My career, projects and how I work'),
      ('Mi CV (PDF)' if es else 'My resume (PDF)', 'https://www.xilema.net/maia/assets/CV-Maia-Honczaryk.pdf' if es else 'https://www.xilema.net/maia/assets/CV-Maia-Honczaryk-EN.pdf', 'Versión en español' if es else 'English version'),
      ('Mi artículo en la Revista Iberoamericana de Psicología' if es else 'My article in Revista Iberoamericana de Psicología', URL_ART, 'Estimulación cognitiva con tecnología en adultos mayores' if es else 'Cognitive stimulation with technology in older adults'),
      ('Speaker: Convención Nacional, Costa Rica' if es else 'Speaker: National Convention, Costa Rica', 'https://www.xilema.net/proyectos/assets/multi/ponencia1.mp4', 'Fragmento de mi ponencia' if es else 'Excerpt of my talk'),
      ('Xilema by Maia' if es else 'Xilema by Maia', 'https://www.xilema.net', 'Mi consultoría de personas por proyectos' if es else 'My project-based people consultancy'),
    ]
    ff = []
    for i, (t, u, d) in enumerate(feat, 1):
        ff += [F(f'{i}. ' + ('Título' if es else 'Title'), t), F('   ' + ('Enlace' if es else 'URL'), u), F('   ' + ('Descripción' if es else 'Description'), d)]
    s.append({'id': 'dest', 'title': 'Destacados' if es else 'Featured',
      'where': 'Tu perfil → sección "Destacados" → "+" → "Añadir un enlace"' if es else 'Your profile → "Featured" → "+" → "Add a link"',
      'fields': ff})
    s.append({'id': 'empleo', 'title': 'Preferencias de empleo ("Tengo interés en…")' if es else 'Job preferences ("Open to…")',
      'where': 'Tu perfil → botón "Tengo interés en…" → "Buscar empleo". Hoy tienes "Solo técnicos de selección": cámbialo por estos cargos. Mantén visible solo para reclutadores.' if es else 'Your profile → "Open to" → "Finding a new job". Today it says "selection technicians only": change it to these titles. Keep it recruiter-only.',
      'fields': [F(('Cargo' if es else 'Job title') + f' {i+1}', t) for i, t in enumerate(['HR Business Partner', 'People Partner', 'People Operations Specialist', 'People Operations Manager', 'People Analyst', 'HR Operations Specialist', 'Talent Acquisition Specialist'])] + [F('Ubicaciones' if es else 'Locations', 'Alicante (España) · En remoto · Híbrido' if es else 'Alicante (Spain) · Remote · Hybrid'), F('Tipo de empleo' if es else 'Job type', 'Jornada completa' if es else 'Full-time')]})
    s.append({'id': 'idi', 'title': 'Idiomas' if es else 'Languages',
      'where': 'Tu perfil → "Añadir sección del perfil" → "Añadir idiomas"' if es else 'Your profile → "Add profile section" → "Add languages"',
      'fields': [F('Idioma 1' if es else 'Language 1', 'Castellano — Nativo o bilingüe' if es else 'Spanish — Native or bilingual'), F('Idioma 2' if es else 'Language 2', 'Inglés — Competencia profesional completa' if es else 'English — Full professional proficiency')]})
    return s

D = {'es': data('es'), 'en': data('en')}


def to_md(lang):
    es = lang == 'es'
    out_ = ['# ' + ('Perfil de LinkedIn adaptado · Maia B. Honczaryk (español)' if es else 'Adapted LinkedIn profile · Maia B. Honczaryk (English)'), '',
            ('> Generado junto con `cv/LinkedIn - copiar y pegar.html` (ahí están los botones para copiar). Xilema no va como experiencia laboral.' if es else '> Generated together with `cv/LinkedIn - copiar y pegar.html`. Xilema is not listed as a job.'), '']
    for sec in D[lang]:
        out_ += ['---', '', '## ' + sec['title'], '', '*' + sec['where'] + '*', '']
        for f in sec['fields']:
            out_ += ['**' + f['label'].strip() + '**', '', '```', f['text'], '```', '']
    return '\n'.join(out_)
for lg, name in (('es', 'perfil-linkedin-ES.md'), ('en', 'perfil-linkedin-EN.md')):
    (portfolio / 'linkedin' / name).write_text(to_md(lg), encoding='utf-8')

CSS = '''
:root{--blue:#09318D;--pink:#EED2E2;--soft:#F8EAF2;--ink:#25304F;--muted:#5D6786}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Instrument Sans',system-ui,sans-serif;background:#fff;color:var(--ink);line-height:1.55;font-size:16px}
header{position:sticky;top:0;z-index:5;background:rgba(252,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid rgba(9,49,141,.12);padding:14px 28px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
header h1{font-family:'Instrument Serif',Georgia,serif;font-weight:400;font-size:26px;color:var(--blue);flex:1 1 280px}
.lang button,.cv a{font:inherit;border:1px solid var(--blue);background:#fff;color:var(--blue);padding:7px 16px;cursor:pointer;border-radius:2px;letter-spacing:.06em;font-size:13px;text-decoration:none;display:inline-block}
.lang button.on,.cv a:hover{background:var(--blue);color:#fff}
.lang{display:flex;gap:6px}.cv{display:flex;gap:6px}
nav.toc{display:flex;gap:8px;flex-wrap:wrap;padding:14px 28px 0;max-width:980px;margin:0 auto}
nav.toc a{font-size:13px;color:var(--blue);border:1px solid rgba(9,49,141,.3);border-radius:99px;padding:3px 12px;text-decoration:none}
main{max-width:980px;margin:0 auto;padding:10px 28px 80px}
.intro{background:var(--soft);border-radius:6px;padding:16px 20px;margin:18px 0 6px;font-size:15px}
section{margin-top:34px}
section h2{font-family:'Instrument Serif',Georgia,serif;font-weight:400;font-size:32px;color:var(--blue);line-height:1.1}
.where{font-size:13px;color:var(--muted);margin:4px 0 14px}
.f{border:1px solid rgba(9,49,141,.2);border-radius:4px;padding:10px 14px;margin-bottom:10px;background:#fff}
.f.done{background:#f3faf5;border-color:#8cc9a0}
.f .top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.f .lab{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue);flex:1 1 200px;white-space:pre}
.f .cnt{font-size:12px;color:var(--muted)}.f .cnt.bad{color:#c0392b;font-weight:600}
.f button.copy{font:inherit;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;background:var(--blue);color:#fff;border:1px solid var(--blue);padding:6px 16px;cursor:pointer;border-radius:2px}
.f button.copy.ok{background:#2e8b57;border-color:#2e8b57}
.f label.chk{font-size:12.5px;color:var(--muted);display:flex;align-items:center;gap:5px;cursor:pointer}
.f pre{white-space:pre-wrap;word-break:break-word;font-family:inherit;font-size:15px;margin-top:8px;color:var(--ink)}
.f.big pre{background:var(--soft);padding:12px 14px;border-radius:4px;font-size:14.5px}
.prog{font-size:13px;color:var(--muted)}
'''
JS = '''
const D = __DATA__;
let lang = localStorage.getItem('li_lang') || 'es';
const T = {es:{h:'LinkedIn: copiar y pegar',intro:'Pulsa <b>Copiar</b> en cada campo y pégalo en LinkedIn (Cmd+V). Marca "hecho" para llevar la cuenta. Objetivo del perfil: un puesto remoto de People Operations / HR Business Partner en una startup o empresa remota. Xilema <b>no</b> va como experiencia laboral: solo como sitio web y en Destacados.',cv:'Descargar CV',cp:'Copiar',ok:'¡Copiado!',done:'hecho',of:'hechos',ch:'caracteres'},
           en:{h:'LinkedIn: copy & paste',intro:'Press <b>Copy</b> on each field and paste it into LinkedIn (Cmd+V). Tick "done" to keep track. Profile goal: a remote People Operations / HR Business Partner role at a startup or remote-first company. Xilema is <b>not</b> listed as a job: only as a website and in Featured.',cv:'Download resume',cp:'Copy',ok:'Copied!',done:'done',of:'done',ch:'characters'}};
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
function render(){
  const t=T[lang], secs=D[lang]; let n=0,total=0; const st=JSON.parse(localStorage.getItem('li_done')||'{}');
  document.documentElement.lang=lang;
  document.getElementById('h1').textContent=t.h;
  document.getElementById('intro').innerHTML=t.intro;
  document.getElementById('cvs').innerHTML='<a href="CV-Maia-Honczaryk-ES.pdf" download>'+t.cv+' ES</a><a href="CV-Maia-Honczaryk-EN.pdf" download>'+t.cv+' EN</a>';
  document.querySelectorAll('.lang button').forEach(b=>b.classList.toggle('on',b.dataset.l===lang));
  document.getElementById('toc').innerHTML=secs.map(s=>'<a href="#'+s.id+'">'+s.title+'</a>').join('');
  document.getElementById('main').innerHTML=secs.map(s=>'<section id="'+s.id+'"><h2>'+s.title+'</h2><p class="where">'+esc(s.where)+'</p>'+s.fields.map((f,i)=>{
    const key=lang+'|'+s.id+'|'+i; total++; const d=!!st[key]; if(d)n++;
    const len=f.text.length, bad=f.limit&&len>f.limit;
    return '<div class="f'+(f.big?' big':'')+(d?' done':'')+'" data-k="'+key+'"><div class="top"><span class="lab">'+esc(f.label)+'</span>'+(f.limit?'<span class="cnt'+(bad?' bad':'')+'">'+len+' / '+f.limit+'</span>':'')+'<label class="chk"><input type="checkbox" '+(d?'checked':'')+'> '+t.done+'</label><button class="copy" data-s="'+s.id+'" data-i="'+i+'">'+t.cp+'</button></div><pre>'+esc(f.text)+'</pre></div>';
  }).join('')+'</section>').join('');
  document.getElementById('prog').textContent=n+' / '+total+' '+t.of;
}
async function copyText(x){try{await navigator.clipboard.writeText(x)}catch(e){const a=document.createElement('textarea');a.value=x;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}}
document.addEventListener('click',async e=>{
  const b=e.target.closest('button.copy');
  if(b){const f=D[lang].find(s=>s.id===b.dataset.s).fields[+b.dataset.i];await copyText(f.text);const o=b.textContent;b.textContent=T[lang].ok;b.classList.add('ok');setTimeout(()=>{b.textContent=o;b.classList.remove('ok')},1300);return}
  const l=e.target.closest('.lang button'); if(l){lang=l.dataset.l;localStorage.setItem('li_lang',lang);render()}
});
document.addEventListener('change',e=>{
  const c=e.target.closest('.chk input'); if(!c)return; const k=c.closest('.f').dataset.k; const st=JSON.parse(localStorage.getItem('li_done')||'{}');
  if(c.checked)st[k]=1;else delete st[k]; localStorage.setItem('li_done',JSON.stringify(st));
  c.closest('.f').classList.toggle('done',c.checked);
  const all=document.querySelectorAll('.f').length, dn=document.querySelectorAll('.f.done').length; document.getElementById('prog').textContent=dn+' / '+all+' '+T[lang].of;
});
render();
'''
page = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LinkedIn: copiar y pegar · Maia B. Honczaryk</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Instrument+Serif&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><h1 id="h1"></h1><span class="prog" id="prog"></span><div class="cv" id="cvs"></div><div class="lang"><button data-l="es">ES</button><button data-l="en">EN</button></div></header>
<nav class="toc" id="toc"></nav>
<main><div class="intro" id="intro"></div><div id="main"></div></main>
<script>{JS.replace('__DATA__', json.dumps(D, ensure_ascii=False))}</script>
</body></html>'''
(out / 'LinkedIn - copiar y pegar.html').write_text(page, encoding='utf-8')
shutil.copy2(portfolio / 'assets' / 'CV-Maia-Honczaryk.pdf', out / 'CV-Maia-Honczaryk-ES.pdf')
shutil.copy2(portfolio / 'assets' / 'CV-Maia-Honczaryk-EN.pdf', out / 'CV-Maia-Honczaryk-EN.pdf')
print('ok ->', out, sorted(p.name for p in out.iterdir()))
