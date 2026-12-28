# -*- coding: utf-8 -*-
# Varie le vocabulaire (RAF, DAF, gestion administrative et financière externalisée, direction financière,
# contrôle de gestion…) pour éviter la répétition d'une même formule sur tout le site. Idempotent.
import os, re, glob
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
def rd(n): return open(os.path.join(PUB, n), encoding='utf-8').read()
def wr(n, s): open(os.path.join(PUB, n), 'w', encoding='utf-8').write(s)

INTRO = {
 "A": ("Une direction financière indépendante", "Une PME a besoin de chiffres fiables pour décider, sans forcément pouvoir financer un directeur administratif et financier à temps plein. Je prends ce rôle quelques heures par mois : je structure le suivi, je tiens les outils à jour et je présente les chiffres à la direction."),
 "B": ("La gestion financière externalisée, concrètement", "Externaliser sa gestion administrative et financière, c'est confier à une professionnelle indépendante ce qu'un cadre salarié ferait : suivre la trésorerie, tenir les tableaux de bord, préparer les clôtures. Vous ne payez que le temps réellement passé."),
 "C": ("Des chiffres fiables pour décider", "Beaucoup de dirigeants pilotent encore leur entreprise avec le relevé bancaire comme seul indicateur. Une responsable administrative et financière externalisée met en place des outils simples et présente chaque mois des chiffres fiables à la direction."),
 "D": ("Un contrôle de gestion à la juste mesure", "Le contrôle de gestion et le suivi financier ne demandent pas toujours un poste à temps plein. En tant que RAF indépendante, j'interviens au volume dont vous avez besoin, en lien avec votre expert-comptable."),
}
# slug: (h1, titre Google, intertitre des missions, rôle « En bref », intro)
VILLES = {
 "rennes": ("RAF et DAF externalisée à Rennes", "RAF et DAF externalisée à Rennes (35000)", "Missions de RAF et DAF à Rennes", "RAF et DAF externalisée : pilotage financier et gestion administrative", "A"),
 "cesson-sevigne": ("Direction financière externalisée à Cesson-Sévigné", "Direction financière externalisée à Cesson-Sévigné", "Les missions les plus demandées à Cesson-Sévigné", "Direction financière externalisée : projets, marges, trésorerie", "C"),
 "saint-gregoire": ("Gestion administrative et financière externalisée à Saint-Grégoire", "Gestion financière externalisée à Saint-Grégoire (35760)", "Ce que je prends en charge à Saint-Grégoire", "Gestion administrative et financière externalisée", "B"),
 "bruz": ("RAF indépendante à Bruz et dans le sud de Rennes", "RAF indépendante à Bruz (35170)", "Mes missions de RAF à Bruz", "Gestionnaire administrative et financière indépendante", "D"),
 "vitre": ("Contrôle de gestion et DAF externalisée à Vitré", "Contrôle de gestion et DAF externalisée à Vitré", "Coûts, marges, trésorerie : les missions à Vitré", "DAF externalisée et contrôle de gestion", "C"),
 "chantepie": ("Responsable administrative et financière externalisée à Chantepie", "RAF externalisée à Chantepie (35135)", "Mes missions à Chantepie", "RAF externalisée, renfort du service comptable et financier", "B"),
 "laval": ("RAF et DAF indépendante à Laval", "RAF et DAF indépendante à Laval (53000)", "Missions de RAF et DAF à Laval", "RAF et DAF indépendante : pilotage et gestion financière", "A"),
 "change": ("DAF externalisée à Changé et à la Technopole", "DAF externalisée à Changé (53810)", "Ce que je fais pour les entreprises de Changé", "Direction administrative et financière externalisée", "D"),
 "saint-berthevin": ("Gestion financière externalisée à Saint-Berthevin", "Gestion financière externalisée à Saint-Berthevin", "Les missions les plus utiles à Saint-Berthevin", "Gestion financière externalisée : coûts, marges, poste clients", "C"),
 "la-gravelle": ("RAF externalisée à La Gravelle", "RAF externalisée à La Gravelle (53410)", "Mes missions au parc des Pavés et alentour", "Gestionnaire administrative indépendante et RAF externalisée", "B"),
}
POLES = {
 "eurorennes": ("Direction administrative et financière externalisée à EuroRennes", "DAF externalisée EuroRennes, quartier de la gare"),
 "la-courrouze": ("Missions de RAF externalisée à La Courrouze (Saint-Jacques-de-la-Lande)", "RAF externalisée à La Courrouze, Saint-Jacques"),
 "atalante": ("DAF indépendante pour les start-up d'Atalante et ViaSilva", "DAF indépendante pour start-up, Atalante et ViaSilva"),
 "champeaux-route-de-lorient": ("Contrôle de gestion et RAF externalisée à Champeaux et route de Lorient", "Contrôle de gestion externalisé, Champeaux et Lorient"),
 "laval-gare": ("DAF externalisée dans le quartier de la gare de Laval", "DAF externalisée, quartier de la gare de Laval"),
}
PAGES = {  # h1 des pages principales
 "index.html": ("<h1>RAF et DAF indépendante</h1>", "<h1>RAF et DAF indépendante</h1>"),
 "entreprises.html": ("<h1>RAF et DAF indépendante pour les PME et ETI</h1>", "<h1>Direction administrative et financière externalisée pour les PME et ETI</h1>"),
 "prestations.html": ("<h1>RAF et DAF externalisée : missions et tarif</h1>", "<h1>Gestion administrative et financière externalisée : missions et tarif</h1>"),
 "rennes-metropole.html": ("<h1>RAF et DAF externalisée à Rennes, Laval et partout en France</h1>", "<h1>RAF externalisée à Rennes, Laval et partout en France</h1>"),
 "poles-affaires.html": ("<h1>RAF et DAF externalisée dans les pôles d'affaires de Rennes et Laval</h1>", "<h1>Direction financière externalisée dans les pôles d'affaires de Rennes et Laval</h1>"),
 "faq.html": ("<h1>Questions fréquentes sur la RAF et la DAF externalisée</h1>", "<h1>Questions fréquentes sur la gestion financière externalisée</h1>"),
}

def run():
    for k, (h1, _t, mh2, role, intro) in VILLES.items():
        n = f"raf-externalise-{k}.html"; s = rd(n)
        s = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', s, count=1)
        s = re.sub(r'<h2>Missions de RAF et DAF à [^<]*</h2>|<h2>(?:Les missions|Ce que je|Mes missions|Coûts, marges)[^<]*</h2>(?=\s*<ul>)', f'<h2>{mh2}</h2>', s, count=1)
        s = re.sub(r'(<dt>Rôle</dt><dd>)[^<]*(</dd>)', rf'\g<1>{role}\2', s, count=1)
        ih2, ip = INTRO[intro]
        for t, p in INTRO.values():
            s = s.replace(f"<h2>{t}</h2>\n        <p>{p}</p>", f"<h2>{ih2}</h2>\n        <p>{ip}</p>")
        wr(n, s)
    for k, (h1, _t) in POLES.items():
        n = f"raf-externalise-{k}.html"; s = rd(n)
        s = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', s, count=1); wr(n, s)
    for n, (a, b) in PAGES.items():
        s = rd(n); wr(n, s.replace(a, b))
    # Accueil : bloc local et textes
    s = rd("index.html")
    s = s.replace("RAF et DAF indépendante à Rennes, Cesson-Sévigné, Saint-Grégoire et Laval", "Gestion financière externalisée à Rennes, Cesson-Sévigné, Saint-Grégoire et Laval")
    s = s.replace("Je prends en charge la fonction administrative et financière de votre entreprise quelques heures par mois :",
                  "Responsable administrative et financière indépendante, je prends en charge la gestion financière de votre entreprise au volume dont vous avez besoin :")
    s = s.replace("<h2>Une direction financière sans recrutement</h2>", "<h2>Une gestion financière externalisée, sans recrutement</h2>")
    wr("index.html", s)
    s = rd("entreprises.html")
    s = s.replace("<h2>Pourquoi faire appel à une RAF ou DAF indépendante</h2>", "<h2>Pourquoi externaliser la direction financière</h2>")
    wr("entreprises.html", s)
    # En-tête et pied de page de toutes les pages
    for f in glob.glob(os.path.join(PUB, "*.html")):
        s = open(f, encoding='utf-8').read()
        s = re.sub(r'<small>[^<]*· Rennes, Laval et à distance</small>', '<small>RAF · DAF · Gestion financière externalisée · Rennes, Laval</small>', s, count=1)
        s = s.replace('<li><a href="/entreprises">RAF / DAF pour PME</a></li>', '<li><a href="/entreprises">Direction financière des PME</a></li>')
        s = s.replace('<li><a href="/raf-externalise-laval">RAF externalisée Laval</a></li>', '<li><a href="/raf-externalise-laval">DAF indépendante Laval</a></li>')
        s = s.replace('<li><a href="/prestations">Missions et tarif</a></li>', '<li><a href="/prestations">Gestion financière externalisée</a></li>')
        open(f, 'w', encoding='utf-8').write(s)

if __name__ == "__main__":
    run(); print("ok")
