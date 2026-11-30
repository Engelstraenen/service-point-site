#!/usr/bin/env python3
"""Lädt fertige sjinn-Bilder: Argument = JSON-Datei [[id,url],...]; überspringt Vorhandenes. ID 'SP6-K2' → assets-roh/v5/K2.png"""
import json, os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for i, u in json.load(open(sys.argv[1])):
    n = i.replace('SP6-', ''); dst = os.path.join(ROOT, 'assets-roh/v5', n + '.png')
    if os.path.exists(dst) and os.path.getsize(dst) > 10000: continue
    subprocess.run(['curl', '-s', '-o', dst, u], check=True); print('geladen', n, os.path.getsize(dst) // 1024, 'KB')
