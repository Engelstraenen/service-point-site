#!/usr/bin/env python3
"""Abnahme V5: je Storyboard-Panel (SP5-3) Panel + Desktop 1600x900 + Handy 390x844 → abnahme/<n>-{storyboard,desktop,handy}.jpg
und abnahme/abnahme.html (Status/Abweichungen aus tools/abnahme5.json). python3 tools/abnahme5.py [port]"""
import asyncio, json, os, sys, html
from playwright.async_api import async_playwright
from PIL import Image
PORT = sys.argv[1] if len(sys.argv) > 1 else '4437'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'abnahme'); os.makedirs(OUT, exist_ok=True)
P = json.load(open(os.path.join(ROOT, 'tools/abnahme5.json')))
async def main():
    im = Image.open(os.path.join(ROOT, 'konzepte/v5/SP5-3.png')).convert('RGB'); W, H = im.size; pw, ph = W / 3, H / 3
    for i in range(9):
        r, c = divmod(i, 3); im.crop((int(c * pw), int(r * ph), int((c + 1) * pw), int((r + 1) * ph))).save(f'{OUT}/{i+1}-storyboard.jpg', quality=88)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for tag, w, h, mob in (('desktop', 1600, 900, False), ('handy', 390, 844, True)):
            pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
            await pg.goto(f'http://127.0.0.1:{PORT}/index.html', wait_until='load'); await pg.wait_for_timeout(3200)
            for i, d in enumerate(P['panels']):
                sel, t = d['at']
                await pg.evaluate(f"""(()=>{{const s=document.querySelector('{sel}'); if(!s) return; const vh=innerHeight;
                  const pane=s.classList.contains('pane'); const y = pane ? (s.id ? s.offsetTop+vh : 0) + (s.offsetHeight-2*vh)*{t} : s.offsetTop + {t}*s.offsetHeight - 60; scrollTo(0, Math.max(0,y)); }})()""")
                await pg.wait_for_timeout(1800 if i else 600)
                await pg.evaluate("document.querySelectorAll('.rv,.kin,.tm,.fact').forEach(e=>e.classList.add('in'))"); await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'{OUT}/{i+1}-{tag}.jpg', type='jpeg', quality=82)
            await pg.close()
        await b.close()
    cards = ''
    for i, d in enumerate(P['panels']):
        n = i + 1; st = {'ok': 'wie Storyboard', 'warn': 'Abweichung'}[d['st']]
        cards += f'''<section class="ch"><h2><span>{n}</span>{html.escape(d['name'])} <em class="{d['st']}">{st}</em></h2>
<div class="row"><a href="{n}-storyboard.jpg" target="_blank"><img src="{n}-storyboard.jpg" alt="Storyboard {n}"><b>Storyboard</b></a><a href="{n}-desktop.jpg" target="_blank"><img src="{n}-desktop.jpg" alt="Laptop {n}"><b>Laptop</b></a><a class="ph" href="{n}-handy.jpg" target="_blank"><img src="{n}-handy.jpg" alt="Handy {n}"><b>Handy</b></a></div>
<p>{d['txt']}</p></section>'''
    links = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in P['links'])
    page = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Abnahme Service Point „Klare Sicht“</title>
<style>:root{{--bg:#e6ebee;--ink:#2a3138;--acc:#2f6489;--mut:#5d6873}}*{{box-sizing:border-box;margin:0}}body{{font:16px/1.5 system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--ink);padding:28px 4vw 60px}}
header{{display:grid;gap:10px;margin-bottom:28px}}h1{{font-size:clamp(28px,4vw,48px);letter-spacing:-.02em}}.links{{display:flex;flex-wrap:wrap;gap:8px}}.links a{{background:var(--acc);color:#fff;text-decoration:none;padding:10px 16px;border-radius:999px;font-weight:600}}
.st{{background:#fff;border-radius:14px;padding:14px 18px}}.ch{{background:#fff;border-radius:18px;padding:18px;margin-bottom:18px}}h2{{font-size:20px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px}}h2 span{{background:var(--ink);color:#fff;border-radius:8px;padding:2px 10px}}
em{{font-style:normal;font-size:13px;padding:3px 10px;border-radius:999px}}em.ok{{background:#dff1e4;color:#1f6b35}}em.warn{{background:#fff1d6;color:#8a5a00}}
.row{{display:grid;grid-template-columns:1fr 1fr .32fr;gap:12px;align-items:start}}.row a{{display:block;text-decoration:none;color:var(--mut);font-size:13px}}.row img{{width:100%;border-radius:10px;display:block;border:1px solid #d5dde2}}
.ch p{{margin-top:12px;color:var(--mut)}}@media(max-width:800px){{.row{{grid-template-columns:1fr 1fr}}.row a:first-child{{grid-column:1/-1}}}}
pre{{background:#fff;border-radius:14px;padding:16px;white-space:pre-wrap;font-size:13px;overflow:auto}}</style></head><body>
<header><p class="k">SERVICE POINT Dienstleistungen GmbH · Storyboard 3 „Klare Sicht“ · Stand {P['stand']}</p><h1>Abnahme: Storyboard ↔ Seite</h1><div class="links">{links}</div><p class="st">{P['status']}</p></header>
{cards}<h2 style="margin-top:28px">Einbetten (iframe)</h2><pre>{html.escape(P['iframe'])}</pre></body></html>'''
    open(f'{OUT}/abnahme.html', 'w').write(page); print('abnahme/abnahme.html')
asyncio.run(main())
