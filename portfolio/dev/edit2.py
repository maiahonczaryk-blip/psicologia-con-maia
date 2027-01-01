import re
# ---------- stage.js ----------
s = open('stage.js', encoding='utf-8').read()
s = re.sub(r"    \{ id: 'coaching'.*?\n.*?\n", "", s, count=1)
for old, new in [("num: '03', name: 'Habilidades'", "num: '02', name: 'Habilidades'"), ("num: '04', name: 'Trayectoria'", "num: '03', name: 'Trayectoria'"),
                 ("num: '05', name: 'Xilema'", "num: '04', name: 'Xilema'"), ("num: '06', name: 'Proyectos'", "num: '05', name: 'Proyectos'"),
                 ("num: '07', name: 'Formación', sub: 'Máster y tesis publicada'", "num: '06', name: 'Formación', sub: 'Máster, tesis y speaker'"),
                 ("num: '08', name: 'Contacto'", "num: '07', name: 'Contacto'")]:
    assert old in s, old
    s = s.replace(old, new)
assert 'coaching' not in s
open('stage.js', 'w', encoding='utf-8').write(s)

# ---------- app.js ----------
a = open('app.js', encoding='utf-8').read()
def rep(old, new):
    global a
    assert old in a, old[:60]
    a = a.replace(old, new, 1)
rep("const order = ['hacer', 'coaching', 'habilidades',", "const order = ['hacer', 'habilidades',")
rep("hacer: 'Qué aporto', coaching: 'Coaching', habilidades", "hacer: 'Qué aporto', habilidades")
rep("coaching: ['coffee', 'think'], ", "")
# apertura/cierre fluidos
i0 = a.index("  function openPanel(id) {")
i1 = a.index("  function leave()")
new_nav = '''  const hideT = {};
  function hidePanel(id) {
    const p = panels[id]; if (!p) return;
    p.classList.remove('open'); p.classList.add('closing'); clearTimeout(hideT[id]);
    hideT[id] = setTimeout(() => { p.hidden = true; p.classList.remove('closing'); }, 320);
  }
  function openPanel(id) {
    const p = panels[id]; if (!p) return;
    if (openId && openId !== id) hidePanel(openId);
    clearTimeout(hideT[id]);
    p.hidden = false; p.classList.remove('closing'); p.classList.add('open'); p.scrollTop = 0; openId = id;
    body.classList.add('has-panel'); fly(p); if (id === 'ruta') counters(p);
    if (window.World && World.cover) { World.cover(true); World.place(false); }
    setActive(id);
    try { history.replaceState(null, '', '#' + id); } catch (e) { }
    const c = $('.p-close', p); if (c) setTimeout(() => c.focus({ preventScroll: true }), 650);
  }
  function closePanel() {
    if (!openId) return; hidePanel(openId); openId = null; body.classList.remove('has-panel');
    if (window.World && World.cover) World.cover(false);
  }
  function go(id) {
    if (!id) id = 'inicio';
    if (id === current && (id === 'inicio' || openId === id)) return;
    ++token;
    if (!window.World || !World.ready) { if (id === 'inicio') { closePanel(); setActive('inicio'); } else openPanel(id); return; }
    if (id === 'inicio') {
      closePanel(); setActive('inicio');
      World.home(() => { try { history.replaceState(null, '', location.pathname); } catch (e) { } });
      return;
    }
    /* El panel se abre (o se cambia) al instante; el avatar camina por el círculo mientras tanto. */
    openPanel(id);
    World.goTo(id);
  }
'''
a = a[:i0] + new_nav + a[i1:]

# habilidades: acordeón persistente
j = a.index("  const gbox = $('#skGroups')")
skills_ui = r'''  const gbox = $('#skGroups'), cnt = $('#ulCount'), tot = $('#ulTotal'), fill = $('#ulFill'), done = $('#ulDone');
  if (!gbox) return;
  const unlocked = new Set(), openBy = {};
  tot.textContent = skills.length;
  const lockSvg = '<svg viewBox="0 0 20 20" aria-hidden="true"><rect x="4" y="9" width="12" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9"/></svg>';
  const okSvg = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>';
  groups.forEach((g, gi) => {
    const box = document.createElement('div'); box.className = 'skg'; box.style.setProperty('--c', g.c);
    box.innerHTML = `<h4><i></i>${g.n}</h4><div class="skchips"></div><div class="skd" hidden aria-live="polite"></div>`;
    const wrap = $('.skchips', box);
    skills.forEach((s, i) => {
      if (s.g !== gi) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'skc locked'; b.dataset.i = i;
      b.innerHTML = `<span class="ic">${lockSvg}</span>${s.n}`; b.setAttribute('aria-label', s.n + ' (bloqueada, toca para desbloquear)');
      b.addEventListener('click', () => pick(i)); wrap.appendChild(b);
    });
    gbox.appendChild(box);
  });
  function refresh() {
    cnt.textContent = unlocked.size; fill.style.width = (unlocked.size / skills.length * 100) + '%';
    $('#ulAll').disabled = unlocked.size === skills.length;
    done.hidden = unlocked.size < skills.length;
  }
  function closeFicha(gi) {
    const box = gbox.children[gi], d = $('.skd', box);
    d.hidden = true; d.innerHTML = ''; openBy[gi] = null;
    $$('.skc', box).forEach(x => { x.classList.remove('sel'); x.setAttribute('aria-expanded', 'false'); });
  }
  function openFicha(i) {
    const s = skills[i], gi = s.g, box = gbox.children[gi], d = $('.skd', box);
    d.hidden = false; d.classList.remove('swap'); void d.offsetWidth; d.classList.add('swap');
    d.innerHTML = `<button class="skd-x" type="button" aria-label="Cerrar ficha">×</button><b>${s.n}</b><p>${s.d}</p><div class="tags">${s.t.map(t => `<span>${t}</span>`).join('')}</div><span class="skd-h">Toca la habilidad otra vez, o la ×, para cerrar la ficha.</span>`;
    $('.skd-x', d).addEventListener('click', () => closeFicha(gi));
    $$('.skc', box).forEach(x => { const on = +x.dataset.i === i; x.classList.toggle('sel', on); x.setAttribute('aria-expanded', on); });
    openBy[gi] = i;
    setTimeout(() => d.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }), 60);
  }
  function unlock(i, quiet) {
    if (unlocked.has(i)) return; unlocked.add(i);
    const b = $(`.skc[data-i="${i}"]`, gbox); b.classList.remove('locked'); b.classList.add('open');
    if (!quiet) { b.classList.add('pop'); setTimeout(() => b.classList.remove('pop'), 700); }
    b.querySelector('.ic').innerHTML = okSvg; b.setAttribute('aria-label', skills[i].n);
  }
  function pick(i) {
    const gi = skills[i].g;
    if (openBy[gi] === i) { closeFicha(gi); return; }
    const was = unlocked.has(i); unlock(i); openFicha(i); refresh();
    if (!was && !reduce) { const r = $(`.skc[data-i="${i}"]`, gbox).getBoundingClientRect(); burst(r.left + r.width / 2, r.top); }
  }
  $('#ulAll').addEventListener('click', () => { skills.forEach((s, i) => unlock(i, true)); refresh(); });
  /* Tarjetas de proyectos: pista para volver */
  $$('.face.back').forEach(f => { const h = document.createElement('span'); h.className = 'back-hint'; h.textContent = '↺ Toca para volver'; f.appendChild(h); });
  refresh();
})();
'''
a = a[:j] + skills_ui
# skill nuevo: speaker, y DISC sólo como herramienta
rep("    { n: 'Perfiles DISC', g: 1, d: 'Talleres de estilos de comportamiento para que equipos comerciales se entiendan y vendan mejor.', t: ['DISC', 'Talleres'] },",
    "    { n: 'Speaker y ponencias', g: 1, d: 'Tengo formación como speaker y me han invitado a eventos como la Convención Nacional de RE/MAX en Costa Rica, donde hablé ante más de 200 personas. Hablo de personas, productividad y liderazgo, con herramientas como DISC para que los equipos se entiendan mejor.', t: ['Speaker', 'Ponencias', 'DISC', 'Costa Rica'] },")
open('app.js', 'w', encoding='utf-8').write(a)
print('ok')
