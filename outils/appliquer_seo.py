# -*- coding: utf-8 -*-
# Applique les métadonnées SEO/GEO (seo_data.py) aux pages de public/. Idempotent.
import re, json, html, os, sys, glob, datetime
sys.path.insert(0, os.path.dirname(__file__))
from seo_data import *
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
TODAY = datetime.date.today().isoformat()
ORG = D + "/#entreprise"; PERSON = D + "/#anne-machon"; SITE = D + "/#site"

def esc(s): return html.escape(s, quote=True)
def text(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

SERVICES = ["RAF indépendante", "DAF indépendante", "Prévisionnel et suivi de trésorerie", "Tableaux de bord et contrôle de gestion",
            "Gestion du poste clients et recouvrement amiable", "Préparation des clôtures avec l'expert-comptable",
            "Accompagnement à la facturation électronique", "Formation Excel en entreprise"]
AREAS = [{"@type": "City", "name": v, "containedInPlace": {"@type": "AdministrativeArea", "name": d}} for v, cp, d in CITIES.values()] + \
        [{"@type": "AdministrativeArea", "name": "Ille-et-Vilaine"}, {"@type": "AdministrativeArea", "name": "Mayenne"}, {"@type": "Country", "name": "France"}]
PRICE = {"@type": "UnitPriceSpecification", "price": 40, "priceCurrency": "EUR", "unitText": "heure", "valueAddedTaxIncluded": False}

org = {"@type": ["ProfessionalService", "LocalBusiness"], "@id": ORG, "name": "Excellya",
       "alternateName": ["Excellya – Anne Machon, RAF et DAF externalisée", "Excellya – gestionnaire administrative et financière indépendante"],
       "description": "RAF et DAF indépendante pour PME, ETI, TPE et cabinets libéraux : trésorerie, tableaux de bord, contrôle de gestion, clôtures. Interventions sur site en Ille-et-Vilaine et en Mayenne (Rennes, Laval), et à distance partout en France.",
       "url": D + "/", "logo": D + "/logo.png", "image": D + "/og-image.jpg",
       "telephone": "+33 6 77 16 04 58", "email": "contact.excellya@gmail.com",
       "address": {"@type": "PostalAddress", "addressLocality": "Port-Brillet", "postalCode": "53410", "addressRegion": "Pays de la Loire", "addressCountry": "FR"},
       "founder": {"@id": PERSON}, "employee": {"@id": PERSON}, "sameAs": [LINKEDIN],
       "priceRange": "40 € HT/h", "currenciesAccepted": "EUR", "areaServed": AREAS,
       "knowsAbout": ["Direction administrative et financière", "Trésorerie", "Prévisionnel", "Contrôle de gestion", "Tableaux de bord", "Facturation électronique", "Microsoft Excel", "Clôtures comptables"],
       "identifier": {"@type": "PropertyValue", "propertyID": "SIRET", "value": "91025845800025"},
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Prestations Excellya", "itemListElement": [
           {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}, "priceSpecification": PRICE} for s in SERVICES]}}
person = {"@type": "Person", "@id": PERSON, "name": "Anne Machon", "jobTitle": "Gestionnaire administrative et financière indépendante, RAF et DAF externalisée",
          "worksFor": {"@id": ORG}, "url": D + "/qui-suis-je", "sameAs": [LINKEDIN],
          "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "DECF – Diplôme d'études comptables et financières", "credentialCategory": "Diplôme de niveau Bac+4"},
          "knowsAbout": ["Gestion financière", "Comptabilité d'entreprise", "Contrôle de gestion", "Trésorerie", "Microsoft Excel"]}
website = {"@type": "WebSite", "@id": SITE, "url": D + "/", "name": "Excellya", "inLanguage": "fr-FR", "publisher": {"@id": ORG}}

COORDS = {"rennes": (48.1147, -1.6794), "cesson-sevigne": (48.1211, -1.6033), "saint-gregoire": (48.1517, -1.6850)}
KIND_TYPE = {"home": "WebPage", "service": "WebPage", "collection": "CollectionPage", "faqpage": "FAQPage", "contact": "ContactPage", "about": "AboutPage", "page": "WebPage", "article": "WebPage"}

def faq_html(faq):
    items = "\n".join(f'      <details><summary>{esc(q)}</summary><div class="ans"><p>{esc(a)}</p></div></details>' for q, a in faq)
    return f'''<div class="block seo-faq">
      <h2 style="margin-bottom:16px">Questions fréquentes</h2>
{items}
    </div>
    '''

def bref_html(d, page):
    ville = CITIES[d["city"]][0]
    if page.startswith("formation-excel"):
        rows = [("Lieu", f"Dans vos locaux à {ville}, ou en visio"), ("Format", "Individuel ou petit groupe, séances de 2 à 3 h"), ("Niveau", "Du débutant à l'avancé, sur vos propres fichiers"), ("Tarif", "Sur devis"), ("Formatrice", "Anne Machon, DECF (Bac+4)")]
    else:
        rows = [("Zone", f"{ville} et alentours, sur site ou à distance"), ("Tarif", "40 € HT de l'heure, sans engagement"), ("Missions", "Trésorerie, tableaux de bord, contrôle de gestion, clôtures"), ("Interlocutrice", "Anne Machon, DECF (Bac+4)"), ("Contact", "06 77 16 04 58")]
    dl = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
    return f'<div class="card bref"><span class="ref">En bref</span><dl>{dl}</dl></div>\n    '

BREF_CSS = ".bref{margin-bottom:28px}.bref dl{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;margin:6px 0 0}.bref dt{font:500 .78rem/1.6 var(--f-nav);text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}.bref dd{margin:0;font-weight:500}.seo-faq details{margin-top:10px}@media (max-width:520px){.bref dl{grid-template-columns:1fr;gap:0}.bref dd{margin-bottom:8px}}"

def graph(page, d, s, title, desc, canon):
    kind = d.get("kind", "page")
    crumbs = [("Accueil", "/")] + d.get("crumbs", []) + ([] if page == "index" else [(text(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1)), "/" + page)])
    bc = {"@type": "BreadcrumbList", "@id": canon + "#ariane", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": D + (p if p != "/" else "/")} for i, (n, p) in enumerate(crumbs)]}
    wp = {"@type": KIND_TYPE[kind], "@id": canon + "#page", "url": canon, "name": title.replace(" | Excellya", ""), "description": desc,
          "isPartOf": {"@id": SITE}, "about": {"@id": ORG}, "inLanguage": "fr-FR", "dateModified": TODAY, "breadcrumb": {"@id": bc["@id"]}}
    if kind == "about": wp["mainEntity"] = {"@id": PERSON}
    nodes = [org, person, website, wp, bc]
    faq = list(d.get("faq", []))
    if kind == "faqpage":
        faq = [(text(q), text(a)) for q, a in re.findall(r'<details[^>]*><summary>(.*?)</summary><div class="ans">(.*?)</div></details>', s, re.S)]
        wp["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
    elif faq:
        wp["@type"] = [KIND_TYPE[kind], "FAQPage"]
        wp["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
    if d.get("service"):
        name, stype = d["service"]
        svc = {"@type": "Service", "@id": canon + "#service", "name": name, "serviceType": stype, "provider": {"@id": ORG},
               "description": desc, "offers": {"@type": "Offer", "priceSpecification": PRICE} if "formation" not in name.lower() else {"@type": "Offer", "description": "Sur devis"}}
        if d.get("city"):
            v, cp, dep = CITIES[d["city"]]
            svc["areaServed"] = {"@type": "City", "name": v, "address": {"@type": "PostalAddress", "postalCode": cp, "addressLocality": v, "addressCountry": "FR"}, "containedInPlace": {"@type": "AdministrativeArea", "name": dep}}
            if d.get("place"): svc["areaServed"] = {"@type": "Place", "name": d["place"], "containedInPlace": svc["areaServed"]}
            elif d["city"] in COORDS: svc["areaServed"]["geo"] = {"@type": "GeoCoordinates", "latitude": COORDS[d["city"]][0], "longitude": COORDS[d["city"]][1]}
        else:
            svc["areaServed"] = AREAS
        nodes.append(svc)
    if kind == "article":
        h1 = text(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1))
        nodes.append({"@type": "Article", "@id": canon + "#article", "headline": h1, "description": desc, "author": {"@id": PERSON}, "publisher": {"@id": ORG},
                      "datePublished": PUBLISHED, "dateModified": TODAY, "image": D + "/og-image.jpg", "mainEntityOfPage": {"@id": wp["@id"]}, "inLanguage": "fr-FR"})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(",", ":")) + '</script>'

def insert_in_section(s, block, before_cta=True):
    a = s.index('<main>'); b = s.index('</main>')
    m = s[a:b]
    if before_cta and '<div class="cta-row block"' in m:
        i = m.rindex('<div class="cta-row block"')
    else:
        e = m.rindex('</section>')
        k = e; n = 2 if 'class="view photo"' in m else 1
        for _ in range(n): k = m.rindex('</div>', 0, k)
        i = k
    m = m[:i] + block + m[i:]
    return s[:a] + m + s[b:]

for path in sorted(glob.glob(os.path.join(PUB, '*.html'))):
    page = os.path.basename(path)[:-5]
    s = open(path, encoding='utf-8').read()
    if page == '404':
        open(path, 'w', encoding='utf-8').write(re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)); continue
    d = P.get(page, {})
    canon = D + ('/' if page == 'index' else '/' + page)
    title = d.get("title") or re.search(r'<title>(.*?)</title>', s).group(1)
    desc = d.get("desc")
    if not desc and d.get("city"):
        v = CITIES[d["city"]][0]
        desc = (f"Formation Excel à {v} sur vos propres fichiers : formules de gestion, tableaux croisés dynamiques, tableaux de bord. Dans vos locaux ou en visio."
                if page.startswith("formation-excel") else
                f"Assistante administrative indépendante à {v} : facturation, relances, trésorerie, tableaux de bord. Sur site ou à distance, 40 € HT/h, sans engagement.")
    if not desc: desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    # head
    s = re.sub(r'<title>.*?</title>', '<title>' + esc(title).replace('&#x27;', "'") + '</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + esc(desc) + '">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + esc(title) + '">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + esc(desc) + '">', s, count=1)
    s = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="' + ('article' if d.get("kind") == "article" else 'website') + '">', s, count=1)
    s = re.sub(r'\n<meta property="og:(image|site_name)[^>]*>|\n<meta name="(twitter:[a-z]+|geo\.[a-z]+|author|theme-color)"[^>]*>|\n<link rel="apple-touch-icon"[^>]*>', '', s)
    extra = ('\n<meta property="og:site_name" content="Excellya">\n<meta property="og:image" content="' + D + '/og-image.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">'
             '\n<meta name="twitter:card" content="summary_large_image">\n<meta name="author" content="Anne Machon">\n<meta name="geo.region" content="FR-53">\n<meta name="geo.placename" content="Port-Brillet">'
             '\n<meta name="theme-color" content="#393731">\n<link rel="apple-touch-icon" href="/logo.png">')
    s = s.replace('<meta property="og:locale" content="fr_FR">', '<meta property="og:locale" content="fr_FR">' + extra, 1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', graph(page, d, s, title, desc, canon) + '\n</head>', 1)
    if BREF_CSS not in s: s = s.replace('</style>', BREF_CSS + '\n</style>', 1)
    # body : bloc "En bref" et FAQ (une seule fois)
    if d.get("city") and 'class="card bref"' not in s:
        a = s.index('<div class="grid2">', s.index('<main>'))
        s = s[:a] + bref_html(d, page) + s[a:]
    s = re.sub(r'<div class="block seo-faq">.*?\n    </div>\n    ', '', s, flags=re.S)
    if d.get("faq"):
        s = insert_in_section(s, faq_html(d["faq"]))
    # articles : auteur et dates visibles
    if d.get("kind") == "article" and '<time' not in s:
        s = re.sub(r'<p class="meta ref"><span>Par Anne Machon</span>',
                   '<p class="meta ref"><span>Par <a href="/qui-suis-je">Anne Machon</a>, DECF</span><span>Publié le <time datetime="2026-11-11">11 novembre 2026</time></span><span>Mis à jour le <time datetime="' + TODAY + '">' +
                   datetime.date.fromisoformat(TODAY).strftime('%d/%m/%Y') + '</time></span>', s, count=1)
    open(path, 'w', encoding='utf-8').write(s)
    print('%-46s %2d | %s' % (page, len(title), title))

# sitemap
urls = [D + ('/' if p == 'index' else '/' + p) for p in sorted(os.path.basename(x)[:-5] for x in glob.glob(os.path.join(PUB, '*.html'))) if p != '404']
urls.sort(key=lambda u: (u != D + '/', u))
open(os.path.join(PUB, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
