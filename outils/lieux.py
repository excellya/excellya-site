# -*- coding: utf-8 -*-
# Données des pages « RAF / DAF externalisée » par ville et par pôle d'affaires.
# Chaque lieu a un angle propre : tissu local, missions prioritaires, FAQ.
LIEUX = {}
def L(slug, **k): LIEUX[slug] = k

# ---------- Villes ----------
L("rennes", kind="ville", nom="Rennes", cp="35000", dep="Ille-et-Vilaine",
  lead="Trésorerie, prévisionnel, tableaux de bord, contrôle de gestion, préparation des clôtures : je tiens la fonction administrative et financière des PME rennaises quelques heures par mois, en lien avec la direction et l'expert-comptable.",
  local_titre="Le tissu économique rennais",
  local="""<p>Rennes concentre des sièges régionaux, des sociétés de services et du numérique, des PME industrielles et de nombreux cabinets libéraux. Beaucoup de ces entreprises ont dépassé le stade où le dirigeant peut tout suivre seul, sans atteindre la taille qui justifie un directeur administratif et financier à temps plein.</p>
        <ul>
          <li><b>Quartiers d'affaires</b> : EuroRennes autour de la gare, Atalante Beaulieu, Atalante Champeaux et Villejean.</li>
          <li><b>Zones d'activités</b> : l'Écopôle Sud-Est, la ZI Nord vers Saint-Grégoire, Saint-Sulpice et la route de Lorient.</li>
          <li><b>Centre-ville</b> : cabinets d'avocats, d'architectes, d'experts et sociétés de conseil.</li>
        </ul>""",
  missions=["Prévisionnel de trésorerie à 12 mois et suivi mensuel", "Tableau de bord de direction : chiffre d'affaires, marge, charges, trésorerie", "Budget annuel et analyse des écarts", "Poste clients : facturation, relances, recouvrement amiable", "Préparation des clôtures et interface avec l'expert-comptable", "Dossiers bancaires : prévisionnel et pièces pour un financement"],
  carte=("Sur place à Rennes ou à distance", "Je travaille surtout à distance, avec vos outils. Pour un comité de direction, un point mensuel ou une clôture, je viens dans vos locaux : par l'A81, depuis Port-Brillet, c'est moins d'une heure de route."),
  faq=[("Quelle différence entre une RAF et une DAF indépendante ?", "La RAF organise et suit la gestion administrative et financière au quotidien : facturation, trésorerie, fournisseurs, clôtures. La DAF indépendante ajoute le pilotage : prévisionnel, budget, tableaux de bord, aide à la décision et relation avec les banques. Les deux se font quelques heures par mois, sans recrutement."),
       ("Intervenez-vous dans les entreprises rennaises ?", "Oui. Anne Machon se déplace à Rennes pour les lancements, les comités de direction ou les clôtures. Le suivi courant se fait à distance."),
       ("Quel volume d'heures faut-il prévoir ?", "Pour une PME, une à deux journées par mois suffisent souvent pour le prévisionnel, le tableau de bord et le suivi du poste clients, avec un renfort en période de clôture.")])
L("cesson-sevigne", kind="ville", nom="Cesson-Sévigné", cp="35510", dep="Ille-et-Vilaine",
  lead="Sociétés de services, d'ingénierie et du numérique de Cesson-Sévigné : je pilote vos chiffres en tant qu'indépendante, de la facturation au jalon au prévisionnel de trésorerie, pour que la direction décide sur des données fiables.",
  local_titre="Les pôles d'activité de Cesson-Sévigné",
  local="""<p>Cesson-Sévigné réunit une forte concentration d'entreprises de services, d'ingénierie et de technologie. Leur modèle repose souvent sur des projets facturés au jalon ou au temps passé : la rentabilité se joue projet par projet, et la trésorerie dépend du rythme des encaissements.</p>
        <ul>
          <li><b>Atalante ViaSilva</b> et les Champs Blancs, desservis par le métro (stations Atalante et Cesson – ViaSilva).</li>
          <li><b>Les zones d'activités</b> de la Rigourdière, de Bray, des Peupliers, du Bordage et du Grand Gué.</li>
          <li><b>L'Écopôle Sud-Est</b>, partagé avec Rennes et Chantepie.</li>
        </ul>""",
  missions=["Rentabilité par projet : temps passés, coûts, marge", "Facturation au jalon et suivi des encaissements", "Prévisionnel de trésorerie et besoin en fonds de roulement", "Tableau de bord mensuel pour les associés", "Contrôle des notes de frais et des dépenses", "Passage à la facturation électronique"],
  carte=("Sur place ou en visio", "Je me déplace à Cesson-Sévigné pour les comités et les points importants. Le suivi se fait à distance, y compris avec des équipes en télétravail."),
  faq=[("Pouvez-vous suivre la rentabilité de nos projets ?", "Oui : rapprochement des temps passés, des coûts et de la facturation par projet, dans un tableau de bord mis à jour chaque mois."),
       ("Notre trésorerie est tendue à cause des délais de paiement, que faire ?", "Un prévisionnel de trésorerie, un suivi serré du poste clients et une facturation au jalon sans retard sont les premiers leviers. Anne Machon les met en place et les suit."),
       ("Intervenez-vous sur place à Cesson-Sévigné ?", "Oui, pour les lancements et les points mensuels. Le reste du suivi se fait à distance.")])
L("saint-gregoire", kind="ville", nom="Saint-Grégoire", cp="35760", dep="Ille-et-Vilaine",
  lead="Agences du parc Edonia, PME des zones d'activités, commerces et cabinets de santé : je prends en charge le pilotage administratif et financier des entreprises de Saint-Grégoire, en tant qu'indépendante.",
  local_titre="Un pôle économique au nord de Rennes",
  local="""<p>Saint-Grégoire réunit des bureaux du parc Edonia et du secteur Alphasis, des PME et artisans des zones d'activités, des commerces et un pôle santé important. Les besoins financiers y sont très différents : reporting vers un siège pour une agence, suivi de marge pour un commerce, pilotage de trésorerie pour une PME.</p>
        <ul>
          <li><b>Parc Edonia et Alphasis</b> : agences, réseaux bancaires, centres d'affaires.</li>
          <li><b>Zones d'activités</b> : ZAC du Champ Daguet, ZA du Pontay, ZA de la Brosse et ZI Nord.</li>
          <li><b>Commerces et professions de santé</b>.</li>
        </ul>""",
  missions=["Suivi de marge et de chiffre d'affaires pour les commerces", "Reporting mensuel vers un siège ou un réseau", "Prévisionnel de trésorerie et suivi bancaire", "Contrôle des factures fournisseurs et des contrats", "Préparation des clôtures avec l'expert-comptable"],
  carte=("Confidentialité", "Les documents sont traités avec discrétion, sur mon propre matériel. Les modalités sont précisées au devis selon votre activité."),
  faq=[("Pouvez-vous préparer le reporting que notre siège demande ?", "Oui : collecte des chiffres de l'agence, mise au format du siège, envoi dans les délais et suivi des écarts."),
       ("Accompagnez-vous les commerces de Saint-Grégoire ?", "Oui : suivi du chiffre d'affaires et de la marge, des stocks et des fournisseurs, prévisionnel de trésorerie pour les périodes creuses."),
       ("Intervenez-vous sur place ?", "Oui, à Saint-Grégoire pour les lancements et les points réguliers. Le suivi courant se fait à distance.")])
L("bruz", kind="ville", nom="Bruz", cp="35170", dep="Ille-et-Vilaine",
  lead="PME du campus de Ker Lann et du sud de la métropole : je vous apporte une fonction financière en tant qu'indépendante, du prévisionnel au tableau de bord, sans recruter de cadre financier.",
  local_titre="Le sud de la métropole",
  local="""<p>Autour du campus de Ker Lann et dans les communes du sud de Rennes, de nombreuses PME sont en phase de croissance : nouveaux locaux, embauches, premiers financements bancaires. C'est le moment où un suivi financier structuré fait la différence.</p>
        <p>J'interviens aussi à Chartres-de-Bretagne, Saint-Jacques-de-la-Lande, Pont-Péan, Laillé et Orgères.</p>""",
  missions=["Prévisionnel financier pour un projet de croissance ou un financement", "Plan de trésorerie et suivi mensuel", "Tableau de bord d'activité sous Excel", "Suivi des emprunts et des échéances", "Organisation de la facturation et des relances"],
  carte=("Formation Excel", "Besoin d'un tableau de bord que vous ferez vivre seul ? Je le construis et je vous forme à son utilisation."),
  faq=[("Pouvez-vous préparer un prévisionnel pour notre banque ?", "Oui : hypothèses d'activité, plan de trésorerie, compte de résultat prévisionnel et pièces à joindre au dossier. Votre expert-comptable peut le valider si la banque le demande."),
       ("Faut-il un minimum d'heures ?", "Non. Une mission ponctuelle, comme un prévisionnel, est possible, comme un suivi mensuel."),
       ("Intervenez-vous sur place à Bruz ?", "Oui, pour les lancements et les points importants. Le reste se fait à distance.")])
L("vitre", kind="ville", nom="Vitré", cp="35500", dep="Ille-et-Vilaine",
  lead="Industriels, PME et entreprises artisanales du pays de Vitré : basée à Port-Brillet, entre Vitré et Laval, je pilote vos coûts, vos marges et votre trésorerie en tant qu'indépendante.",
  local_titre="Un tissu industriel dense",
  local="""<p>Le pays de Vitré compte de nombreuses PME industrielles et entreprises artisanales. Les enjeux financiers y sont concrets : coûts de revient, marges, stocks, besoin en fonds de roulement. Les dirigeants y gèrent souvent eux-mêmes le suivi financier, sans outil adapté.</p>
        <p>J'interviens aussi à Châteaubourg, Argentré-du-Plessis, Étrelles, Val-d'Izé et La Guerche-de-Bretagne.</p>""",
  missions=["Calcul des coûts de revient et suivi des marges", "Suivi des stocks et du besoin en fonds de roulement", "Reporting de production et indicateurs, y compris QSE", "Prévisionnel de trésorerie", "Contrôle des factures fournisseurs et des commandes"],
  carte=("Tout près de chez vous", "Basée à Port-Brillet, je peux passer régulièrement dans vos locaux du pays de Vitré pour les points mensuels et les clôtures."),
  faq=[("Pouvez-vous calculer nos coûts de revient ?", "Oui : rapprochement des achats, de la main-d'œuvre et des frais, puis tableau de suivi des marges par produit ou par chantier."),
       ("Pouvez-vous gérer un reporting QSE ?", "Oui. Anne Machon travaille régulièrement sur des données chiffrées d'entreprise, par exemple le suivi des déchets dans une démarche QSE."),
       ("Êtes-vous loin de Vitré ?", "Non. Le bureau d'Excellya est à Port-Brillet, entre Vitré et Laval.")])
L("chantepie", kind="ville", nom="Chantepie", cp="35135", dep="Ille-et-Vilaine",
  lead="PME industrielles, grossistes et sociétés de services de l'Écopôle Sud-Est : je renforce votre fonction financière en tant qu'indépendante, notamment en période de clôture.",
  local_titre="Au cœur de l'Écopôle Sud-Est",
  local="""<p>L'Écopôle Sud-Est, ancienne ZI Sud-Est, réunit environ 700 entreprises sur Rennes, Cesson-Sévigné et Chantepie : PME industrielles, grossistes, artisans et sociétés de services. Beaucoup ont un service comptable réduit, vite saturé lors des clôtures ou des pics d'activité.</p>
        <p>À Chantepie : la ZA des Loges - Logettes, la ZAC des Rives du Blosne, le Val Blanc et le parc d'activités Rocade Sud.</p>""",
  missions=["Renfort du service comptable et financier en période de clôture", "Suivi de trésorerie et du poste clients", "Contrôle des factures fournisseurs", "Tableaux de bord de direction", "Passage à la facturation électronique"],
  carte=("Accès rapide", "Depuis la rocade sud, Chantepie est facile d'accès. Je viens dans vos locaux pour les clôtures et les points réguliers."),
  faq=[("Pouvez-vous renforcer notre service comptable pendant la clôture ?", "Oui : préparation des pièces, pointage bancaire, suivi des factures, interface avec l'expert-comptable. La tenue de la comptabilité reste du ressort de votre cabinet ou de votre service."),
       ("Intervenez-vous pour un besoin ponctuel ?", "Oui, sans engagement ni durée minimale."),
       ("Quels services pour un grossiste ?", "Suivi du poste clients et des encaissements, contrôle des factures fournisseurs, suivi de marge et prévisionnel de trésorerie.")])
L("laval", kind="ville", nom="Laval", cp="53000", dep="Mayenne",
  lead="PME, sièges et cabinets de l'agglomération lavalloise : basée à Port-Brillet, à une vingtaine de minutes, je tiens votre fonction administrative et financière en tant qu'indépendante.",
  local_titre="Le premier pôle économique de la Mayenne",
  local="""<p>Laval concentre une grande partie des entreprises du département : industriels des zones d'activités, sièges de groupes mayennais, sociétés de services, cabinets du centre-ville. La proximité de mon bureau permet des passages fréquents sur site.</p>
        <ul>
          <li><b>La zone industrielle des Touches</b> et la grande zone d'activités du nord-est.</li>
          <li><b>Le quartier de la gare</b>, nouveau pôle de bureaux.</li>
          <li><b>Le futur Parc Grand Ouest</b>, le long de l'A81.</li>
        </ul>""",
  missions=["Prévisionnel et suivi de trésorerie", "Tableaux de bord de direction", "Contrôle de gestion : coûts, marges, écarts au budget", "Relation avec les banques et dossiers de financement", "Passage à la facturation électronique"],
  carte=("Tout près de Laval", "Installée à Port-Brillet, je rejoins l'agglomération lavalloise en une vingtaine de minutes, avec des frais de déplacement réduits."),
  faq=[("Pouvez-vous être présente chaque mois dans nos locaux à Laval ?", "Oui. La proximité de Port-Brillet permet un passage mensuel ou plus, pour le comité de direction ou le suivi des chiffres."),
       ("Accompagnez-vous une PME lavalloise vers la facturation électronique ?", "Oui : diagnostic, comparatif des plateformes agréées, mise à jour du fichier clients et prise en main. Les PME doivent émettre leurs factures électroniques au 1er septembre 2027."),
       ("Faites-vous la comptabilité ?", "Non. La tenue de la comptabilité est réservée aux experts-comptables. Anne Machon prépare les pièces et fait l'interface avec le cabinet.")])
L("change", kind="ville", nom="Changé", cp="53810", dep="Mayenne",
  lead="Start-up de la Technopole, PME des zones d'activités : je vous apporte une fonction financière en tant qu'indépendante, du suivi des financements aux tableaux de bord pour les associés.",
  local_titre="La Technopole et les zones d'activités",
  local="""<p>Changé compte six zones artisanales, plus de 200 entreprises dont de grands groupes, et le parc Technopole avec les écoles d'ingénieurs. Les jeunes entreprises de la Technopole ont des besoins financiers précis : suivi des aides et des prêts, prévisionnel pour les investisseurs, tableau de bord pour les associés.</p>
        <ul>
          <li><b>Le parc Technopole</b> et la Maison de la Technopole.</li>
          <li><b>Le Parc Cérès</b> et <b>la zone des Grands Prés</b>.</li>
        </ul>""",
  missions=["Suivi des aides, prêts et subventions", "Prévisionnel financier pour les associés et les investisseurs", "Tableau de bord mensuel", "Facturation et suivi des encaissements", "Formation Excel des équipes"],
  carte=("Start-up et jeunes entreprises", "Quand l'équipe est petite, le suivi financier retombe sur les fondateurs. Je le prends en charge quelques heures par mois."),
  faq=[("Pouvez-vous suivre nos aides et subventions ?", "Oui : calendrier des échéances, pièces justificatives, suivi des versements. Le montage des dossiers reste de votre ressort ou de celui de vos conseils."),
       ("Pouvez-vous préparer un prévisionnel pour une levée de fonds ?", "Anne Machon prépare le prévisionnel financier et le plan de trésorerie à partir de vos hypothèses. La valorisation et la négociation restent l'affaire de vos conseils."),
       ("Êtes-vous loin de Changé ?", "Non, à une vingtaine de minutes, depuis Port-Brillet.")])
L("saint-berthevin", kind="ville", nom="Saint-Berthevin", cp="53940", dep="Mayenne",
  lead="Transport, logistique, artisanat et commerce : à quelques minutes de mon bureau de Port-Brillet, j'accompagne les entreprises de Saint-Berthevin dans le pilotage de leurs coûts et de leur trésorerie.",
  local_titre="Transport, logistique et zones d'activités",
  local="""<p>À l'ouest de Laval, Saint-Berthevin accueille plusieurs zones d'activités et une plateforme de transport combiné rail-route. Dans le transport et la logistique, les marges sont faibles et les volumes de factures importants : un écart de facturation ou un retard de paiement pèse vite sur la trésorerie.</p>
        <ul><li>La ZA des Giraumeries, la ZA des Chênes et la ZA Louis Armand.</li></ul>""",
  missions=["Suivi des coûts et des marges par client ou par tournée", "Rapprochement commandes, livraisons et factures", "Suivi du poste clients et recouvrement", "Prévisionnel de trésorerie", "Contrôle des contrats et des frais"],
  carte=("Proximité", "Saint-Berthevin est à deux pas de Port-Brillet : je peux passer dans vos locaux aussi souvent que la mission le demande."),
  faq=[("Pouvez-vous suivre nos marges par client ?", "Oui : rapprochement du chiffre d'affaires, des coûts directs et des frais par client ou par tournée, dans un tableau de bord mensuel."),
       ("Gérez-vous les litiges de facturation ?", "Oui : rapprochement des commandes, des livraisons et des factures, puis suivi des écarts jusqu'à leur règlement."),
       ("Quel est le tarif ?", "40 € HT de l'heure, au temps réel, sans engagement.")])
L("la-gravelle", kind="ville", nom="La Gravelle", cp="53410", dep="Mayenne",
  lead="Au bord de l'A81, le parc d'activités des Pavés accueille des entreprises de la logistique et de l'industrie. Installée à quelques minutes, à Port-Brillet, je pilote leurs chiffres en tant qu'indépendante.",
  local_titre="Le parc d'activités des Pavés",
  local="""<p>Le parc d'activités des Pavés, juste à côté du péage de La Gravelle, attire des entreprises qui ont besoin d'être entre Rennes et Laval. Logistique, transport, industrie : ce sont des activités où les flux financiers sont importants et où un suivi rigoureux protège la marge.</p>
        <p>J'interviens aussi à Port-Brillet, Saint-Pierre-la-Cour, La Brûlatte et Loiron-Ruillé.</p>""",
  missions=["Reporting d'activité et indicateurs", "Suivi des coûts et des marges", "Contrôle des factures fournisseurs et des commandes", "Prévisionnel de trésorerie", "Préparation des clôtures"],
  carte=("Votre voisine", "La Gravelle est la commune la plus proche de mon bureau : un interlocuteur disponible et des frais de déplacement réduits au minimum."),
  faq=[("Travaillez-vous avec les entreprises du parc des Pavés ?", "Oui. Le parc est à quelques minutes du bureau d'Excellya, ce qui permet des passages fréquents sur site."),
       ("Pouvez-vous mettre en place un reporting pour notre siège ?", "Oui : indicateurs d'activité, coûts et marges, au format demandé par le siège, chaque mois."),
       ("Faut-il un engagement ?", "Non, ni engagement ni durée minimale.")])

# ---------- Pôles d'affaires ----------
L("eurorennes", kind="pole", nom="EuroRennes", ville="rennes", place="EuroRennes – quartier de la gare de Rennes", ref="Rennes · Quartier d'affaires de la gare",
  h1="RAF et DAF externalisée à EuroRennes et dans le quartier de la gare",
  lead="Sièges régionaux, cabinets de conseil, d'avocats et d'expertise du quartier de la gare de Rennes : je renforce votre fonction financière en tant qu'indépendante, sans créer de poste.",
  bref=[("Pour qui", "Sièges et directions régionales, cabinets de conseil, d'avocats, d'expertise"), ("Accès", "Gare de Rennes, métro lignes A et B"), ("Missions", "Reporting au siège, honoraires, trésorerie, clôtures"), ("Tarif", "40 € HT de l'heure, sans engagement")],
  corps="""        <h2>Un quartier de sièges et de cabinets</h2>
        <p>Le quartier d'affaires de la gare de Rennes accueille surtout des directions régionales, des sièges d'entreprises bretonnes et des cabinets de conseil, d'avocats ou d'expertise. Les équipes sont réduites : la fonction financière repose souvent sur une seule personne, qui sature dès qu'une clôture ou un audit arrive.</p>
        <h2>Pour une direction régionale ou un siège</h2>
        <ul>
          <li><b>Reporting</b> : remontée mensuelle des chiffres au groupe, au format et dans les délais demandés.</li>
          <li><b>Clôtures et audits</b> : préparation des pièces, justification des comptes de tiers, interface avec les commissaires aux comptes et l'expert-comptable.</li>
          <li><b>Remplacement</b> : continuité de la fonction financière pendant une absence ou un recrutement.</li>
        </ul>
        <h2>Pour un cabinet d'avocats ou de conseil</h2>
        <p>Je suis la rentabilité des dossiers, l'émission des notes d'honoraires, les provisions et le recouvrement, et je tiens un prévisionnel de trésorerie pour les associés. Les modalités de confidentialité sont précisées au devis.</p>""",
  faq=[("Pouvez-vous préparer le reporting mensuel vers notre groupe ?", "Oui : collecte des chiffres, mise au format du groupe, envoi dans les délais et explication des écarts."),
       ("Suivez-vous la rentabilité des dossiers d'un cabinet ?", "Oui : temps passés, honoraires facturés et encaissés, provisions, dans un tableau de bord pour les associés."),
       ("Combien coûte une RAF externalisée à EuroRennes ?", "40 € HT de l'heure (48 € TTC), au temps réel, sans engagement.")])
L("la-courrouze", kind="pole", nom="La Courrouze", ville="rennes", place="La Courrouze – Saint-Jacques-de-la-Lande", ref="Saint-Jacques-de-la-Lande · Rennes sud-ouest",
  h1="RAF et DAF externalisée à La Courrouze (Saint-Jacques-de-la-Lande)",
  lead="Grands comptes, sièges et PME de services du pôle tertiaire de La Courrouze : je prends en charge des missions financières ponctuelles ou un suivi régulier, à deux stations de métro de la gare.",
  bref=[("Pour qui", "Sièges, grandes entreprises, PME de services, entreprises en centre d'affaires"), ("Accès", "Métro B, stations La Courrouze et Saint-Jacques – Gaîté"), ("Missions", "Missions ponctuelles, clôtures, tableaux de bord, trésorerie"), ("Tarif", "40 € HT de l'heure, sans engagement")],
  corps="""        <h2>Un pôle tertiaire récent</h2>
        <p>Construit sur une ancienne friche militaire, à cheval sur Rennes et Saint-Jacques-de-la-Lande, le quartier de La Courrouze accueille des immeubles de bureaux récents, des sièges, des centres d'affaires et des espaces de coworking : de grandes structures comme de petites équipes.</p>
        <h2>Pour les grandes structures : des missions bornées</h2>
        <p>Le besoin n'est pas toujours de créer un poste, mais de passer un cap : rattrapage d'un retard de factures fournisseurs, justification de comptes avant un audit, mise en place d'un tableau de bord, préparation d'une clôture. J'interviens sur une mission définie, avec un début et une fin.</p>
        <h2>Pour les petites équipes : une fonction financière légère</h2>
        <p>Une entreprise de quelques personnes en bureaux flexibles n'a pas de responsable financier. Je tiens le prévisionnel de trésorerie, le suivi du poste clients et le tableau de bord mensuel, quelques heures par mois.</p>
        <p>J'interviens aussi dans la zone Airlande, près de l'aéroport, et dans tout le sud-ouest de la métropole.</p>""",
  faq=[("Intervenez-vous pour une mission ponctuelle ?", "Oui : rattrapage, préparation d'audit ou de clôture, mise en place d'un outil, avec un début et une fin définis au devis."),
       ("Travaillez-vous avec les petites équipes en centre d'affaires ?", "Oui : prévisionnel de trésorerie, poste clients, tableau de bord, quelques heures par mois."),
       ("Intervenez-vous près de l'aéroport ?", "Oui, dans la zone Airlande et dans tout le sud-ouest de la métropole rennaise.")])
L("atalante", kind="pole", nom="Atalante Beaulieu et ViaSilva", ville="cesson-sevigne", place="Technopole Atalante Beaulieu et ViaSilva", ref="Rennes Beaulieu · Cesson-Sévigné ViaSilva",
  h1="DAF indépendante pour les start-up d'Atalante et ViaSilva",
  lead="Start-up, éditeurs de logiciels, entreprises de cybersécurité et de R&D de la technopole : je tiens votre fonction financière en tant qu'indépendante pour que les fondateurs restent sur le produit et les clients.",
  bref=[("Pour qui", "Start-up, scale-up, éditeurs, cybersécurité, R&D"), ("Accès", "Métro B, stations Atalante et Cesson – ViaSilva"), ("Missions", "Prévisionnel, suivi des financements, tableaux de bord investisseurs"), ("Tarif", "40 € HT de l'heure, sans engagement")],
  corps="""        <h2>La fonction financière d'une start-up</h2>
        <p>Autour du campus de Beaulieu et du quartier ViaSilva, la technopole rassemble des entreprises du numérique, de la cybersécurité et de la recherche. Dans une start-up, la finance retombe souvent sur un fondateur, alors que les enjeux sont forts : autonomie de trésorerie, échéances des aides, attentes des investisseurs.</p>
        <h2>Ce que je prends en charge</h2>
        <ul>
          <li><b>Prévisionnel et autonomie de trésorerie</b> : combien de mois devant vous, et quand préparer le prochain financement.</li>
          <li><b>Suivi des financements</b> : échéances des prêts, des aides et des subventions, pièces justificatives.</li>
          <li><b>Tableaux de bord pour les investisseurs</b> : chiffre d'affaires récurrent, dépenses, trésorerie.</li>
          <li><b>Facturation des abonnements et des prestations</b>, suivi des encaissements.</li>
          <li><b>Organisation</b> : notes de frais, procédures simples, interface avec l'expert-comptable.</li>
        </ul>
        <h2>À distance, comme vos équipes</h2>
        <p>Je travaille avec vos outils en ligne, que l'équipe soit sur site, en télétravail ou répartie. Je me déplace à Beaulieu ou à ViaSilva pour les comités et les points importants.</p>""",
  faq=[("Une start-up a-t-elle besoin d'une DAF indépendante ?", "Dès que la trésorerie, les financements et le reporting aux investisseurs prennent du temps aux fondateurs, oui. Quelques heures par mois suffisent souvent."),
       ("Pouvez-vous suivre notre autonomie de trésorerie ?", "Oui : prévisionnel mensuel, nombre de mois d'autonomie, alerte quand il faut préparer le prochain financement."),
       ("Préparez-vous un tableau de bord pour nos investisseurs ?", "Oui, sous Excel, mis à jour chaque mois, avec les indicateurs qu'ils suivent.")])
L("champeaux-route-de-lorient", kind="pole", nom="Champeaux et route de Lorient", ville="rennes", place="Atalante Champeaux et route de Lorient, Rennes", ref="Rennes nord-ouest et ouest",
  h1="RAF externalisée à Atalante Champeaux et route de Lorient",
  lead="PME installées et agences régionales de l'ouest et du nord-ouest rennais : je reprends le pilotage financier courant et je structure vos outils de suivi, en tant qu'indépendante.",
  bref=[("Pour qui", "PME installées, agences de groupes nationaux, sociétés de services"), ("Secteurs", "Atalante Champeaux, route de Lorient, parc des Chevrons"), ("Missions", "Structuration, contrôle de gestion, reporting, trésorerie"), ("Tarif", "40 € HT de l'heure, sans engagement")],
  corps="""        <h2>Des entreprises installées de longue date</h2>
        <p>Au nord-ouest de Rennes, Atalante Champeaux réunit des entreprises de technologie et de services, des centres d'affaires et des agences. À l'ouest, la route de Lorient concentre de grands immeubles de bureaux et des PME établies, et le parc des Chevrons accueille de nouvelles surfaces de bureaux sur une ancienne friche industrielle.</p>
        <p>Ces entreprises ont des process en place depuis des années. Leur besoin est souvent de fiabiliser leurs chiffres et de gagner en visibilité, pas de tout réorganiser.</p>
        <h2>Ce que je reprends le plus souvent</h2>
        <ul>
          <li><b>Contrôle de gestion</b> : coûts par activité, marges, écarts au budget.</li>
          <li><b>Tableaux de bord</b> : remplacement de fichiers anciens par un outil fiable et partagé.</li>
          <li><b>Coûts</b> : revue des contrats d'assurance, des prestataires et des frais bancaires.</li>
          <li><b>Trésorerie</b> : prévisionnel et suivi du poste clients.</li>
        </ul>
        <h2>Pour les agences de groupes nationaux</h2>
        <p>Une agence régionale doit remonter des chiffres au siège dans des formats précis. Je prends en charge ces envois réguliers et je fais l'interface avec les services centraux.</p>""",
  faq=[("Pouvez-vous fiabiliser nos tableaux de bord ?", "Oui : reprise des fichiers existants, contrôle des formules et des sources, puis un tableau de bord clair que l'équipe peut faire vivre."),
       ("Travaillez-vous pour des agences de groupes nationaux ?", "Oui : reporting vers le siège, suivi des coûts locaux et interface avec les services centraux."),
       ("Pouvez-vous réduire nos coûts ?", "Anne Machon passe en revue les contrats d'assurance, de prestataires et les frais bancaires, et vous propose des pistes d'économie chiffrées.")])
L("laval-gare", kind="pole", nom="Quartier de la gare de Laval", ville="laval", place="Quartier de la gare de Laval", ref="Laval · Quartier d'affaires de la gare",
  h1="RAF et DAF externalisée dans le quartier de la gare de Laval",
  lead="Sièges mayennais, agences et sociétés de services installés autour de la gare de Laval : je tiens votre fonction financière en tant qu'indépendante, à une vingtaine de minutes de mon bureau.",
  bref=[("Pour qui", "Sièges mayennais, agences, sociétés de services"), ("Accès", "Gare LGV de Laval, à une vingtaine de minutes de Port-Brillet"), ("Missions", "Pilotage, trésorerie, reporting, facturation électronique"), ("Tarif", "40 € HT de l'heure, sans engagement")],
  corps="""        <h2>Un nouveau quartier de bureaux</h2>
        <p>Depuis l'arrivée de la ligne à grande vitesse, le quartier de la gare de Laval s'est transformé : immeubles de bureaux face au parvis, Maison des entreprises, espaces de coworking. Il réunit des sièges de groupes mayennais, des agences bancaires et des sociétés de services.</p>
        <h2>Ce que je fais pour ces entreprises</h2>
        <ul>
          <li><b>Pour les PME et les sièges</b> : prévisionnel, tableaux de bord de direction, contrôle de gestion, préparation des clôtures.</li>
          <li><b>Pour les agences</b> : reporting vers le réseau, suivi du poste clients, contrôle des dépenses.</li>
          <li><b>Pour toutes</b> : passage à la facturation électronique, obligatoire pour l'émission des factures des PME au 1er septembre 2027.</li>
        </ul>
        <h2>La proximité comme atout</h2>
        <p>Mon bureau est à Port-Brillet. Je peux participer à vos comités de direction, passer chaque mois pour le suivi des chiffres ou former vos équipes à Excel, avec des frais de déplacement limités.</p>""",
  faq=[("Pouvez-vous participer à nos comités de direction à Laval ?", "Oui. La proximité de Port-Brillet permet une présence régulière, pour présenter les chiffres du mois et le prévisionnel."),
       ("Accompagnez-vous les PME vers la facturation électronique ?", "Oui : diagnostic, comparatif des plateformes agréées, mise à jour des données clients et prise en main."),
       ("Proposez-vous la formation Excel à Laval ?", "Oui, dans vos locaux ou en visio, sur vos propres fichiers, sur devis.")])
