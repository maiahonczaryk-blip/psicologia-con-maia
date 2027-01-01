#!/usr/bin/env python3
"""Genera index.html: inserta el sprite SVG de la monstera (de ../index.html) en dev/index.src.html."""
import re, pathlib
here = pathlib.Path(__file__).parent
root = here.parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
sym = re.search(r'<symbol id="monstera".*?</symbol>', src, re.S).group(0)
sprite = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + sym + '</svg>'
t = (here / 'index.src.html').read_text(encoding='utf-8')
(here.parent / 'index.html').write_text(t.replace('<!--MONSTERA-->', sprite), encoding='utf-8')
print('ok')
