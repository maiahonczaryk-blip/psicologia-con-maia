#!/usr/bin/env python3
"""Copia el portfolio a ../maia/ (subpágina oculta de Xilema: xilema.net/maia)."""
import shutil, pathlib, re, sys
here = pathlib.Path(__file__).parent
src = here.parent
dst = src.parent / 'maia'
slug = sys.argv[1] if len(sys.argv) > 1 else 'maia'
dst = src.parent / slug
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir()
for f in ('index.html', 'styles.css', 'app.js', 'stage.js'):
    shutil.copy2(src / f, dst / f)
shutil.copytree(src / 'assets', dst / 'assets', ignore=shutil.ignore_patterns('.DS_Store'))
idx = (dst / 'index.html').read_text(encoding='utf-8')
idx = idx.replace('<head>', '<head>\n<base href="/%s/">' % slug, 1)
(dst / 'index.html').write_text(idx, encoding='utf-8')
print('ok ->', dst)
