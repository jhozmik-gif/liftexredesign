"""Generate the static Czech LIFTEX demo. Links are portable across Pages subpaths."""
from base64 import b64encode
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import shutil
from catalog import PRODUCTS

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
STYLE_VERSION = sha256((ROOT / 'assets' / 'style.css').read_bytes()).hexdigest()[:12]
PHOTOS = json.loads((ROOT / 'photos.json').read_text(encoding='utf-8'))
NAV = [('','Úvod'),('produkty','Produkty'),('realizace','Realizace'),('o-spolecnosti','O společnosti'),('dokumenty','Dokumenty'),('kontakt','Kontakt')]

def page(route, title, description, body):
    base = '../' * len(route.split('/')) if route else './'
    def link(slug):
        return base + (slug + '/' if slug else '')
    nav = ''.join(f'<a href="{link(slug)}"{" aria-current=page" if (route.split("/")[0] == slug) else ""}>{name}</a>' for slug, name in NAV)
    logo = f'<a class="wordmark" href="{link("")}" aria-label="LIFTEX PRO, úvod"><img src="{base}assets/liftex-brand.svg" alt="" width="142" height="57"></a>'
    destination = DIST / route / 'index.html'
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f'''<!doctype html>
<html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | LIFTEX PRO</title><meta name="description" content="{escape(description, quote=True)}"><meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0b1420"><meta property="og:title" content="{escape(title, quote=True)} | LIFTEX PRO"><meta property="og:description" content="{escape(description, quote=True)}">
<link rel="icon" href="{base}assets/liftex-brand.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/manrope-ext.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="{base}assets/style.css?v={STYLE_VERSION}">
<script src="{base}assets/site.js" defer></script></head><body>
<a class="skip" href="#obsah">Přejít na obsah</a>
<header class="header"><div class="shell header-inner">{logo}<button type="button" class="menu" aria-expanded="false" aria-controls="navigace">Menu <span aria-hidden="true">☰</span></button><nav id="navigace" aria-label="Hlavní navigace">{nav}</nav><a class="button header-cta" href="{link("poptavka")}">Poptat řešení</a></div></header>
<main id="obsah">{body.replace("@BASE@", base)}</main>
<footer><div class="shell footer-top">{logo}<p>Prezentační návrh webu</p><a href="{link("kontakt")}">Kontaktní údaje</a></div></footer>
</body></html>''', encoding='utf-8')

def intro(heading, description, section=None):
    crumb = f'<a href="@BASE@">Úvod</a><span aria-hidden="true"> / </span>'
    if section:
        crumb += f'<a href="@BASE@{section[0]}/">{section[1]}</a><span aria-hidden="true"> / </span>'
    return f'<section class="intro grid-bg"><div class="shell"><nav class="crumb" aria-label="Drobečková navigace">{crumb}<span aria-current="page">{heading}</span></nav><h1>{heading}</h1><p>{description}</p></div></section>'

def photo(item):
    stem, alt, width, height, _ = item
    return f'<img src="@BASE@assets/{stem}-small.webp" alt="{escape(alt, quote=True)}" loading="lazy" decoding="async" width="{width}" height="{height}">'

def photo_button(item):
    stem, description, *_ = item
    return f'<button type="button" class="photo-button" data-enlarge="@BASE@assets/{stem}.webp" aria-label="Zvětšit fotografii – {escape(description, quote=True)}">{photo(item)}<span class="zoom-label" aria-hidden="true">Zvětšit</span></button>'

def photo_gallery(slug):
    return '<div class="photo-gallery">' + ''.join(
        f'<figure>{photo_button(item)}<figcaption>{escape(item[1])}</figcaption></figure>'
        for item in PHOTOS[slug]
    ) + '</div>'

def cards(products):
    markup = []
    for slug, name, _, desc, specs, _ in products:
        markup.append(f'''<article class="card" data-reveal><a class="card-image" href="@BASE@produkty/{slug}/" aria-label="{name}">{photo(PHOTOS[slug][0])}</a>
<div class="card-copy"><h3><a href="@BASE@produkty/{slug}/">{name}</a></h3><p>{desc}</p><small>{specs[0][0]} · {specs[0][1]}</small>
<div class="card-actions"><a href="@BASE@produkty/{slug}/">Detail produktu<span class="sr"> – {name}</span></a><a href="@BASE@poptavka/?produkt={slug}">Poptat<span class="sr"> – {name}</span></a></div></div></article>''')
    return '<div class="cards">' + ''.join(markup) + '</div>'

def catalog(title='Technika pro váš provoz', heading='h2'):
    return f'<section class="section light"><div class="shell"><div class="section-title" data-reveal><div><p class="eyebrow">Produktové portfolio</p><{heading}>{title}</{heading}></div><p>Od zvedacích stolů po nákladní výtahy. Prohlédněte si jednotlivé typy zařízení a jejich použití.</p></div>{cards(PRODUCTS)}</div></section>'

def cta():
    return '<section class="cta-band"><div class="shell"><h2>Jaký náklad potřebujete zvedat?</h2><a class="button" href="@BASE@poptavka/">Vyzkoušet poptávku</a></div></section>'

def visualization():
    return '''<section class="section diagram-section grid-bg"><div class="shell diagram-layout">
<div data-reveal><p class="eyebrow">Princip zdvihu</p><h2>Jak pracuje<br>nůžková plošina</h2><p>Posuvníkem změňte polohu stolu. Vyberte některou ze součástí a zobrazte její úlohu.</p><div class="point-buttons" aria-label="Součásti plošiny"><button type="button" data-part="deck" aria-pressed="true">Stůl</button><button type="button" data-part="arms" aria-pressed="false">Ramena</button><button type="button" data-part="base" aria-pressed="false">Základna</button></div><p id="part-info" aria-live="polite">Stůl nese přepravovaný materiál a mění výšku spolu s rameny.</p></div>
<figure class="diagram" data-reveal><svg id="lift" viewBox="0 0 540 310" role="img" aria-labelledby="lift-title">
<title id="lift-title">Schéma stolu na křížených ramenech</title>
<path class="guide" d="M66 45v218m405-218v218M42 100h452M42 260h452M58 46h16m389 0h16M58 261h16m389 0h16"/>
<path class="diagram-ruler" d="M488 54v190m-5-185 5-5 5 5m-10 180 5 5 5-5m-8-145h6m-6 55h6m-6 55h6"/>
<g id="deck" class="part-selected"><rect x="95" y="100" width="350" height="22" rx="2"/></g>
<g id="arms"><line id="arm-a" x1="147" y1="252" x2="397" y2="124"/><line id="arm-b" x1="397" y1="252" x2="147" y2="124"/><circle id="pivot" cx="272" cy="188" r="8"/></g>
<g id="base"><rect x="95" y="250" width="350" height="21" rx="2"/></g></svg>
<div class="range-control"><label for="height">Poloha stolu</label><input id="height" type="range" min="0" max="100" value="65" aria-valuetext="65 % rozsahu modelu"></div><button class="lift-demo" type="button" aria-controls="lift" hidden>Přehrát zdvih</button><figcaption>Ilustrační schéma bez technického měřítka</figcaption></figure></div></section>'''

PROCESS = [
    ('Zadání','Upřesnění nákladu, výškových úrovní a prostoru pro instalaci.'),
    ('Technický návrh','Projektové a konstrukční práce podle požadavků zakázky.'),
    ('Výroba na míru','Výroba zařízení a konstrukcí v dílnách v Ostravě.'),
    ('Montáž zařízení','Montáž zvedacího zařízení v místě instalace.'),
]
def process():
    icons = [
        '<path d="M4 5h16v11H9l-5 4Z"/><path d="M8 9h8m-8 3h5"/>',
        '<path d="m3 20 17-17v17Z"/><path d="M12 16l4-4v4Z"/>',
        '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9Zm0 9 8-4.5M12 12 4 7.5M12 12v9"/>',
        '<path d="m14 7 3 3 4-4v4a5 5 0 0 1-6 5l-6 6a2 2 0 0 1-3-3l6-6a5 5 0 0 1 5-6l-3 1Z"/>',
    ]
    steps = ''.join(
        f'<li data-reveal><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg><h3>{name}</h3><p>{desc}</p></li>'
        for (name, desc), icon in zip(PROCESS, icons)
    )
    return '<section class="section light"><div class="shell"><div data-reveal><p class="eyebrow">Zakázková výroba</p><h2>Od prvního návrhu až po realizaci</h2></div><ol class="timeline" data-reveal>' + steps + '</ol></div></section>'

def homepage():
    return '''<section class="hero"><picture><source media="(max-width: 650px)" srcset="@BASE@assets/hero-mobile.webp"><img src="@BASE@assets/hero.webp" alt="" fetchpriority="high" width="1024" height="576"></picture><div class="hero-shade"></div><div class="hero-lines" aria-hidden="true"></div><div class="shell hero-copy"><p class="eyebrow">Zvedací technika na míru</p><h1><span class="hero-line"><span>Zvedáme vaše</span></span><span class="hero-line"><em>možnosti.</em></span></h1><p class="hero-description">Navrhujeme a vyrábíme zvedací plošiny, nákladní výtahy a manipulační techniku přesně podle vašich potřeb.</p><div class="actions"><a class="button" href="@BASE@poptavka/">Poptat řešení na míru</a><a class="button outline" href="@BASE@produkty/">Prohlédnout produkty</a></div></div><div class="shell hero-note"><span>Návrh webu k posouzení</span><span>Nůžková plošina · realizace LIFTEX PRO</span></div></section>
<div class="trust"><div class="shell"><div><strong>Od roku 1999</strong><span>Kořeny odborné praxe</span></div><div><strong>Ostrava</strong><span>Výrobní zázemí</span></div><div><strong>Výroba na míru</strong><span>Návrh, výroba a montáž</span></div><div><strong>Česko · Slovensko · Polsko</strong><span>Trhy, které firma uvádí</span></div></div></div>''' + catalog() + visualization() + process() + '''
<section class="section light references-strip"><div class="shell section-title" data-reveal><div><p class="eyebrow">Reference</p><h2>Naše realizace v praxi</h2><p>Prohlédněte si fotografie skutečných instalací a zakázkové výroby.</p></div><a class="button dark-outline" href="@BASE@realizace/">Přehled realizací</a></div></section>''' + cta()

def product(p):
    slug, name, _, desc, specs, use = p
    rows = ''.join(f'<tr><th scope="row">{key}</th><td>{value}</td></tr>' for key, value in specs)
    return intro(name, desc, ('produkty','Produkty')) + f'''<section class="section light"><div class="shell detail-layout">
<div><h2>Použití a konfigurace</h2><p>{use}</p><table><caption>Technické údaje a provedení</caption><thead><tr><th scope="col">Parametr</th><th scope="col">Údaj</th></tr></thead><tbody>{rows}</tbody></table>
<div class="actions"><a class="button" href="@BASE@poptavka/?produkt={slug}">Poptat tento produkt</a></div></div>
<figure>{photo_button(PHOTOS[slug][0])}<figcaption>{escape(PHOTOS[slug][0][1])}</figcaption></figure></div></section>
<section class="section light gallery-section"><div class="shell"><div class="section-title" data-reveal><h2>Ukázky realizací</h2><a href="@BASE@realizace/{slug}/">Prohlédnout galerii oboru</a></div>{photo_gallery(slug)}</div></section>'''''''''

def references():
    filters = '<button type="button" data-filter="all" aria-pressed="true">Všechny obory</button>' + ''.join(f'<button type="button" data-filter="{slug}" aria-pressed="false">{short}</button>' for slug, _, short, *_ in PRODUCTS)
    galleries = ''.join(f'''<article class="reference-card" data-reveal data-category="{slug}">{photo_button(PHOTOS[slug][0])}
<div class="card-copy"><h2>{name}</h2><a href="@BASE@realizace/{slug}/">Prohlédnout galerii<span class="sr"> – {name}</span></a><a href="@BASE@produkty/{slug}/">Související produkt<span class="sr"> – {name}</span></a></div></article>''' for slug, name, *_ in PRODUCTS)
    return intro('Naše realizace v praxi','Fotografie skutečných instalací a zakázkové výroby z galerií LIFTEX PRO.') + f'<section class="section light"><div class="shell"><div class="point-buttons filters" role="group" aria-label="Filtrovat realizace">{filters}</div><p id="filter-status" class="sr" aria-live="polite"></p><div class="cards">{galleries}</div></div></section>'

def reference_detail(item):
    slug, name, _, description, *_ = item
    return intro(name, description, ('realizace', 'Realizace')) + f'''<section class="section light"><div class="shell">
<div class="section-title" data-reveal><h2>Fotografie realizací</h2></div>
{photo_gallery(slug)}<div class="actions"><a class="button" href="@BASE@produkty/{slug}/">Související produkt</a><a href="@BASE@realizace/">Přehled realizací</a></div></div></section>'''


def form():
    options = ''.join(f'<option value="{slug}">{name}</option>' for slug, name, *_ in PRODUCTS)
    fields = [('jmeno','Jméno','text',True),('firma','Společnost','text',False),('email','E-mail','email',True),('telefon','Telefon','tel',False),('nosnost','Požadovaná nosnost (kg)','number',False),('zdvih','Výška zdvihu (mm)','number',False),('rozmery','Rozměry (mm)','text',False),('misto','Místo instalace','text',False)]
    inputs = []
    for field, name, kind, required in fields:
        attrs = (' data-required' if required else '') + (' min="1"' if kind == 'number' else '')
        inputs.append(f'<label>{name}{" *" if required else ""}<input id="{field}" type="{kind}"{attrs} aria-describedby="{field}-chyba"><span class="error" id="{field}-chyba"></span></label>')
    return intro('Poptat řešení na míru','Ukázkový formulář pro zadání parametrů zdvihacího zařízení.') + f'''<section class="section light"><div class="shell form-layout"><aside><h2>Demo formuláře</h2><p>Zadejte pouze smyšlené údaje. Vyzkoušíte si kontrolu polí přímo v prohlížeči. Údaje a přílohy se nikam neodesílají ani neukládají.</p></aside>
<div><noscript><p>Pro kontrolu zkušebních údajů zapněte JavaScript.</p></noscript><form id="inquiry" autocomplete="off" novalidate hidden><p>* Povinná pole</p><div class="form-grid">
{''.join(inputs[:4])}<label class="wide">Typ zařízení *<select id="typ" data-required aria-describedby="typ-chyba"><option value="">Vyberte typ zařízení</option>{options}<option value="jine">Jiné zařízení</option></select><span class="error" id="typ-chyba"></span></label>{''.join(inputs[4:])}
<label class="wide">Popis projektu *<textarea id="popis" rows="5" data-required aria-describedby="popis-chyba"></textarea><span class="error" id="popis-chyba"></span></label>
<div class="wide attachment"><button type="button" id="attachment" aria-pressed="false">Přidat ukázkovou přílohu</button><span id="attachment-state" aria-live="polite">Výběr souboru je simulovaný.</span></div></div>
<button class="button" id="check-inquiry" type="button">Ověřit zkušební poptávku</button><p id="result" role="status" tabindex="-1"></p>
</form></div></div></section>'''

def build_brand_logo():
    original = b64encode((ROOT / 'assets' / 'liftex-logo.png').read_bytes()).decode('ascii')
    logo = f'''<svg xmlns="http://www.w3.org/2000/svg" width="142" height="57" viewBox="0 0 142 57">
<defs>
<filter id="brand-palette" color-interpolation-filters="sRGB">
<feColorMatrix type="matrix" values="4 0 -4 0 -1  4 0 -4 0 -1  4 0 -4 0 -1  0 0 0 1 0"/>
<feComponentTransfer>
<feFuncR type="table" tableValues=".961 1"/><feFuncG type="table" tableValues=".965 .420"/><feFuncB type="table" tableValues=".973 0"/>
</feComponentTransfer>
</filter>
</defs>
<image width="142" height="57" href="data:image/png;base64,{original}" filter="url(#brand-palette)"/>
</svg>'''
    (DIST / 'assets' / 'liftex-brand.svg').write_text(logo, encoding='utf-8')

def main():
    shutil.copytree(ROOT / 'assets', DIST / 'assets', dirs_exist_ok=True)
    build_brand_logo()
    (DIST / '.nojekyll').touch()
    page('', 'Zvedáme vaše možnosti', 'Zvedací plošiny, nákladní výtahy a manipulační technika na míru.', homepage())
    page('produkty','Produkty','Přehled zvedacích plošin, výtahů a zakázkové výroby.',intro('Produkty','Zvedací plošiny, výtahy a zakázková výroba podle požadavků konkrétního provozu.') + '<section class="section light"><div class="shell">'+cards(PRODUCTS)+'</div></section>' + cta())
    for item in PRODUCTS:
        page('produkty/' + item[0],item[1],item[3],product(item))
        page('realizace/' + item[0],item[1] + ' – realizace',item[3],reference_detail(item))
    page('realizace','Naše realizace v praxi','Oborové galerie LIFTEX PRO a související produkty.',references())
    page('o-spolecnosti','O společnosti','Historie a výrobní zázemí LIFTEX PRO s.r.o. v Ostravě.',intro('O společnosti','LIFTEX PRO s.r.o. navazuje na sdružení LIFTEX CZ a zajišťuje zakázkovou výrobu v Ostravě.') + f'''<section class="section light"><div class="shell editorial"><div><h2>Výroba v Ostravě</h2><p>Ve výrobních prostorách v Ostravě vznikají i rozměrnější zakázky, například nákladní nůžkové plošiny nebo ocelové konstrukce šachet.</p><h2>Historie a působnost</h2><p>Kořeny odborné praxe sahají do roku 1999, kdy budoucí jednatelé získávali zkušenosti ve výtahových firmách na Ostravsku. V roce 2007 založili sdružení LIFTEX CZ. Na něj navázala společnost LIFTEX PRO s.r.o., která působí v Česku, na Slovensku a v Polsku.</p></div><figure>{photo(PHOTOS["nuzkove-plosiny"][1])}<figcaption>Nůžková plošina zapuštěná v podlaze · realizace LIFTEX PRO</figcaption></figure></div></section>''' + process() + cta())
    page('dokumenty','Dokumenty','Dokumenty ke stažení od LIFTEX PRO.',intro('Dokumenty','Technické podklady ke stažení.') + f'''<section class="section light"><div class="shell doc-list"><article><div><h2>Tahová trhací zkouška</h2><p>Závěsné řetězové šrouby M16-LL1622</p></div><a class="button dark-outline" href="@BASE@assets/dokumenty/tahova-zkouska-zavesneho-sroubu.pdf" download>Stáhnout PDF</a></article></div></section>''')
    page('kontakt','Kontakt','Kontakty společnosti LIFTEX PRO s.r.o. v Ostravě.',intro('Kontakt','Obchod, výroba a montáže zvedací techniky v Ostravě.') + '''<section class="section light"><div class="shell contact-layout">
<article><h2>LIFTEX PRO s.r.o.</h2><address>Pohraniční 1435/86<br>703 00 Ostrava</address><p>Po–Pá 7:00–15:00</p><a href="https://www.google.com/maps/search/?api=1&amp;query=Pohrani%C4%8Dn%C3%AD+1435%2F86%2C+Ostrava">Zobrazit na mapě</a><a href="https://www.facebook.com/LiftexProSro/">Facebook</a><a href="https://www.youtube.com/channel/UCps6eY8bxcGN0ocSsFsXl5Q">YouTube</a></article>
<article><h2>Obchodní činnost</h2><p>Bc. Martin Holub · jednatel</p><a href="tel:+420604408330">+420 604 408 330</a><a href="mailto:martin.holub@liftex.cz">martin.holub@liftex.cz</a></article>
<article><h2>Výroba a kovoobrábění</h2><p>Petr Sedláček · jednatel</p><a href="tel:+420605848858">+420 605 848 858</a><a href="mailto:petr.sedlacek@liftex.cz">petr.sedlacek@liftex.cz</a></article>
<article><h2>Elektrické rozvaděče a montáže</h2><p>Dominik Růžek · vedoucí elektro a montáží</p><a href="tel:+420734122862">+420 734 122 862</a></article>
</div></section>''' + cta())
    page('poptavka','Poptat řešení na míru','Lokální ukázka poptávkového formuláře.',form())

if __name__ == '__main__':
    main()
