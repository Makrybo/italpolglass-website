"""Generate portable static HTML. Run from repository root."""

import json, re
from pathlib import Path
from html import escape
from urllib.parse import quote, urljoin

out = Path("docs")
products = json.loads(Path("data/pl/products.json").read_text())
brands = {"bovone": "BOVONE", "rcn": "RCN SOLUTIONS", "skillglass": "SKILLGLASS"}
nav = {
    "index": "Strona główna",
    "bovone": "BOVONE Szkło",
    "bovone-kamien": "BOVONE Kamień",
    "rcn": brands["rcn"],
    "skillglass": brands["skillglass"],
    "pozostali": "Pozostali producenci",
    "uzywane": "Maszyny używane",
    "katalogi": "Katalogi",
    "firma": "O firmie",
    "kontakt": "Kontakt",
}
mak = "https://www.makrybo.pl/maszyny-skillglass"
ital = "https://italpolglass.pl/home/"
edge = "https://bovone.com/molatrici-rettilinee-per-finiture-vetro"
bev = "https://bovone.com/bisellatrici-rettilinee-vetro"
logo = '<a class="logo" href="index.html" aria-label="ITALPOL GLASS – Strona główna"><img src="italpol.webp" width="180" height="60" alt="ITALPOL GLASS"></a>'
branding = (
    f'<div class="branding">{logo}'
    '<a class="brand-tagline" href="firma.html" lang="en">'
    'BUSINESS PROMOTER IN THE GLASS INDUSTRY</a></div>'
)
contact = '<a href="tel:+48608119225">PL &nbsp; +48 608 119 225</a> <a href="tel:+393355622250">IT &nbsp; +39 335 562 2250</a> <a href="mailto:italpol@italpolglass.it">italpol@italpolglass.it</a> <a href="mailto:italpolglass@italpolglass.pl">italpolglass@italpolglass.pl</a>'


def link(url, label, cls=""):
    return f'<a class="{cls}" href="{escape(url)}">{label}</a>'


def offer(name):
    return link(
        "mailto:italpol@italpolglass.it?subject="
        + quote("Zapytanie o ofertę – " + name),
        "Zapytaj o ofertę &nbsp; →",
        "btn",
    )


def slug(p):
    return (
        p["brand"]
        + "-"
        + re.sub(
            "[^a-z0-9]+", "-", p["name"].lower().replace("ł", "l").replace("ó", "o")
        ).strip("-")
    )


supplementary_brands = {
    "mazzaroppi": [
        "Mazzaroppi",
        "MAZZAROPPI ENGINEERING",
        "Piece i instalacje do obróbki cieplnej szkła: hartowanie płaskich tafli, gięcie, laminowanie EVA i testy Heat Soak.",
        "https://www.mazzaroppi.com/en/products/",
        [
            [
                "Hartowanie szkła płaskiego",
                "Piece dla zakładów o różnej wydajności. TP Compact jest przeznaczony dla mniejszych i średnich zakładów, a TP Advanced dla większych formatów i produkcji przemysłowej.",
                [
                    [
                        "TP Compact",
                        "https://www.mazzaroppi.com/en/tp-compact-en/"
                    ],
                    [
                        "TP Advanced",
                        "https://www.mazzaroppi.com/en/tp-advance/"
                    ]
                ],
                "https://www.mazzaroppi.com/wp-content/uploads/2020/05/TEMPERING-MEDIUM-MACHINE-2-370x218.jpg",
                "Piec TP Advanced",
                "https://www.mazzaroppi.com/en/tp-advance/",
                "Zdjęcie: Mazzaroppi"
            ],
            [
                "Gięcie i hartowanie",
                "Linie do szkła giętego i hartowanego, dostosowywane do wymaganej krzywizny oraz zastosowania w architekturze, wyposażeniu wnętrz lub motoryzacji.",
                [
                    [
                        "Linie do gięcia i hartowania",
                        "https://www.mazzaroppi.com/en/tc-en/"
                    ]
                ],
                "https://www.mazzaroppi.com/wp-content/uploads/2022/02/forno-TC-320-2-370x218.jpg",
                "Piec TC do gięcia i hartowania szkła",
                "https://www.mazzaroppi.com/en/tc-en/",
                "Zdjęcie: Mazzaroppi"
            ],
            [
                "Laminowanie szkła EVA",
                "Piece do łączenia tafli za pomocą folii EVA. LM Tower pozwala organizować pracę na niezależnych platformach.",
                [
                    [
                        "LM Revolution",
                        "https://www.mazzaroppi.com/en/lm-en/"
                    ],
                    [
                        "LM Tower",
                        "https://www.mazzaroppi.com/en/lm-en/"
                    ]
                ],
                "https://www.mazzaroppi.com/wp-content/uploads/2022/02/LM_NO-LOGO2-Copia-370x218.jpg",
                "Piec z serii LM do laminowania szkła",
                "https://www.mazzaroppi.com/en/lm-en/",
                "Zdjęcie: Mazzaroppi"
            ],
            [
                "Test Heat Soak",
                "Urządzenia do kontrolowanego cyklu cieplnego szkła hartowanego; do kontroli jakości i dokumentowania przebiegu testu.",
                [
                    [
                        "HST",
                        "https://www.mazzaroppi.com/en/hst-en/"
                    ]
                ],
                "https://www.mazzaroppi.com/wp-content/uploads/2022/02/hst-2-370x218.jpg",
                "Urządzenie HST do testu Heat Soak",
                "https://www.mazzaroppi.com/en/hst-en/",
                "Zdjęcie: Mazzaroppi"
            ]
        ]
    ],
    "maroso": [
        "Maroso",
        "MAROSO",
        "Autoklawy przemysłowe do laminowania szkła płaskiego, giętego i specjalnego, projektowane pod konkretną linię produkcyjną.",
        "https://maroso.it/autoclavi/?lang=en",
        [
            [
                "Autoklawy do laminowania szkła",
                "Komory ciśnieniowe z kontrolą temperatury i ciśnienia w kolejnych fazach cyklu. Przeznaczone do szkła laminowanego stosowanego w budownictwie, wnętrzach i motoryzacji.",
                [
                    [
                        "Autoklawy do szkła",
                        "https://maroso.it/autoclavi/?lang=en"
                    ]
                ],
                "https://maroso.it/wp-content/uploads/2020/11/download-1-copia.png",
                "Autoklaw MAROSO do szkła",
                "https://maroso.it/autoclavi/?lang=en",
                "Zdjęcie: MAROSO"
            ],
            [
                "Instalacje na zamówienie",
                "Dobór średnicy i długości komory, wsadu, wózków, systemów chłodzenia i zasilania oraz integracji z linią laminowania. Rozwiązanie dobierane indywidualnie, nie według sztywnych modeli katalogowych.",
                [
                    [
                        "Konfiguracja autoklawu",
                        "https://maroso.it/autoclavi/?lang=en"
                    ]
                ],
                "https://maroso.it/wp-content/uploads/2020/11/IMG_3826-copia.png",
                "Przykładowa instalacja MAROSO",
                "https://maroso.it/autoclavi/?lang=en",
                "Zdjęcie: MAROSO"
            ],
            [
                "Kontrola i rejestracja cyklu",
                "System sterowania może uwzględniać zapisy parametrów procesu i połączenie z infrastrukturą informatyczną klienta. Dobór wyposażenia zależy od projektu.",
                [
                    [
                        "Informacje techniczne",
                        "https://maroso.it/autoclavi/?lang=en"
                    ]
                ],
                "",
                "",
                "",
                ""
            ]
        ]
    ],
    "lovati": [
        "Lovati",
        "LOVATI",
        "Maszyny do obróbki szkła o kształtach nieregularnych, od ręcznych szlifierek i fazowarek po centra CNC, wiercenie, frezowanie i automatyzację.",
        "https://www.lovatif.com/en",
        [
            [
                "Centra obróbcze CNC",
                "Centra do szlifowania i polerowania krawędzi oraz innych operacji zależnie od modelu. W ofercie producenta są konfiguracje wielowrzecionowe oraz 3-, 4- i 5-osiowe.",
                [
                    [
                        "LYNX",
                        "https://www.lovatif.com/en/products/cnc"
                    ],
                    [
                        "BEM",
                        "https://www.lovatif.com/en/products/cnc/bem-3-axis-cnc"
                    ],
                    [
                        "IZAR",
                        "https://www.lovatif.com/en/products/cnc"
                    ],
                    [
                        "ZEPHYR",
                        "https://www.lovatif.com/en/products/cnc"
                    ],
                    [
                        "CONCEPT",
                        "https://www.lovatif.com/en/products/cnc"
                    ],
                    [
                        "GROOVE",
                        "https://www.lovatif.com/en/products/cnc"
                    ]
                ],
                "https://www.lovatif.com/public/UserFiles/Image/BEM.jpg",
                "Centrum CNC BEM",
                "https://www.lovatif.com/en/products/cnc/bem-3-axis-cnc",
                "Zdjęcie: LOVATI"
            ],
            [
                "Wiercenie, frezowanie i narożniki",
                "Wiertarki i frezarki do otworów, wycięć i obróbki narożników. Maszyny ALCOR i RIGEL oraz specjalistyczne centra narożnikowe SOLO i TWIN07.",
                [
                    [
                        "ALCOR 100",
                        "https://www.lovatif.com/en/products/drillers-routers"
                    ],
                    [
                        "RIGEL",
                        "https://www.lovatif.com/en/products/drillers-routers"
                    ],
                    [
                        "SOLO",
                        "https://www.lovatif.com/en/products/cnc-for-corners"
                    ],
                    [
                        "TWIN07",
                        "https://www.lovatif.com/en/products/cnc-for-corners"
                    ]
                ],
                "https://www.lovatif.com/public/UserFiles/Image/ALCOR-100.jpg",
                "Maszyna CNC ALCOR 100",
                "https://www.lovatif.com/en/products/drillers-routers",
                "Zdjęcie: LOVATI"
            ],
            [
                "Szlifowanie i fazowanie szkła kształtowego",
                "Ręczne i półautomatyczne urządzenia do obróbki nietypowych tafli; DIMAPRO automatyzuje obróbkę z wykorzystaniem szablonu.",
                [
                    [
                        "ARIES",
                        "https://www.lovatif.com/en/products/macchine-semiautomatiche-e-manuali/aries-manual-edger"
                    ],
                    [
                        "VELA",
                        "https://www.lovatif.com/en/products/semiautomatic-and-manual-machines"
                    ],
                    [
                        "DIMAPRO",
                        "https://www.lovatif.com/en/products/automatic-machines-with-template"
                    ]
                ],
                "https://www.lovatif.com/public/UserFiles/Image/DIMAPRO.jpg",
                "Szlifierka automatyczna DIMAPRO",
                "https://www.lovatif.com/en/products/automatic-machines-with-template",
                "Zdjęcie: LOVATI"
            ],
            [
                "Załadunek i rozładunek",
                "Systemy obsługi tafli CARGO wspomagają przekładanie szkła z pozycji pionowej na poziomą i automatyzację pracy linii.",
                [
                    [
                        "CARGO",
                        "https://www.lovatif.com/en/products/caricatori-scaricatori/cargo-numerical-control-loading-unloading-unit"
                    ],
                    [
                        "CARGO A",
                        "https://www.lovatif.com/en/products/loading-unloading-units"
                    ]
                ],
                "",
                "",
                "",
                ""
            ]
        ]
    ]
}


# Public demo URL used only for share previews, not for canonical indexing.
demo_url = "https://makrybo.github.io/italpolglass-website/"

seo_pages = {
    "index": ("Maszyny do obróbki szkła", "Włoskie maszyny do obróbki szkła dla polskich zakładów. Poznaj krawędziarki, fazowarki, piece do laminowania oraz centra CNC BOVONE, RCN i SKILLGLASS."),
    "bovone": ("BOVONE – krawędziarki i fazowarki do szkła", "Krawędziarki ELB, fazowarki, linie do laminowania i robotyzacji oraz myjki do szkła BOVONE. Porównaj technologie i przejdź do katalogu producenta."),
    "bovone-kamien": ("BOVONE – maszyny do obróbki kamienia", "Krawędziarki, systemy robotyczne i narzędzia BOVONE do obróbki płyt kamiennych i ceramicznych. Zobacz zakres oferty Stone Division."),
    "bovone-serwis": ("Serwis BOVONE w Polsce – MAKRYBO", "MAKRYBO wykonuje naprawy gwarancyjne i pogwarancyjne maszyn BOVONE oraz instaluje nowe krawędziarki i fazowarki w Polsce. Zobacz zakres usług i kontakt."),
    "rcn": ("RCN SOLUTIONS – piece do laminowania szkła", "Poznaj piece i linie RCN SOLUTIONS do laminowania szkła, w tym LAMMY SYSTEM, POWERLAM i SMART LINE, oraz technologie gięcia i hartowania chemicznego."),
    "skillglass": ("SKILLGLASS – maszyny CNC do szkła", "Porównaj pionowe maszyny CNC SKILLGLASS do wiercenia, frezowania i obróbki krawędzi szkła. Zobacz serie E-D, DRILL, MILL, SFILL i WASH."),
    "mazzaroppi": ("Mazzaroppi – piece do hartowania szkła", "Piece Mazzaroppi do hartowania i gięcia szkła, laminowania EVA oraz testów Heat Soak. Zobacz serie TP, TC, LM i HST oraz ofertę producenta."),
    "maroso": ("Maroso – autoklawy do laminowania szkła", "Autoklawy Maroso do laminowania szkła płaskiego, giętego i specjalnego. Poznaj instalacje na zamówienie oraz systemy kontroli cyklu."),
    "lovati": ("Lovati – centra CNC do szkła kształtowego", "Maszyny Lovati do szkła kształtowego: centra CNC, wiercenie, frezowanie, szlifowanie i fazowanie. Zobacz przykładowe modele i ofertę producenta."),
    "maszyny": ("Katalog maszyn do szkła – wyszukiwarka", "Znajdź maszynę do obróbki szkła według producenta lub technologii. Porównaj modele BOVONE, RCN SOLUTIONS i SKILLGLASS."),
    "uzywane": ("Używane krawędziarki BOVONE ELB 10 i ELB 10/45", "Zobacz używane krawędziarki BOVONE ELB 10 i ELB 10/45 z ogłoszeń MAKRYBO. Sprawdź zdjęcia, ceny z ogłoszeń i zapytaj o dostępność."),
    "katalogi": ("Katalogi PDF maszyn do obróbki szkła", "Katalog BOVONE Glass, prospekty modeli SKILLGLASS oraz dokumentacja online RCN SOLUTIONS, Mazzaroppi, Maroso i Lovati."),
    "firma": ("Jarosław Strejczek – o firmie", "Jarosław Strejczek pomaga polskim zakładom dobrać włoskie maszyny do obróbki szkła oraz poznać technologie i ofertę producentów."),
    "kontakt": ("Kontakt – Jarosław Strejczek", "Kontakt do ITALPOL GLASS w sprawie włoskich maszyn do obróbki szkła. Jarosław Strejczek, Cesena. Telefon w Polsce: +48 608 119 225."),
}


def seo_head(key, title, description):
    title, description = seo_pages.get(key, (title, description))
    full_title = f"{title} | ITALPOL GLASS"
    page_url = urljoin(demo_url, f"{key}.html")
    image_url = urljoin(demo_url, "italpol.webp")
    tags = [
        f"<title>{escape(full_title)}</title>",
        f'<meta name="description" content="{escape(description)}">',
        '<meta name="robots" content="noindex,nofollow,noarchive">',
    ]
    open_graph = {
        "type": "website",
        "locale": "pl_PL",
        "site_name": "ITALPOL GLASS",
        "title": full_title,
        "description": description,
        "url": page_url,
        "image": image_url,
        "image:alt": "Logo ITALPOL GLASS",
    }
    tags.extend(
        f'<meta property="og:{name}" content="{escape(value)}">'
        for name, value in open_graph.items()
    )
    if key == "index":
        organization = {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "ITALPOL GLASS",
            "url": page_url,
            "logo": image_url,
            "address": {"@type": "PostalAddress", "addressLocality": "Cesena", "addressCountry": "IT"},
            "contactPoint": [
                {"@type": "ContactPoint", "telephone": "+48 608 119 225", "areaServed": "PL", "contactType": "sales"},
                {"@type": "ContactPoint", "telephone": "+39 335 562 2250", "contactType": "sales"},
            ],
        }
        tags.append(f'<script type="application/ld+json">{json.dumps(organization, ensure_ascii=False)}</script>')
    return "\n".join(tags)


manufacturer_contact_labels = {
    "bovone": "BOVONE Szkło",
    "bovone-kamien": "BOVONE Kamień",
    "rcn": brands["rcn"],
    "skillglass": brands["skillglass"],
    **{key: entry[0] for key, entry in supplementary_brands.items()},
}


def manufacturer_contact(label):
    return f"""
<link rel="stylesheet" href="kontakt-producenta.css">
<script defer src="kontakt-producenta.js?v=powitanie-dzienne"></script>
<aside id="manufacturer-contact" class="manufacturer-contact" aria-labelledby="manufacturer-contact-title" hidden>
  <div class="manufacturer-contact-portrait">
    <img src="jaroslaw-powitanie-obraczka.webp" alt="Jarosław Strejczek" width="598" height="800">
  </div>
  <div class="manufacturer-contact-panel">
    <button class="manufacturer-contact-close" type="button" aria-label="Zamknij zaproszenie">×</button>
    <p id="manufacturer-contact-title">Zapraszam do kontaktu</p>
    <p>Potrzebujesz pomocy z ofertą {escape(label)}? Zostaw numer telefonu lub e-mail.</p>
    <button class="manufacturer-contact-audio" type="button" hidden>Odsłuchaj powitanie</button>
    <form data-manufacturer="{escape(label)}">
      <label>Numer telefonu<input name="phone" type="tel" autocomplete="tel" maxlength="40"></label>
      <label>E-mail<input name="email" type="email" autocomplete="email" maxlength="254"></label>
      <p class="manufacturer-contact-status" role="status"></p>
      <button class="btn" type="submit">Otwórz wiadomość e-mail</button>
    </form>
  </div>
</aside>
"""


def page(key, title, desc, body):
    def nav_link(route, label):
        current = ' aria-current="page"' if key == route else ""
        return f'<a href="{route}.html"{current}>{label}</a>'

    def nav_group(label, entries):
        active = ' class="nav-active"' if key in dict(entries) else ""
        children = "".join(nav_link(route, name) for route, name in entries)
        return f'<details{active}><summary>{label}</summary><div class="nav-drop">{children}</div></details>'

    menu = (
        nav_link("index", "Start")
        + nav_group('<span class="menu-brand menu-brand-bovone">BOVONE</span>', [("bovone", "Szkło"), ("bovone-kamien", "Kamień")])
        + nav_link("rcn", '<span class="menu-brand menu-brand-rcn">RCN</span>')
        + nav_link("skillglass", '<span class="menu-brand menu-brand-skillglass">SKILLGLASS</span>')
        + "".join(
            nav_link(slug, f'<span class="menu-brand menu-brand-{slug}">{label}</span>')
            for slug, (label, _, _, _, _) in supplementary_brands.items()
        )
        + nav_link("bovone-serwis", "MAKRYBO")
        + nav_group("Oferta", [(route, nav[route]) for route in ("uzywane", "katalogi")])
        + nav_link("firma", "O firmie")
        + '<a class="search" href="maszyny.html" aria-label="Wyszukaj maszyny"></a>'
        + '<a class="nav-contact" href="kontakt.html">Kontakt</a>'
    )
    invitation = manufacturer_contact(manufacturer_contact_labels[key]) if key in manufacturer_contact_labels else ""
    (out / (key + ".html")).write_text(
        f"""<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{seo_head(key, title, desc)}
<link rel="stylesheet" href="style.css?v={ {'index': 'wybrane-maszyny', 'katalogi': 'katalogi', 'uzywane': 'uzywane-oferty'}.get(key, 'menu-producenci') }"><script defer src="app.js"></script></head>
<body><header>
<div class="top site-tagline"><a href="firma.html" lang="en">BUSINESS PROMOTER IN THE GLASS INDUSTRY</a></div>
<div class="wrap bar"><div class="header-brand">{logo}<span class="header-signature">Jarosław Strejczek</span></div>
<div class="header-phones">
<a href="tel:+393355622250"><span>Włochy</span> +39 335 562 2250</a>
<a href="tel:+48608119225"><span>Polska</span> +48 608 119 225</a>
</div></div>
<div class="nav-band">
<button aria-controls="menu" aria-expanded="false" id="toggle">Menu <span aria-hidden="true">☰</span></button>
<nav id="menu" class="wrap" aria-label="Menu główne">{menu}</nav></div></header>
<main>{body}</main><footer><div class="wrap">{branding}<div>Jarosław Strejczek<br>Cesena, Włochy</div><div>{contact}</div><div>{link('maszyny.html','Wszystkie maszyny')}{link('zrodla.html','Źródła i materiały')}Wersja demonstracyjna</div></div></footer>{invitation}</body></html>"""
    )


def intro(title, desc, label="ITALPOL GLASS", *, illustration=None):
    copy = f'<small>{label}</small><h1>{title}</h1><p>{desc}</p>'
    if illustration:
        src, width, height = illustration
        return (
            f'<section class="wrap intro intro-illustrated"><div class="intro-copy">{copy}</div>'
            f'<img class="intro-illustration" src="{src}" width="{width}" height="{height}" alt="">'
            '</section>'
        )
    return f'<section class="wrap intro">{copy}</section>'


def photo(p):
    return (
        '<div class="photo"><strong>'
        + brands[p["brand"]]
        + "</strong>"
        + (
            f'<img loading="lazy" src="{p["image"]}" alt="{p["name"] if not p["group"] else "Maszyna z rodziny "+p["name"].split()[-2]}">'
            if p["image"]
            else ""
        )
        + "</div>"
    )


def card(p):
    return f"""<a class="card" data-brand="{p['brand']}" data-tech="{','.join(p['technology'])}" data-description="{p['description']}" href="{slug(p)}.html">{photo(p)}<div><small>{brands[p['brand']]} · {p['technology'][0]}</small><h3>{p['name']} →</h3>{p['description']}</div></a>"""


def grid(items):
    return '<div class="grid">' + "".join(map(card, items)) + "</div>"


def filters(items, allbrands=False):
    sel = (
        '<select aria-label="Producent" id="brand"><option value="">Wszyscy producenci</option>'
        + "".join(f'<option value="{b}">{v}</option>' for b, v in brands.items())
        + "</select>"
        if allbrands
        else ""
    )
    return (
        '<div class="filters"><input type="search" aria-label="Szukaj" placeholder="Szukaj maszyny lub technologii…">'
        + sel
        + '<select aria-label="Technologia" id="tech"><option value="">Wszystkie technologie</option>'
        + "".join(
            f"<option>{t}</option>"
            for t in sorted(set(t for p in items for t in p["technology"]))
        )
        + '</select><button id="clear">Wyczyść</button></div><p role="status"></p>'
        + grid(items)
    )


slides = [
    ("bovone-brs", "Robotyzacja linii BRS",
     "Od szlifowania i fazowania po laminowanie szkła i robotyzację całych linii produkcyjnych."),
    ("rcn-lammy-system-4", "Piec LAMMY SYSTEM 4",
     "Piece i linie do laminowania szkła oraz urządzenia do gięcia i hartowania chemicznego."),
    ("skillglass-skill-e-d", "Centrum CNC SKILL E-D",
     "Pionowe maszyny CNC do wiercenia, frezowania i wykańczania krawędzi szkła."),
]
products_by_slug = {slug(product): product for product in products}
featured_machines = [
    products_by_slug[key]
    for key in ("bovone-elb-14-45", "rcn-lammy-system-4", "skillglass-skill-e-d")
]
featured_supplementary = [
    ("mazzaroppi", "TP Advanced", "Hartowanie szkła", "Piec do hartowania płaskich tafli w większych formatach."),
    ("maroso", "Autoklaw do szkła", "Laminowanie szkła", "Komora ciśnieniowa do laminowania szkła płaskiego, giętego i specjalnego."),
    ("lovati", "BEM", "Obróbka CNC", "Centrum CNC do obróbki krawędzi szkła kształtowego."),
]


def featured_supplementary_card(key, model, technology, summary):
    label, _, _, _, groups = supplementary_brands[key]
    image, alt = groups[0][3:5]
    return (
        f'<a class="card" href="{key}.html"><div class="photo"><strong>{escape(label)}</strong>'
        f'<img loading="lazy" src="{escape(image)}" alt="{escape(alt)}"></div>'
        f'<div><small>{escape(label)} · {escape(technology)}</small>'
        f'<h3>{escape(model)} →</h3>{escape(summary)}</div></a>'
    )


media = []
for key, caption, description in slides:
    machine = products_by_slug[key]
    brand = machine["brand"]
    name = "RCN" if brand == "rcn" else brands[brand]
    hidden = "hidden" if media else ""
    media.append(
        f'<img class="slide" src="{machine["image"]}" alt="{caption}" '
        f'data-url="{brand}.html" data-brand="{name}" '
        f'data-description="{escape(description)}" {hidden}>'
    )
service_title = "Serwis BOVONE w Polsce"
service_summary = "MAKRYBO serwisuje krawędziarki i fazowarki BOVONE w zakładach klientów oraz we własnym warsztacie."
media.append(
    f'<div class="slide service-slide" data-url="bovone-serwis.html" data-brand="BOVONE" '
    f'data-caption="{service_title}" data-cta="Poznaj serwis BOVONE" '
    f'data-description="{service_summary}" hidden>'
    '<img class="service-artwork" src="bovone-serwis.jpg" '
    'alt="Samochód serwisowy MAKRYBO i zespół serwisu BOVONE" width="1200" height="630">'
    '<span class="service-brand"><img src="makrybo-logo.webp" alt="MAKRYBO" width="273" height="87"></span>'
    '<span class="service-region">Serwis w Polsce<br>i krajach<br>ościennych</span></div>'
)
page(
    "index",
    "Włoskie maszyny do obróbki szkła",
    "Maszyny BOVONE, RCN SOLUTIONS i SKILLGLASS dla polskich zakładów szklarskich. Kontakt z Jarosławem Strejczkiem.",
    f"""
<section class="hero">{"".join(media)}<a class="hero-link" href="bovone.html" tabindex="-1" aria-hidden="true"></a><div class="wrap">
<small>Włoska technologia <span>BOVONE</span></small>
<h1>Maszyny do<br>obróbki szkła<span>.</span></h1>
<p>{slides[0][2]}</p>
<div class="actions">{link('bovone.html','Poznaj BOVONE &nbsp; →','btn')}{link('maszyny.html','Wszystkie maszyny','outline')}</div>
<div class="controls">
<button class="previous" aria-label="Poprzedni slajd">←</button>
<button class="next" aria-label="Następny slajd">→</button>
<button class="pause" aria-label="Wstrzymaj pokaz"></button>
<b>01</b><progress aria-label="Numer slajdu" value="1" max="{len(media)}"></progress>{len(media):02}
<a href="bovone.html">{slides[0][1]} →</a></div></div></section>
<section class="wrap"><small>Oferta ITALPOL GLASS</small><div class="row"><h2>Główni producenci</h2>{link('maszyny.html','Wyszukaj maszynę →')}</div><div class="makers">"""
    + "".join(
        f'<a href="{b}.html"><small>0{i+1} /</small><h3>{v} →</h3>{d}</a>'
        for i, ((b, v), d) in enumerate(
            zip(
                brands.items(),
                [
                    "Krawędziarki, fazowarki, linie i roboty",
                    "Laminowanie, gięcie i hartowanie",
                    "Pionowe centra obróbcze CNC",
                ],
            )
        )
    )
    + '</div><div class="row"><h2>Wybrane maszyny</h2>'
    + link("maszyny.html", "Porównaj modele →")
    + '</div><p>Przykłady z oferty głównych producentów oraz marek uzupełniających.</p>'
    + '<div class="grid featured-grid">'
    + "".join(map(card, featured_machines))
    + "".join(featured_supplementary_card(*entry) for entry in featured_supplementary)
    + '</div><aside class="featured-contact"><div><h3>Dobierz maszynę do produkcji</h3>'
    + '<p>Podaj format i grubość szkła oraz rodzaj obróbki. Jarosław Strejczek pomoże dobrać rozwiązanie.</p></div>'
    + link("firma.html", "Zobacz, jak pomagam →", "btn")
    + '</aside></section>',
)
page(
    "maszyny",
    "Wyszukiwarka maszyn",
    "Porównaj technologie i wybierz producenta.",
    intro("Wszystkie maszyny", "Wyszukaj model lub wybierz technologię.")
    + '<section class="wrap">'
    + filters(products, True)
    + "</section>",
)
bovone_groups = [
    (
        "Krawędziarki prostoliniowe",
        ("2024/08/ELB_14_45-556x313.jpg", "Krawędziarka ELB 14/45"),
        "Szlifują i polerują krawędzie prostych tafli. Seria ELB obejmuje maszyny do krawędzi płaskich oraz wersje z regulacją kąta do obróbki pod skosem.",
        [edge],
        [
            ('ELB 102', 'molatrice-rettilinea-elb-102'),
            ('ELB 10', 'molatrice-rettilinea-elb-10'),
            ('ELB 10 +1', 'molatrice-rettilinea-elb-10-1'),
            ('ELB 9 +2', 'molatrice-rettilinea-elb-9-2'),
            ('ELB 12 HS', 'molatrice-rettilinea-elb-12-hs'),
            ('ELB 12 100', 'molatrice-rettilinea-elb-12-100'),
            ('ELB 14', 'molatrice-rettilinea-elb-14'),
            ('ELB 10/45', 'molatrice-rettilinea-elb-10-45'),
            ('ELB 11/45', 'molatrice-rettilinea-elb-11-45'),
            ('ELB 14/45', 'molatrice-rettilinea-elb-14-45'),
            ('ELB 17/45', 'molatrice-rettilinea-elb-17-45'),
        ],
    ),
    (
        "Fazowarki prostoliniowe",
        ("2024/08/471-400x225.jpg", "Fazowarka 471"),
        "Wykonują dekoracyjną fazę wzdłuż krawędzi tafli, na przykład przy produkcji luster.",
        [bev],
        [
            ('251', 'bisellatrice-rettilinea-vetro-251-252'),
            ('252', 'bisellatrice-rettilinea-vetro-251-252'),
            ('251+1', 'bisellatrice-rettilinea-vetro-2511'),
            ('361+2', 'bisellatrice-rettilinea-3612'),
            ('462', 'bisellatrice-rettilinea-462'),
            ('461+1', 'bisellatrice-rettilinea-4611'),
            ('471', 'bisellatrice-rettilinea-vetro-471'),
        ],
    ),
    (
        "Laminowanie szkła",
        ("2024/11/prova-linea-min-400x193.png", "Linia do laminowania szkła BOVONE"),
        "BOVONE oferuje linie do laminowania z folią PVB oraz piece do szkła laminowanego. Dobór zależy od rodzaju laminatu, formatu tafli i wydajności produkcji.",
        ["https://bovone.com/linee-per-vetro-laminato", "https://bovone.com/forni-per-il-vetro-laminato"],
        [
            ('Linia do laminowania PVB', 'linee-per-vetro-laminato'),
            ('EVATHERM', 'evatherm-forno'),
            ('HRC', 'forno-hrc'),
        ],
    ),
    (
        "Robotyzacja obróbki",
        ("2024/11/Applicazioni-High-Load-024-400x225.jpg", "Robot przemysłowy w linii BRS"),
        "Systemy BRS automatyzują podawanie, obracanie i przekazywanie tafli między stanowiskami. Układ linii zależy od liczby obrabianych krawędzi i przebiegu produkcji.",
        ["https://bovone.com/sistemi-robotici-integrati-vetro"],
        [('BRS', 'sistemi-robotici-integrati-vetro')],
    ),
    (
        "Myjki do szkła",
        ("2024/08/macchina_BWM-400x143.jpg", "Myjka pozioma BWM"),
        "Myjki poziome BWM i pionowe BVR myją i suszą tafle. Wybór układu zależy od orientacji szkła na stanowiskach sąsiednich.",
        ["https://bovone.com/lavatrici"],
        [
            ('BWM', 'lavatrici-orizzontali-bwm'),
            ('BVR', 'lavatrici-verticali-bvr'),
        ],
    ),
    (
        "Linie do produkcji luster",
        ("2024/09/Carico-e-preparazione-lastra.jpg", "Stanowisko załadunku tafli w linii do produkcji luster"),
        "Linie do srebrzenia przygotowują powierzchnię szkła i nakładają warstwę odbijającą, z której powstaje lustro.",
        ["https://bovone.com/linee-di-argentatura"],
        [('Linia do produkcji luster', 'linee-di-argentatura')],
    ),
    (
        "BOVONE DIAMOND TOOLS",
        ("2024/09/glass-Cup-diamond-metal-bond-wheels-and-peripheral-541x313.jpg", "Ściernice diamentowe BOVONE"),
        "Ściernice i narzędzia do szlifowania, fazowania i polerowania szkła. Dobór zależy od maszyny i wymaganego wykończenia krawędzi.",
        ["https://bovone.com/utensili-vetro"],
        [('BOVONE DIAMOND TOOLS', 'utensili-vetro')],
    ),
]
bovone_overview = (
    "Wybierz technologię według operacji w zakładzie. Przy każdej grupie "
    "znajdziesz modele lub rodziny urządzeń oraz link do oferty producenta."
)
def technology_guide(
    groups, brand="BOVONE", model_base="https://bovone.com/",
    image_base="https://bovone.com/wp-content/uploads/",
):
    sections = []
    for title, (image_path, image_alt), summary, sources, models in groups:
        model_links = [
            f"<li>{link(urljoin(model_base, path), escape(name))}</li>"
            for name, path in models
        ]
        source_labels = [f"Oferta {brand} ↗"] if len(sources) == 1 else ["Linie BOVONE ↗", "Piece BOVONE ↗"]
        source_links = " · ".join(link(url, label) for url, label in zip(sources, source_labels))
        sections.append(
            f'<article class="bovone-group"><div><h2>{title}</h2>'
            f'<img class="bovone-thumb" src="{escape(urljoin(image_base, image_path))}" '
            f'alt="{escape(image_alt)}" width="160" height="90" loading="lazy"></div>'
            f'<div><p>{summary}</p>'
            f'<ul>{"".join(model_links)}</ul><div class="bovone-source">{source_links}</div></div></article>'
        )
    return f'<section class="wrap bovone-guide" aria-label="Technologie {brand}">' + "".join(sections) + "</section>"


page(
    "bovone",
    "BOVONE Szkło",
    bovone_overview,
    intro("BOVONE Szkło", bovone_overview, illustration=("bovone-szklo-ikona.svg", 320, 160))
    + technology_guide(bovone_groups),
)
stone_groups = [
    (
        "Szlifowanie i polerowanie krawędzi",
        ("2024/08/Stonedge_15_45-556x313.jpg", "Szlifierka prostoliniowa BOVONE Stonedge 15/45"),
        "Seria Stonedge obejmuje maszyny do wykańczania krawędzi płyt kamiennych i ceramicznych. W zależności od modelu pozwalają polerować krawędź płaską, obrabiać ją pod kątem, kalibrować lub zaokrąglać. Jolly 4 przygotowuje krawędzie pod 45° do łączenia płyt.",
        ["https://bovone.com/molatrici-rettilinee-pietra"],
        [
            ("Stonedge 9+1", "lucidatrice-bordi-pietra-ceramica-stonedge-9-1"),
            ("Jolly 4", "jolly-4"),
            ("Stonedge 10", "lucidatrice-verticale-pietra-stonedge-10"),
            ("Stonedge 11/45", "molatrice-rettilinea-pietra-stonedge-11-45"),
            ("Stonedge 15/45", "molatrice-rettilinea-automatica-pietra-stonedge-15-45"),
            ("Stonedge 15/45 Radius", "molatrice-rettilinea-automatica-pietra-stonedge-15-45-radius"),
        ],
    ),
    (
        "Robotyzacja obróbki kamienia",
        ("2026/08/Robot-7-assi.jpg", "Robot przemysłowy BOVONE do obsługi płyt kamiennych"),
        "Modułowy system BRS łączy szlifierkę Stonedge z robotem oraz stanowiskami załadunku i rozładunku. Automatyzuje obsługę płyt podczas szlifowania i polerowania krawędzi.",
        ["https://bovone.com/sistemi-robotici-integrati-pietra"],
        [("BRS do kamienia", "sistemi-robotici-integrati-pietra")],
    ),
    (
        "Narzędzia do kamienia",
        ("2024/09/stone-BLUE-LINE-541x313.png", "Narzędzia BOVONE Blue Line do kamienia"),
        "Oferta obejmuje między innymi narzędzia CNC o małych średnicach, narzędzia do obróbki płyt Dekton oraz serię Blue Line. Szczegóły zastosowań podaje producent.",
        ["https://bovone.com/stone-tools"],
        [("Narzędzia CNC i Blue Line", "stone-tools")],
    ),
]
stone_overview = (
    "Maszyny do obróbki krawędzi płyt kamiennych i ceramicznych, "
    "systemy robotyczne oraz narzędzia do kamienia."
)
page(
    "bovone-kamien",
    "BOVONE Kamień",
    stone_overview,
    intro("BOVONE Kamień", stone_overview, illustration=("bovone-kamien-ikona.svg", 320, 160))
    + '<div class="wrap bovone-source">'
    + link("https://bovone.com/stone-division", "Pełna oferta BOVONE Stone Division ↗")
    + "</div>"
    + technology_guide(stone_groups),
)
page(
    "bovone-serwis",
    service_title,
    service_summary,
    intro(service_title, service_summary, illustration=("makrybo-serwis-ikony.webp", 720, 240))
    + """
<section class="wrap service-page">
  <h2>Naprawy i remonty maszyn BOVONE</h2>
  <p>MAKRYBO przedstawia się jako rekomendowany serwis BOVONE w Polsce. Wykonuje naprawy gwarancyjne i pogwarancyjne maszyn BOVONE do obróbki szkła płaskiego. Realizuje zlecenia w Polsce i krajach ościennych. Zakres prac, dojazd i termin potwierdza po zapoznaniu się ze zgłoszeniem.</p>
  <ul>
    <li><strong>Instalacje nowych maszyn.</strong> MAKRYBO instaluje nowe fazowarki i krawędziarki BOVONE w zakładach w Polsce.</li>
    <li><strong>Diagnostyka i naprawy.</strong> Ustalenie przyczyny usterki oraz naprawy krawędziarek i fazowarek, również z dojazdem do zakładu.</li>
    <li><strong>Remonty i regeneracja.</strong> Remonty generalne szlifierek i fazowarek oraz szlifowanie tylnego pasa prowadzącego.</li>
    <li><strong>Relokacja.</strong> Demontaż, transport i ponowny montaż maszyn do obróbki szkła według uzgodnionego zakresu.</li>
    <li><strong>Części i narzędzia.</strong> Dobór do modelu maszyny według <a href="https://www.makrybo.pl/sprzedaz-czesci-i-narzedzi-do-maszyn-bovone">oferty części i narzędzi BOVONE</a>.</li>
  </ul>
  <div class="service-photos service-workshop-photo">
    <figure>
      <img src="makrybo-warsztat-profesjonalny.webp" alt="Przedstawiciele MAKRYBO i ITALPOL przy maszynach do obróbki szkła" width="1448" height="1086" loading="lazy">
    </figure>
  </div>
  <h2>Jak zgłosić maszynę do serwisu?</h2>
  <p>Przygotuj model maszyny, zdjęcie tabliczki znamionowej, opis usterki, komunikaty ze sterowania i lokalizację zakładu.</p>
  <a class="btn" href="tel:+48608599985">Zadzwoń do MAKRYBO · +48 608 599 985</a>
  <p><a href="https://www.makrybo.pl/">Odwiedź stronę MAKRYBO.pl →</a></p>
  <p><a href="https://www.makrybo.pl/oferta">Zakres usług na MAKRYBO.pl →</a> · <a href="https://www.makrybo.pl/kontakt">Kontakt do MAKRYBO →</a></p>
</section>
""",
)
rcn_overview = (
    "Porównaj piece z workami próżniowymi i technologię bezworkową POWERLAM. "
    "Osobne grupy urządzeń służą do gięcia i hartowania chemicznego."
)
page(
    "rcn",
    brands["rcn"],
    rcn_overview,
    intro(brands["rcn"], rcn_overview)
    + '<section class="wrap">'
    + filters([p for p in products if p["brand"] == "rcn"])
    + "</section>",
)

skill_catalog = "https://www.skillglassmachinery.com/macchinari/"
skill_products = {p["name"]: p for p in products if p["brand"] == "skillglass"}
skill_families = [
    (
        "Pionowe centra obróbcze CNC",
        "Centra E-D łączą obróbkę krawędzi z wierceniem i frezowaniem otworów oraz wycięć. Sprawdź tę grupę, jeśli jeden detal wymaga kilku operacji.",
        ("SKILL E-D", "E-D 101"),
    ),
    (
        "Wiercenie i wiercenie z frezowaniem",
        "DRILL 1600 służy do wiercenia. Wersje FF umożliwiają także frezowanie wycięć, na przykład pod okucia.",
        ("DRILL 101FF", "DRILL 1600", "DRILL 1600FF"),
    ),
    (
        "Frezowanie pionowe CNC",
        "MILL 1600 służy do wykonywania wycięć i obróbki wewnętrznej tafli. Obsługuje również wiercenie za pomocą odpowiednich narzędzi.",
        ("MILL 1600",),
    ),
    (
        "Zatępianie i obróbka krawędzi",
        "Rodzina SFILL obejmuje urządzenia do zatępiania oraz konfiguracje do szlifowania i polerowania. Zakres operacji zależy od wersji i wyposażenia.",
        ("SKILL SFILL", "SFILL 101", "SFILL 101ML"),
    ),
    (
        "Mycie i suszenie szkła",
        "SKILL WASH myje i suszy tafle szkła w pionie. Sprawdź warianty wyposażenia na karcie producenta.",
        ("SKILL WASH",),
    ),
]
skill_groups = []
for title, summary, names in skill_families:
    first = skill_products[names[0]]
    models = [
        (
            name,
            skill_products["SFILL 101"]["source"]
            if name == "SFILL 101ML"
            else skill_products[name]["source"],
        )
        for name in names
    ]
    skill_groups.append((title, (first["image"], first["name"]), summary, [], models))

skill_overview = (
    "Pionowe maszyny do szkła według operacji. Linki prowadzą do kart modeli "
    "lub rodzin maszyn SKILLGLASS."
)
page(
    "skillglass",
    brands["skillglass"],
    skill_overview,
    intro(brands["skillglass"], skill_overview)
    + '<div class="wrap bovone-source">'
    + link(skill_catalog, "Pełna oferta maszyn SKILLGLASS ↗")
    + "</div>"
    + technology_guide(skill_groups, brand="SKILLGLASS"),
)
pdfs = {brand: {} for brand in brands}
for p in products:
    b = p["brand"]
    title = p["name"] if p["name"].startswith(brands[b] + " ") else f'{brands[b]} {p["name"]}'
    resources = link(p["source"], "Źródło danych →")
    if p["group"]:
        resources += " " + link(mak, "Porównanie MAKRYBO →")
    if p["pdf"]:
        pdfs[b][p["pdf"]] = (
            "BOVONE Glass"
            if b == "bovone"
            else (
                "SKILLGLASS "
                + p["pdf"].split("/")[-1].split("_low")[0].replace("EN_250831_", "")
                if "makrybo" in p["pdf"]
                else p["name"]
            )
        )
        resources += " " + link(p["pdf"], "Katalog PDF →")
    if p.get("manufacturer_pdf"):
        pdfs[b][p["manufacturer_pdf"]] = p["name"] + " (producent)"
        resources += " " + link(p["manufacturer_pdf"], "PDF producenta →")
    if p["video"]:
        resources += " " + link(p["video"], "▷ Film z pracy serii →")
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"].items())
    page(
        slug(p),
        title,
        p["description"],
        f"""<section class="wrap detail"><div>{photo(p)}<p>{"Zdjęcie poglądowe rodziny maszyn." if p["group"] else ""}</p></div><div>{link(b+'.html','← '+brands[b])}<h1>{p['name']}</h1><small>{' / '.join(p['technology'])}</small><p>{p['description']}</p><table>{rows}</table>{offer(title)}<div class="links">{resources}</div></div></section>""",
    )


def simple(key, desc, content):
    page(
        key,
        nav[key],
        desc,
        intro(nav[key], desc) + '<section class="wrap list">' + content + "</section>",
    )


catalog_intro = "Katalogi PDF, prospekty modeli i dokumentacja online. Wybierz producenta, aby przejść do materiałów."
catalog_groups = [
    (
        "bovone", "BOVONE",
        "Katalog maszyn do szkła i oferta urządzeń do kamienia.",
        [
            ("BOVONE Szkło – katalog maszyn", url, "PDF")
            for url in pdfs["bovone"]
        ] + [("BOVONE Stone Division – oferta producenta", "https://bovone.com/stone-division", "Online")],
    ),
    (
        "rcn", "RCN SOLUTIONS",
        "Dokumentacja pieców i linii do laminowania oraz urządzeń do gięcia i hartowania chemicznego.",
        [("Przegląd technologii i modele", "rcn.html", "Online")]
        + [(p["name"], p["source"], "Online") for p in products if p["brand"] == "rcn"],
    ),
    (
        "skillglass", "SKILLGLASS",
        "Prospekty centrów CNC, wiertarek, frezarek i myjek.",
        [(name, url, "PDF") for url, name in pdfs["skillglass"].items()],
    ),
    *[
        (key, name, description, [("Oferta producenta", website, "Online")])
        for key, (_, name, description, website, _) in supplementary_brands.items()
    ],
]

catalog_navigation = "".join(
    link(f"#katalog-{key}", name) for key, name, _, _ in catalog_groups
)
catalog_sections = "".join(
    f'<article class="catalog-card" id="katalog-{key}"><h2>{name}</h2><p>{description}</p><ul>'
    + "".join(
        f'<li><a href="{escape(url, quote=True)}"><span>{escape(title)}</span>'
        f'<span class="catalog-format">{kind}</span></a></li>'
        for title, url, kind in entries
    )
    + "</ul></article>"
    for key, name, description, entries in catalog_groups
)
page(
    "katalogi",
    nav["katalogi"],
    catalog_intro,
    '<section class="wrap intro intro-illustrated">'
    f'<div class="intro-copy"><small>ITALPOL GLASS</small><h1>{nav["katalogi"]}</h1><p>{catalog_intro}</p></div>'
    '<div class="catalog-visual" aria-hidden="true"><span></span></div></section>'
    + '<section class="wrap catalog-library" aria-label="Materiały producentów">'
    + f'<nav class="catalog-nav" aria-label="Producenci w katalogach">{catalog_navigation}</nav>'
    + f'<div class="catalog-grid">{catalog_sections}</div></section>',
)
simple(
    "kontakt",
    "ITALPOL GLASS · Jarosław Strejczek · Cesena, Włochy",
    contact + offer("Maszyny do szkła"),
)
def supplementary_guide(key):
    label, name, description, website, groups = supplementary_brands[key]
    sections = []
    for title, summary, models, image, alt, photo_url, photo_credit in groups:
        picture = ""
        if image:
            picture = (
                f'<a href="{escape(photo_url)}"><img class="bovone-thumb" src="{escape(image)}" '
                f'alt="{escape(alt)}" width="160" height="90" loading="lazy"></a>'
                f'<div><small>{escape(photo_credit)}</small></div>'
            )
        model_links = "".join(f'<li>{link(url, escape(model))}</li>' for model, url in models)
        sections.append(
            f'<article class="bovone-group"><div><h2>{escape(title)}</h2>{picture}</div>'
            f'<div><p>{escape(summary)}</p><ul>{model_links}</ul>'
            f'<div class="bovone-source">{link(models[0][1], "Oferta producenta ↗")}</div></div></article>'
        )
    return (
        f'<section class="wrap bovone-guide" aria-label="Technologie {escape(name)}">'
        + "".join(sections)
        + '<p>Zakres wyposażenia i aktualną dostępność potwierdzamy indywidualnie.</p>'
        + '<div class="actions">' + offer(name) + link(website, "Strona producenta ↗", "outline")
        + '</div></section>'
    )


for key, (_, name, description, _, _) in supplementary_brands.items():
    illustration = (f"{key}-ikona.svg", 320, 160) if key in ("lovati", "maroso") else None
    page(key, name, description, intro(name, description, illustration=illustration) + supplementary_guide(key))


# Zachowujemy starsze adresy z kotwicami; menu prowadzi do zakładek marek.
simple(
    "pozostali",
    "Katalog producentów. Aktualność oferty i dostępność urządzeń wymagają potwierdzenia.",
    "".join(
        f'<article class="supplementary-brand" id="{key}"><h2>{escape(name)}</h2>'
        f'<p>{escape(description)}</p>' + link(key + ".html", "Zobacz ofertę →") + "</article>"
        for key, (_, name, description, _, _) in supplementary_brands.items()
    )
    + "".join(
        link("mailto:italpol@italpolglass.it?subject=" + quote("Dostępność – " + name), name + " →")
        for name in ("RBB", "NUOVA OXIDAL", "MG STUDIO", "ALFEMA")
    ),
)
used_intro = "Używane krawędziarki BOVONE z oferty MAKRYBO. Zapytaj o dostępność konkretnego egzemplarza."
used_models = [
    (
        "BOVONE ELB 10", "300 000 zł", "bovone-elb-10-makrybo.webp",
        "pfbid0aGDiuPAxmqFERy6kWjhSLrLBXW5ATakPk5whrpcukT7d9StagVCFGifoP1uEtEuDl",
        "W cenie komplet nowych tarcz, roczna gwarancja, transport, uruchomienie i szkolenie.",
        "Przedłużony wjazd i wyjazd, podwyższona konstrukcja, szczotki na przednich i tylnych klepkach oraz sprzęgło przenośnika wjazdowego. Tylny pas jest nowy, przedni pochodzi z 2023 r. Według ogłoszenia przebieg wynosi poniżej 500 000 m, a zużyte i uszkodzone elementy zostały wymienione.",
    ),
    (
        "BOVONE ELB 10/45", "61 000 EUR", "bovone-elb-10-45-makrybo.webp",
        "pfbid0Kh9mKuPoDGpEiJ2tuGqodyfxfP3m2Lu1stb7vYbqK3ZAdRd8xLWtHU9Y6FhiLBs2l",
        "Krawędziarka z funkcją ukosowania po generalnym remoncie. Maszynę można przetestować w Gliwicach.",
        "Wymieniono łożyska traków, przedni i tylny pas oraz nawrót. W ogłoszeniu podano możliwość dokupienia rocznej gwarancji.",
    ),
]
used_cards = "".join(
    f'<article class="catalog-card used-card"><h2>{model}</h2>'
    f'<p class="used-price"><strong>{price}</strong> <span>· cena z ogłoszenia</span></p>'
    f'<img src="{photo}" alt="{model} – zdjęcie egzemplarza z ogłoszenia MAKRYBO" loading="lazy">'
    f'<p><strong>{summary}</strong></p><p>{details}</p>'
    + offer(f"{model} – maszyna używana")
    + '<p class="links">' + link(f"https://www.facebook.com/makrybo/posts/{post}", "Ogłoszenie i zdjęcia MAKRYBO →")
    + "</p></article>"
    for model, price, photo, post, summary, details in used_models
)

page(
    "uzywane",
    nav["uzywane"],
    used_intro,
    intro(nav["uzywane"], used_intro)
    + '<section class="wrap catalog-library" aria-label="Używane maszyny BOVONE">'
    + f'<div class="catalog-grid used-grid">{used_cards}</div>'
    + '<p class="links">' + link("https://www.facebook.com/makrybo", "Profil MAKRYBO na Facebooku →") + "</p></section>",
)
about_intro = (
    "ITALPOL GLASS reprezentuje w Polsce włoskich producentów maszyn do obróbki szkła. "
    "Pomagam klientom przejść od wyboru technologii do rozmów z producentem."
)
page(
    "firma",
    "O firmie",
    about_intro,
    intro("O firmie", about_intro)
    + """
<section class="wrap about-visit" aria-labelledby="about-visit-title">
  <div class="about-visit-copy">
    <small>Jarosław Strejczek · ITALPOL GLASS</small>
    <h2 id="about-visit-title">Zobacz maszynę w pracy, zanim ją wybierzesz</h2>
    <p>Opowiedz mi, jakie szkło obrabiasz i co chcesz usprawnić w produkcji. Pomogę Ci dobrać maszynę do Twoich detali, tempa pracy i miejsca w zakładzie. Wyjaśnię też, które opcje wyposażenia przydadzą Ci się w codziennej pracy.</p>
    <p>Jeśli chcesz zobaczyć technologię z bliska, pomogę Ci uzgodnić wizytę u producenta we Włoszech. Oprowadzę Cię po fabryce, pokażę, jak działa maszyna, i pomogę zadać technikom pytania dotyczące Twojej produkcji.</p>
    <p>Po wizycie omówimy konfigurację i kolejne kroki. Będę Twoją osobą do kontaktu przez cały proces doboru.</p>
    <div class="about-brands">
      <a href="bovone.html">BOVONE</a>
      <a href="rcn.html">RCN SOLUTIONS</a>
      <a href="skillglass.html">SKILLGLASS</a>
    </div>
    <a class="btn" href="kontakt.html">Porozmawiajmy o Twojej produkcji →</a>
  </div>
  <div class="about-greeting">
    <img class="about-portrait" src="jaroslaw-powitanie-obraczka.webp" alt="Jarosław Strejczek w geście powitania" width="598" height="800">
    <details>
      <summary><span class="about-wave" aria-hidden="true">👋</span> Przywitaj się z Jarosławem</summary>
      <div class="about-message">
        <p>Dzień dobry, zapraszam do rozmowy! Opowiedz mi o swoim zakładzie. Wspólnie ustalimy, jaką maszynę warto zobaczyć w pracy.</p>
        <a href="tel:+48608119225">Zadzwoń · +48 608 119 225</a>
      </div>
    </details>
  </div>
</section>
<section class="wrap about-request">
  <h2>Jak przygotować zapytanie?</h2>
  <p>Podaj rodzaj szkła, najmniejszy i największy format tafli oraz liczbę elementów na zmianę. Przy obróbce pod okucia dołącz rysunek z wymiarami otworów i wycięć.</p>
  <p>ITALPOL GLASS · Cesena, Włochy</p>
</section>
""",
)
page(
    "zrodla",
    "Źródła",
    "Materiały techniczne i fotografie.",
    intro(
        "Źródła i materiały",
        "Zdjęcia i dokumentacja pozostają własnością autorów. Zakres wyposażenia i dostępność potwierdzamy indywidualnie.",
    )
    + '<section class="wrap list">'
    + "".join(
        link(u, n + " →")
        for u, n in [
            (ital, "ITALPOL GLASS"),
            (mak, "MAKRYBO"),
            (edge, "BOVONE · ELB"),
            (bev, "BOVONE · fazowarki"),
        ]
        + [(p["source"], p["name"]) for p in products]
    )
    + "</section>",
)
