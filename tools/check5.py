"""Schnellprüfung: Konsolenfehler, Querscroll, Kopfzeile, kleine Schrift/Tipp-Flächen je Seite und Viewport.
python3 tools/check.py [url] [--shots ordner]"""
import sys, json
from playwright.sync_api import sync_playwright
URL = (sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'http://127.0.0.1:4437/').rstrip('/') + '/'
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
PAGES = ['index.html','buero.html','praxis.html','treppenhaus.html','glas.html','hausmeister.html','winterdienst.html','garten.html','sicherheit.html','fullservice.html','sonderreinigung.html','impressum.html','datenschutz.html']
VPS = [(390, 844), (360, 740), (430, 932), (844, 390), (1100, 800), (1280, 800), (1440, 900), (1600, 900)]
PROBE = r"""() => {
 const W = innerWidth, out = {qs: document.documentElement.scrollWidth - W, nav: 0, small: [], tap: []};
 document.querySelectorAll('.nav > *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && getComputedStyle(e).display !== 'none') out.nav = Math.max(out.nav, r.right - W); });
 document.querySelectorAll('p,li,a,span,label,dd,dt,figcaption,small,button').forEach(e => { const r = e.getBoundingClientRect(); if (!r.width || !e.textContent.trim() || e.closest('[hidden],dialog:not([open]),.nav-sheet[hidden]')) return; const fs = parseFloat(getComputedStyle(e).fontSize); if (fs < 13.5 && out.small.length < 6) out.small.push(e.className + ':' + e.textContent.trim().slice(0, 24) + ':' + fs); });
 document.querySelectorAll('a,button,input,select').forEach(e => { const r = e.getBoundingClientRect(); if (!r.width || e.closest('[hidden],dialog:not([open])') || e.closest('p,li,label,.foot,.legal') || getComputedStyle(e).visibility === 'hidden') return; if ((r.height < 44 || r.width < 44) && out.tap.length < 6 && e.type !== 'checkbox') out.tap.push((e.textContent || e.placeholder || e.className).trim().slice(0, 20) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height)); });
 return out; }"""
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in VPS:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
        for pg in PAGES:
            page = ctx.new_page(); errs = []
            page.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
            page.on('pageerror', lambda e: errs.append(str(e)))
            page.goto(URL + pg, wait_until='load'); page.wait_for_timeout(900)
            hs = page.evaluate('document.documentElement.scrollHeight')
            res = page.evaluate(PROBE)
            for y in (0.3, 0.6, 0.95):
                page.evaluate(f'scrollTo(0,{int(hs*y)})'); page.wait_for_timeout(150)
                r2 = page.evaluate(PROBE); res['qs'] = max(res['qs'], r2['qs'])
            if SHOTS and pg == 'index.html':
                page.evaluate('scrollTo(0,0)'); page.screenshot(path=f'{SHOTS}/{w}x{h}-top.png')
            issues = []
            if res['qs'] > 1: issues.append(f"Querscroll {res['qs']}px")
            if res['nav'] > 0: issues.append(f"Kopfzeile ragt {res['nav']:.0f}px raus")
            if res['small'] and w < 900: issues.append('klein: ' + '; '.join(res['small'][:3]))
            if res['tap'] and w < 900: issues.append('tap: ' + '; '.join(res['tap'][:3]))
            if errs: issues.append('Konsole: ' + ' | '.join(errs[:2]))
            if issues: bad += 1; print(f'{w}x{h} {pg}: ' + ' · '.join(issues))
            page.close()
        ctx.close()
    b.close()
print('FERTIG', 'ohne Befund' if not bad else f'{bad} Befunde')
