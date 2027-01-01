#!/usr/bin/env python3
"""Recorta fondos con PIL (sin numpy). Uso:
   python3 cutout.py gray  entrada.jpg salida.png     (fondo gris/blanco liso)
   python3 cutout.py key   entrada.jpg salida.png     (fondo magenta #FF00FF)
"""
import sys
from collections import deque
from PIL import Image, ImageFilter, ImageChops

mode, src, dst = sys.argv[1:4]
MAXH = 1000
im = Image.open(src).convert('RGB')
W, H = im.size
S = 500 if max(W, H) > 500 else max(W, H)
sm = im.resize((int(W * S / max(W, H)), int(H * S / max(W, H))), Image.BILINEAR)
w, h = sm.size
px = sm.load()

def is_bg(p):
    r, g, b = p
    if mode == 'gray':
        return max(p) - min(p) < 16 and min(p) > 165
    # key magenta
    return r > 170 and b > 170 and g < 130 and abs(r - b) < 90

bg = bytearray(w * h)
q = deque()
for x in range(w):
    for y in (0, h - 1):
        if is_bg(px[x, y]): bg[y * w + x] = 1; q.append((x, y))
for y in range(h):
    for x in (0, w - 1):
        if is_bg(px[x, y]) and not bg[y * w + x]: bg[y * w + x] = 1; q.append((x, y))
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < w and 0 <= ny < h and not bg[ny * w + nx] and is_bg(px[nx, ny]):
            bg[ny * w + nx] = 1; q.append((nx, ny))

mask = Image.new('L', (w, h))
mask.putdata([0 if v else 255 for v in bg])
mask = mask.resize((W, H), Image.BILINEAR)
# suaviza y ajusta el borde (erosiona 1px para quitar el halo)
mask = mask.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: 0 if v < 110 else (255 if v > 200 else int((v - 110) * 255 / 90)))
mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
out = im.convert('RGBA'); out.putalpha(mask)
if mode == 'key':  # quita el tinte magenta en el borde
    r, g, b, a = out.split()
    r = ImageChops.darker(r, ImageChops.lighter(g, ImageChops.add(g, Image.new('L', g.size, 40))))
    b = ImageChops.darker(b, ImageChops.lighter(g, ImageChops.add(g, Image.new('L', g.size, 40))))
    out = Image.merge('RGBA', (r, g, b, a))
bbox = mask.point(lambda v: 255 if v > 20 else 0).getbbox()
if bbox: out = out.crop(bbox)
if out.height > MAXH: out = out.resize((int(out.width * MAXH / out.height), MAXH), Image.LANCZOS)
out.save(dst, optimize=True)
print(dst, out.size)
