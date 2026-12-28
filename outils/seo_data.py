# -*- coding: utf-8 -*-
# Métadonnées SEO/GEO de chaque page (titre, description, fil d'Ariane, FAQ, type). Positionnement : RAF / DAF externalisée.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lieux import LIEUX
D = "https://www.excellya.fr"
LINKEDIN = "https://www.linkedin.com/in/anne-machon-administratif/"
PUBLISHED = "2026-11-11"
TARIF = "40 € HT de l'heure (48 € TTC), facturé au temps réel et ajusté au quart d'heure, sans engagement ni durée minimale"
CITIES = {k: (v["nom"], v["cp"], v["dep"]) for k, v in LIEUX.items() if v["kind"] == "ville"}

P = {}
P["index"] = dict(title="RAF et DAF indépendante, Rennes & Laval | Excellya",
 desc="RAF et DAF indépendante pour PME, TPE et cabinets libéraux : trésorerie, tableaux de bord, contrôle de gestion, clôtures. Rennes, Laval, à distance. 40 € HT/h.",
 kind="home")
P["prestations"] = dict(title="RAF / DAF externalisée : missions et tarif | Excellya",
 desc="Trésorerie, budget, tableaux de bord, contrôle de gestion, poste clients, clôtures, banques : les missions de RAF et DAF externalisée d'Excellya, à 40 € HT de l'heure.",
 kind="service", service=("RAF et DAF indépendante", "Direction administrative et financière externalisée"),
 faq=[("Quel est le tarif d'Excellya ?", f"Le tarif est de {TARIF}. Une PME prévoit souvent une à deux journées par mois."),
      ("Excellya tient-elle la comptabilité ?", "Non. La tenue de la comptabilité est réservée aux experts-comptables. Anne Machon prépare les clôtures, suit les chiffres entre deux bilans et fait l'interface avec votre cabinet."),
      ("Peut-on confier une mission ponctuelle ?", "Oui : un prévisionnel, une clôture, un tableau de bord ou un dossier bancaire, sans engagement ni durée minimale.")])
P["entreprises"] = dict(title="RAF et DAF indépendante pour PME et ETI | Excellya",
 desc="Une RAF ou une DAF indépendante pour les PME et ETI : budget, prévisionnel, tableaux de bord, contrôle de gestion, clôtures et banques, sans recruter de cadre.",
 kind="service", service=("RAF et DAF indépendante pour PME et ETI", "Direction administrative et financière externalisée"),
 faq=[("Qu'est-ce qu'une DAF indépendante ?", "Une directrice administrative et financière qui intervient comme prestataire indépendante, sans contrat de travail. Elle apporte le pilotage financier (prévisionnel, budget, tableaux de bord, banques) au volume dont l'entreprise a réellement besoin."),
      ("Pouvez-vous assurer l'intérim d'un responsable financier ?", "Oui. Pendant une absence ou un recrutement, Anne Machon assure la continuité de la fonction financière : trésorerie, poste clients, fournisseurs, clôtures."),
      ("Travaillez-vous avec notre expert-comptable ?", "Oui, systématiquement. Il reste en charge de la comptabilité et des comptes annuels ; Excellya prépare les éléments et pilote les chiffres en cours d'année.")])
P["independants"] = dict(title="Pilotage financier pour TPE et indépendants | Excellya",
 desc="Trésorerie, marge, encaissements, prévisionnel et dossier bancaire : un suivi financier clair pour les TPE, artisans et indépendants, quelques heures par mois.",
 kind="service", service=("Pilotage financier pour TPE et indépendants", "Conseil en gestion financière"),
 faq=[("Une TPE a-t-elle besoin d'un suivi financier ?", "Oui, dès que la trésorerie devient difficile à anticiper ou qu'une décision importante approche (embauche, investissement, prêt). Quelques heures par mois suffisent."),
      ("Pouvez-vous préparer mon dossier de prêt ?", "Oui : prévisionnel de trésorerie et de résultat, hypothèses chiffrées et pièces à fournir à la banque."),
      ("Est-ce compatible avec mon expert-comptable ?", "Oui. Il garde la comptabilité et les déclarations ; Excellya s'occupe du pilotage en cours d'année.")])
P["professions-liberales"] = dict(title="Gestion financière des cabinets libéraux | Excellya",
 desc="Avocats, architectes, consultants, professions de santé : rentabilité, honoraires, trésorerie et dossier pour l'AGA, suivis par une RAF externalisée, en toute confidentialité.",
 kind="service", service=("Gestion financière des cabinets libéraux", "Conseil en gestion financière"),
 faq=[("Que suivez-vous pour un cabinet libéral ?", "Les honoraires facturés et encaissés, les charges du cabinet, la marge, la trésorerie avec les cotisations et l'impôt, et le dossier pour le comptable ou l'AGA."),
      ("Comment la confidentialité est-elle garantie ?", "Les données sont traitées sur le propre matériel d'Anne Machon, avec discrétion. Les modalités sont précisées au devis."),
      ("Remplissez-vous la déclaration 2035 ?", "Non. La déclaration reste du ressort du praticien ou de son comptable. Excellya prépare les éléments chiffrés et les pièces.")])
P["facturation-electronique"] = dict(title="Facturation électronique 2026-2027 : accompagnement | Excellya",
 desc="Réception obligatoire depuis septembre 2026, émission pour les PME en septembre 2027 : Excellya vous aide à choisir une plateforme agréée et à adapter vos factures.",
 kind="service", service=("Accompagnement à la facturation électronique", "Conseil administratif et financier"),
 faq=[("Quand la facturation électronique devient-elle obligatoire pour une PME ?", "Depuis le 1er septembre 2026, toutes les entreprises assujetties à la TVA doivent pouvoir recevoir des factures électroniques. Les PME, TPE et micro-entreprises devront aussi les émettre à partir du 1er septembre 2027. Vérifiez les dernières informations sur impots.gouv.fr."),
      ("Un PDF envoyé par e-mail suffit-il encore ?", "Non, pas entre entreprises soumises à la réforme. Les factures doivent passer par une plateforme agréée, dans un format structuré."),
      ("Comment Excellya aide-t-elle concrètement ?", "Diagnostic de votre facturation, comparatif des plateformes adaptées à votre taille, mise à jour des données clients (SIREN, mentions obligatoires) et prise en main de l'outil.")])
P["cout-raf-daf-externalise"] = dict(title="Coût d'une RAF ou DAF externalisée | Excellya",
 desc="Simulateur : comparez le coût d'une RAF ou DAF externalisée à 40 € HT/h avec celui d'un cadre financier salarié. Rentable quand le besoin est de quelques jours par mois.",
 kind="service", service=("RAF et DAF indépendante", "Direction administrative et financière externalisée"),
 faq=[("Combien coûte une RAF externalisée ?", "Chez Excellya, 40 € HT de l'heure, soit 48 € TTC, au temps réel. Une à deux journées par mois représentent 280 à 560 € HT."),
      ("Est-ce moins cher qu'un recrutement ?", "Quand le besoin est de quelques jours par mois, oui : vous ne payez que les heures utiles, sans recrutement, sans poste à équiper et sans charges sur un temps plein."),
      ("La TVA est-elle récupérable ?", "Oui, si votre entreprise est assujettie à la TVA. C'est alors le prix hors taxes qu'il faut comparer.")])
P["rennes-metropole"] = dict(title="Zone d'intervention : Rennes, Laval et à distance | Excellya",
 desc="RAF et DAF externalisée sur site à Rennes, Cesson-Sévigné, Saint-Grégoire, Chantepie, Vitré, Laval, Changé, Saint-Berthevin, La Gravelle, et à distance partout en France.",
 kind="collection")
P["poles-affaires"] = dict(title="Pôles d'affaires de Rennes et Laval | Excellya",
 desc="EuroRennes, La Courrouze, Atalante, Champeaux, Edonia, ViaSilva, gare de Laval : une RAF et DAF externalisée pour chaque quartier de bureaux.",
 kind="collection", crumbs=[("Villes", "/rennes-metropole")])
P["formation-excel"] = dict(title="Formation Excel pour entreprises, Rennes et Laval | Excellya",
 desc="Formation Excel sur vos propres fichiers : formules de gestion, tableaux croisés dynamiques, tableaux de bord financiers. Individuel ou petit groupe, sur site ou en visio.",
 kind="service", service=("Formation Excel en entreprise", "Formation bureautique"),
 faq=[("À qui s'adresse la formation Excel ?", "Aux dirigeants, comptables, contrôleurs de gestion et équipes administratives, du niveau débutant au niveau avancé, à partir de vos propres fichiers."),
      ("Comment se déroulent les séances ?", "En individuel ou en petit groupe, dans vos locaux en Ille-et-Vilaine et en Mayenne, ou en visio. Séances de 2 à 3 heures."),
      ("Quel est le prix d'une formation Excel ?", "Sur devis, après un échange pour évaluer votre niveau et vos objectifs.")])
P["faq"] = dict(title="FAQ RAF et DAF externalisée | Excellya",
 desc="RAF ou DAF, tarif, engagement, comptabilité, travail à distance : les réponses aux questions fréquentes sur la fonction financière externalisée avec Excellya.",
 kind="faqpage")
P["contact"] = dict(title="Devis RAF / DAF externalisée | Excellya",
 desc="Demandez un devis à Anne Machon, RAF et DAF externalisée : 06 77 16 04 58 ou contact.excellya@gmail.com. Rennes, Laval et à distance partout en France.",
 kind="contact")
P["qui-suis-je"] = dict(title="Anne Machon, RAF et DAF externalisée (DECF) | Excellya",
 desc="Diplômée du DECF (Bac+4) en 2005, Anne Machon a exercé en cabinet comptable, en association et en PME avant de créer Excellya, RAF et DAF externalisée entre Rennes et Laval.",
 kind="about")
P["blog"] = dict(title="Conseils de gestion financière | Excellya",
 desc="Relancer un impayé, préparer son bilan, savoir quand externaliser sa fonction financière : des conseils pratiques d'Anne Machon pour les dirigeants.",
 kind="collection")
P["mentions-legales"] = dict(title="Mentions légales et confidentialité | Excellya",
 desc="Mentions légales du site excellya.fr : éditeur, hébergement, propriété intellectuelle et protection des données personnelles.", kind="page")
P["relancer-un-impaye"] = dict(title="Relancer un impayé : la méthode en 5 étapes | Excellya",
 desc="Rappel courtois, appel, relance écrite, mise en demeure, recouvrement : la méthode en 5 étapes pour se faire payer, avec les délais légaux et l'indemnité de 40 €.",
 kind="article", crumbs=[("Conseils", "/blog")])
P["preparer-dossier-bilan"] = dict(title="Préparer son dossier de bilan pour le comptable | Excellya",
 desc="La liste des pièces à rassembler pour votre expert-comptable (banque, ventes, achats, frais, stocks) et le bon calendrier pour une clôture au 31 décembre.",
 kind="article", crumbs=[("Conseils", "/blog")])
P["externaliser-administratif-rentable"] = dict(title="Externaliser sa fonction financière : quand ? | Excellya",
 desc="Cinq signaux qui montrent qu'il est temps d'externaliser sa fonction administrative et financière, le calcul à faire et par où commencer.",
 kind="article", crumbs=[("Conseils", "/blog")])

# Villes et pôles (contenu dans lieux.py)
for k, v in LIEUX.items():
    key = "raf-externalise-" + k
    if v["kind"] == "ville":
        P[key] = dict(title=f"RAF et DAF externalisée à {v['nom']} ({v['cp']}) | Excellya",
          desc=f"RAF et DAF externalisée à {v['nom']} : trésorerie, prévisionnel, tableaux de bord, contrôle de gestion, clôtures. Indépendante, sur site ou à distance, 40 € HT/h."[:160],
          kind="service", city=k, crumbs=[("Villes", "/rennes-metropole")],
          service=(f"RAF et DAF externalisée à {v['nom']}", "Direction administrative et financière externalisée"), faq=v["faq"])
    else:
        P[key] = dict(title=f"RAF / DAF externalisée – {v['nom']} | Excellya",
          desc=v["lead"][:157].rsplit(" ", 1)[0] + "…" if len(v["lead"]) > 160 else v["lead"],
          kind="service", city=v["ville"], place=v["place"], crumbs=[("Villes", "/rennes-metropole"), ("Pôles d'affaires", "/poles-affaires")],
          service=(f"RAF et DAF externalisée – {v['place']}", "Direction administrative et financière externalisée"), faq=v["faq"])
# descriptions écrites à la main pour les pôles
P["raf-externalise-eurorennes"]["desc"] = "RAF et DAF externalisée pour les sièges, directions régionales et cabinets d'EuroRennes : reporting groupe, clôtures, audits, rentabilité des dossiers."
P["raf-externalise-la-courrouze"]["desc"] = "RAF et DAF externalisée à La Courrouze (Saint-Jacques-de-la-Lande) : missions financières ponctuelles pour grands comptes, suivi régulier pour petites équipes."
P["raf-externalise-atalante"]["desc"] = "DAF indépendante pour les start-up d'Atalante Beaulieu et ViaSilva : prévisionnel, autonomie de trésorerie, suivi des financements, reporting investisseurs."
P["raf-externalise-champeaux-route-de-lorient"]["desc"] = "RAF externalisée pour les PME et agences d'Atalante Champeaux et de la route de Lorient : contrôle de gestion, tableaux de bord, revue des coûts, reporting siège."
P["raf-externalise-laval-gare"]["desc"] = "RAF et DAF externalisée pour les sièges, agences et sociétés de services du quartier de la gare de Laval, à 20 minutes de Port-Brillet. 40 € HT/h."
P["raf-externalise-atalante"]["title"] = "DAF indépendante start-up Atalante, ViaSilva | Excellya"
P["raf-externalise-eurorennes"]["title"] = "RAF / DAF externalisée EuroRennes, quartier gare | Excellya"

# Services × ville conservés
_R = [("Villes", "/rennes-metropole"), ("Rennes", "/raf-externalise-rennes")]
_C = [("Villes", "/rennes-metropole"), ("Cesson-Sévigné", "/raf-externalise-cesson-sevigne")]
_G = [("Villes", "/rennes-metropole"), ("Saint-Grégoire", "/raf-externalise-saint-gregoire")]
P["facturation-electronique-rennes"] = dict(title="Facturation électronique à Rennes : accompagnement PME | Excellya",
 desc="Accompagnement des PME rennaises vers la facturation électronique : diagnostic, choix d'une plateforme agréée, mise à jour des factures et prise en main.",
 kind="service", city="rennes", crumbs=_R, service=("Accompagnement à la facturation électronique à Rennes", "Conseil administratif et financier"),
 faq=[("Quand une PME rennaise doit-elle émettre des factures électroniques ?", "Au 1er septembre 2027 pour les PME, TPE et micro-entreprises. La réception est obligatoire pour toutes les entreprises depuis le 1er septembre 2026."),
      ("Pouvez-vous venir dans nos locaux à Rennes ?", "Oui. Le diagnostic et la prise en main peuvent se faire sur place à Rennes ou en visio."),
      ("Choisissez-vous la plateforme à notre place ?", "Non. Anne Machon compare les plateformes agréées adaptées à votre taille et à votre budget, et vous choisissez en connaissance de cause.")])
P["facturation-electronique-cesson-sevigne"] = dict(title="Facturation électronique à Cesson-Sévigné | Excellya",
 desc="Facturation électronique pour les sociétés de services de Cesson-Sévigné : facturation au jalon, grands comptes, SIREN clients, choix de la plateforme.",
 kind="service", city="cesson-sevigne", crumbs=_C, service=("Accompagnement à la facturation électronique à Cesson-Sévigné", "Conseil administratif et financier"),
 faq=[("Nos clients grands comptes exigent déjà des factures électroniques, que faire ?", "Choisir rapidement une plateforme agréée compatible avec votre logiciel et vérifier que chaque facture reprend les références de commande attendues."),
      ("La facturation au jalon est-elle compatible avec la réforme ?", "Oui, si la plateforme reprend correctement vos jalons et vos références de projet. C'est vérifié lors du diagnostic."),
      ("Quelle est l'échéance pour une PME de Cesson-Sévigné ?", "Réception obligatoire depuis le 1er septembre 2026, émission obligatoire au 1er septembre 2027.")])
P["cabinet-liberal-saint-gregoire"] = dict(title="Gestion financière de cabinet libéral, Saint-Grégoire | Excellya",
 desc="Médecins, kinés, dentistes, avocats à Saint-Grégoire : rentabilité, trésorerie, honoraires et dossier AGA, suivis par une RAF externalisée, en toute confidentialité.",
 kind="service", city="saint-gregoire", crumbs=_G, service=("Gestion financière des cabinets libéraux à Saint-Grégoire", "Conseil en gestion financière"),
 faq=[("Que suivez-vous pour un cabinet de Saint-Grégoire ?", "Honoraires facturés et encaissés, charges, marge, trésorerie avec les cotisations et l'impôt, et dossier pour le comptable ou l'AGA."),
      ("Faites-vous le secrétariat du cabinet ?", "Non. Excellya ne fait ni secrétariat, ni prise de rendez-vous, ni permanence téléphonique : la mission porte sur la gestion financière du cabinet."),
      ("Comment la confidentialité est-elle assurée ?", "Les documents sont traités sur le propre matériel d'Anne Machon, avec discrétion. Les modalités sont précisées au devis.")])

# Formation Excel par ville
FX = {"rennes": ("Proposez-vous des formations Excel dans nos bureaux à Rennes ?", "Oui, dans vos locaux à Rennes ou en visio, sur vos propres fichiers."),
      "cesson-sevigne": ("Nos équipes connaissent déjà Excel, la formation est-elle utile ?", "Oui. Pour un niveau intermédiaire ou avancé, la formation porte sur l'analyse, la consolidation de données et les tableaux de bord financiers."),
      "saint-gregoire": ("Je débute sur Excel, puis-je suivre la formation ?", "Oui. La formation commence par les bases, à votre rythme, et vous construisez le premier fichier dont vous avez besoin."),
      "bruz": ("Pouvez-vous créer un prévisionnel de trésorerie sous Excel ?", "Oui, puis vous former à le tenir à jour vous-même."),
      "vitre": ("La formation peut-elle porter sur nos indicateurs de production ?", "Oui : reporting de production, suivi QSE, import et nettoyage de données issues de vos logiciels.")}
for slug, (q, a) in FX.items():
    v, cp, dep = CITIES[slug]
    P["formation-excel-" + slug] = dict(title=f"Formation Excel à {v} ({cp}) | Excellya",
      desc=f"Formation Excel à {v} sur vos propres fichiers : formules de gestion, tableaux croisés dynamiques, tableaux de bord financiers. Dans vos locaux ou en visio.",
      kind="service", city=slug, crumbs=[("Formation Excel", "/formation-excel")], service=(f"Formation Excel à {v}", "Formation bureautique"),
      faq=[(q, a), (f"Combien coûte une formation Excel à {v} ?", "Sur devis, selon votre niveau, vos objectifs et le nombre de participants.")])

# --- Vocabulaire varié (RAF, DAF, gestion financière externalisée, contrôle de gestion…) ---
from varier_termes import VILLES as _V, POLES as _PO
_OPEN = {"A": "{t} : trésorerie, prévisionnel, tableaux de bord, contrôle de gestion et clôtures, sur site ou à distance. 40 € HT/h, sans engagement.",
         "B": "{t} : suivi de trésorerie, poste clients, fournisseurs et préparation des clôtures avec votre expert-comptable. Sur site ou à distance, 40 € HT/h.",
         "C": "{t} : des chiffres fiables chaque mois pour décider. Tableaux de bord, marges, prévisionnel. Une indépendante, sur site ou à distance, 40 € HT/h.",
         "D": "{t} : pilotage financier et contrôle de gestion au volume dont vous avez besoin, en lien avec votre expert-comptable. 40 € HT/h, sans engagement."}
for _k, (_h1, _t, _m, _r, _i) in _V.items():
    _p = P["raf-externalise-" + _k]
    _p["title"] = _t + " | Excellya"
    _d = _OPEN[_i].format(t=_t)
    _p["desc"] = _d if len(_d) <= 160 else _d[:157].rsplit(" ", 1)[0] + "…"
    _p["service"] = (_h1, "Direction administrative et financière externalisée")
for _k, (_h1, _t) in _PO.items():
    P["raf-externalise-" + _k]["title"] = _t + " | Excellya"
    P["raf-externalise-" + _k]["service"] = (_h1, "Direction administrative et financière externalisée")
P["entreprises"]["title"] = "Direction financière externalisée pour PME et ETI | Excellya"
P["prestations"]["title"] = "Gestion financière externalisée : missions et tarif | Excellya"
P["faq"]["title"] = "FAQ gestion financière externalisée, RAF, DAF | Excellya"
P["rennes-metropole"]["title"] = "RAF externalisée : Rennes, Laval et à distance | Excellya"
P["poles-affaires"]["title"] = "Direction financière externalisée, pôles d'affaires | Excellya"

P["independants"]["title"] = "Gestionnaire administrative indépendante pour TPE | Excellya"
P["independants"]["desc"] = "Gestionnaire administrative et financière indépendante pour TPE, artisans et indépendants : trésorerie, marge, encaissements, prévisionnel et dossier bancaire."
