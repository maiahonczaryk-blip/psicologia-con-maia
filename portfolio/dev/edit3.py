import re
P = 'dev/index.src.html'
h = open(P, encoding='utf-8').read()
def rep(old, new):
    global h
    assert old in h, 'NOT FOUND: ' + old[:80]
    h = h.replace(old, new, 1)

# nav
rep('<a href="#formacion" data-go="formacion">Formación</a>', '<a href="#speaker" data-go="speaker">Speaker</a>\n  <a href="#formacion" data-go="formacion">Formación</a>')

# hub
rep('<p class="lead">HR Business Partner, psicóloga y coach de negocios y de vida.', '<p class="lead">HR Business Partner, psicóloga (Máster en Psicología General Sanitaria) y coach de negocios y de vida.')
m0 = h.index('<p class="mission">'); m1 = h.index('</p>', m0) + 4
h = h[:m0] + '<p class="mission">Desde el principio me atrajo usar la tecnología para potenciar a las personas: mejorar su calidad de vida y su bienestar, impulsar su rendimiento y llevar a las empresas al siguiente nivel. Para mí son dos mundos muy vinculados, y creo que <em>ser competitivos hoy es adaptarse</em>.</p>' + h[m1:]
rep('<div class="cred"><span>🧭 Coach', '<div class="cred"><span>🧠 Máster en Psicología General Sanitaria</span><span>🧭 Coach')

# proyectos: se quita la tarjeta 07 (pasa a la sección Speaker)
i0 = h.index('<span class="k">07 · Personas</span>')
i0 = h.rindex('<div class="flip"', 0, i0)
i1 = h.index('</div>\n  </div>\n</div>', i0)  # cierre de la última .flip, luego .flips y panel
h = h[:i0] + h[i1+len('</div>\n'):]

# trayectoria
rep('<p class="lead">Toca cada parada: de Buenos Aires a Alicante y al mundo.</p>', '<p class="lead">Desde mis inicios me atrajo usar la tecnología para potenciar a las personas y mejorar su calidad de vida y su bienestar: veía ambos mundos muy unidos. Toca cada parada: de Buenos Aires a Alicante y al mundo.</p>')
rep('<div class="hito" style="--c:var(--sun)"><b data-count="200" data-prefix="+">+200</b><span>Personas de audiencia como speaker en la Convención Nacional de RE/MAX en Costa Rica</span></div>',
    '<a class="hito" href="#speaker" data-go="speaker" style="--c:var(--sun)"><b data-count="200" data-prefix="+">+200</b><span>Personas de audiencia como speaker en la Convención Nacional de RE/MAX en Costa Rica</span><em>Ver mis ponencias →</em></a>')
rep('<li><strong>Speaker</strong> en la Convención Nacional de RE/MAX en Costa Rica, ante más de 200 personas.</li>',
    '<li><strong>Dirijo y presento las reuniones extraordinarias</strong> para todo el equipo, junto al director de la compañía.</li>\n          <li><strong>Speaker</strong> en la Convención Nacional de RE/MAX en Costa Rica, ante más de 200 personas, con una ponencia general y otra para brokers.</li>')

# speaker panel
SPK = '''<!-- ================= PANEL · SPEAKER ================= -->
<div class="panel" id="p-speaker" role="dialog" aria-label="Speaker" hidden>
  <button class="p-close" aria-label="Cerrar">×</button>
  <div class="p-head" data-fly><span class="eyebrow">06 · Speaker</span><h2>Hablar para que las personas <em>den el paso</em></h2><p class="lead">Tengo formación como speaker y me invitan a eventos de RE/MAX. En la Convención Nacional de Costa Rica hablé ante más de 200 personas y, además de la ponencia general, di otra específica para brokers.</p></div>
  <div class="hitos spk-h" data-fly>
    <div class="hito" style="--c:var(--sun)"><b data-count="200" data-prefix="+">+200</b><span>Personas en la ponencia general de Costa Rica</span></div>
    <div class="hito" style="--c:var(--pink)"><b data-count="2">2</b><span>Ponencias en la convención: una general y otra para brokers</span></div>
    <div class="hito" style="--c:var(--rose)"><b>Eventos</b><span>Dirijo y presento las reuniones extraordinarias del equipo junto al director</span></div>
  </div>
  <h3 class="sub-h2" data-fly>Convención Nacional de RE/MAX · Costa Rica</h3>
  <div class="vids">
    <figure class="vid" data-fly><video controls preload="none" playsinline poster="assets/multi/poster1.jpg" src="assets/multi/ponencia1.mp4"></video><figcaption>Ponencia general · Clip 1</figcaption></figure>
    <figure class="vid" data-fly><video controls preload="none" playsinline poster="assets/multi/poster2.jpg" src="assets/multi/ponencia2.mp4"></video><figcaption>Ponencia general · Clip 2</figcaption></figure>
    <figure class="vid" data-fly><video controls preload="none" playsinline poster="assets/multi/poster3.jpg" src="assets/multi/ponencia3.mp4"></video><figcaption>Ponencia general · Clip 3</figcaption></figure>
  </div>
  <h3 class="sub-h2" data-fly>Dirigiendo y presentando eventos</h3>
  <div class="shots">
    <figure class="shot wide" data-fly><img src="assets/multi/reunion-extra.jpg" alt="Maia presentando la reunión extraordinaria de RE/MAX Inmomás junto al director de la compañía" loading="lazy"><figcaption>Presentando la 2.ª Reunión Extraordinaria 2026 para todo el equipo, junto al director de la compañía</figcaption></figure>
    <figure class="shot" data-fly><img src="assets/multi/ponencia-foto.jpg" alt="Maia en una ponencia con micrófono" loading="lazy"><figcaption>En plena ponencia</figcaption></figure>
    <figure class="shot" data-fly><img src="assets/multi/evento-equipo.jpg" alt="Maia con el equipo de RE/MAX en un evento" loading="lazy"><figcaption>Con el equipo de RE/MAX en un evento</figcaption></figure>
  </div>
  <div class="spk-cta" data-fly><span>Hablo de <b>personas, productividad y liderazgo</b>, con herramientas como DISC para que cada equipo se entienda mejor. ¿Una ponencia para tu equipo o tu evento?</span><a href="#contacto" data-go="contacto" class="btn solid sm">Hablemos</a></div>
</div>

'''
rep('<!-- ================= PANEL · FORMACIÓN ================= -->', SPK + '<!-- ================= PANEL · FORMACIÓN ================= -->')

# formación
rep('<span class="eyebrow">06 · Formación, docencia e investigación</span>', '<span class="eyebrow">07 · Formación, docencia e investigación</span>')
f0 = h.index('<article class="ecard big" data-fly>'); f1 = h.index('</article>', f0) + len('</article>')
MASTER = '''<article class="ecard big edu-main" data-fly>
      <div class="em-txt"><img class="uca-l" src="assets/logos/uca.png" alt="UCA"><span class="yr">1 · Formación principal · 2018 – 2022</span><h3>Máster en Psicología General Sanitaria</h3><p>Estudié Psicología en la Universidad Católica Argentina (UCA), en Buenos Aires, y mi Licenciatura fue <b>homologada en España</b> al título de Máster en Psicología General Sanitaria. La psicología es la base de todo lo que hago.</p></div>
      <figure class="homol"><img src="assets/multi/homologacion.jpg" alt="Maia con la resolución de homologación de su título" loading="lazy"><figcaption>El día de la homologación 🎉</figcaption></figure>
    </article>'''
h = h[:f0] + MASTER + h[f1:]
rep('mantener la mente activa y a mejorar la calidad de vida. <em>Revista', 'mantener la mente activa y a mejorar la calidad de vida. Ya desde la universidad me atraía unir tecnología y bienestar. <em>Revista')
rep('donde hablé ante <b>más de 200 personas</b>.</p></article>', 'donde hablé ante <b>más de 200 personas</b>.</p><a class="lnk2" href="#speaker" data-go="speaker">Ver mis ponencias →</a></article>')

# contacto
rep('<span class="eyebrow">07 · Contacto</span>', '<span class="eyebrow">08 · Contacto</span>')
open(P, 'w', encoding='utf-8').write(h)

# ---- stage.js ----
s = open('stage.js', encoding='utf-8').read()
def srep(o, n):
    global s
    assert o in s, o
    s = s.replace(o, n, 1)
srep("num: '06', name: 'Formación', sub: 'Máster, tesis y speaker'", "num: '07', name: 'Formación', sub: 'Máster y tesis publicada'")
srep("num: '07', name: 'Contacto'", "num: '08', name: 'Contacto'")
srep("    { id: 'formacion'", """    { id: 'speaker', num: '06', name: 'Speaker', sub: 'Ponencias y eventos', c: 'var(--sun)', pose: 'present',
      ico: I('<rect x="14" y="4" width="12" height="20" rx="6"/><path d="M9 20a11 11 0 0 0 22 0M20 31v5M14 36h12"/>') },
    { id: 'formacion'""")
open('stage.js', 'w', encoding='utf-8').write(s)

# ---- app.js ----
a = open('app.js', encoding='utf-8').read()
def arep(o, n):
    global a
    assert o in a, o
    a = a.replace(o, n, 1)
arep("'proyectos', 'formacion', 'contacto'];", "'proyectos', 'speaker', 'formacion', 'contacto'];")
arep("proyectos: 'Proyectos', formacion", "proyectos: 'Proyectos', speaker: 'Speaker', formacion")
arep("proyectos: ['thumbs', 'present'], ", "proyectos: ['thumbs', 'present'], speaker: ['present', 'celebrate'], ")
arep("if (id === 'ruta') counters(p);", "if (id === 'ruta' || id === 'speaker') counters(p);")
arep("p.classList.remove('open'); p.classList.add('closing'); clearTimeout(hideT[id]);", "p.classList.remove('open'); p.classList.add('closing'); clearTimeout(hideT[id]);\n    $$('video', p).forEach(v => v.pause());")
open('app.js', 'w', encoding='utf-8').write(a)
print('ok')
