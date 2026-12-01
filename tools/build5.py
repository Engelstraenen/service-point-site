#!/usr/bin/env python3
"""SERVICE POINT V5 „Klare Sicht“ – baut neu/index.html + Unterseiten aus Daten.
Storyboard konzepte/v5/SP5-3.png (bestätigt 30.11.2026). Bilder: neu/assets/img/<name>.webp (+ -m.webp)."""
import os, html, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'neu')
V = '8'  # Cache-Version
VV = json.load(open(os.path.join(OUT, 'assets/vid/versions.json'))) if os.path.exists(os.path.join(OUT, 'assets/vid/versions.json')) else {}
STAND = '30.11.2026'
GOOGLE = 'https://maps.google.com/?cid=6250888675735287782'
PE = 'https://www.provenexpert.com/de-de/service-point-dienstleistungen-gmbh/'
IG = 'https://www.instagram.com/servicepoint.ratingen/'
TEL = '+4921021485962'

def img(name, alt, cls='', sizes='100vw', eager=False, mob=True):
    s = f'assets/img/{name}.webp'
    ss = f' srcset="assets/img/{name}-m.webp 1400w, {s} 2560w" sizes="{sizes}"' if mob else ''
    ld = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{s}"{ss} alt="{html.escape(alt)}"{ld}>'

def stars(v, cls=''):
    return f'<span class="stars {cls}" aria-hidden="true">★★★★★<i data-w="{v/5*100:.0f}%">★★★★★</i></span>'

IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.2" fill="currentColor"/></svg>'

SERV = [  # slug, Titel, Kurztext, Kapitel-Anker
 ('buero', 'Büroreinigung', 'Abends oder früh, Schreibtisch bis Teeküche.', 'buero'),
 ('praxis', 'Praxisreinigung', 'Hygiene mit dem Vier-Farben-System.', 'praxis'),
 ('treppenhaus', 'Treppenhaus', 'Für Hausverwaltungen und Eigentümer.', 'treppe'),
 ('glas', 'Glas & Fassade', 'Reinwasser, Teleskopstange, Seilzugang.', 'glas'),
 ('hausmeister', 'Hausmeisterservice', 'Kontrollgänge, Kleinreparaturen, Technik.', 'haus'),
 ('winterdienst', 'Winterdienst', 'Räumen und streuen, bevor es losgeht.', 'aussen'),
 ('garten', 'Gartenpflege', 'Rasen, Hecken, Laub, Außenanlagen.', 'aussen'),
 ('sicherheit', 'Sicherheitsdienst', 'Kontrollgänge und Objektschutz.', 'haus'),
 ('fullservice', 'Gebäude-Fullservice', 'Alles in einem Vertrag.', 'leistungen'),
 ('sonderreinigung', 'Sonderreinigung', 'Teppich, Parkett, Wasserschaden.', 'leistungen'),
]

GORD = ['buero', 'praxis', 'glas', 'sicherheit', 'hausmeister', 'fullservice', 'sonderreinigung', 'treppenhaus', 'winterdienst', 'garten']
PORD = ['treppenhaus', 'hausmeister', 'winterdienst', 'garten', 'glas', 'fullservice', 'sonderreinigung', 'buero', 'praxis', 'sicherheit']
def oattr(slug):
    return f' data-og="{GORD.index(slug) + 1}" data-op="{PORD.index(slug) + 1}"'

def head(title, desc, preload=''):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#e6ebee">
<link rel="preload" href="assets/fonts/inter-tight-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="assets/css/sp.css?v={V}">
<link rel="icon" href="assets/img/logo-mark.svg" type="image/svg+xml">
</head>
'''

def nav(home=True):
    p = '' if home else 'index.html'
    links = [('#glas', 'Leistungen'), ('#team', 'Team'), ('#karriere', 'Karriere'), ('#angebot', 'Angebot'), ('#bewertungen', 'Bewertungen'), ('#kontakt', 'Kontakt')]
    lis = ''.join(f'<li><a href="{p}{h}">{t}</a></li>' for h, t in links)
    mlinks = ''.join(f'<a href="{p}{h}">{t}</a>' for h, t in links) + ''.join(f'<a href="{s}.html"{oattr(s)} style="font-size:20px;font-weight:550">{t}</a>' for s, t, _, _ in SERV)
    seg = '<div class="seg" role="group" aria-label="Kundenart"><button data-mode="gewerblich" aria-pressed="true">Gewerblich</button><button data-mode="privat" aria-pressed="false">Privat</button></div>'
    return f'''<header class="nav"><div class="wrap">
<a class="logo" href="{p or '#top'}" aria-label="Service Point Startseite"><img src="assets/img/logo-sp.svg" alt="Service Point Dienstleistungen GmbH" width="210" height="60"></a>
<ul>{lis}</ul>{seg}<a class="btn btn-or" href="{p}#angebot">Angebot anfragen</a>
<button class="burger" data-menu aria-label="Menü öffnen"><i></i><i></i><i></i></button>
</div></header>
<nav class="menu" aria-label="Menü"><button class="x" data-menu aria-label="Menü schließen">×</button>{seg}{mlinks}<a class="btn btn-or" href="tel:{TEL}" style="margin-top:14px;justify-content:center;font-size:18px;order:99">02102 1485962 anrufen</a></nav>
'''

def footer():
    serv = ''.join(f'<li{oattr(s)}><a href="{s}.html">{t}</a></li>' for s, t, _, _ in SERV)
    return f'''<footer class="foot" id="kontakt"><div class="wrap">
<div class="foot-grid">
 <div><span class="flogo"><img src="assets/img/logo-sp.svg" alt="Service Point Dienstleistungen GmbH" loading="lazy"></span>
  <p style="margin-top:16px">Service Point Dienstleistungen GmbH<br>Preußenstr. 27, 40883 Ratingen<br><a href="tel:{TEL}">02102 1485962</a> · <a href="tel:+491626083624">0162 6083624</a><br><a href="mailto:info@service-point-ratingen.de">info@service-point-ratingen.de</a></p></div>
 <div><h4>Leistungen</h4><ul class="f-serv">{serv}</ul></div>
 <div><h4>Bewertungen</h4>
  <a class="f-rv" href="{GOOGLE}" target="_blank" rel="noopener"><b>4,6</b>{stars(4.6)}<span>Google<br><small>11 Rezensionen · Stand {STAND}</small></span></a>
  <a class="f-rv" href="{PE}" target="_blank" rel="noopener"><b>4,60</b>{stars(4.6)}<span>ProvenExpert<br><small>11 Bewertungen · Stand {STAND}</small></span></a>
  <a class="f-rv" href="{GOOGLE}" target="_blank" rel="noopener"><small>Jetzt auf Google bewerten →</small></a>
 </div>
 <div><h4>Social</h4><a class="soc" href="{IG}" target="_blank" rel="noopener">{IG_SVG}<span>Instagram<br><small style="color:#9fb2c0">@servicepoint.ratingen</small></span></a>
  <h4 style="margin-top:22px">Zeiten</h4><p>Büro Mo–Fr ab 9 Uhr<br>Reinigung nach Vereinbarung, auch abends und früh</p></div>
</div>
<div class="legal"><span>© 2026 Service Point Dienstleistungen GmbH</span><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a><span>Entwurf · Inhalte und Leistungsversprechen mit dem Kunden abstimmen</span></div>
</div></footer>
<div class="toast" role="status" hidden></div>
'''

def bewerben_modal():
    chips = lambda n, opts: '<div class="chips">' + ''.join(f'<label><input type="radio" name="{n}" value="{o}"><span>{o}</span></label>' for o in opts) + '</div>'
    return f'''<dialog class="mod" id="bewerben" aria-label="Bewerbung in 60 Sekunden"><div class="in">
<button class="x" data-close aria-label="Schließen">×</button>
<p class="k">Bewerbung in 60 Sekunden · <span class="timer">60 s</span></p><h3>Kein Lebenslauf. Vier Fragen.</h3>
<div class="steps"><i></i><i></i><i></i><i></i></div>
<form>
<div class="q"><h4>Wo möchten Sie arbeiten?</h4>{chips('bereich', ['Büro & Praxis', 'Treppenhaus', 'Glas', 'Hausmeister', 'Winterdienst & Garten'])}</div>
<div class="q"><h4>Wie viele Stunden pro Woche?</h4>{chips('std', ['bis 10', '10–20', '20–30', 'Vollzeit'])}</div>
<div class="q"><h4>Führerschein Klasse B?</h4>{chips('fs', ['Ja', 'Nein'])}</div>
<div class="q"><h4>Wie erreichen wir Sie?</h4><div class="form"><input name="an" placeholder="Vor- und Nachname" autocomplete="name"><input name="at" type="tel" placeholder="Telefon" autocomplete="tel"><button class="btn btn-or" id="ap-send" style="justify-content:center">Absenden</button><p class="note">Öffnet Ihr E-Mail-Programm mit allen Angaben. Wir rufen zurück.</p></div></div>
</form></div></dialog>'''

def scripts():
    return f'<script src="assets/js/sp.js?v={V}" defer></script>\n</body>\n</html>\n'

def vid(name, poster, alt):
    q = VV.get(name, V)
    return (f'<video class="media" data-scrub data-d="assets/vid/{name}.mp4?v={q}" data-m="assets/vid/{name}-m.mp4?v={q}" '
            f'poster="assets/img/{poster}.webp" muted playsinline preload="none" aria-label="{html.escape(alt)}"></video>')

def cap(no, k, h2, p, facts=(), more=(), src='', cls=''):
    f = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in facts)
    m = ''.join(f'<a class="more" href="{u}">{t} →</a> ' for u, t in more)
    s = f'<small>{src}</small>' if src else ''
    return f'<span class="chap-no">{no}</span><div class="cap {cls}"><p class="k">{k}</p><h2>{h2}</h2><p>{p}</p>' + (f'<div class="facts">{f}</div>' if f else '') + s + m + '</div>'

# ---------------- Startseite ----------------
def index():
    pre = ('<link rel="preload" as="image" imagesrcset="assets/img/k1m.webp" media="(max-width: 760px)">\n'
           '<link rel="preload" as="image" imagesrcset="assets/img/k1.webp" media="(min-width: 761px)">\n')
    o = head('Service Point Ratingen · Gebäudereinigung, Glas, Hausmeister', 'Service Point Dienstleistungen GmbH, Ratingen: Büro-, Praxis- und Treppenhausreinigung, Glas- und Fassadenreinigung, Hausmeisterservice, Winterdienst, Gartenpflege und Sicherheitsdienst. Gewerblich und privat, seit 2018.', pre)
    o += '<body id="top">\n' + nav()
    o += '<main class="story">\n'
    # 0 HERO
    o += f'''<section class="pane" style="height:200svh" aria-label="Start"><div class="stage hero" data-dust="assets/img/staub.webp">
<picture><source media="(max-width: 760px)" srcset="assets/img/k1m.webp"><img src="assets/img/k1.webp" alt="Blick durch eine frisch gereinigte Bürofensterscheibe in ein helles Büro" fetchpriority="high"></picture>
<canvas aria-hidden="true"></canvas>
<svg class="squeegee" viewBox="0 0 200 60" aria-hidden="true"><rect x="4" y="34" width="192" height="12" rx="3" fill="#1f252b"/><rect x="2" y="24" width="196" height="14" rx="4" fill="#5b93b8"/><rect x="88" y="0" width="24" height="28" rx="6" fill="#2f6489"/></svg>
<span class="hint">Selbst wischen ↔</span>
<div class="copy"><div class="wrap"><p class="k" data-only="gewerblich">Gebäudereinigung für Firmen · Ratingen</p><p class="k" data-only="privat" hidden>Für Hausverwaltungen und Eigentümer · Ratingen</p>
<h1>Sauber sieht man.</h1>
<p class="lead" data-only="gewerblich">Büros, Praxen, Glasfassaden und Firmengebäude. Gereinigt, wenn alle weg sind, seit 2018 aus Ratingen.</p>
<p class="lead" data-only="privat" hidden>Treppenhäuser, Wohnanlagen und Außenanlagen. Feste Tage, festes Team, seit 2018 aus Ratingen.</p>
<div class="row"><a class="btn btn-or" href="#angebot">Angebot in 60 Sekunden</a><a class="btn btn-gl" href="#leistungen">Alle 10 Leistungen</a></div>
<div class="row hero-seg"><div class="seg" role="group" aria-label="Kundenart"><button data-mode="gewerblich" aria-pressed="true">Gewerblich</button><button data-mode="privat" aria-pressed="false">Privat</button></div></div></div></div>
</div></section>
'''
    # 1 GLAS – Film
    o += f'''<section class="pane" id="glas" style="height:330svh"><div class="stage">
{vid('f1-glas', 'k2', 'Industriekletterer reinigt eine Glasfassade am Seil')}<div class="scrub-bar"></div>
{cap('01 / 07', 'Glas & Fassade', 'Seil statt <span class="blue">Hebebühne.</span>', 'Wo keine Leiter hinkommt, arbeiten wir am Seil. Gereinigt wird mit Reinwasser: ohne Kalk, ohne Schlieren, ohne Nachpolieren.', [('2 Seile', 'Arbeits- und Sicherungsseil'), ('Reinwasser', 'trocknet streifenfrei')], [('glas.html', 'Glas & Fassade im Detail')])}
</div></section>
'''
    # 2 BÜRO – Film
    o += f'''<section class="pane" id="buero" style="height:330svh"><div class="stage">
{vid('f2-buero', 'k3', 'Reinigungskraft wischt abends Schreibtische im Büro')}<div class="scrub-bar"></div>
{cap('02 / 07', 'Büroreinigung', 'Wenn alle weg sind, <span class="blue">kommen wir.</span>', 'Schreibtische, Teeküche, Besprechungsräume, Müll getrennt. Am nächsten Morgen ist alles fertig, ohne dass jemand gestört wurde.', [('150 m²/h', 'Richtwert bei täglicher Reinigung'), ('110 m²/h', 'bei Reinigung jeden 2. Tag')], [('buero.html', 'Büroreinigung im Detail')], 'Richtwerte aus Zeitstudien: <a href="https://shop.forum-verlag.com/media/pdf/LP_1805_objektarten.pdf" target="_blank" rel="noopener">Forum Verlag</a>', 'r')}
</div></section>
'''
    # 3 PRAXIS – Vorher/Nachher mit Abzieher-Griff
    o += f'''<section class="pane" id="praxis" style="height:240svh"><div class="stage">
<div class="ba" data-drag>{img('k4b', 'Behandlungsraum vor der Reinigung', 'before')}{img('k4a', 'Behandlungsraum nach der Reinigung, desinfiziert', 'after')}
<span class="lab l">Vorher</span><span class="lab rr">Nachher</span>
<div class="handle"><span class="rub"></span><button class="grip" aria-label="Abzieher ziehen: Vorher und Nachher vergleichen">⟷</button></div></div>
{cap('03 / 07', 'Praxisreinigung', 'Hygiene, die man <span class="blue">nicht sieht.</span>', 'Ziehen Sie den Abzieher. Wir arbeiten mit dem Vier-Farben-System: Kein Tuch aus dem Sanitärbereich berührt je eine Liege oder einen Tresen.', [('4 Farben', 'Rot · Gelb · Blau · Grün'), ('täglich', 'Flächen mit Hand- und Hautkontakt')], [('praxis.html', 'Praxisreinigung im Detail')], '', 'top')}
</div></section>
'''
    # 4 TREPPENHAUS – Film
    o += f'''<section class="pane" id="treppe" style="height:330svh"><div class="stage">
{vid('f3-treppe', 'k5', 'Reinigungskraft wischt das Treppenhaus einer Wohnanlage')}<div class="scrub-bar"></div>
{cap('04 / 07', 'Treppenhaus', 'Der erste Eindruck ist das <span class="blue">Treppenhaus.</span>', 'Für Hausverwaltungen und Eigentümer: feste Tage, festes Team. Stufen, Handläufe, Briefkästen, Glas der Haustür.', [('§ 2 Nr. 9', 'BetrKV: als Betriebskosten umlagefähig')], [('treppenhaus.html', 'Treppenhausreinigung im Detail')], 'Betriebskostenverordnung: <a href="https://www.gesetze-im-internet.de/betrkv/__2.html" target="_blank" rel="noopener">§ 2 BetrKV</a>')}
</div></section>
'''
    # 5 AUSSEN – Winter-Film, Sommer wischt sich drüber
    o += f'''<section class="pane" id="aussen" style="height:330svh"><div class="stage">
{vid('f4-winter', 'k6w', 'Winterdienst räumt und streut die Wege einer Wohnanlage')}
<div class="ba" data-scrollwipe style="--x:100%"><span class="after" style="position:absolute;inset:0;clip-path:inset(0 0 0 var(--x))">{img('k6s', 'Dieselbe Wohnanlage im Sommer, Rasen wird gemäht')}</span></div>
<div class="scrub-bar"></div>
{cap('05 / 07', 'Winterdienst & Gartenpflege', 'Winter wie Sommer: <span class="blue">Die Wege sind frei.</span>', 'Räumen und streuen, bevor die Ersten aus dem Haus gehen. Im Sommer Rasen, Hecken und Laub. Ein Vertrag für das ganze Jahr.', [('vor 7 Uhr', 'Wege geräumt und gestreut'), ('ganzjährig', 'Außenanlagen aus einer Hand')], [('winterdienst.html', 'Winterdienst'), ('garten.html', 'Gartenpflege')], '', 'r')}
</div></section>
'''
    # 6 HAUSMEISTER & SICHERHEIT
    lg = ''.join(f'<li>{t}</li>' for t in ['Kontrollgänge im Objekt', 'Leuchtmittel und Kleinreparaturen', 'Haustechnik-Checks', 'Schließdienst morgens und abends', 'Objektschutz nach § 34a GewO', 'Handwerker koordinieren'])
    lp = ''.join(f'<li>{t}</li>' for t in ['Mülltonnen raus und rein', 'Treppenhaus und Keller kontrollieren', 'Zählerstände ablesen', 'Kleinreparaturen', 'Spielplatz- und Außenkontrolle', 'Ansprechpartner für Mieter'])
    o += f'''<section class="pane" id="haus" style="height:240svh"><div class="stage">
<div class="media">{img('k7', 'Hausmeister wechselt eine Deckenleuchte, draußen kontrolliert der Sicherheitsdienst')}</div>
<span class="chap-no">06 / 07</span><div class="cap"><p class="k">Hausmeister & Sicherheit</p><h2>Einer, der sich <span class="blue">kümmert.</span></h2>
<p data-only="gewerblich">Für Firmengebäude und Gewerbeparks: Technik, Zutritt und Sicherheit in einer Hand.</p>
<p data-only="privat" hidden>Für Wohnanlagen und Hausverwaltungen: alles, was ein Mehrfamilienhaus jede Woche braucht.</p>
<ul class="tasks" data-only="gewerblich">{lg}</ul><ul class="tasks" data-only="privat" hidden>{lp}</ul>
<div class="seg" role="group" aria-label="Kundenart" style="margin-top:12px"><button data-mode="gewerblich" aria-pressed="true">Gewerblich</button><button data-mode="privat" aria-pressed="false">Privat</button></div><br>
<a class="more" href="hausmeister.html">Hausmeisterservice →</a> <a class="more" href="sicherheit.html">Sicherheitsdienst →</a></div>
</div></section>
'''
    # 7 TEAM & KARRIERE im Glas
    team = [('team-tayyar', 'Tayyar Celik', 'Geschäftsführer'), ('team-cennet', 'Cennet Cabuk', 'Kaufmännische Leitung'), ('team-ismail', 'Ismail Cabuk', 'Hausmeister'), ('team-ilker', 'Ilker Sahin', 'Objektleitung')]
    tm = ''.join(f'<figure class="tm">{img(a, b, mob=False)}<figcaption><b>{b}</b><span>{c}</span></figcaption></figure>' for a, b, c in team)
    o += f'''<section class="pane" id="team" style="height:240svh"><div class="stage">
<div class="media">{img('k8', 'Frisch gereinigte Glaswand in einem hellen Foyer')}</div>
<span class="chap-no">07 / 07</span>
<div class="team-stage"><div class="wrap" style="margin-bottom:18px"><p class="k">Familienbetrieb seit 2018</p><h2 class="h2" style="font-size:clamp(30px,4vw,58px)">Vier Namen. <span class="blue">Ein Ansprechpartner.</span></h2></div>
<div class="team-row">{tm}</div>
<div class="kin" id="karriere"><span>Feste Teams.</span><span>Faire Bezahlung.</span><span>Bewerbung in 60 Sekunden.</span></div>
<div class="team-cta"><button class="btn btn-or" data-apply>Jetzt in 60 Sekunden bewerben</button><a class="btn btn-gl" href="tel:{TEL}">Lieber anrufen</a></div>
</div></div></section>
'''
    o += '</main>\n'
    # LEISTUNGEN
    tiles = ''.join(f'<a class="tile" href="{s}.html"{oattr(s)}><span class="n">{i+1:02d}</span><span class="go">→</span><h3>{t}</h3><p>{d}</p></a>' for i, (s, t, d, _) in enumerate(SERV))
    o += f'''<section class="sec" id="leistungen"><div class="wrap">
<p class="k rv">Alles aus einer Hand</p><h2 class="h2 rv">Zehn Leistungen. <span class="blue">Eine Scheibe nach der anderen.</span></h2>
<p class="lead rv" style="margin-top:14px"><span data-only="gewerblich">Für Firmen vorne: Büro, Praxis, Glas und Sicherheit.</span><span data-only="privat" hidden>Für Wohnanlagen vorne: Treppenhaus, Hausmeister, Winterdienst und Garten.</span> Fahren Sie mit der Maus über die Scheiben. Jede Leistung hat eine eigene Seite mit Ablauf, Zahlen und Antworten.</p>
<div class="grid10">{tiles}</div>
<div class="row rv" style="margin-top:26px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-or" href="#angebot">Angebot in 60 Sekunden</a><a class="btn btn-gl" href="https://service-point-ratingen.de/" target="_blank" rel="noopener" style="display:none">alt</a></div>
<div class="sp-counts rv" style="display:flex;gap:40px;flex-wrap:wrap;margin-top:50px">
 <div><b class="bign" data-count="100">0</b><b class="bign">+</b><p class="note">Gebäude in langfristiger Zusammenarbeit</p></div>
 <div><b class="bign" data-count="450">0</b><b class="bign">+</b><p class="note">abgeschlossene Aufträge</p></div>
 <div><b class="bign">2018</b><p class="note">gegründet in Ratingen</p></div>
</div></div></section>
'''
    # ZAHLEN
    o += f'''<section class="sec paper" id="zahlen"><div class="wrap">
<p class="k rv">Zahlen aus der Branche</p><h2 class="h2 rv">Was hinter <span class="blue">sauber</span> steckt.</h2>
<div class="facts3">
<figure class="fact"><h3>Wer öfter reinigt, reinigt schneller.</h3><div class="bars"><div class="bar"><span>täglich</span><div class="tr"><div class="fl" style="--w:100%">150 m²/h</div></div></div><div class="bar b2"><span>jeden 2. Tag</span><div class="tr"><div class="fl" style="--w:73%">110 m²/h</div></div></div></div><p>Je weniger Schmutz sich festsetzt, desto mehr Fläche schafft eine Fachkraft pro Stunde. Unser Rechner nutzt genau diese Richtwerte.</p><small>Zeitstudien Büroreinigung (u. a. FIGR, RAL): <a href="https://shop.forum-verlag.com/media/pdf/LP_1805_objektarten.pdf" target="_blank" rel="noopener">Forum Verlag</a></small></figure>
<figure class="fact"><h3>Ein Drittel Papierkram.</h3><div class="donut"><svg viewBox="0 0 160 160" width="160" height="160"><circle class="bgc" cx="80" cy="80" r="64"/><circle class="fg" cx="80" cy="80" r="64" data-v=".333"/></svg><b>⅓</b></div><p>So viel Arbeitszeit geht in den Firmenzentralen der Branche für Bürokratie drauf. Bei uns läuft das Protokoll digital, Sie bekommen es aufs Handy.</p><small>BIV-Herbstumfrage 2025: <a href="https://www.deutsche-handwerks-zeitung.de/?p=370116" target="_blank" rel="noopener">Deutsche Handwerks Zeitung</a></small></figure>
<figure class="fact"><h3>Deutschlands größtes Handwerk.</h3><p class="bign" data-count="1005213">0</p><p>Beschäftigungsverhältnisse in der Gebäudereinigung (2024). Ein sicherer Beruf, auch für Quereinsteiger: <button class="more" data-apply style="display:inline;min-height:0">Jetzt bewerben →</button></p><small>Bundesinnungsverband des Gebäudereiniger-Handwerks, PM 09.07.2026: <a href="https://www.die-gebaeudedienstleister.de/wp-content/uploads/2026/07/260709_PM_Neue-Beschaeftigungsstatistik.pdf" target="_blank" rel="noopener">die-gebaeudedienstleister.de</a></small></figure>
</div></div></section>
'''
    # ANGEBOT
    arts = [('buero', 'Büro', 'g'), ('praxis', 'Praxis', 'g'), ('treppe', 'Treppenhaus', ''), ('glas', 'Glas', '')]
    ch = ''.join(f'<label{" data-only=\"gewerblich\"" if w else ""}><input type="radio" name="art" value="{v}" data-l="{l}"{" checked" if i == 0 else ""}><span>{l}</span></label>' for i, (v, l, w) in enumerate(arts))
    o += f'''<section class="sec" id="angebot"><div class="wrap">
<p class="k rv">Angebot in 60 Sekunden</p><h2 class="h2 rv">Fläche rein. <span class="blue">Stunden raus.</span></h2>
<p class="lead rv" style="margin-top:14px"><span data-only="gewerblich">Kein Telefon-Pingpong: Sie sehen sofort, mit wie vielen Stunden wir rechnen. Danach kommen wir zur Begehung, meist innerhalb von 48 Stunden.</span><span data-only="privat" hidden>Für Hausverwaltungen und Eigentümer: Sie sehen sofort die Stunden pro Monat. Treppenhausreinigung ist als Betriebskosten auf die Mieter umlagefähig.</span></p>
<div class="calc"><form class="card" id="calc" onsubmit="return false">
<span class="fl-lab">Was soll gereinigt werden?</span><div class="chips">{ch}</div>
<label class="fl-lab" for="m2">Fläche: <span class="val" id="m2v">400</span> m²</label><input type="range" id="m2" name="m2" min="50" max="5000" step="50" value="400">
<label class="fl-lab" for="x">Wie oft pro Woche: <span class="val" id="xv">5</span>×</label><input type="range" id="x" name="x" min="1" max="6" step="1" value="5">
<label class="fl-lab" for="fe" data-only="gewerblich">Betriebsferien / Pausen: <span class="val" id="fev">3</span> Wochen im Jahr</label><input type="range" id="fe" name="fe" min="0" max="8" step="1" value="3" data-only="gewerblich">
<input type="hidden" id="sum">
</form>
<div class="card out"><p class="k">Ihr Richtwert</p><div><span class="big" id="h">0</span><p class="unit" id="einheit">Reinigungsstunden pro Monat</p></div>
<div class="rows"><div><span>Grundlage</span><b id="rw"></b></div><div><span>Einsätze</span><b id="n"></b></div><div data-only="gewerblich"><span>Nachweis</span><b>digitales Protokoll je Einsatz</b></div><div data-only="privat" hidden><span>Abrechnung</span><b>umlagefähig, § 2 Nr. 9 BetrKV</b></div></div>
<div class="form"><input id="nm" placeholder="Name" autocomplete="name"><input id="tel" type="tel" placeholder="Telefon" autocomplete="tel"><textarea id="msg" placeholder="Adresse des Objekts, Wunschtermin für die Begehung" data-ph-g="Adresse des Objekts, Wunschtermin für die Begehung" data-ph-p="Adresse der Wohnanlage, Anzahl Wohneinheiten, Wunschtermin"></textarea>
<button class="btn btn-or" id="send" style="justify-content:center">Begehung anfragen</button><p class="note">Öffnet Ihr E-Mail-Programm mit allen Angaben. Richtwert, kein verbindliches Angebot. Oder direkt: <a href="tel:{TEL}">02102 1485962</a></p></div></div>
</div></div></section>
'''
    # BEWERTUNGEN – ganz unten
    ex = ['„Die Glasfront sieht seit dem Wechsel aus wie neu, und es wird jeden Morgen kurz gemeldet, was erledigt ist.“', '„Ein fester Ansprechpartner für Reinigung und Hausmeister, das spart uns als Hausverwaltung viele Telefonate.“', '„Im Winter waren die Wege immer vor sieben frei, auch am Wochenende.“']
    exh = ''.join(f'<div><em>Beispiel · noch keine echte Bewertung</em>{t}</div>' for t in ex)
    tick = f'<b>Google 4,6 ★</b><span>11 Rezensionen</span><b>ProvenExpert 4,60 / 5</b><span>„Sehr gut“ · 11 Bewertungen</span><b>Häufig genannt</b><span>gute Leistung · immer erreichbar · kurzfristig bei Notfällen</span><span>Stand {STAND}</span>'
    o += f'''<section class="sec paper reviews" id="bewertungen"><div class="wrap">
<p class="k rv">Bewertungen</p><h2 class="h2 rv">Was Kunden <span class="blue">sagen.</span></h2>
<div class="rv-grid">
<a class="rv-card" href="{GOOGLE}" target="_blank" rel="noopener"><span class="score" data-count="4.6" data-dec="1">0</span><div><span class="src">Google</span><br>{stars(4.6)}<p>11 Rezensionen · Stand {STAND} · Profil öffnen →</p></div></a>
<a class="rv-card" href="{PE}" target="_blank" rel="noopener"><span class="score" data-count="4.6" data-dec="2">0</span><div><span class="src">ProvenExpert</span><br>{stars(4.6)}<p>11 Bewertungen · „Sehr gut“ · Stand {STAND} →</p></div></a>
</div>
<div class="ticker" aria-hidden="true"><div>{tick}{tick}</div></div>
<div class="ex">{exh}</div>
</div></section>
'''
    o += footer() + bewerben_modal() + scripts()
    open(os.path.join(OUT, 'index.html'), 'w').write(o)

# ---------------- Unterseiten ----------------
SUB = {
 'buero': dict(t='Büroreinigung', h='Wenn alle weg sind, <span class="blue">kommen wir.</span>', lead='Unterhaltsreinigung für Büros und Verwaltungen in Ratingen und Umgebung: abends, früh morgens oder am Wochenende.', imgs=[('buero1', 'Reinigungskraft wischt den Konferenztisch'), ('buero2', 'Getrennte Abfälle werden in den Reinigungswagen geleert')],
   steps=[('Begehung', 'Wir sehen uns Räume, Bodenbeläge und Zeiten vor Ort an.'), ('Leistungsverzeichnis', 'Was wird wie oft gereinigt? Raum für Raum, schriftlich.'), ('Festes Team', 'Dieselben Leute in Ihrem Gebäude, mit Schlüsselregelung.'), ('Protokoll', 'Jede Reinigung digital abgehakt, Auffälligkeiten mit Foto.')],
   kpis=[('150 m²/h', 'Richtwert tägliche Büroreinigung', 'Forum Verlag, Zeitstudien'), ('110 m²/h', 'Richtwert bei Reinigung jeden 2. Tag', 'Forum Verlag, Zeitstudien'), ('4 Farben', 'Tücher getrennt nach Bereichen', 'Branchenstandard')],
   text='Schreibtische, Telefone, Türklinken und Lichtschalter, Teeküche und Spülmaschine, Sanitärräume, Böden je nach Belag, Papierkörbe und Mülltrennung. Wie oft was gereinigt wird, legen wir gemeinsam fest: Flächen mit viel Kontakt öfter, Archive seltener. So zahlen Sie nur, was Ihr Büro wirklich braucht.',
   faq=[('Wann wird gereinigt?', 'Wann es Ihnen passt: abends nach Feierabend, früh vor Arbeitsbeginn oder am Wochenende.'), ('Bekomme ich immer dieselben Leute?', 'Ja, feste Teams sind uns wichtig. Bei Urlaub oder Krankheit übernimmt eine eingearbeitete Vertretung.'), ('Was kostet die Büroreinigung?', 'Das hängt von Fläche, Belag und Intervall ab. Der Rechner auf der Startseite zeigt sofort einen Richtwert in Stunden.')]),
 'praxis': dict(t='Praxisreinigung', h='Hygiene, die man <span class="blue">nicht sieht.</span>', lead='Reinigung für Arzt-, Zahnarzt- und Therapiepraxen: gründlich, diskret und nach festem Hygieneplan.', imgs=[('praxis1', 'Reinigungskraft wischt die Armlehnen im Wartezimmer'), ('praxis2', 'Farbcodierte Mikrofasertücher auf dem Reinigungswagen')],
   steps=[('Hygieneplan', 'Wir richten uns nach dem Hygieneplan Ihrer Praxis und stimmen Mittel und Intervalle ab.'), ('Vier-Farben-System', 'Rot für WC und Urinal, Gelb für Waschbecken und Fliesen, Blau für Mobiliar, Grün für Küche.'), ('Kontaktflächen', 'Türklinken, Tresen, Armlehnen, Liegen: täglich.'), ('Nachweis', 'Jede Reinigung dokumentiert, auf Wunsch zur Vorlage bei Begehungen.')],
   kpis=[('4 Farben', 'getrennte Tücher, kein Verschleppen', 'Branchenstandard Vier-Farben-System'), ('täglich', 'Flächen mit Hand- und Hautkontakt', 'nach Hygieneplan'), ('außerhalb', 'der Sprechzeiten, ohne Störung', 'nach Absprache')],
   text='In einer Praxis zählt, was man nicht sieht. Darum arbeiten wir mit getrennten Tüchern pro Bereich, wechseln Wischbezüge nach jedem Raum und desinfizieren nach dem Plan Ihrer Praxis. Behandlungsräume, Wartezimmer, Empfang und Sanitärräume werden in fester Reihenfolge gereinigt: von sauber nach unrein.',
   faq=[('Arbeiten Sie nach unserem Hygieneplan?', 'Ja. Wir übernehmen Ihre Vorgaben zu Mitteln, Einwirkzeiten und Intervallen.'), ('Wann reinigen Sie?', 'Außerhalb der Sprechzeiten, abends oder früh morgens.'), ('Können Sie die Reinigung nachweisen?', 'Ja, jede Reinigung wird dokumentiert.')]),
 'treppenhaus': dict(t='Treppenhausreinigung', h='Der erste Eindruck ist das <span class="blue">Treppenhaus.</span>', lead='Für Hausverwaltungen, Eigentümergemeinschaften und Vermieter: feste Tage, festes Team, saubere Treppenhäuser.', imgs=[('treppe1', 'Reinigungskraft wischt den Handlauf im Treppenhaus'), ('treppe2', 'Flachmopp auf frisch gewischten Steinstufen')],
   steps=[('Plan', 'Feste Reinigungstage, im Treppenhaus ausgehängt.'), ('Stufen und Podeste', 'Nass gewischt, je nach Belag mit dem passenden Mittel.'), ('Handläufe, Briefkästen, Klingeln', 'Alles, was täglich angefasst wird.'), ('Haustür und Glas', 'Innen- und Außenseite der Eingangstür.')],
   kpis=[('§ 2 Nr. 9', 'BetrKV: Kosten als Betriebskosten umlagefähig', 'gesetze-im-internet.de'), ('1 Plan', 'für alle Mieter sichtbar', 'Aushang'), ('fest', 'dieselben Reinigungstage jede Woche', 'nach Vertrag')],
   text='Ein sauberes Treppenhaus sorgt für weniger Streit in der Hausgemeinschaft und für einen guten ersten Eindruck bei Besuchern und Interessenten. Die Kosten der Hausreinigung dürfen nach der Betriebskostenverordnung auf die Mieter umgelegt werden, wenn das im Mietvertrag vereinbart ist.',
   faq=[('Kann ich die Kosten umlegen?', 'Die Kosten der Gebäudereinigung zählen nach § 2 Nr. 9 BetrKV zu den Betriebskosten, sofern der Mietvertrag das vorsieht.'), ('Wie oft wird gereinigt?', 'Meist wöchentlich oder 14-tägig, je nach Größe und Nutzung des Hauses.'), ('Übernehmen Sie auch Keller und Dachboden?', 'Ja, auf Wunsch in festen Abständen.')]),
 'glas': dict(t='Glas- und Fassadenreinigung', h='Seil statt <span class="blue">Hebebühne.</span>', lead='Fenster, Glasfassaden, Wintergärten und Lichtbänder: mit Teleskopstange, Hubarbeitsbühne oder am Seil.', imgs=[('glas1', 'Fensterreinigung mit wasserführender Teleskopstange'), ('glas2', 'Abzieher zieht einen klaren Streifen über die Scheibe')],
   steps=[('Besichtigung', 'Höhe, Zugang und Glasart bestimmen das Verfahren.'), ('Verfahren wählen', 'Teleskopstange mit Reinwasser, Leiter, Hubarbeitsbühne oder Seilzugang.'), ('Rahmen und Falze', 'Nicht nur das Glas: Rahmen, Falze und Fensterbänke gehören dazu.'), ('Kontrolle', 'Gegenlicht-Check vor der Abnahme.')],
   kpis=[('2 Seile', 'Arbeits- und Sicherungsseil beim Seilzugang', 'Sicherheitsstandard'), ('Reinwasser', 'entmineralisiert, trocknet streifenfrei', 'Osmose-Verfahren'), ('bis 20 m', 'mit der Teleskopstange vom Boden aus', 'je nach Gebäude')],
   text='Mit entmineralisiertem Reinwasser bleibt kein Kalk auf dem Glas zurück, nachpolieren ist nicht nötig. Für hohe Glasfassaden ohne Platz für eine Hebebühne arbeiten wir am Seil, gesichert mit Arbeits- und Sicherungsseil.',
   faq=[('Wie oft sollten Fenster gereinigt werden?', 'Büros meist zwei- bis viermal im Jahr, Eingänge und Schaufenster öfter.'), ('Reinigen Sie auch Rahmen?', 'Ja, Rahmen, Falze und Fensterbänke gehören bei uns dazu.'), ('Brauchen Sie Strom und Wasser?', 'Für Reinwasser-Anlagen genügt ein Wasseranschluss, den Rest bringen wir mit.')]),
 'hausmeister': dict(t='Hausmeisterservice', h='Einer, der sich <span class="blue">kümmert.</span>', lead='Für Wohnanlagen, Hausverwaltungen und Firmengebäude: Kontrolle, Kleinreparaturen und Haustechnik aus einer Hand.', imgs=[('haus1', 'Hausmeister stellt den Türschließer der Haustür ein'), ('haus2', 'Hausmeister prüft den Druck der Heizungsanlage')],
   steps=[('Objektaufnahme', 'Wir lernen Ihr Gebäude kennen: Technik, Schlüssel, Ansprechpartner.'), ('Kontrollgänge', 'Regelmäßig nach festem Plan, innen und außen.'), ('Kleinreparaturen', 'Leuchtmittel, Türschließer, Schlösser, kleine Schäden.'), ('Koordination', 'Handwerker bestellen, begleiten, abnehmen.')],
   kpis=[('§ 2 Nr. 14', 'BetrKV: Hauswartkosten umlagefähig', 'gesetze-im-internet.de'), ('Privat', 'Wohnanlagen und Hausverwaltungen', ''), ('Gewerblich', 'Firmengebäude und Gewerbeparks', '')],
   text='Ein Hausmeister ist der Mensch vor Ort. Er bemerkt den tropfenden Wasserhahn, bevor ein Schaden entsteht, und ist der Ansprechpartner für Mieter, Mitarbeiter und Handwerker. Bei uns ist das Ismail Cabuk mit seinem Team.',
   faq=[('Was gehört zum Hausmeisterservice?', 'Kontrollgänge, Kleinreparaturen, Haustechnik-Checks, Mülltonnenservice und die Koordination von Handwerkern. Bau und Sanierung sind keine Hausmeisteraufgaben, die koordinieren wir mit Fachbetrieben.'), ('Sind die Kosten umlagefähig?', 'Hauswartkosten zählen nach § 2 Nr. 14 BetrKV zu den Betriebskosten, soweit der Hauswart keine Verwaltungs- oder Reparaturarbeiten übernimmt.'), ('Für welche Gebäude?', 'Für Mehrfamilienhäuser, Wohnanlagen und Firmengebäude.')]),
 'winterdienst': dict(t='Winterdienst', h='Die Wege sind frei, <span class="blue">bevor es losgeht.</span>', lead='Räumen und streuen für Wohnanlagen, Firmengelände und Parkplätze in Ratingen und Umgebung.', imgs=[('winter1', 'Winterdienst räumt den Gehweg vor einem Bürogebäude'), ('winter2', 'Streuwagen streut den frisch geräumten Weg')],
   steps=[('Flächenplan', 'Welche Wege, Eingänge, Parkplätze? Wir zeichnen es gemeinsam ein.'), ('Bereitschaft', 'Wetterlage im Blick, Einsatz ab den frühen Morgenstunden.'), ('Räumen und streuen', 'So oft wie nötig, auch bei anhaltendem Schneefall.'), ('Dokumentation', 'Jeder Einsatz mit Uhrzeit festgehalten.')],
   kpis=[('§ 823 BGB', 'Verkehrssicherungspflicht des Eigentümers', 'Haftung bei Glätteunfällen'), ('Satzung', 'Zeiten regelt die Stadt Ratingen', 'Straßenreinigungssatzung'), ('§ 2 Nr. 8', 'BetrKV: Schneebeseitigung umlagefähig', 'gesetze-im-internet.de')],
   text='Wer Wege auf seinem Grundstück nicht räumt und streut, haftet, wenn jemand stürzt. Mit einem Winterdienst-Vertrag geht diese Aufgabe in Profi-Hände, und jeder Einsatz ist dokumentiert. Welche Zeiten gelten, legt die Straßenreinigungssatzung der Stadt fest.',
   faq=[('Ab wann räumen Sie?', 'Rechtzeitig vor den in der Satzung genannten Zeiten, an Werktagen in der Regel vor 7 Uhr.'), ('Was ist mit Wochenenden und Feiertagen?', 'Auch dann, Winterdienst kennt keinen Feierabend.'), ('Wird jeder Einsatz dokumentiert?', 'Ja, mit Datum und Uhrzeit. Das hilft im Haftungsfall.')]),
 'garten': dict(t='Gartenpflege', h='Außenanlagen, <span class="blue">die gepflegt aussehen.</span>', lead='Rasen, Hecken, Beete, Laub und Wege für Wohnanlagen und Firmengelände.', imgs=[('garten1', 'Gärtner schneidet die Hecke im Innenhof'), ('garten2', 'Laub wird im Herbst mit dem Akku-Laubbläser gesammelt')],
   steps=[('Pflegeplan', 'Was wann gemacht wird, von März bis November.'), ('Rasen und Hecken', 'Mähen, Kanten, Formschnitt zu den erlaubten Zeiten.'), ('Laub', 'Im Herbst regelmäßig, damit Wege sicher bleiben.'), ('Entsorgung', 'Grünschnitt nehmen wir mit.')],
   kpis=[('§ 2 Nr. 10', 'BetrKV: Gartenpflege umlagefähig', 'gesetze-im-internet.de'), ('1. März', 'bis 30. September: kein radikaler Heckenschnitt', '§ 39 BNatSchG'), ('Akku', 'leise Geräte für Wohnanlagen', '')],
   text='Gepflegte Außenanlagen sind die Visitenkarte einer Wohnanlage oder eines Firmensitzes. Starke Rückschnitte von Hecken sind laut Bundesnaturschutzgesetz vom 1. März bis 30. September verboten, schonende Form- und Pflegeschnitte sind erlaubt. Wir planen das Jahr entsprechend.',
   faq=[('Wann schneiden Sie Hecken?', 'Pflegeschnitte während der Saison, starke Rückschnitte nur von Oktober bis Februar.'), ('Nehmen Sie den Grünschnitt mit?', 'Ja.'), ('Lässt sich Gartenpflege mit Winterdienst kombinieren?', 'Ja, als Jahresvertrag für die Außenanlagen.')]),
 'sicherheit': dict(t='Sicherheitsdienst', h='Abends schaut <span class="blue">jemand nach.</span>', lead='Kontrollgänge, Schließdienst und Objektschutz für Firmengelände und Wohnanlagen.', imgs=[('sicher1', 'Sicherheitsdienst kontrolliert nachts eine Seitentür'), ('sicher2', 'Empfang mit Besucherkontrolle im Foyer')],
   steps=[('Sicherheitsanalyse', 'Zugänge, Beleuchtung, Schwachstellen: wir sehen uns alles an.'), ('Streifenplan', 'Kontrollgänge zu wechselnden Zeiten.'), ('Schließdienst', 'Öffnen und Schließen nach festem Plan.'), ('Bericht', 'Jeder Rundgang wird dokumentiert.')],
   kpis=[('§ 34a', 'GewO: Erlaubnis und Sachkunde für Bewachung', 'gesetze-im-internet.de'), ('wechselnd', 'Kontrollzeiten, nicht vorhersehbar', ''), ('dokumentiert', 'jeder Rundgang', '')],
   text='Bewachung ist in Deutschland erlaubnispflichtig: Unternehmen und Mitarbeitende brauchen nach § 34a Gewerbeordnung eine Erlaubnis beziehungsweise eine Unterrichtung oder Sachkundeprüfung. Kombiniert mit Hausmeister und Reinigung kennt das Team Ihr Gebäude ohnehin am besten.',
   faq=[('Was umfasst der Sicherheitsdienst?', 'Kontrollgänge, Schließdienst, Objektschutz und auf Wunsch Empfangsdienst.'), ('Zu welchen Zeiten?', 'Abends, nachts und am Wochenende, nach Absprache.'), ('Gibt es Berichte?', 'Ja, jeder Rundgang wird dokumentiert.')]),
 'fullservice': dict(t='Gebäude-Fullservice', h='Ein Vertrag. <span class="blue">Ein Anruf.</span>', lead='Reinigung, Glas, Hausmeister, Winterdienst, Garten und Sicherheit gebündelt: abgestimmt auf Ihr Gebäude.', imgs=[('full1', 'Objektbegehung mit der Hausverwaltung'), ('full2', 'Luftbild einer Wohn- und Gewerbeanlage')],
   steps=[('Begehung', 'Wir gehen das ganze Gebäude durch, vom Keller bis zum Dach.'), ('Paket schnüren', 'Nur die Leistungen, die Ihr Gebäude wirklich braucht.'), ('Ein Ansprechpartner', 'Ilker Sahin aus der Objektleitung koordiniert alles.'), ('Jahresplan', 'Reinigung, Glas, Garten, Winter: alles in einem Kalender.')],
   kpis=[('10', 'Leistungen aus einer Hand', ''), ('1', 'Ansprechpartner für alles', ''), ('100+', 'Gebäude in langfristiger Zusammenarbeit', 'Service Point')],
   text='Viele Dienstleister bedeuten viele Rechnungen, viele Telefonnummern und Lücken dazwischen. Im Fullservice übernimmt Service Point alles rund ums Gebäude und stimmt die Leistungen aufeinander ab: Wenn der Hausmeister einen Schaden sieht, weiß es das Reinigungsteam schon.',
   faq=[('Kann ich später Leistungen dazunehmen?', 'Ja, das Paket wächst mit.'), ('Für wen lohnt sich der Fullservice?', 'Für Hausverwaltungen, Eigentümergemeinschaften und Firmen mit eigenem Gebäude.'), ('Wer ist mein Ansprechpartner?', 'Ein fester Ansprechpartner aus der Objektleitung.')]),
 'sonderreinigung': dict(t='Sonderreinigung', h='Wenn normal <span class="blue">nicht reicht.</span>', lead='Teppichreinigung, Parkettaufbereitung, Wasserschaden-Trocknung und Grundreinigungen.', imgs=[('sonder1', 'Teppichreinigung mit Sprühextraktion im Büroflur'), ('sonder2', 'Parkettaufbereitung mit der Einscheibenmaschine'), ('sonder3', 'Bautrockner nach einem Wasserschaden')],
   steps=[('Teppich', 'Sprühextraktion entfernt Schmutz aus der Tiefe der Fasern.'), ('Parkett', 'Schleifen, Einpflegen, Versiegeln: der Boden sieht wieder aus wie neu.'), ('Wasserschaden', 'Feuchte messen, Trockner aufstellen, kontrollieren, bis alles trocken ist.'), ('Grundreinigung', 'Nach Umbau, Auszug oder vor der Übergabe.')],
   kpis=[('Tiefenreinigung', 'statt nur saugen', 'Sprühextraktion'), ('Feuchtemessung', 'vor, während und nach der Trocknung', ''), ('einmalig', 'oder als fester Termin im Jahr', '')],
   text='Manche Aufgaben stehen nicht jede Woche an, sind dann aber dringend: Teppiche nach dem Winter, Parkett nach Jahren der Nutzung, Böden und Wände nach einem Wasserschaden. Dafür haben wir die Maschinen und die Erfahrung.',
   faq=[('Wie lange dauert eine Trocknung?', 'Das hängt von Bauteil und Wassermenge ab. Wir messen regelmäßig und sagen Ihnen, wann es trocken ist.'), ('Kann der Teppich danach gleich betreten werden?', 'Nach Sprühextraktion sollte er einige Stunden trocknen.'), ('Machen Sie auch Grundreinigungen nach Umbau?', 'Ja, auch Bauendreinigungen.')]),
}

def sub(slug):
    d = SUB[slug]; i = [s for s, _, _, _ in SERV].index(slug)
    anchor = SERV[i][3]
    prev_, next_ = SERV[i - 1], SERV[(i + 1) % len(SERV)]
    pre = f'<link rel="preload" as="image" imagesrcset="assets/img/{d["imgs"][0][0]}-m.webp 1400w, assets/img/{d["imgs"][0][0]}.webp 2560w" imagesizes="100vw">\n'
    o = head(f'{d["t"]} in Ratingen · Service Point', f'{d["t"]} von Service Point Dienstleistungen GmbH, Ratingen. {d["lead"]}', pre)
    o += '<body class="subp">\n' + nav(False) + '<main>\n'
    o += f'<section class="sub-hero">{img(d["imgs"][0][0], d["imgs"][0][1], eager=True)}<div class="cap"><p class="k"><a href="index.html#{anchor}" style="text-decoration:none">← zurück zur Geschichte</a> · {d["t"]}</p><h1>{d["h"]}</h1><p>{d["lead"]}</p><a class="more" href="index.html#angebot">Angebot in 60 Sekunden →</a></div></section>\n'
    steps = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d['steps'])
    o += f'<section class="sec"><div class="wrap prose"><div><p class="k rv">So läuft es</p><h2 class="rv">In vier Schritten.</h2><p class="rv">{d["text"]}</p></div><ol class="steps-l rv">{steps}</ol></div></section>\n'
    kp = ''.join(f'<div class="rv"><b>{a}</b><span>{b}</span>' + (f'<small>{c}</small>' if c else '') + '</div>' for a, b, c in d['kpis'])
    photos = ''.join(f'<figure class="photo rv">{img(n, a, sizes="(max-width:800px) 100vw, 50vw")}</figure>' for n, a in d['imgs'][1:])
    cols = 'grid-template-columns:1fr 1fr' if len(d['imgs']) > 2 else 'grid-template-columns:1fr'
    o += f'<section class="sec paper"><div class="wrap"><p class="k rv">Fakten</p><h2 class="h2 rv" style="font-size:clamp(30px,3.6vw,52px)">Gut zu wissen.</h2><div class="kpis">{kp}</div><div style="display:grid;{cols};gap:18px;margin-top:30px">{photos}</div></div></section>\n'
    fq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])
    o += f'''<section class="sec"><div class="wrap prose"><div><p class="k rv">Häufige Fragen</p><h2 class="rv">Kurz beantwortet.</h2><p class="rv">Noch etwas offen? Rufen Sie an: <a href="tel:{TEL}">02102 1485962</a>.</p><a class="btn btn-or rv" href="index.html#angebot" style="margin-top:10px">Angebot in 60 Sekunden</a></div><div class="faq">{fq}</div></div>
<div class="wrap subnav"><a href="{prev_[0]}.html"><span>← vorherige Leistung</span>{prev_[1]}</a><a href="index.html#{anchor}"><span>zurück zur Stelle in der Geschichte</span>Startseite</a><a href="{next_[0]}.html"><span>nächste Leistung →</span>{next_[1]}</a></div></section>
'''
    o += '</main>\n' + footer() + bewerben_modal() + scripts()
    open(os.path.join(OUT, f'{slug}.html'), 'w').write(o)

def legal(slug, title, body):
    o = head(f'{title} · Service Point Ratingen', f'{title} der Service Point Dienstleistungen GmbH, Ratingen.')
    o += '<body class="subp">\n' + nav(False) + f'<main class="legalpage"><div class="wrap"><h1>{title}</h1>{body}</div></main>\n' + footer() + scripts()
    open(os.path.join(OUT, f'{slug}.html'), 'w').write(o)

IMPRESSUM = f'''<p>Angaben gemäß § 5 DDG</p>
<h2>Service Point Dienstleistungen GmbH</h2><p>Preußenstr. 27<br>40883 Ratingen</p>
<h2>Kontakt</h2><p>Telefon: <a href="tel:{TEL}">02102-1485962</a><br>Mobil: <a href="tel:+491626083624">0162-6083624</a><br>E-Mail: <a href="mailto:info@service-point-ratingen.de">info@service-point-ratingen.de</a></p>
<h2>Geschäftsführer</h2><p>Melih Tayyar Celik</p>
<h2>Steuern</h2><p>USt-ID: DE365498977<br>Steuernummer: 147/5867/1096</p>
<h2>Verbraucherstreitbeilegung</h2><p>Wir sind zur Teilnahme an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle weder verpflichtet noch bereit.</p>
<h2>Team</h2><p>Tayyar Celik (Geschäftsführer), Cennet Cabuk (Kaufmännische Leitung), Ismail Cabuk (Hausmeister), Ilker Sahin (Objektleitung).</p>'''
DATENSCHUTZ = '''<p>Diese Seite ist ein Entwurf. Die vollständige Datenschutzerklärung der Service Point Dienstleistungen GmbH steht unter <a href="https://service-point-ratingen.de/datenschutz/" target="_blank" rel="noopener">service-point-ratingen.de/datenschutz</a>.</p>
<h2>Was diese Seite speichert</h2><p>Keine Cookies, kein Tracking, keine eingebundenen Schriften oder Dienste von Dritten. Eingaben im Rechner und im Bewerbungsformular bleiben auf Ihrem Gerät, bis Sie sie selbst per E-Mail-Programm absenden. Gespeichert wird lokal nur Ihre Wahl „Gewerblich“ oder „Privat“.</p>
<h2>Externe Links</h2><p>Links zu Google, ProvenExpert und Instagram öffnen die Seiten dieser Anbieter. Erst dann gelten deren Datenschutzbestimmungen.</p>
<h2>Verantwortlich</h2><p>Service Point Dienstleistungen GmbH, Preußenstr. 27, 40883 Ratingen, info@service-point-ratingen.de</p>'''

if __name__ == '__main__':
    index()
    for s in SUB: sub(s)
    legal('impressum', 'Impressum', IMPRESSUM)
    legal('datenschutz', 'Datenschutz', DATENSCHUTZ)
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    print('gebaut:', 1 + len(SUB) + 2, 'Seiten')
