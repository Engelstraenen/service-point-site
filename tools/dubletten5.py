#!/usr/bin/env python3
"""Doppelte Bilder (V2.94) je Seite UND seitenübergreifend. Ein Tag/<picture> zählt einmal (Desktop + -m = eine Quelle).
Ausnahme: Logos/SVG. Start: python3 tools/dubletten5.py"""
import re, pathlib, collections, sys
S = pathlib.Path(__file__).resolve().parent.parent / 'neu'
seen = collections.defaultdict(list)
for f in sorted(S.glob('*.html')):
    t = re.sub(r'<link rel="preload"[^>]*>', '', f.read_text(encoding='utf-8'))
    units = re.findall(r'<picture>.*?</picture>', t, flags=re.S); t = re.sub(r'<picture>.*?</picture>', '', t, flags=re.S)
    units += re.findall(r'<(?:img|video|source|div|section|span)\b[^>]*>', t)
    for u in units:
        for n in set(re.findall(r'assets/img/([a-z0-9-]+?)(?:-m)?\.(?:webp|jpg|png)', u)):
            seen[n].append(f.name)
# Startbild eines Films = erstes Filmbild: Poster + Film gelten als ein Motiv; Film-Startbild darf nirgends sonst stehen
bad = {k: v for k, v in seen.items() if len(v) > 1}
for k, v in bad.items(): print('DOPPELT', k, v)
print(f'{len(seen)} Bilder geprüft, ' + ('keine Dubletten' if not bad else f'{len(bad)} Dubletten')); sys.exit(1 if bad else 0)
