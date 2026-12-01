"""Prüft den Umschalter Gewerblich/Privat: Texte, Reihenfolge, Rechner, Menü, Footer, Konsole.
python3 tools/modus_check.py [basis-url]"""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4437/'
JS = '''() => {
  const vis = s => [...document.querySelectorAll(s)].filter(e => e.offsetParent !== null || getComputedStyle(e).position === 'fixed');
  const tiles = [...document.querySelectorAll('.tile')].sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top || a.getBoundingClientRect().left - b.getBoundingClientRect().left);
  return {
    mode: document.documentElement.dataset.mode,
    lead: vis('.hero .lead').map(e => e.textContent.slice(0, 40)),
    tiles: tiles.map(t => t.querySelector('.n').textContent + ' ' + t.querySelector('h3').textContent + (t.classList.contains('top') ? '*' : '')),
    chips: vis('.chips label').map(e => e.textContent),
    checked: document.querySelector('[name=art]:checked').value,
    m2: document.querySelector('#m2').value, x: document.querySelector('#x').value,
    feVisible: !!vis('#fe').length, h: document.querySelector('#h').textContent,
    rows: vis('.rows > div').map(e => e.textContent),
    ph: document.querySelector('#msg').placeholder,
    foot: [...document.querySelectorAll('.f-serv li')].sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top).map(e => e.textContent).slice(0, 4),
    toast: document.querySelector('.toast').hidden ? '' : document.querySelector('.toast').textContent,
    sw: document.documentElement.scrollWidth, w: innerWidth,
  };
}'''
fails = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for vw, vh in [(1440, 900), (390, 844), (360, 740)]:
        pg = b.new_page(viewport={'width': vw, 'height': vh})
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(BASE, wait_until='networkidle')
        a = pg.evaluate(JS)
        # Umschalten: Desktop über Kopfzeile, Handy über Hero-Umschalter
        sel = '.nav .seg button[data-mode=privat]' if vw > 1180 else '.hero-seg button[data-mode=privat]'
        pg.click(sel)
        pg.wait_for_timeout(300)
        bb = pg.evaluate(JS)
        pg.screenshot(path=f'/tmp/sp_modus_{vw}_privat.png')
        pg.reload(wait_until='networkidle')
        c = pg.evaluate(JS)
        pg.goto(BASE + '?modus=gewerblich', wait_until='networkidle')
        d = pg.evaluate(JS)
        print(f'--- {vw}x{vh}')
        for name, r in [('start', a), ('privat', bb), ('reload', c), ('?modus=gewerblich', d)]:
            print(name, r)
        if a['mode'] != 'gewerblich' or bb['mode'] != 'privat' or c['mode'] != 'privat' or d['mode'] != 'gewerblich':
            fails.append(f'{vw}: Modus falsch')
        if not bb['toast']: fails.append(f'{vw}: kein Hinweis beim Umschalten')
        if bb['tiles'][0].split(' ', 1)[1].rstrip('*') != 'Treppenhaus': fails.append(f'{vw}: Kachel 1 privat {bb["tiles"][0]}')
        if a['tiles'][0].split(' ', 1)[1].rstrip('*') != 'Büroreinigung': fails.append(f'{vw}: Kachel 1 gewerblich {a["tiles"][0]}')
        if bb['chips'] != ['Treppenhaus', 'Glas'] or bb['checked'] != 'treppe' or bb['feVisible']: fails.append(f'{vw}: Rechner privat')
        if len(a['lead']) != 1 or len(bb['lead']) != 1 or a['lead'] == bb['lead']: fails.append(f'{vw}: Hero-Text')
        for r in (a, bb):
            if r['sw'] > r['w']: fails.append(f'{vw}: Querscroll')
        if errs: fails.append(f'{vw}: Konsole {errs[:3]}')
        pg.close()
    # Unterseite: Menü-/Footer-Reihenfolge
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(BASE + 'glas.html?modus=privat', wait_until='networkidle')
    print('glas privat footer', pg.evaluate(JS.replace("document.querySelector('#m2').value", "0").split('return')[0] and "() => [...document.querySelectorAll('.f-serv li')].sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top).map(e=>e.textContent).slice(0,4)"))
    b.close()
print('FEHLER:' if fails else 'ALLES OK', fails)
