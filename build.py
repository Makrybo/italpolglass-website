"""Generate portable static HTML. Run from repository root."""

import json, re
from pathlib import Path
from html import escape
from urllib.parse import quote

out = Path("docs")
products = json.loads(Path("data/pl/products.json").read_text())
brands = {"bovone": "BOVONE", "rcn": "RCN SOLUTIONS", "skillglass": "SKILLGLASS"}
nav = {
    "index": "Strona główna",
    **brands,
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
    '<a class="brand-tagline" href="http://italpolglass.pl/" lang="en">'
    'BUISNESS PROMOTER IN THE GLASS INDUSTRY</a></div>'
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


def page(key, title, desc, body):
    menu = "".join(
        link(i + ".html", "RCN" if i == "rcn" else v, "current" if i == key else "")
        for i, v in nav.items()
    )
    (out / (key + ".html")).write_text(
        f"""<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | ITALPOL GLASS</title><meta name="description" content="{escape(desc)}">
<meta name="robots" content="noindex,nofollow,noarchive"><link rel="stylesheet" href="style.css"><script defer src="app.js"></script></head>
<body><header><div class="top"><div class="wrap"><span>Wersja demonstracyjna</span>{contact.split('</a>')[0]}</a></div></div>
<div class="wrap bar">{branding}<nav id="menu">{menu}</nav><a class="search" href="maszyny.html" aria-label="Wyszukaj maszyny"></a><button aria-controls="menu" aria-expanded="false" id="toggle">Menu ☰</button></div></header>
<main>{body}</main><footer><div class="wrap">{branding}<div>Jarosław Strejczek<br>Cesena, Włochy</div><div>{contact}</div><div>{link('maszyny.html','Wszystkie maszyny')}{link('zrodla.html','Źródła i materiały')}Wersja demonstracyjna</div></div></footer></body></html>"""
    )


def intro(title, desc, label="ITALPOL GLASS"):
    return f'<section class="wrap intro"><small>{label}</small><h1>{title}</h1><p>{desc}</p></section>'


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
<b>01</b><progress aria-label="Numer slajdu" value="1" max="{len(slides)}"></progress>{len(slides):02}
<a href="bovone.html">{slides[0][1]} →</a></div></div></section>
<section class="wrap"><small>Oferta ITALPOL GLASS</small><div class="row"><h2>Producenci</h2>{link('maszyny.html','Wyszukaj maszynę →')}</div><div class="makers">"""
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
    + "</div><h2>Wybrane maszyny</h2>"
    + grid(featured_machines)
    + "</section>",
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
        "Szlifują i polerują krawędzie prostych tafli. Seria ELB obejmuje maszyny do krawędzi płaskich oraz wersje z regulacją kąta do obróbki pod skosem.",
        [edge],
        ["bovone-elb-12-100", "bovone-elb-14-45"],
    ),
    (
        "Fazowarki prostoliniowe",
        "Wykonują dekoracyjną fazę wzdłuż krawędzi tafli, na przykład przy produkcji luster.",
        [bev],
        ["bovone-471"],
    ),
    (
        "Laminowanie szkła",
        "BOVONE oferuje linie do laminowania z folią PVB oraz piece do szkła laminowanego. Dobór zależy od rodzaju laminatu, formatu tafli i wydajności produkcji.",
        ["https://bovone.com/linee-per-vetro-laminato", "https://bovone.com/forni-per-il-vetro-laminato"],
        ["bovone-linia-do-laminowania-pvb"],
    ),
    (
        "Robotyzacja obróbki",
        "Systemy BRS automatyzują podawanie, obracanie i przekazywanie tafli między stanowiskami. Układ linii zależy od liczby obrabianych krawędzi i przebiegu produkcji.",
        ["https://bovone.com/sistemi-robotici-integrati-vetro"],
        ["bovone-brs"],
    ),
    (
        "Myjki do szkła",
        "Myjki poziome BWM i pionowe BVR myją i suszą tafle. Wybór układu zależy od orientacji szkła na stanowiskach sąsiednich.",
        ["https://bovone.com/lavatrici"],
        ["bovone-bwm"],
    ),
    (
        "Linie do produkcji luster",
        "Linie do srebrzenia przygotowują powierzchnię szkła i nakładają warstwę odbijającą, z której powstaje lustro.",
        ["https://bovone.com/linee-di-argentatura"],
        ["bovone-linia-do-produkcji-luster"],
    ),
    (
        "BOVONE DIAMOND TOOLS",
        "Ściernice i narzędzia do szlifowania, fazowania i polerowania szkła. Dobór zależy od maszyny i wymaganego wykończenia krawędzi.",
        ["https://bovone.com/utensili-vetro"],
        ["bovone-bovone-diamond-tools"],
    ),
]
bovone_overview = (
    "Wybierz technologię według operacji w zakładzie. Przy każdej grupie "
    "znajdziesz przykładowe urządzenia z naszej oferty i katalog producenta."
)
bovone_sections = []
for title, summary, sources, models in bovone_groups:
    model_links = "".join(
        f"<li>{link(key + '.html', escape(products_by_slug[key]['name']) + ' →')}</li>"
        for key in models
    )
    source_labels = ["Oferta BOVONE ↗"] if len(sources) == 1 else ["Linie BOVONE ↗", "Piece BOVONE ↗"]
    source_links = " · ".join(link(url, label) for url, label in zip(sources, source_labels))
    bovone_sections.append(
        f'<article class="bovone-group"><h2>{title}</h2><div><p>{summary}</p>'
        f'<ul>{model_links}</ul><div class="bovone-source">{source_links}</div></div></article>'
    )
page(
    "bovone",
    "BOVONE",
    bovone_overview,
    intro("BOVONE", bovone_overview)
    + '<section class="wrap bovone-guide" aria-label="Technologie BOVONE">'
    + "".join(bovone_sections)
    + link("kontakt.html", "Porozmawiajmy o doborze maszyny →", "btn")
    + "</section>",
)
descriptions = [
    "Porównaj piece z workami próżniowymi i technologię bezworkową POWERLAM. Osobne grupy urządzeń służą do gięcia i hartowania chemicznego.",
    "Wybierz główną operację na tafli. Centra E-D łączą obróbkę krawędzi z wierceniem i frezowaniem. Poniżej znajdziesz porównanie dziesięciu modeli.",
]
for (b, v), desc in zip(list(brands.items())[1:], descriptions):
    items = [p for p in products if p["brand"] == b]
    extra = ""
    if b == "skillglass":
        extra = (
            "<h2>Porównanie SKILLGLASS</h2><table><tr><th>Model</th><th>Główna funkcja</th></tr>"
            + "".join(
                "<tr><td>"
                + link(slug(p) + ".html", p["name"])
                + "</td><td>"
                + p["group"]
                + "</td></tr>"
                for p in items
            )
            + "</table>"
            + link(mak, "Zestawienie źródłowe MAKRYBO →")
        )
    page(
        b,
        v,
        desc,
        intro(v, desc)
        + '<section class="wrap">'
        + extra
        + filters(items)
        + "</section>",
    )
pdfs = {}
for p in products:
    b = p["brand"]
    title = brands[b] + " " + p["name"]
    resources = link(p["source"], "Źródło danych →")
    if p["group"]:
        resources += " " + link(mak, "Porównanie MAKRYBO →")
    if p["pdf"]:
        pdfs[p["pdf"]] = (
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
        pdfs[p["manufacturer_pdf"]] = p["name"] + " (producent)"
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


simple(
    "katalogi",
    "Katalogi PDF otwierają się w serwisach producentów lub MAKRYBO. Dokumentację RCN znajdziesz na stronach poszczególnych urządzeń.",
    "".join(link(u, v + " · PDF →") for u, v in pdfs.items())
    + link("rcn.html", "Dokumentacja RCN →"),
)
simple(
    "kontakt",
    "ITALPOL GLASS · Jarosław Strejczek · Cesena, Włochy",
    contact + offer("Maszyny do szkła"),
)
simple(
    "pozostali",
    "Marki z archiwalnej oferty ITALPOL GLASS. Aktualność oferty i dostępność urządzeń wymagają potwierdzenia.",
    "".join(
        link(
            "mailto:italpol@italpolglass.it?subject=" + quote("Dostępność – " + n),
            n + " →",
        )
        for n in [
            "LOVATI FRATELLI",
            "RBB",
            "MAROSO",
            "NUOVA OXIDAL",
            "MG STUDIO",
            "ALFEMA",
            "MAZZAROPPI ENGINEERING",
        ]
    ),
)
simple(
    "uzywane",
    "Obecnie brak potwierdzonych ogłoszeń. W zapytaniu podaj rodzaj maszyny, oczekiwany rocznik, zakres grubości szkła i budżet.",
    offer("Maszyny używane"),
)
page(
    "firma",
    "O firmie",
    "ITALPOL GLASS z Ceseny – maszyny do obróbki szkła, BOVONE, RCN SOLUTIONS i SKILLGLASS.",
    intro(
        "O firmie ITALPOL GLASS",
        "Business Promoter in the Glass Industry · Cesena, Forlì-Cesena, Włochy",
    )
    + f"""<section class="wrap about">
<h2>Włoskie technologie dla branży szklarskiej</h2>
<p>ITALPOL GLASS działa w branży maszyn do obróbki szkła. Jarosław Strejczek jest kontaktem dla klientów w Polsce. ITALPOL figuruje w sieci BOVONE jako agent na Polskę; w ofercie demo prezentujemy również RCN SOLUTIONS i SKILLGLASS. Aktualny zakres współpracy i dostępność wymagają potwierdzenia.</p>
<h2>Główne marki</h2>
<div class="makers">
<a href="bovone.html"><small>01 / Priorytet</small><h3>BOVONE →</h3>Krawędziarki, fazowarki, linie do laminowania i produkcji luster oraz robotyzacja. BOVONE Diamond Tools to narzędzia diamentowe do obróbki szkła.</a>
<a href="rcn.html"><small>02 /</small><h3>RCN SOLUTIONS →</h3>Rozwiązania do laminowania, gięcia i hartowania chemicznego szkła.</a>
<a href="skillglass.html"><small>03 /</small><h3>SKILLGLASS →</h3>Pionowe maszyny CNC do obróbki, wiercenia i frezowania szkła.</a>
</div>
<h2>Maszyny i zapytania</h2>
<p>Informacje o ofercie obejmują sprzedaż maszyn nowych i używanych oraz maszyn po generalnym remoncie. Aktualny zakres oferty, dostępność i stan konkretnej maszyny należy potwierdzić w zapytaniu. Nie publikujemy niepotwierdzonych ogłoszeń.</p>
<p>Wśród przedstawionych technologii znajdują się m.in. obróbka krawędzi, wiercenie, frezowanie, mycie oraz linie do produkcji luster. O inne urządzenia i serwis zapytaj bezpośrednio ITALPOL GLASS; zakres i dostępność wymagają potwierdzenia.</p>
<p>Przy zapytaniu podaj wymiary tafli, rodzaj szkła i planowaną produkcję. Przy obróbce pod okucia dołącz rysunek otworów i wycięć.</p>
<h2>Oferta uzupełniająca</h2>
<p>W materiałach dotyczących dotychczasowej oferty ITALPOL GLASS wymieniano również poniższe firmy. Zakresy podano według informacji o producentach; aktualną ofertę i dostępność należy potwierdzić. Lista nie oznacza deklaracji oficjalnego przedstawicielstwa.</p>
<ul>
<li>Mazzaroppi Engineering – piece do gięcia i hartowania szkła.</li>
<li>Lovati Fratelli – maszyny do obróbki szkła.</li>
<li>RBB – urządzenia do podnoszenia i magazynowania szkła.</li>
<li>Nuova Oxidal – okucia do szkła.</li>
<li>Alfema – piaskarki.</li>
<li>Maroso i MG Studio – zakres i dostępność wymagają potwierdzenia.</li>
</ul>
<p>{link('pozostali.html', 'Pozostali producenci →')} · {link('uzywane.html', 'Maszyny używane →')}</p>
<h2>Kontakt</h2>
<div class="links">{contact}</div>
<p>{link('kontakt.html', 'Przejdź do kontaktu →')}</p>
<h2>Źródła informacji</h2>
<p>Informacje o ofercie wymagają potwierdzenia. Wskazanych stron ITALPOL GLASS i artykułu Świata Szkła nie udało się otworzyć podczas opracowania; poniżej podajemy je do ponownej weryfikacji wraz ze źródłami producentów.</p>
<ul>
<li>{link('https://italpolglass.pl/about-us/', 'ITALPOL GLASS – O firmie')}</li>
<li>{link('https://italpolglass.pl/contact-us/', 'ITALPOL GLASS – Kontakt')}</li>
<li>{link(ital, 'ITALPOL GLASS – strona główna')}</li>
<li>{link('https://swiat-szkla.pl/article/13264-budynki-przeszklone-generacji-40-komfortowe-inteligentne-bezpieczne', 'Świat Szkła – artykuł branżowy')}</li>
<li>{link('https://bovone.com/en', 'BOVONE – maszyny i Diamond Tools')}</li>
<li>{link('https://bovone.com/network', 'BOVONE – sieć przedstawicieli')}</li>
<li>{link('https://www.rcnsolutions.it/en/kilns/', 'RCN SOLUTIONS – piece')}</li>
<li>{link('https://www.skillglassmachinery.com/en/skill-e-d-vertical-cnc-center/', 'SKILLGLASS – centrum CNC')}</li>
<li>{link('https://www.mazzaroppi.com/en/about/', 'Mazzaroppi Engineering')}</li>
<li>{link('https://www.lovatif.com/en/company', 'Lovati Fratelli')}</li>
<li>{link('https://www.rbbimola.com/en/', 'RBB')}</li>
<li>{link('https://www.nuovaoxidal.com/en/company-profile/', 'Nuova Oxidal')}</li>
<li>{link('http://www.fpgroup-italia.com/it-it/azienda', 'Alfema')}</li>
</ul>
</section>""",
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
