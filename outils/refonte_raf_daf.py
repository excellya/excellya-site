# -*- coding: utf-8 -*-
# Repositionnement RAF / DAF externalisée (décembre 2026) : pages villes et pôles, pages principales, liens.
import os, re, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from lieux import LIEUX
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
D = "https://www.excellya.fr"
def rd(n): return open(os.path.join(PUB, n), encoding='utf-8').read()
def wr(n, s): open(os.path.join(PUB, n), 'w', encoding='utf-8').write(s)
TPL = rd('assistante-administrative-cesson-sevigne.html')

def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def card(t, body): return f'<div class="card"><h3>{t}</h3>{body}</div>'
def bref(rows): return '<div class="card bref"><span class="ref">En bref</span><dl>' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows) + '</dl></div>\n    '
TARIF = card("Tarif", "<p><b>40 € HT de l'heure</b> (48 € TTC), au temps réel, ajusté au quart d'heure, sans engagement ni durée minimale.</p><a class=\"more\" href=\"/cout-raf-daf-externalise\">Comparer avec un recrutement →</a>")
PROCESS = """        <h2>Comment se déroule une mission</h2>
        <ol>
          <li><b>Un premier échange</b> pour faire le point sur vos chiffres, vos outils et vos priorités.</li>
          <li><b>Un devis</b> avec le périmètre de la mission et une estimation des heures par mois.</li>
          <li><b>La mise en place</b> : accès à vos outils, premiers tableaux de bord, calendrier des points.</li>
          <li><b>Le suivi</b> : un point régulier avec la direction et une facture au temps réellement passé.</li>
        </ol>"""
LIENS_VILLE = {
 "rennes": [("Facturation électronique à Rennes", "/facturation-electronique-rennes"), ("Formation Excel à Rennes", "/formation-excel-rennes"), ("EuroRennes", "/raf-externalise-eurorennes"), ("La Courrouze", "/raf-externalise-la-courrouze"), ("Champeaux et route de Lorient", "/raf-externalise-champeaux-route-de-lorient")],
 "cesson-sevigne": [("Facturation électronique à Cesson-Sévigné", "/facturation-electronique-cesson-sevigne"), ("Formation Excel à Cesson-Sévigné", "/formation-excel-cesson-sevigne"), ("Start-up d'Atalante et ViaSilva", "/raf-externalise-atalante")],
 "saint-gregoire": [("Cabinets libéraux à Saint-Grégoire", "/cabinet-liberal-saint-gregoire"), ("Formation Excel à Saint-Grégoire", "/formation-excel-saint-gregoire")],
 "laval": [("Quartier de la gare de Laval", "/raf-externalise-laval-gare"), ("Changé et la Technopole", "/raf-externalise-change")],
 "bruz": [("Formation Excel à Bruz", "/formation-excel-bruz")], "vitre": [("Formation Excel à Vitré", "/formation-excel-vitre")],
}
POLES = [("EuroRennes et quartier de la gare", "/raf-externalise-eurorennes"), ("La Courrouze", "/raf-externalise-la-courrouze"), ("Atalante Beaulieu et ViaSilva", "/raf-externalise-atalante"),
         ("Champeaux et route de Lorient", "/raf-externalise-champeaux-route-de-lorient"), ("Parc Edonia (Saint-Grégoire)", "/raf-externalise-saint-gregoire"), ("Quartier de la gare de Laval", "/raf-externalise-laval-gare"), ("Technopole (Changé)", "/raf-externalise-change")]

def section(slug, crumb, ref, h1, lead, rows, left, right, cta):
    btns = "".join(f'<a class="btn {"solid" if i == 0 else "ghost"}" href="{h}">{t}</a>' for i, (t, h) in enumerate(cta))
    return f'''<section class="view" id="v-{slug}" data-nav="rennes-metropole">
  <div class="wrap">
    <p class="crumb">{crumb}</p>
    <div class="sec-head" style="margin-top:12px">
      <span class="ref">{ref}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    {bref(rows)}<div class="grid2">
      <div class="prose">
{left}
      </div>
      <div class="stack">
        {right}
      </div>
    </div>
    <div class="cta-row block" style="margin-top:40px">{btns}</div>
  </div>
</section>
'''
def write_page(slug, main):
    s = TPL; a = s.index('<main>') + 6; b = s.index('</main>')
    s = s[:a] + "\n" + main + "\n" + s[b:]
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{D}/{slug}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{D}/{slug}">', s, count=1)
    s = s.replace('class="block seo-faq"', 'class="block seo-faq-old"')
    s = re.sub(r'<div class="block seo-faq-old">.*?</div>\s*</div>', '', s, flags=re.S)
    wr(slug + ".html", s)

# 1. Pages villes et pôles
for k, d in LIEUX.items():
    slug = "raf-externalise-" + k
    if d["kind"] == "ville":
        rows = [("Pour qui", "PME, ETI, TPE, sièges et cabinets libéraux"), ("Rôle", "RAF et DAF à temps partagé : pilotage financier et gestion administrative"), ("Zone", f"{d['nom']} et alentours, sur site ou à distance"), ("Tarif", "40 € HT de l'heure, sans engagement"), ("Interlocutrice", "Anne Machon, DECF (Bac+4)")]
        left = f"""        <h2>Une fonction financière à temps partagé</h2>
        <p>Une PME a besoin de chiffres fiables pour décider, sans forcément pouvoir financer un directeur administratif et financier à temps plein. Je prends ce rôle quelques heures par mois : je structure le suivi, je tiens les outils à jour et je présente les chiffres à la direction.</p>
        <h2>{d['local_titre']}</h2>
        {d['local']}
        <h2>Missions de RAF et DAF à {d['nom']}</h2>
        {ul(d['missions'])}
{PROCESS}"""
        right = card(*d["carte"]) if isinstance(d["carte"], tuple) else ""
        right = card(d["carte"][0], f"<p>{d['carte'][1]}</p>")
        if k in LIENS_VILLE: right += "\n        " + card(f"Aussi à {d['nom']}", ul([f'<a href="{h}">{t}</a>' for t, h in LIENS_VILLE[k]]))
        right += "\n        " + TARIF
        main = section(slug, f'<a href="/rennes-metropole">Villes</a> › {d["nom"]}', f"{d['nom']} · {d['cp']} · {d['dep']}",
                       f"RAF et DAF externalisée à {d['nom']}", d["lead"], rows, left, right, [(f"Demander un devis à {d['nom']}", "/contact"), ("Toutes les villes", "/rennes-metropole")])
    else:
        right = TARIF + "\n        " + card("Autres pôles d'affaires", ul([f'<a href="{h}">{t}</a>' for t, h in POLES if h != "/" + slug]) + '<a class="more" href="/poles-affaires">Tous les pôles →</a>')
        main = section(slug, f'<a href="/rennes-metropole">Villes</a> › <a href="/poles-affaires">Pôles d\'affaires</a> › {d["nom"]}', d["ref"], d["h1"], d["lead"], d["bref"], d["corps"], right,
                       [("Parler de votre besoin", "/contact"), (f"RAF externalisée à {LIEUX[d['ville']]['nom']}", "/raf-externalise-" + d["ville"])])
    write_page(slug, main)

# 2. Anciennes pages supprimées
OLD = {f"assistante-administrative-{k}": f"raf-externalise-{k}" for k in LIEUX}
OLD.update({"secretaire-independante-rennes": "raf-externalise-rennes", "secretaire-independante-cesson-sevigne": "raf-externalise-cesson-sevigne",
            "secretaire-independante-saint-gregoire": "raf-externalise-saint-gregoire", "cout-assistante-externalisee": "cout-raf-daf-externalise"})
if os.path.exists(os.path.join(PUB, "cout-assistante-externalisee.html")):
    s = rd("cout-assistante-externalisee.html").replace('id="v-cout-assistante-externalisee"', 'id="v-cout-raf-daf-externalise"')
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{D}/cout-raf-daf-externalise">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{D}/cout-raf-daf-externalise">', s, count=1)
    wr("cout-raf-daf-externalise.html", s)
for old in OLD:
    p = os.path.join(PUB, old + ".html")
    if os.path.exists(p): os.remove(p)
red = rd("_redirects")
for old, new in OLD.items():
    line = f"/{old} /{new} 301"
    if line not in red: red += line + "\n"
wr("_redirects", red)
print("pages lieux :", len(LIEUX), "· supprimées :", len(OLD))
