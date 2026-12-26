# -*- coding: utf-8 -*-
# Pages renforcées pour le secteur rennais : Rennes, Cesson-Sévigné, Saint-Grégoire.
# Réécrit le contenu principal des 3 pages villes et crée les pages service × ville.
import os, re
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
D = "https://www.excellya.fr"
TPL = open(os.path.join(PUB, 'assistante-administrative-rennes.html'), encoding='utf-8').read()

def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def card(t, body): return f'<div class="card"><h3>{t}</h3>{body}</div>'
def bref(rows): return '<div class="card bref"><span class="ref">En bref</span><dl>' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows) + '</dl></div>\n    '

def page(slug, crumbs, ref, h1, lead, left, right, cta, bref_rows=None, after=""):
    cr = " › ".join(f'<a href="{p}">{n}</a>' for n, p in crumbs) + " › " + crumbs[-1][2] if False else \
         " › ".join([f'<a href="{p}">{n}</a>' for n, p in crumbs[:-1]] + [crumbs[-1][0]])
    btns = "".join(f'<a class="btn {"solid" if i == 0 else "ghost"}" href="{h}">{t}</a>' for i, (t, h) in enumerate(cta))
    return f'''<section class="view" id="v-{slug}" data-nav="rennes-metropole">
  <div class="wrap">
    <p class="crumb">{cr}</p>
    <div class="sec-head" style="margin-top:12px">
      <span class="ref">{ref}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    {bref(bref_rows) if bref_rows else ""}<div class="grid2">
      <div class="prose">
{left}
      </div>
      <div class="stack">
{right}
      </div>
    </div>
{after}    <div class="cta-row block" style="margin-top:40px">{btns}</div>
  </div>
</section>
'''

def write(slug, main_html, title="Excellya"):
    s = TPL
    a = s.index('<main>') + 6; b = s.index('</main>')
    s = s[:a] + "\n" + main_html + "\n" + s[b:]
    canon = D + "/" + slug
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{canon}">', s, count=1)
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1)
    open(os.path.join(PUB, slug + ".html"), "w", encoding="utf-8").write(s)

TARIF_CARD = card("Tarif", "<p><b>40 € HT de l'heure</b> (48 € TTC), au temps réel, ajusté au quart d'heure, sans engagement ni durée minimale.</p><a class=\"more\" href=\"/cout-assistante-externalisee\">Comparer avec un salarié →</a>")
PROCESS = """        <h2>Comment ça se passe</h2>
        <ol>
          <li><b>Un premier échange</b>, par téléphone ou en visio, pour lister les tâches à confier et leur volume.</li>
          <li><b>Un devis détaillé</b>, avec le contenu de la mission et une estimation des heures.</li>
          <li><b>La mise en place</b> : accès à vos outils, dossier partagé, point de démarrage dans vos locaux si vous le souhaitez.</li>
          <li><b>Le suivi</b> : un point régulier, à la fréquence que vous choisissez, et une facture au temps réellement passé.</li>
        </ol>"""

def services_links(city_slug, ville, items):
    return card(f"Mes services à {ville}", ul([f'<a href="{h}">{t}</a>' for t, h in items]))

# ---------- RENNES ----------
R_LINKS = [("Assistante administrative à Rennes", "/assistante-administrative-rennes"), ("Secrétaire indépendante à Rennes", "/secretaire-independante-rennes"),
           ("RAF externalisée à Rennes", "/raf-externalise-rennes"), ("Facturation électronique à Rennes", "/facturation-electronique-rennes"), ("Formation Excel à Rennes", "/formation-excel-rennes")]
C_LINKS = [("Assistante administrative à Cesson-Sévigné", "/assistante-administrative-cesson-sevigne"), ("Secrétaire indépendante à Cesson-Sévigné", "/secretaire-independante-cesson-sevigne"),
           ("Facturation électronique à Cesson-Sévigné", "/facturation-electronique-cesson-sevigne"), ("Formation Excel à Cesson-Sévigné", "/formation-excel-cesson-sevigne")]
G_LINKS = [("Assistante administrative à Saint-Grégoire", "/assistante-administrative-saint-gregoire"), ("Secrétaire indépendante à Saint-Grégoire", "/secretaire-independante-saint-gregoire"),
           ("Gestion administrative des cabinets libéraux à Saint-Grégoire", "/cabinet-liberal-saint-gregoire"), ("Formation Excel à Saint-Grégoire", "/formation-excel-saint-gregoire")]

PAGES = {}
PAGES["assistante-administrative-rennes"] = page("assistante-administrative-rennes",
 [("Villes", "/rennes-metropole"), ("Rennes", "")], "Rennes · 35000 · Ille-et-Vilaine",
 "Assistante administrative indépendante à Rennes",
 "Facturation, relances, trésorerie, tableaux de bord, préparation des bilans : je prends en charge la gestion administrative des PME, indépendants et professions libérales de Rennes, quelques heures par mois ou sur un projet ponctuel, sans engagement.",
 """        <h2>Un renfort administratif sans recruter</h2>
        <p>À Rennes, beaucoup d'entreprises ont un besoin administratif réel mais trop petit pour un poste : la facturation prend une journée par mois, les relances s'accumulent, le dossier du comptable se prépare dans l'urgence. Je m'occupe de ces tâches au temps passé, sur devis, avec vos outils.</p>
        <p>Je suis diplômée du DECF (Bac+4) et j'ai travaillé en cabinet comptable, en association et en PME. Je ne me limite donc pas au secrétariat : je peux aussi tenir un suivi de trésorerie, construire des tableaux de bord ou jouer le rôle de RAF externalisée.</p>
        <h2>Les entreprises rennaises que j'accompagne</h2>
        <ul>
          <li><b>Quartiers d'affaires</b> : EuroRennes autour de la gare, Atalante Beaulieu, Atalante Champeaux et Villejean, où sont installées de nombreuses sociétés de services, de conseil et du numérique.</li>
          <li><b>Zones d'activités</b> : l'Écopôle Sud-Est, la ZI Nord vers Saint-Grégoire, les zones de Saint-Sulpice et de la route de Lorient, avec leurs PME industrielles, grossistes et artisans.</li>
          <li><b>Centre-ville et quartiers</b> : cabinets d'avocats, d'architectes, d'experts et professions de santé, du Colombier à l'Alma, de Saint-Hélier à Cleunay et La Courrouze.</li>
        </ul>
        <h2>Missions fréquentes à Rennes</h2>
        <ul>
          <li>Facturation clients, relance des impayés et suivi des encaissements</li>
          <li>Commandes, contrôle et règlement des factures fournisseurs</li>
          <li>Suivi de trésorerie, pointage bancaire et tableaux de bord mensuels</li>
          <li>Préparation du dossier de bilan et interface avec l'expert-comptable</li>
          <li>Passage à la facturation électronique, obligatoire pour l'émission des factures des PME en septembre 2027</li>
        </ul>
""" + PROCESS,
 "        " + services_links("rennes", "Rennes", R_LINKS) + "\n        " +
 card("Sur place à Rennes ou à distance", "<p>Je travaille surtout à distance, avec vos outils. Pour un lancement, un point mensuel ou une récupération de documents, je viens dans vos locaux à Rennes : par l'A81, depuis Port-Brillet, c'est moins d'une heure de route.</p>") + "\n        " + TARIF_CARD,
 [("Demander un devis à Rennes", "/contact"), ("Cesson-Sévigné", "/assistante-administrative-cesson-sevigne"), ("Saint-Grégoire", "/assistante-administrative-saint-gregoire")])

PAGES["assistante-administrative-cesson-sevigne"] = page("assistante-administrative-cesson-sevigne",
 [("Villes", "/rennes-metropole"), ("Cesson-Sévigné", "")], "Cesson-Sévigné · 35510 · Ille-et-Vilaine",
 "Assistante administrative indépendante à Cesson-Sévigné",
 "Entreprises du numérique, de l'ingénierie et des services de Cesson-Sévigné : je reprends votre facturation, vos relances, vos notes de frais et vos tableaux de bord, pour que vos équipes restent concentrées sur leurs projets.",
 """        <h2>Libérer vos équipes de l'administratif</h2>
        <p>Dans une société de services ou une start-up cessonnaise, ce sont souvent les fondateurs ou les chefs de projet qui font la facturation, suivent les notes de frais et relancent les clients. Chaque heure passée là-dessus est une heure non facturée à vos clients.</p>
        <p>Je reprends ces tâches de façon régulière ou ponctuelle : un rythme mensuel pour la facturation et les relances, ou une mission courte pour remettre à plat un classement, un fichier clients ou un suivi de trésorerie.</p>
        <h2>Les pôles d'activité de Cesson-Sévigné</h2>
        <ul>
          <li><b>Atalante ViaSilva</b> et les Champs Blancs, avec leurs immeubles tertiaires desservis par le métro (stations Atalante et Cesson ViaSilva).</li>
          <li><b>Les zones d'activités</b> de la Rigourdière, de Bray, des Peupliers, du Bordage et du Grand Gué.</li>
          <li><b>L'Écopôle Sud-Est</b>, partagé avec Rennes et Chantepie.</li>
        </ul>
        <h2>Missions adaptées aux entreprises cessonnaises</h2>
        <ul>
          <li><b>Suivi commercial</b> : relance des devis, facturation au jalon, suivi des encaissements.</li>
          <li><b>Pilotage</b> : tableaux de bord d'activité et de trésorerie sous Excel, pour la direction ou les associés.</li>
          <li><b>Notes de frais</b> : collecte, contrôle et préparation pour le comptable.</li>
          <li><b>Facturation électronique</b> : choix de la plateforme, mise à jour des données clients, prise en main.</li>
        </ul>
""" + PROCESS,
 "        " + services_links("cesson-sevigne", "Cesson-Sévigné", C_LINKS) + "\n        " +
 card("Sur place ou en visio", "<p>Je me déplace à Cesson-Sévigné pour les réunions de lancement et la récupération de documents. Le reste se fait à distance, y compris avec des équipes en télétravail.</p>") + "\n        " + TARIF_CARD,
 [("Parler de votre besoin", "/contact"), ("Rennes", "/assistante-administrative-rennes"), ("Saint-Grégoire", "/assistante-administrative-saint-gregoire")])

PAGES["assistante-administrative-saint-gregoire"] = page("assistante-administrative-saint-gregoire",
 [("Villes", "/rennes-metropole"), ("Saint-Grégoire", "")], "Saint-Grégoire · 35760 · Ille-et-Vilaine",
 "Assistante administrative indépendante à Saint-Grégoire",
 "Sièges et agences du parc Edonia, PME des zones d'activités, commerces et cabinets de santé : j'accompagne les entreprises de Saint-Grégoire dans leur gestion administrative, sur place ou à distance.",
 """        <h2>Un pôle économique au nord de Rennes</h2>
        <p>Saint-Grégoire compte de nombreuses entreprises : bureaux du parc Edonia et du secteur Alphasis, PME et artisans des zones d'activités, commerces, et un pôle santé important. Leur besoin administratif est très variable : quelques heures par mois pour un cabinet, un renfort régulier pour une agence ou une PME.</p>
        <h2>Les secteurs que j'accompagne</h2>
        <ul>
          <li><b>Parc Edonia et Alphasis</b> : agences, centres d'affaires et sociétés de services.</li>
          <li><b>Zones d'activités</b> : ZAC du Champ Daguet, ZA du Pontay, ZA de la Brosse et ZI Nord, à la limite de Rennes.</li>
          <li><b>Professions de santé et libérales</b> : médecins, kinés, dentistes, avocats, experts.</li>
          <li><b>Commerces</b> : suivi des fournisseurs, des factures et du chiffre d'affaires.</li>
        </ul>
        <h2>Ce que je prends en charge</h2>
        <ul>
          <li>Contrôle et règlement des factures fournisseurs, gestion des litiges</li>
          <li>Facturation, suivi des règlements et relances</li>
          <li>Comparatif et renégociation des contrats (assurances, prestataires)</li>
          <li>Classement, numérisation et archivage</li>
          <li>Préparation des pièces pour le bilan ou la déclaration de l'AGA</li>
        </ul>
""" + PROCESS,
 "        " + services_links("saint-gregoire", "Saint-Grégoire", G_LINKS) + "\n        " +
 card("Confidentialité", "<p>Les documents sont traités avec discrétion, sur mon propre matériel. Les modalités sont précisées au devis selon votre activité, notamment pour les cabinets de santé.</p>") + "\n        " + TARIF_CARD,
 [("Demander un devis", "/contact"), ("Rennes", "/assistante-administrative-rennes"), ("Cesson-Sévigné", "/assistante-administrative-cesson-sevigne")])

# ---------- SERVICE × VILLE ----------
def svc(slug, crumbs, ref, h1, lead, bref_rows, left, right, cta):
    return page(slug, crumbs, ref, h1, lead, left, right, cta, bref_rows=bref_rows)

PAGES["secretaire-independante-rennes"] = svc("secretaire-independante-rennes",
 [("Villes", "/rennes-metropole"), ("Rennes", "/assistante-administrative-rennes"), ("Secrétaire indépendante", "")], "Rennes · Secrétariat",
 "Secrétaire indépendante à Rennes",
 "Devis, factures, courriers, classement, relances : une secrétaire indépendante pour les TPE, artisans et indépendants rennais, à l'heure et sans engagement.",
 [("Pour qui", "TPE, artisans, indépendants, associations"), ("Format", "À distance ou dans vos locaux à Rennes"), ("Tarif", "40 € HT de l'heure, au quart d'heure près"), ("Minimum", "Aucun : une heure suffit pour démarrer")],
 """        <h2>Votre secrétariat, sans embauche</h2>
        <p>Vous n'avez pas besoin d'une secrétaire à temps plein, mais l'administratif déborde sur vos soirées et vos week-ends. Je prends en charge votre secrétariat au temps passé : vous ne payez que les heures réellement travaillées sur votre dossier.</p>
        <h2>Les tâches que je reprends</h2>
        <ul>
          <li>Mise en forme et envoi des devis, suivi des acceptations</li>
          <li>Émission des factures et suivi des paiements</li>
          <li>Relances amiables des clients en retard</li>
          <li>Courriers, e-mails et démarches auprès des organismes</li>
          <li>Classement et numérisation des documents</li>
          <li>Préparation des pièces pour votre comptable</li>
        </ul>
        <h2>Ce que je ne fais pas</h2>
        <p>Je n'assure pas de permanence téléphonique et je ne tiens pas la comptabilité, qui est réservée aux experts-comptables. Je prépare en revanche le travail de votre cabinet et fais l'interface avec lui.</p>""",
 "        " + card("Pourquoi une secrétaire indépendante plutôt qu'une plateforme ?", "<p>Vous avez une seule interlocutrice, qui connaît votre activité et vos clients, et qui peut se déplacer à Rennes quand c'est utile.</p>") + "\n        " + services_links("rennes", "Rennes", R_LINKS) + "\n        " + TARIF_CARD,
 [("Demander un devis", "/contact"), ("Assistante administrative à Rennes", "/assistante-administrative-rennes")])

PAGES["raf-externalise-rennes"] = svc("raf-externalise-rennes",
 [("Villes", "/rennes-metropole"), ("Rennes", "/assistante-administrative-rennes"), ("RAF externalisée", "")], "Rennes · Gestion et finance",
 "RAF externalisée à temps partagé à Rennes",
 "Trésorerie, tableaux de bord, analyse des coûts, préparation des clôtures : une responsable administrative et financière quelques heures par mois, pour les PME rennaises qui n'ont pas besoin d'un cadre à temps plein.",
 [("Pour qui", "PME et ETI, de quelques salariés à plusieurs dizaines"), ("Rythme", "Quelques heures par semaine ou par mois"), ("Profil", "DECF (Bac+4), expérience en PME et en cabinet comptable"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Le rôle d'une RAF externalisée</h2>
        <p>Une PME a besoin d'un suivi financier fiable sans forcément pouvoir financer un poste de responsable administratif et financier. La RAF à temps partagé apporte ce suivi quelques heures par mois, en lien avec la direction et l'expert-comptable.</p>
        <h2>Mes missions de RAF</h2>
        <ul>
          <li><b>Trésorerie</b> : suivi des encaissements et décaissements, prévisionnel, rapprochements bancaires.</li>
          <li><b>Pilotage</b> : tableaux de bord mensuels d'activité, de marge et de charges, sous Excel.</li>
          <li><b>Coûts</b> : analyse et renégociation des contrats (assurances, prestataires, frais bancaires).</li>
          <li><b>Clôtures</b> : préparation du dossier de bilan, suivi des emprunts et échéanciers, interface avec le cabinet.</li>
          <li><b>Organisation</b> : mise en place de procédures simples de facturation, de relance et de classement.</li>
        </ul>
        <h2>Ce qui reste à l'expert-comptable</h2>
        <p>La tenue de la comptabilité, les comptes annuels et les déclarations fiscales et sociales restent du ressort de votre cabinet. Mon rôle est de lui transmettre des pièces complètes et de vous donner une vision claire de vos chiffres entre deux bilans.</p>""",
 "        " + card("Un exemple de rythme", "<p>Une demi-journée par mois pour le suivi de trésorerie et le tableau de bord, et quelques heures de plus en période de clôture.</p>") + "\n        " + services_links("rennes", "Rennes", R_LINKS) + "\n        " + TARIF_CARD,
 [("Parler de votre besoin", "/contact"), ("PME et grandes entreprises", "/entreprises")])

PAGES["facturation-electronique-rennes"] = svc("facturation-electronique-rennes",
 [("Villes", "/rennes-metropole"), ("Rennes", "/assistante-administrative-rennes"), ("Facturation électronique", "")], "Rennes · Réforme 2026-2027",
 "Facturation électronique à Rennes : accompagnement des PME",
 "Les entreprises doivent pouvoir recevoir des factures électroniques depuis le 1er septembre 2026, et les PME devront les émettre au 1er septembre 2027. J'accompagne les entreprises rennaises dans ce passage, du choix de la plateforme à la prise en main.",
 [("Réception", "Obligatoire depuis le 1er septembre 2026"), ("Émission PME", "Obligatoire au 1er septembre 2027"), ("Format", "Diagnostic, puis mise en place dans vos locaux ou à distance"), ("Tarif", "40 € HT de l'heure, sur devis")],
 """        <h2>Où en est votre entreprise ?</h2>
        <p>Beaucoup de PME rennaises reçoivent déjà des factures électroniques de leurs grands fournisseurs, sans avoir encore choisi leur propre plateforme pour émettre les leurs. Plus le choix se fait tôt, plus le passage est simple.</p>
        <h2>Mon accompagnement, étape par étape</h2>
        <ol>
          <li><b>Diagnostic</b> : volume de factures, logiciel actuel, clients et fournisseurs concernés.</li>
          <li><b>Comparatif des plateformes agréées</b> adaptées à votre taille et à votre budget, pour que vous choisissiez en connaissance de cause.</li>
          <li><b>Mise à jour des données</b> : numéro SIREN de chaque client, modèles de factures, nouvelles mentions obligatoires.</li>
          <li><b>Prise en main</b> de l'outil avec vous et votre équipe.</li>
          <li><b>Suivi</b> des premières émissions et réceptions, et relances si besoin.</li>
        </ol>
        <p>Votre expert-comptable reste votre interlocuteur pour les questions fiscales. Je travaille en lien avec lui.</p>""",
 "        " + card("Tout savoir sur la réforme", "<p>Calendrier, nouvelles mentions, e-reporting et amendes : les points clés de la réforme.</p><a class=\"more\" href=\"/facturation-electronique\">Lire la page complète →</a>") + "\n        " + services_links("rennes", "Rennes", R_LINKS),
 [("Faire le point sur ma situation", "/contact"), ("Facturation électronique à Cesson-Sévigné", "/facturation-electronique-cesson-sevigne")])

PAGES["secretaire-independante-cesson-sevigne"] = svc("secretaire-independante-cesson-sevigne",
 [("Villes", "/rennes-metropole"), ("Cesson-Sévigné", "/assistante-administrative-cesson-sevigne"), ("Secrétaire indépendante", "")], "Cesson-Sévigné · Secrétariat",
 "Secrétaire indépendante à Cesson-Sévigné",
 "Start-up, consultants, petites sociétés de services de Cesson-Sévigné : je prends en charge votre secrétariat et votre suivi administratif à l'heure, sans engagement, sur place ou à distance.",
 [("Pour qui", "Start-up, consultants, TPE et sociétés de services"), ("Format", "À distance ou sur place à Cesson-Sévigné"), ("Tarif", "40 € HT de l'heure"), ("Engagement", "Aucun, ni durée minimale")],
 """        <h2>Quand l'équipe est trop petite pour un poste administratif</h2>
        <p>Dans une jeune entreprise cessonnaise, l'administratif est souvent réparti entre les associés, entre deux rendez-vous clients. Résultat : des factures envoyées en retard, des notes de frais qui s'empilent, des relances oubliées. Une secrétaire indépendante reprend ces tâches quelques heures par mois.</p>
        <h2>Les tâches que je reprends</h2>
        <ul>
          <li>Devis et factures, y compris la facturation au jalon des projets</li>
          <li>Suivi des encaissements et relances des clients</li>
          <li>Collecte et contrôle des notes de frais</li>
          <li>Courriers, e-mails et démarches administratives</li>
          <li>Classement numérique partagé avec l'équipe</li>
          <li>Préparation des pièces pour l'expert-comptable</li>
        </ul>
        <h2>Des outils en ligne, sans contrainte</h2>
        <p>Je travaille avec vos outils (logiciel de facturation, dossier partagé, messagerie) ou je vous aide à en mettre en place de simples. L'équipe peut être sur site, en télétravail ou répartie : cela ne change rien à l'organisation.</p>""",
 "        " + services_links("cesson-sevigne", "Cesson-Sévigné", C_LINKS) + "\n        " + TARIF_CARD,
 [("Demander un devis", "/contact"), ("Assistante administrative à Cesson-Sévigné", "/assistante-administrative-cesson-sevigne")])

PAGES["facturation-electronique-cesson-sevigne"] = svc("facturation-electronique-cesson-sevigne",
 [("Villes", "/rennes-metropole"), ("Cesson-Sévigné", "/assistante-administrative-cesson-sevigne"), ("Facturation électronique", "")], "Cesson-Sévigné · Réforme 2026-2027",
 "Facturation électronique à Cesson-Sévigné",
 "Les sociétés de services et du numérique de Cesson-Sévigné facturent souvent de grands comptes déjà passés à la facture électronique. Je vous aide à préparer l'émission obligatoire de septembre 2027 sans perturber votre facturation.",
 [("Réception", "Obligatoire depuis le 1er septembre 2026"), ("Émission PME", "Obligatoire au 1er septembre 2027"), ("Mise en place", "Sur site à Cesson-Sévigné ou en visio"), ("Tarif", "40 € HT de l'heure, sur devis")],
 """        <h2>Les points d'attention pour une société de services</h2>
        <ul>
          <li><b>La facturation au jalon ou au temps passé</b> doit être reprise dans la nouvelle plateforme sans perdre le lien avec vos projets.</li>
          <li><b>Les grands comptes</b> ont souvent leurs propres exigences de référence de commande : elles doivent figurer sur chaque facture.</li>
          <li><b>Le numéro SIREN de chaque client</b> devient obligatoire sur les factures : le fichier clients est à vérifier.</li>
          <li><b>La réception des factures fournisseurs</b> doit être organisée dès maintenant, pour que rien ne se perde.</li>
        </ul>
        <h2>Mon accompagnement</h2>
        <ol>
          <li>Diagnostic de votre facturation et de vos outils actuels.</li>
          <li>Comparatif des plateformes agréées compatibles avec votre logiciel.</li>
          <li>Mise à jour du fichier clients et des modèles de factures.</li>
          <li>Prise en main avec l'équipe, puis suivi des premières factures.</li>
        </ol>""",
 "        " + card("Tout savoir sur la réforme", "<p>Calendrier, nouvelles mentions, e-reporting et amendes.</p><a class=\"more\" href=\"/facturation-electronique\">Lire la page complète →</a>") + "\n        " + services_links("cesson-sevigne", "Cesson-Sévigné", C_LINKS),
 [("Faire le point sur ma situation", "/contact"), ("Facturation électronique à Rennes", "/facturation-electronique-rennes")])

PAGES["secretaire-independante-saint-gregoire"] = svc("secretaire-independante-saint-gregoire",
 [("Villes", "/rennes-metropole"), ("Saint-Grégoire", "/assistante-administrative-saint-gregoire"), ("Secrétaire indépendante", "")], "Saint-Grégoire · Secrétariat",
 "Secrétaire indépendante à Saint-Grégoire",
 "Commerçants, artisans, agences et petites entreprises de Saint-Grégoire : je reprends votre secrétariat et votre suivi administratif à l'heure, sans engagement, pour que vous gardiez votre temps pour vos clients.",
 [("Pour qui", "Commerces, artisans, agences, TPE"), ("Format", "À distance ou dans vos locaux à Saint-Grégoire"), ("Tarif", "40 € HT de l'heure"), ("Engagement", "Aucun, une heure suffit pour démarrer")],
 """        <h2>Un appui simple et ponctuel</h2>
        <p>Un commerce ou une petite entreprise n'a pas besoin d'une secrétaire tous les jours. Mais les factures fournisseurs à contrôler, les devis à envoyer et les relances à faire finissent par prendre des heures. Je m'en charge au fil de l'eau, au rythme qui vous convient.</p>
        <h2>Les tâches que je reprends</h2>
        <ul>
          <li>Contrôle des factures fournisseurs et suivi des litiges de livraison</li>
          <li>Devis, factures et suivi des paiements</li>
          <li>Relances amiables des clients</li>
          <li>Courriers et démarches auprès des banques, assurances et organismes</li>
          <li>Classement, numérisation et archivage</li>
        </ul>
        <h2>Des horaires compatibles avec votre activité</h2>
        <p>Pour un commerce, les points peuvent être calés avant l'ouverture ou en fin de journée. La plupart des tâches se font à distance, à partir des documents que vous me transmettez.</p>""",
 "        " + services_links("saint-gregoire", "Saint-Grégoire", G_LINKS) + "\n        " + TARIF_CARD,
 [("Demander un devis", "/contact"), ("Assistante administrative à Saint-Grégoire", "/assistante-administrative-saint-gregoire")])

PAGES["cabinet-liberal-saint-gregoire"] = svc("cabinet-liberal-saint-gregoire",
 [("Villes", "/rennes-metropole"), ("Saint-Grégoire", "/assistante-administrative-saint-gregoire"), ("Cabinets libéraux", "")], "Saint-Grégoire · Professions libérales",
 "Gestion administrative des cabinets libéraux à Saint-Grégoire",
 "Médecins, kinés, dentistes, infirmiers, avocats, experts : je prends en charge la gestion administrative de votre cabinet à Saint-Grégoire, en toute confidentialité, pour que vous restiez concentré sur vos patients et vos clients.",
 [("Pour qui", "Professions de santé et libérales"), ("Missions", "Honoraires, organismes, classement, dossier AGA"), ("Confidentialité", "Traitement sur mon propre matériel, modalités au devis"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Le temps administratif d'un cabinet</h2>
        <p>Suivi des règlements, courriers des organismes, factures du cabinet, préparation de la déclaration : pour un praticien libéral, ces tâches représentent vite plusieurs heures par mois, souvent prises sur le temps personnel. Je les reprends au rythme que vous choisissez.</p>
        <h2>Ce que je prends en charge</h2>
        <ul>
          <li><b>Honoraires</b> : suivi des règlements et des impayés, notes d'honoraires pour les professions juridiques et de conseil.</li>
          <li><b>Organismes</b> : échanges avec l'URSSAF, les caisses, les banques et les assurances.</li>
          <li><b>Dépenses du cabinet</b> : factures fournisseurs, contrats, comparatif des assurances.</li>
          <li><b>Classement</b> : numérisation et archivage des pièces de l'année.</li>
          <li><b>Déclaration</b> : préparation du dossier pour votre comptable ou votre AGA.</li>
        </ul>
        <h2>Ce que je ne fais pas</h2>
        <p>Je n'assure ni prise de rendez-vous ni permanence téléphonique, et je ne remplis pas les déclarations fiscales, qui restent de votre ressort ou de celui de votre comptable.</p>""",
 "        " + card("Confidentialité", "<p>Les documents sont traités avec discrétion, sur mon propre matériel. Les modalités de confidentialité sont précisées au devis selon la nature de votre activité.</p>") + "\n        " + services_links("saint-gregoire", "Saint-Grégoire", G_LINKS) + "\n        " + TARIF_CARD,
 [("Demander un devis", "/contact"), ("Professions libérales", "/professions-liberales")])

for slug, html_ in PAGES.items():
    write(slug, html_)
print(len(PAGES), "pages écrites")
