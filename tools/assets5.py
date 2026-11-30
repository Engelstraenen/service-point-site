#!/usr/bin/env python3
"""Rohbilder assets-roh/v5/<ID>.png → neu/assets/img/<name>.webp (+ -m.webp 1400 px), nachgeschärft (Unsharp 1.6/70/2).
Merkt sich Quelle+mtime (Dropbox-Cache), rechnet nur Neues."""
import os, json, sys
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'assets-roh/v5'); OUT = os.path.join(ROOT, 'neu/assets/img')
CACHE = os.path.join(RAW, '.cache.json')
c = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
BIG = {'K1', 'K2', 'K3', 'K4a', 'K4b', 'K5', 'K6s', 'K6w', 'K7', 'K8'}
def name(i): return i.lower()
jobs = []
for f in sorted(os.listdir(RAW)):
    if not f.endswith('.png'): continue
    i = f[:-4]; src = os.path.join(RAW, f); m = os.path.getmtime(src)
    if c.get(i) == m and os.path.exists(os.path.join(OUT, name(i) + '.webp')): continue
    im = Image.open(src).convert('RGB')
    PAIR = {'K4b': 'K4a', 'K6w': 'K6s'}
    if i in PAIR: im = im.resize(Image.open(os.path.join(RAW, PAIR[i] + '.png')).size, Image.LANCZOS)
    w = 3840 if i in BIG else 2560
    if i == 'K1m': w = 1440
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if i != 'staub': im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    im.save(os.path.join(OUT, name(i) + '.webp'), 'WEBP', quality=80, method=5)
    if i not in ('K1m', 'staub'):
        mm = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
        mm.save(os.path.join(OUT, name(i) + '-m.webp'), 'WEBP', quality=80, method=5)
    c[i] = m; jobs.append(f'{i} {im.size}')
# Team (echte Fotos der Kundenseite)
for p, n in [('SP-TAYYAR', 'tayyar'), ('SP-CENNET', 'cennet'), ('SP-ISMAIL', 'ismail'), ('SP-ILKER', 'ilker')]:
    dst = os.path.join(OUT, f'team-{n}.webp')
    if os.path.exists(dst): continue
    im = Image.open(os.path.join(ROOT, 'assets-roh', p + '.jpg')).convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    im.save(dst, 'WEBP', quality=84, method=5); jobs.append(n)
json.dump(c, open(CACHE, 'w'))
print('neu:', jobs)
