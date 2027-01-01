#!/usr/bin/env python3
"""Realza las pecas del avatar (solo sobre piel clara) y deja el logo de Unitea sin fondo."""
import sys
from PIL import Image, ImageFilter, ImageChops

def freckles(path, strength=1.0):
    im = Image.open(path).convert('RGBA')
    L = im.convert('L')
    Lb = L.filter(ImageFilter.GaussianBlur(3.4))
    px, lp, bp = im.load(), L.load(), Lb.load()
    w, h = im.size
    m = Image.new('L', (w, h), 0); mp = m.load(); n = 0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 200: continue
            base = bp[x, y]
            if base < 175: continue
            if not (r > g + 14 and g > b + 5 and r - g < 58): continue
            d = base - lp[x, y]
            if d < 2.4 or d > 15: continue                # ni ruido ni bordes (cejas, pestañas, sombras)
            mp[x, y] = int(min(0.36, d * 0.036 * strength) * 255); n += 1
    m = m.filter(ImageFilter.GaussianBlur(0.7))
    mp = m.load()
    for y in range(h):
        for x in range(w):
            f = mp[x, y] / 255.0
            if f <= 0.004: continue
            r, g, b, a = px[x, y]
            if a < 200: continue
            px[x, y] = (int(r * (1 - f * .30)), int(g * (1 - f * .82)), int(b * (1 - f * 1.0)), a)
    im.save(path, optimize=True)
    return n

def unitea(path):
    im = Image.open(path).convert('RGBA'); px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            m = min(r, g, b)
            a = 255 - m                                   # color-a-alfa sobre blanco
            if a < 6: px[x, y] = (0, 0, 0, 0); continue
            al = a / 255.0
            px[x, y] = (max(0, min(255, int((r - 255 * (1 - al)) / al))), max(0, min(255, int((g - 255 * (1 - al)) / al))), max(0, min(255, int((b - 255 * (1 - al)) / al))), a)
    bbox = im.getbbox()
    if bbox: im = im.crop(bbox)
    im.save(path, optimize=True)

if sys.argv[1] == 'freckles':
    for p in sys.argv[2:]: print(p, freckles(p))
elif sys.argv[1] == 'unitea':
    unitea(sys.argv[2]); print('unitea ok')
