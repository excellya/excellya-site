# -*- coding: utf-8 -*-
# Métadonnées SEO/GEO de chaque page du site Excellya (titre, description, fil d'Ariane, FAQ, type de page).
D = "https://www.excellya.fr"
LINKEDIN = "https://www.linkedin.com/in/anne-machon-administratif/"
PUBLISHED = "2026-11-11"

TARIF = "40 € HT de l'heure (48 € TTC), facturé au temps réel et ajusté au quart d'heure, sans engagement ni durée minimale"

CITIES = {
 "rennes": ("Rennes", "35000", "Ille-et-Vilaine"),
 "cesson-sevigne": ("Cesson-Sévigné", "35510", "Ille-et-Vilaine"),
 "saint-gregoire": ("Saint-Grégoire", "35760", "Ille-et-Vilaine"),
 "bruz": ("Bruz", "35170", "Ille-et-Vilaine"),
 "vitre": ("Vitré", "35500", "Ille-et-Vilaine"),
 "chantepie": ("Chantepie", "35135", "Ille-et-Vilaine"),
 "laval": ("Laval", "53000", "Mayenne"),
 "change": ("Changé", "53810", "Mayenne"),
 "saint-berthevin": ("Saint-Berthevin", "53940", "Mayenne"),
 "la-gravelle": ("La Gravelle", "53410", "Mayenne"),
}

def prix_q(ville):
    return (f"Combien coûte une assistante administrative à {ville} ?",
            f"Mon tarif est de {TARIF}. Une intervention sur site à {ville} peut entraîner des frais de déplacement, précisés au devis. Les missions réalisées à distance n'en ont pas.")

# page -> dict(title, desc, crumbs=[(label, path)], kind, faq=[(q, a)], service=(nom, type), city=slug)
P = {}
P["index"] = dict(
 title="Assistante administrative indépendante Rennes & Laval | Excellya",
 desc="Gestion administrative externalisée, RAF à temps partagé et formation Excel pour PME, indépendants et libéraux. Rennes, Laval et partout en France à distance. 40 € HT/h.",
 kind="home")
P["prestations"] = dict(
 title="Tarifs assistante administrative : 40 € HT/h | Excellya",
 desc="Facturation, relances, trésorerie, tableaux de bord, préparation des bilans, formation Excel : toutes les prestations d'Excellya à 40 € HT de l'heure, sans engagement.",
 kind="service", service=("Gestion administrative externalisée", "Assistance administrative"),
 faq=[("Quel est le tarif d'Excellya ?", f"Le tarif est de {TARIF}. Il comprend la rémunération, les charges sociales, les congés et le matériel d'Anne Machon. Vous ne payez que les heures réellement passées sur votre dossier."),
      ("Excellya fait-elle la comptabilité ou la paie ?", "Non. La tenue de comptabilité est réservée aux experts-comptables, et Excellya ne fait ni bulletins de salaire, ni déclarations fiscales et sociales, ni permanence téléphonique. Anne Machon prépare en revanche les pièces et fait l'interface avec votre cabinet comptable."),
      ("Peut-on commencer par une seule heure ?", "Oui. Il n'y a ni durée minimale ni engagement : une intervention ponctuelle d'une heure est possible, comme une mission régulière chaque semaine ou chaque mois.")])
P["facturation-electronique"] = dict(
 title="Facturation électronique 2026-2027 : accompagnement | Excellya",
 desc="Réception obligatoire depuis septembre 2026, émission pour les PME en septembre 2027 : Excellya vous aide à choisir une plateforme agréée et à adapter vos factures.",
 kind="service", service=("Accompagnement à la facturation électronique", "Conseil administratif"),
 faq=[("Quand la facturation électronique devient-elle obligatoire pour une PME ?", "Depuis le 1er septembre 2026, toutes les entreprises assujetties à la TVA doivent pouvoir recevoir des factures électroniques. Les PME, TPE et micro-entreprises devront aussi les émettre à partir du 1er septembre 2027. Vérifiez les dernières informations sur impots.gouv.fr."),
      ("Un PDF envoyé par e-mail suffit-il encore ?", "Non, pas entre entreprises soumises à la réforme. Les factures doivent passer par une plateforme agréée, dans un format structuré. Le PDF seul ne répond plus à l'obligation."),
      ("Comment Excellya aide-t-elle concrètement ?", "Anne Machon fait un diagnostic de votre facturation, compare les plateformes adaptées à votre taille, met à jour vos données clients (SIREN, mentions obligatoires) et vous forme à l'outil. Votre expert-comptable reste votre interlocuteur pour la fiscalité.")])
P["cout-assistante-externalisee"] = dict(
 title="Coût d'une assistante administrative externalisée | Excellya",
 desc="Simulateur gratuit : comparez le coût d'une assistante externalisée à 40 € HT/h avec celui d'un salarié. Rentable en dessous d'un mi-temps ou pour un besoin irrégulier.",
 kind="service", service=("Gestion administrative externalisée", "Assistance administrative"),
 faq=[("Combien coûte une assistante administrative indépendante ?", "Chez Excellya, 40 € HT de l'heure, soit 48 € TTC, facturés au temps réel. Sur les plateformes de freelances, les assistantes de la région rennaise affichent en général entre 150 et 350 € la journée."),
      ("Est-ce moins cher qu'un salarié ?", "À l'heure, un salarié coûte souvent moins cher. L'externalisation devient rentable quand le besoin est inférieur à un mi-temps ou irrégulier, car vous ne payez que les heures utiles, sans recrutement, sans poste à équiper et sans durée minimale de contrat."),
      ("La TVA est-elle récupérable ?", "Oui, si votre entreprise est assujettie à la TVA. C'est alors le prix hors taxes, 40 € de l'heure, qu'il faut comparer au coût d'un salarié.")])
P["rennes-metropole"] = dict(
 title="Zone d'intervention : Rennes, Laval et à distance | Excellya",
 desc="Excellya intervient sur site à Rennes, Cesson-Sévigné, Chantepie, Vitré, Laval, Changé, Saint-Berthevin, La Gravelle et alentours, et à distance partout en France.",
 kind="collection")
P["entreprises"] = dict(
 title="Assistante administrative externalisée pour PME | Excellya",
 desc="Renfort administratif pour PME et grandes entreprises : absorber un pic, couvrir une absence, RAF externalisée à temps partagé, reporting. À Rennes, Laval ou à distance.",
 kind="service", service=("RAF externalisée et renfort administratif pour PME", "Assistance administrative"),
 faq=[("Qu'est-ce qu'une RAF externalisée ?", "Une responsable administrative et financière externalisée assure quelques heures par mois le suivi de trésorerie, les tableaux de bord, l'analyse des coûts et la préparation des clôtures, sans que l'entreprise ait à recruter un cadre à temps plein."),
      ("Pouvez-vous remplacer une assistante absente ?", "Oui. Pendant un congé, un arrêt ou un recrutement, Anne Machon assure la continuité des tâches clés : facturation, relances, factures fournisseurs et classement."),
      ("Comment s'intègre-t-on à nos outils ?", "Anne Machon travaille avec vos outils et vos process existants, à distance ou dans vos locaux. Son expérience en PME (informatique, énergies renouvelables, commerce) et en cabinet comptable facilite la prise en main.")])
P["independants"] = dict(
 title="Secrétaire indépendante pour artisans et TPE | Excellya",
 desc="Devis, factures, relances d'impayés et dossier pour le comptable : confiez votre administratif à une secrétaire indépendante, même une heure par mois. 40 € HT/h.",
 kind="service", service=("Secrétariat indépendant pour artisans et TPE", "Secrétariat"),
 faq=[("Je suis artisan, est-ce utile pour moi ?", "Oui, surtout si vous faites vos devis et factures le soir. Chaque heure d'administratif déléguée est une heure de plus pour vos chantiers ou vos clients, et vos factures partent à temps."),
      ("Faut-il un volume minimum d'heures ?", "Non. Une heure par mois suffit pour démarrer, sans engagement. La mission peut ensuite grandir avec votre activité."),
      ("Je ne suis pas à l'aise avec les outils en ligne, est-ce un problème ?", "Non. Anne Machon vous aide à mettre en place des outils simples pour échanger les documents, ou passe récupérer les pièces si vous êtes en Ille-et-Vilaine ou en Mayenne.")])
P["professions-liberales"] = dict(
 title="Assistante pour professions libérales, Rennes | Excellya",
 desc="Médecins, kinés, avocats, architectes, consultants : suivi des honoraires, organismes, courriers, archivage et dossier pour votre AGA, en toute confidentialité.",
 kind="service", service=("Assistance administrative pour professions libérales", "Assistance administrative"),
 faq=[("Quelles professions libérales accompagnez-vous ?", "Professions de santé (médecins, kinés, infirmiers, dentistes), avocats, architectes, consultants et experts. Les missions sont adaptées au fonctionnement de chaque cabinet."),
      ("Comment la confidentialité est-elle garantie ?", "Les documents sont traités avec discrétion, sur le propre matériel d'Anne Machon. Les modalités de confidentialité sont précisées au devis selon la nature de votre activité."),
      ("Pouvez-vous préparer ma déclaration pour l'AGA ?", "Anne Machon classe vos pièces de l'année et prépare le dossier pour votre comptable ou votre AGA. Elle ne remplit pas les déclarations fiscales, qui restent de votre ressort ou de celui de votre comptable.")])
P["formation-excel"] = dict(
 title="Formation Excel pour entreprises, Rennes et Laval | Excellya",
 desc="Formation Excel sur vos propres fichiers : formules de gestion, tableaux croisés dynamiques, tableaux de bord. Individuel ou petit groupe, sur site ou en visio.",
 kind="service", service=("Formation Excel en entreprise", "Formation bureautique"),
 faq=[("À qui s'adresse la formation Excel ?", "Aux dirigeants, assistantes, comptables et équipes administratives, du niveau débutant au niveau avancé. La formation part de vos propres fichiers : suivi des factures, trésorerie, reporting."),
      ("Comment se déroulent les séances ?", "En individuel ou en petit groupe, dans vos locaux en Ille-et-Vilaine et en Mayenne, ou en visio partout en France. Les séances durent 2 à 3 heures pour s'adapter aux agendas."),
      ("Quel est le prix d'une formation Excel ?", "La formation est sur devis, après un échange pour évaluer votre niveau et vos objectifs.")])
P["faq"] = dict(
 title="FAQ assistante administrative indépendante | Excellya",
 desc="Tarif, engagement, comptabilité, déplacements, travail à distance : les réponses aux questions fréquentes sur l'externalisation administrative avec Excellya.",
 kind="faqpage")
P["contact"] = dict(
 title="Devis assistante administrative indépendante | Excellya",
 desc="Demandez un devis gratuit à Anne Machon, assistante administrative indépendante : 06 77 16 04 58 ou contact.excellya@gmail.com. Rennes, Laval et à distance.",
 kind="contact")
P["qui-suis-je"] = dict(
 title="Anne Machon, assistante administrative (DECF) | Excellya",
 desc="Diplômée du DECF (Bac+4) en 2005, Anne Machon a exercé en cabinet comptable, en association et en PME avant de créer Excellya, à Port-Brillet entre Rennes et Laval.",
 kind="about")
P["blog"] = dict(
 title="Conseils de gestion administrative | Excellya",
 desc="Relancer un impayé, préparer son bilan, savoir quand externaliser : des conseils pratiques d'Anne Machon pour les dirigeants, indépendants et libéraux.",
 kind="collection")
P["mentions-legales"] = dict(
 title="Mentions légales et confidentialité | Excellya",
 desc="Mentions légales du site excellya.fr : éditeur, hébergement, propriété intellectuelle et protection des données personnelles.",
 kind="page")
P["relancer-un-impaye"] = dict(
 title="Relancer un impayé : la méthode en 5 étapes | Excellya",
 desc="Rappel courtois, appel, relance écrite, mise en demeure, recouvrement : la méthode en 5 étapes pour se faire payer, avec les délais légaux et l'indemnité de 40 €.",
 kind="article", crumbs=[("Conseils", "/blog")])
P["preparer-dossier-bilan"] = dict(
 title="Préparer son dossier de bilan pour le comptable | Excellya",
 desc="La liste des pièces à rassembler pour votre expert-comptable (banque, ventes, achats, frais, stocks) et le bon calendrier pour une clôture au 31 décembre.",
 kind="article", crumbs=[("Conseils", "/blog")])
P["externaliser-administratif-rentable"] = dict(
 title="Externaliser son administratif : quand est-ce rentable ? | Excellya",
 desc="Cinq signaux qui montrent qu'il est temps de déléguer son administratif, le calcul à faire et par où commencer. Avec un simulateur de coût.",
 kind="article", crumbs=[("Conseils", "/blog")])

# --- Pages villes : assistante administrative ---
CITY_FAQ = {
 "rennes": ("Travaillez-vous avec les cabinets d'avocats ou d'architectes rennais ?", "Oui. Suivi des honoraires et du temps passé, facturation, relances et échanges avec les organismes : ces missions conviennent bien aux cabinets libéraux du centre-ville de Rennes."),
 "cesson-sevigne": ("Pouvez-vous suivre une facturation au jalon pour nos projets ?", "Oui. Anne Machon peut suivre l'avancement facturable de vos projets, émettre les factures à chaque jalon et relancer les encaissements, avec un tableau de suivi partagé."),
 "saint-gregoire": ("Accompagnez-vous les cabinets médicaux de Saint-Grégoire ?", "Oui. Suivi des règlements, échanges avec les organismes, classement et préparation de la déclaration pour l'AGA : le cabinet reste concentré sur ses patients."),
 "bruz": ("Pouvez-vous aider un créateur d'entreprise à Bruz ?", "Oui. Anne Machon peut mettre en place vos modèles de devis et de factures, un suivi des paiements et un prévisionnel de trésorerie, puis vous former à les tenir seul."),
 "vitre": ("Pouvez-vous gérer un reporting QSE ?", "Oui. Anne Machon travaille régulièrement sur des données chiffrées d'entreprise, par exemple le suivi des déchets dans une démarche QSE, sous forme de tableaux de bord Excel."),
 "chantepie": ("Pouvez-vous renforcer notre service comptable pendant la clôture ?", "Oui. En période de clôture, Anne Machon peut prendre en charge le classement des pièces, le pointage bancaire et le suivi des factures, pour libérer votre équipe."),
 "laval": ("Pouvez-vous accompagner une PME lavalloise vers la facturation électronique ?", "Oui. Diagnostic, comparatif des plateformes agréées, mise à jour du fichier clients et prise en main de l'outil : les PME doivent émettre leurs factures électroniques au 1er septembre 2027."),
 "change": ("Accompagnez-vous les start-up de la Technopole de Changé ?", "Oui. Facturation, notes de frais, suivi des échéances et des financements, tableaux de bord pour les associés : l'équipe reste concentrée sur son produit."),
 "saint-berthevin": ("Pouvez-vous gérer les litiges de livraison et de facturation ?", "Oui. Rapprochement des commandes, bons de livraison et factures, puis suivi des litiges avec les fournisseurs et les clients, jusqu'à leur règlement."),
 "la-gravelle": ("Travaillez-vous avec les entreprises du parc d'activités des Pavés ?", "Oui. Le parc des Pavés est à quelques minutes du bureau d'Anne Machon à Port-Brillet, ce qui permet des passages fréquents sur site avec des frais de déplacement réduits."),
}
for slug,(ville,cp,dep) in CITIES.items():
    key="assistante-administrative-"+slug
    P[key]=dict(
      title=f"Assistante administrative à {ville} ({cp}) | Excellya",
      desc=None,  # gardée depuis le lead
      kind="service", city=slug, crumbs=[("Villes","/rennes-metropole")],
      service=(f"Assistante administrative indépendante à {ville}", "Assistance administrative"),
      faq=[(f"Intervenez-vous sur place à {ville} ?", f"Oui. Anne Machon, basée à Port-Brillet, se déplace à {ville} pour récupérer des documents, faire un point ou travailler dans vos locaux. Le reste de la mission peut se faire à distance."),
           prix_q(ville), CITY_FAQ[slug]])

# --- Pages villes : formation Excel ---
FX = {
 "rennes": ("Proposez-vous des formations Excel en intra dans nos bureaux à Rennes ?", "Oui. Anne Machon se déplace dans vos locaux à Rennes pour former vos équipes sur vos propres fichiers, ou anime les séances en visio."),
 "cesson-sevigne": ("Nos équipes connaissent déjà Excel, la formation est-elle utile ?", "Oui. Pour un niveau intermédiaire ou avancé, la formation se concentre sur l'analyse, la consolidation de données, l'automatisation et la fiabilité des fichiers."),
 "saint-gregoire": ("Je débute sur Excel, puis-je suivre la formation ?", "Oui. La formation commence par les bases, à votre rythme, et vous construisez avec Anne Machon le premier fichier dont votre commerce ou votre cabinet a besoin."),
 "bruz": ("Pouvez-vous créer un modèle de devis et de factures sous Excel ?", "Oui. Anne Machon peut construire l'outil pour vous, avec numérotation et calculs automatiques, puis vous former à son utilisation pour que vous restiez autonome."),
 "vitre": ("La formation peut-elle porter sur nos indicateurs de production ?", "Oui. La formation part de vos indicateurs réels : reporting de production, suivi QSE, import et nettoyage de données issues de vos logiciels."),
}
for slug,(q,a) in FX.items():
    ville,cp,dep=CITIES[slug]
    P["formation-excel-"+slug]=dict(
      title=f"Formation Excel à {ville} ({cp}) | Excellya",
      desc=None, kind="service", city=slug, crumbs=[("Formation Excel","/formation-excel")],
      service=(f"Formation Excel à {ville}", "Formation bureautique"),
      faq=[(q,a),(f"Combien coûte une formation Excel à {ville} ?", "La formation est sur devis, selon votre niveau, vos objectifs et le nombre de participants. Un premier échange permet de construire le programme.")])

# --- Secteur rennais : pages service × ville (décembre 2026) ---
def _svc(key, title, desc, city, crumbs, service, faq):
    P[key] = dict(title=title, desc=desc, kind="service", city=city, crumbs=crumbs, service=service, faq=faq)

_R = [("Villes", "/rennes-metropole"), ("Rennes", "/assistante-administrative-rennes")]
_C = [("Villes", "/rennes-metropole"), ("Cesson-Sévigné", "/assistante-administrative-cesson-sevigne")]
_G = [("Villes", "/rennes-metropole"), ("Saint-Grégoire", "/assistante-administrative-saint-gregoire")]

_svc("secretaire-independante-rennes", "Secrétaire indépendante à Rennes | Excellya",
 "Secrétaire indépendante à Rennes pour TPE, artisans et indépendants : devis, factures, relances, courriers, classement. 40 € HT/h, sans engagement.",
 "rennes", _R, ("Secrétaire indépendante à Rennes", "Secrétariat"),
 [("Combien coûte une secrétaire indépendante à Rennes ?", "Chez Excellya, 40 € HT de l'heure (48 € TTC), facturés au temps réel et ajustés au quart d'heure, sans engagement ni minimum d'heures."),
  ("Faites-vous la permanence téléphonique ?", "Non. Le secrétariat porte sur les devis, factures, relances, courriers, classement et la préparation des pièces pour le comptable, à distance ou dans vos locaux à Rennes."),
  ("Peut-on vous confier seulement quelques heures par mois ?", "Oui. Une heure suffit pour démarrer, et la mission peut évoluer avec votre activité.")])
_svc("raf-externalise-rennes", "RAF externalisée à temps partagé à Rennes | Excellya",
 "RAF externalisée à Rennes : trésorerie, tableaux de bord, analyse des coûts, préparation des clôtures, quelques heures par mois. DECF (Bac+4), 40 € HT/h.",
 "rennes", _R, ("RAF externalisée à temps partagé à Rennes", "Gestion administrative et financière"),
 [("Qu'est-ce qu'une RAF à temps partagé ?", "C'est une responsable administrative et financière qui intervient quelques heures par semaine ou par mois dans une PME, pour le suivi de trésorerie, les tableaux de bord, l'analyse des coûts et la préparation des clôtures, sans recrutement d'un cadre à temps plein."),
  ("Une RAF externalisée remplace-t-elle l'expert-comptable ?", "Non. La comptabilité, les comptes annuels et les déclarations restent du ressort de l'expert-comptable. La RAF prépare les pièces, suit les chiffres entre deux bilans et fait l'interface avec le cabinet."),
  ("Combien coûte une RAF externalisée à Rennes ?", "Chez Excellya, 40 € HT de l'heure, au temps réel. Une demi-journée par mois suffit souvent pour le suivi de trésorerie et le tableau de bord d'une petite PME.")])
_svc("facturation-electronique-rennes", "Facturation électronique à Rennes : accompagnement PME | Excellya",
 "Accompagnement des PME rennaises vers la facturation électronique : diagnostic, choix d'une plateforme agréée, mise à jour des factures et prise en main.",
 "rennes", _R, ("Accompagnement à la facturation électronique à Rennes", "Conseil administratif"),
 [("Quand une PME rennaise doit-elle émettre des factures électroniques ?", "Au 1er septembre 2027 pour les PME, TPE et micro-entreprises. La réception est obligatoire pour toutes les entreprises depuis le 1er septembre 2026."),
  ("Pouvez-vous venir dans nos locaux à Rennes ?", "Oui. Le diagnostic et la prise en main peuvent se faire sur place à Rennes ou en visio, selon votre préférence."),
  ("Choisissez-vous la plateforme à notre place ?", "Non. Anne Machon compare les plateformes agréées adaptées à votre taille et à votre budget, et vous choisissez en connaissance de cause.")])
_svc("secretaire-independante-cesson-sevigne", "Secrétaire indépendante à Cesson-Sévigné | Excellya",
 "Secrétaire indépendante à Cesson-Sévigné pour start-up, consultants et TPE : factures, relances, notes de frais, courriers. 40 € HT/h, sans engagement.",
 "cesson-sevigne", _C, ("Secrétaire indépendante à Cesson-Sévigné", "Secrétariat"),
 [("Travaillez-vous avec des équipes en télétravail ?", "Oui. Le secrétariat se fait surtout à distance, avec vos outils, que l'équipe soit à Cesson-Sévigné, en télétravail ou répartie."),
  ("Pouvez-vous gérer les notes de frais ?", "Oui : collecte des justificatifs, contrôle et préparation pour le comptable, chaque mois ou à la fréquence que vous choisissez."),
  ("Quel est le tarif à Cesson-Sévigné ?", "40 € HT de l'heure (48 € TTC), au temps réel, sans engagement. Les déplacements sur place sont précisés au devis.")])
_svc("facturation-electronique-cesson-sevigne", "Facturation électronique à Cesson-Sévigné | Excellya",
 "Facturation électronique pour les sociétés de services de Cesson-Sévigné : facturation au jalon, grands comptes, SIREN clients, choix de la plateforme.",
 "cesson-sevigne", _C, ("Accompagnement à la facturation électronique à Cesson-Sévigné", "Conseil administratif"),
 [("Nos clients grands comptes exigent déjà des factures électroniques, que faire ?", "Il faut choisir rapidement une plateforme agréée compatible avec votre logiciel de facturation et vérifier que chaque facture reprend les références de commande attendues. Anne Machon vous accompagne sur ces deux points."),
  ("La facturation au jalon est-elle compatible avec la réforme ?", "Oui. Il faut simplement que la plateforme choisie reprenne correctement vos jalons et vos références de projet. C'est l'un des points vérifiés lors du diagnostic."),
  ("Quelle est l'échéance pour une PME de Cesson-Sévigné ?", "Réception obligatoire depuis le 1er septembre 2026, émission obligatoire au 1er septembre 2027.")])
_svc("secretaire-independante-saint-gregoire", "Secrétaire indépendante à Saint-Grégoire | Excellya",
 "Secrétaire indépendante à Saint-Grégoire pour commerces, artisans et TPE : factures fournisseurs, devis, relances, courriers. 40 € HT/h, sans engagement.",
 "saint-gregoire", _G, ("Secrétaire indépendante à Saint-Grégoire", "Secrétariat"),
 [("Je tiens un commerce, pouvez-vous vous adapter à mes horaires ?", "Oui. Les points peuvent être calés avant l'ouverture ou en fin de journée, et la plupart des tâches se font à distance à partir des documents transmis."),
  ("Pouvez-vous contrôler les factures de nos fournisseurs ?", "Oui : rapprochement avec les commandes et les livraisons, signalement des écarts et suivi des litiges jusqu'à leur règlement."),
  ("Quel est le tarif à Saint-Grégoire ?", "40 € HT de l'heure (48 € TTC), au temps réel, sans engagement ni minimum.")])
_svc("cabinet-liberal-saint-gregoire", "Gestion administrative de cabinet libéral, Saint-Grégoire | Excellya",
 "Médecins, kinés, dentistes, avocats à Saint-Grégoire : suivi des honoraires, organismes, classement et dossier AGA, en toute confidentialité. 40 € HT/h.",
 "saint-gregoire", _G, ("Gestion administrative des cabinets libéraux à Saint-Grégoire", "Assistance administrative"),
 [("Prenez-vous les rendez-vous des patients ?", "Non. Excellya ne fait ni prise de rendez-vous ni permanence téléphonique. La mission porte sur la gestion administrative du cabinet : honoraires, organismes, dépenses, classement et dossier pour la déclaration."),
  ("Comment la confidentialité est-elle assurée ?", "Les documents sont traités sur le propre matériel d'Anne Machon, avec discrétion. Les modalités sont précisées au devis selon la nature de l'activité du cabinet."),
  ("Pouvez-vous préparer le dossier pour mon AGA ?", "Oui : classement des pièces de l'année et préparation du dossier pour votre comptable ou votre AGA. La déclaration elle-même reste de votre ressort ou de celui de votre comptable.")])

# FAQ enrichies des trois pages principales du secteur rennais
for _slug, _q in [("rennes", ("Quels services proposez-vous aux entreprises rennaises ?", "Secrétariat indépendant, gestion administrative, RAF externalisée à temps partagé, accompagnement à la facturation électronique et formation Excel, pour les PME, indépendants et professions libérales de Rennes.")),
                  ("cesson-sevigne", ("Quels services proposez-vous à Cesson-Sévigné ?", "Secrétariat indépendant, gestion administrative, tableaux de bord, accompagnement à la facturation électronique et formation Excel, pour les entreprises d'Atalante ViaSilva, des Champs Blancs et des zones d'activités de la commune.")),
                  ("saint-gregoire", ("Quels services proposez-vous à Saint-Grégoire ?", "Secrétariat indépendant, gestion administrative des cabinets libéraux, contrôle des factures fournisseurs, préparation des bilans et formation Excel, pour les entreprises, commerces et cabinets de Saint-Grégoire."))]:
    P["assistante-administrative-" + _slug]["faq"].insert(0, _q)
P["assistante-administrative-rennes"]["desc"] = "Assistante administrative indépendante à Rennes : facturation, relances, trésorerie, RAF externalisée, facturation électronique. Sur site ou à distance, 40 € HT/h."
P["assistante-administrative-cesson-sevigne"]["desc"] = "Assistante administrative indépendante à Cesson-Sévigné (ViaSilva, Champs Blancs, Rigourdière) : facturation, relances, notes de frais, tableaux de bord. 40 € HT/h."
P["assistante-administrative-saint-gregoire"]["desc"] = "Assistante administrative indépendante à Saint-Grégoire (Edonia, Champ Daguet, Pontay) : factures, relances, cabinets libéraux, bilans. 40 € HT/h, sans engagement."

# --- Pôles d'affaires ---
def _pole(key, title, desc, city, place, faq):
    P[key] = dict(title=title, desc=desc, kind="service", city=city, place=place, crumbs=[("Villes", "/rennes-metropole"), ("Pôles d'affaires", "/poles-affaires")],
                  service=(f"Assistante administrative indépendante – {place}", "Assistance administrative"), faq=faq)
_pole("assistante-administrative-eurorennes", "Assistante administrative EuroRennes, quartier gare | Excellya",
 "Renfort administratif pour les sièges, cabinets de conseil et d'avocats d'EuroRennes et du quartier de la gare de Rennes : pics, absences, honoraires, reporting.",
 "rennes", "EuroRennes – quartier de la gare de Rennes",
 [("Pouvez-vous renforcer une assistante déjà en poste ?", "Oui. C'est même le cas le plus fréquent dans les sièges et cabinets du quartier de la gare : absorber un pic de facturation, une clôture ou couvrir une absence, sans recruter."),
  ("Gérez-vous les notes d'honoraires d'un cabinet d'avocats ?", "Oui : émission des notes d'honoraires, suivi des provisions et des règlements, relances et classement, avec des modalités de confidentialité précisées au devis."),
  ("Combien coûte une assistante externalisée à EuroRennes ?", "40 € HT de l'heure (48 € TTC), facturés au temps réel et ajustés au quart d'heure, sans engagement.")])
_pole("assistante-administrative-la-courrouze", "Assistante administrative La Courrouze, Saint-Jacques | Excellya",
 "Assistante administrative pour les entreprises de La Courrouze à Saint-Jacques-de-la-Lande : grands comptes, sièges, centres d'affaires. Missions ponctuelles ou régulières.",
 "rennes", "La Courrouze – Saint-Jacques-de-la-Lande",
 [("Intervenez-vous pour une mission ponctuelle dans une grande entreprise ?", "Oui : rattrapage de factures fournisseurs, rapprochement de commandes, archivage avant un déménagement ou préparation d'un audit, sur une mission définie avec un début et une fin."),
  ("Travaillez-vous avec les petites équipes installées en centre d'affaires ?", "Oui. Facturation, relances, notes de frais et pièces pour le comptable, quelques heures par mois, sans engagement."),
  ("Intervenez-vous aussi près de l'aéroport ?", "Oui, dans la zone Airlande et dans tout le sud-ouest de la métropole rennaise, sur site ou à distance.")])
_pole("assistante-administrative-atalante", "Assistante administrative start-up Atalante, ViaSilva | Excellya",
 "Administratif des start-up et entreprises tech d'Atalante Beaulieu et ViaSilva : facturation, notes de frais, suivi des financements, tableaux de bord investisseurs.",
 "cesson-sevigne", "Technopole Atalante Beaulieu et ViaSilva",
 [("Une start-up a-t-elle vraiment besoin d'une assistante externalisée ?", "Quand l'administratif retombe sur un fondateur, oui. Quelques heures par mois suffisent souvent pour la facturation, les notes de frais et le suivi des échéances, ce qui libère du temps pour le produit et les clients."),
  ("Pouvez-vous suivre nos aides et subventions ?", "Oui : calendrier des échéances, pièces justificatives à rassembler, suivi des versements. Le montage des dossiers de financement reste de votre ressort ou de celui de vos conseils."),
  ("Pouvez-vous préparer un tableau de bord pour nos investisseurs ?", "Oui : chiffre d'affaires, trésorerie et dépenses dans un tableau Excel clair, mis à jour chaque mois, que l'équipe peut ensuite faire vivre seule.")])
_pole("assistante-administrative-champeaux-route-de-lorient", "Assistante administrative Champeaux, route de Lorient | Excellya",
 "Assistante administrative pour les PME et agences d'Atalante Champeaux, de la route de Lorient et du parc des Chevrons à Rennes : rattrapage, récurrent, reporting.",
 "rennes", "Atalante Champeaux et route de Lorient, Rennes",
 [("Pouvez-vous rattraper un retard administratif important ?", "Oui. Factures fournisseurs en attente, classement accumulé ou relances jamais faites : je reprends le stock sur une mission courte, puis on décide ensemble s'il faut un suivi régulier."),
  ("Travaillez-vous pour des agences de groupes nationaux ?", "Oui : remontée des chiffres et des pièces au siège dans les formats demandés, suivi des factures locales et interface avec les services centraux."),
  ("Quel est votre tarif ?", "40 € HT de l'heure (48 € TTC), au temps réel, sans engagement ni minimum.")])
_pole("assistante-administrative-laval-gare", "Assistante administrative quartier gare de Laval | Excellya",
 "Assistante administrative pour les sièges, agences et sociétés de services du quartier de la gare de Laval, à 20 minutes de Port-Brillet. 40 € HT/h, sans engagement.",
 "laval", "Quartier de la gare de Laval",
 [("Êtes-vous loin du quartier de la gare de Laval ?", "Non. Le bureau d'Excellya est à Port-Brillet, à une vingtaine de minutes : les passages sur site sont faciles et les frais de déplacement limités."),
  ("Accompagnez-vous les PME lavalloises vers la facturation électronique ?", "Oui : diagnostic, comparatif des plateformes agréées, mise à jour des données clients et prise en main. L'émission devient obligatoire pour les PME au 1er septembre 2027."),
  ("Proposez-vous la formation Excel à Laval ?", "Oui, dans vos locaux ou en visio, sur vos propres fichiers, sur devis.")])
P["poles-affaires"] = dict(title="Pôles d'affaires de Rennes et Laval | Excellya",
 desc="EuroRennes, La Courrouze, Atalante, Champeaux, Edonia, ViaSilva, gare de Laval : une assistante administrative indépendante pour chaque quartier de bureaux.",
 kind="collection", crumbs=[("Villes", "/rennes-metropole")])
