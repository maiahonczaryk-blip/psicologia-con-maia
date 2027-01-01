import re
def edit(path, pairs):
    s = open(path, encoding='utf-8').read()
    for o, n in pairs:
        assert o in s, (path, o[:70])
        s = s.replace(o, n)
    open(path, 'w', encoding='utf-8').write(s)

# ---- web (fuente) ----
edit('dev/index.src.html', [
 ('Diciembre 2022 – Diciembre 2025 · Buenos Aires, Argentina', 'Diciembre 2022 – Septiembre 2025 · Buenos Aires, Argentina'),
 ('coaching 1 a 1 (más de 250 personas acompañadas, 130 en proceso hoy)', 'coaching 1 a 1 (130 personas en proceso hoy)'),
 ('<li><strong>Coaching de negocios y de vida</strong> 1 a 1: propósito, hábitos y disciplina, indicadores clave y plan de negocios para emprendedores y líderes.', '<li><strong>Coaching de negocios y de vida</strong> 1 a 1: propósito, hábitos y disciplina, indicadores clave y plan de negocios para emprendedores y líderes. Más de 50 personas acompañadas.'),
 ('<p class="ins">Escuela de Coaching · enero – agosto 2024.</p>', '<p class="ins">Escuela de Coaching Transpersonal · enero – agosto 2024.</p>'),
 ('<article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span>', '<article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span>'),
])
h = open('dev/index.src.html', encoding='utf-8').read()
# tarjeta de certificaciones (7) al final de las tarjetas de formación
m = re.search(r'(<article class="ecard" data-fly><span class="yr">6 · Formación complementaria</span>.*?</article>\n)', h, re.S)
assert m
CERT = '''    <article class="ecard certs" data-fly><span class="yr">7 · Certificaciones</span><h3>Más credenciales</h3><p class="ins">Coach de Negocios · Selección por Competencias · Gestión de Recursos Humanos y administración de personal</p><p>Además: LinkedIn para recursos humanos, Scrum: Advanced y Diseño UI/UX, que me ayudan a crear herramientas y procesos pensando en quien los va a usar.</p></article>
'''
h = h.replace(m.group(1), m.group(1) + CERT, 1)
open('dev/index.src.html', 'w', encoding='utf-8').write(h)

# ---- variante Xilema ----
edit('dev/build_xilema.py', [
 ('coaching 1 a 1 (más de 250 personas acompañadas), onboarding', 'coaching 1 a 1 (130 personas en proceso hoy), onboarding'),
 ('indicadores clave y plan de negocios. Más de 250 personas acompañadas.', 'indicadores clave y plan de negocios. Más de 50 personas acompañadas.'),
])
# ---- CV ----
edit('dev/gen_cv.py', [
 ("'12/2022 – 12/2025'", "'12/2022 – 09/2025'"),
 ("coaching 1 a 1 (+250 personas acompañadas, 130 en proceso hoy)", "coaching 1 a 1 (130 personas en proceso hoy)"),
 ("1:1 coaching (250+ people coached, 130 in progress today)", "1:1 coaching (130 people in progress today)"),
 ("<b>Coaching de negocios y de vida</b> 1 a 1: propósito, hábitos, KPIs y business plan.", "<b>Coaching de negocios y de vida</b> 1 a 1 (+50 personas): propósito, hábitos, KPIs y business plan."),
 ("<b>Business and life coaching</b> 1:1: purpose, habits, KPIs and business plan.", "<b>Business and life coaching</b> 1:1 (50+ people): purpose, habits, KPIs and business plan."),
 ("<b>Life Coaching</b> · Escuela de Coaching · ", "<b>Life Coaching</b> · Escuela de Coaching Transpersonal · "),
 ("<b>Life Coaching Certification</b> · Escuela de Coaching · ", "<b>Life Coaching Certification</b> · Escuela de Coaching Transpersonal · "),
 ("<b>Neuroventa y coaching de empresas y negocios</b></p>", "<b>Neuroventa y coaching de empresas y negocios</b><br><b>Coach de Negocios</b> · Selección por Competencias · Scrum Advanced</p>"),
 ("<b>Neuro-selling and business coaching</b></p>", "<b>Neuro-selling and business coaching</b><br><b>Business Coach</b> · Competency-Based Selection · Scrum Advanced</p>"),
])
print('ok')
