"""Screenshots der Startseite an festen Scrollständen: python3 tools/shots5.py <breite> <hoehe> <ordner> [anteile...]"""
import sys
from playwright.sync_api import sync_playwright
w, h, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
pts = [float(x) for x in sys.argv[4:]] or [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .7, .75, .8, .85, .9, .95, 1]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('http://127.0.0.1:4437/index.html', wait_until='load'); pg.wait_for_timeout(2600)
    H = pg.evaluate('document.documentElement.scrollHeight - innerHeight')
    for i, t in enumerate(pts):
        pg.evaluate(f'scrollTo(0,{int(H*t)})'); pg.wait_for_timeout(700)
        pg.screenshot(path=f'{out}/{w}-{i:02d}.jpg', type='jpeg', quality=60)
    print('Fehler:', errs[:5])
