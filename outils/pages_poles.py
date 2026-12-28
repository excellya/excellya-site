# -*- coding: utf-8 -*-
# Pages « pôles d'affaires » : un angle propre à chaque quartier de bureaux, plus une page qui les regroupe.
import os, re
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
D = "https://www.excellya.fr"
TPL = open(os.path.join(PUB, 'assistante-administrative-cesson-sevigne.html'), encoding='utf-8').read()

def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def card(t, body): return f'<div class="card"><h3>{t}</h3>{body}</div>'
def bref(rows): return '<div class="card bref"><span class="ref">En bref</span><dl>' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows) + '</dl></div>\n    '
TARIF = card("Tarif", "<p><b>40 € HT de l'heure</b> (48 € TTC), au temps réel, ajusté au quart d'heure, sans engagement ni durée minimale.</p><a class=\"more\" href=\"/cout-assistante-externalisee\">Comparer avec un salarié →</a>")
def autres(cur):
    L = [("EuroRennes et quartier de la gare", "/assistante-administrative-eurorennes"), ("La Courrouze", "/assistante-administrative-la-courrouze"),
         ("Atalante Beaulieu et ViaSilva", "/assistante-administrative-atalante"), ("Champeaux et route de Lorient", "/assistante-administrative-champeaux-route-de-lorient"),
         ("Parc Edonia et Alphasis (Saint-Grégoire)", "/assistante-administrative-saint-gregoire"), ("Quartier de la gare de Laval", "/assistante-administrative-laval-gare"),
         ("Laval Mayenne Technopole (Changé)", "/assistante-administrative-change")]
    return card("Autres pôles d'affaires", ul([f'<a href="{h}">{t}</a>' for t, h in L if h != cur]) + '<a class="more" href="/poles-affaires">Tous les pôles →</a>')

def page(slug, label, ref, h1, lead, rows, left, right, cta):
    btns = "".join(f'<a class="btn {"solid" if i == 0 else "ghost"}" href="{h}">{t}</a>' for i, (t, h) in enumerate(cta))
    return f'''<section class="view" id="v-{slug}" data-nav="rennes-metropole">
  <div class="wrap">
    <p class="crumb"><a href="/rennes-metropole">Villes</a> › <a href="/poles-affaires">Pôles d'affaires</a> › {label}</p>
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
        {autres("/" + slug)}
      </div>
    </div>
    <div class="cta-row block" style="margin-top:40px">{btns}</div>
  </div>
</section>
'''

def write(slug, main_html):
    s = TPL
    a = s.index('<main>') + 6; b = s.index('</main>')
    s = s[:a] + "\n" + main_html + "\n" + s[b:]
    canon = D + "/" + slug
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{canon}">', s, count=1)
    open(os.path.join(PUB, slug + ".html"), "w", encoding="utf-8").write(s)

P = {}
P["assistante-administrative-eurorennes"] = page("assistante-administrative-eurorennes", "EuroRennes",
 "Rennes · Quartier d'affaires de la gare",
 "Assistante administrative à EuroRennes et dans le quartier de la gare",
 "Sièges régionaux, cabinets de conseil, d'avocats et d'expertise installés autour de la gare de Rennes : je prends en charge une partie de votre gestion administrative, en renfort de vos équipes ou à la place d'un poste que vous ne voulez pas créer.",
 [("Pour qui", "Sièges et directions régionales, cabinets de conseil, d'avocats, d'expertise"), ("Accès", "Gare de Rennes, métro lignes A et B, à moins d'une heure de mon bureau par l'A81"), ("Missions", "Renfort de l'assistanat, facturation, reporting, notes de frais"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Un quartier de sièges et de cabinets</h2>
        <p>Le quartier d'affaires qui s'est construit autour de la gare de Rennes accueille surtout des directions régionales, des sièges d'entreprises bretonnes et des cabinets de conseil, d'avocats ou d'expertise. Les équipes y sont souvent réduites et très spécialisées : l'administratif repose sur une ou deux personnes, qui saturent dès qu'un pic arrive.</p>
        <h2>Ce que j'apporte à une équipe déjà en place</h2>
        <ul>
          <li><b>Absorber un pic</b> : clôture, campagne de facturation, audit, déménagement de bureaux.</li>
          <li><b>Couvrir une absence</b> : congé, arrêt, poste vacant pendant un recrutement.</li>
          <li><b>Reprendre une tâche chronophage</b> : notes de frais des consultants, facturation des honoraires, relances.</li>
          <li><b>Fiabiliser le reporting</b> : tableaux de bord mensuels pour la direction régionale ou le siège.</li>
        </ul>
        <h2>Pour les cabinets d'avocats et de conseil</h2>
        <p>Le temps d'un associé ou d'un consultant se facture cher. Je prends en charge l'émission des notes d'honoraires, le suivi des provisions, les relances et le classement des pièces, avec la discrétion qu'exige votre activité. Les modalités de confidentialité sont précisées au devis.</p>
        <h2>Sur place quand c'est utile</h2>
        <p>La plupart des tâches se font à distance, avec vos outils. Pour un lancement ou un point mensuel, je viens dans vos locaux : le quartier de la gare se rejoint facilement en train ou par l'A81.</p>""",
 TARIF, [("Demander un devis", "/contact"), ("Assistante administrative à Rennes", "/assistante-administrative-rennes")])

P["assistante-administrative-la-courrouze"] = page("assistante-administrative-la-courrouze", "La Courrouze",
 "Saint-Jacques-de-la-Lande · Rennes sud-ouest",
 "Assistante administrative à La Courrouze (Saint-Jacques-de-la-Lande)",
 "Grands comptes, sièges sociaux, PME de services et centres d'affaires du pôle tertiaire de La Courrouze : je vous apporte un renfort administratif souple, au temps passé, à deux stations de métro de la gare de Rennes.",
 [("Pour qui", "Sièges, grands comptes, PME de services, entreprises en centre d'affaires"), ("Accès", "Métro B, stations La Courrouze et Saint-Jacques – Gaîté, rocade sud-ouest"), ("Missions", "Factures fournisseurs, litiges, reporting, archivage"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Un pôle tertiaire récent</h2>
        <p>Construit sur une ancienne friche militaire, à cheval sur Rennes et Saint-Jacques-de-la-Lande, le quartier de La Courrouze accueille des immeubles de bureaux récents, des sièges d'entreprises, des centres d'affaires et des espaces de coworking. On y trouve à la fois de grandes structures et de petites équipes installées dans des bureaux flexibles.</p>
        <h2>Pour les grandes structures : un renfort ponctuel</h2>
        <p>Dans une grande entreprise, le besoin n'est pas toujours de créer un poste mais de passer un cap : traitement d'un retard de factures fournisseurs, rapprochement de commandes, archivage avant un déménagement, préparation d'un audit. J'interviens sur une mission définie, avec un début et une fin.</p>
        <h2>Pour les petites équipes en centre d'affaires</h2>
        <p>Une entreprise de trois ou quatre personnes installée en bureaux flexibles n'a pas d'assistante. Je reprends la facturation, les relances, les notes de frais et la préparation des pièces pour le comptable, quelques heures par mois.</p>
        <h2>Les missions les plus demandées</h2>
        <ul>
          <li>Contrôle et règlement des factures fournisseurs, suivi des litiges</li>
          <li>Facturation clients et relance des impayés</li>
          <li>Tableaux de bord et reporting chiffré</li>
          <li>Classement, numérisation et archivage</li>
        </ul>
        <p>Je travaille aussi avec les entreprises de la zone Airlande, près de l'aéroport, et du sud-ouest de la métropole.</p>""",
 TARIF, [("Parler de votre besoin", "/contact"), ("PME et grandes entreprises", "/entreprises")])

P["assistante-administrative-atalante"] = page("assistante-administrative-atalante", "Atalante Beaulieu et ViaSilva",
 "Rennes Beaulieu · Cesson-Sévigné ViaSilva",
 "Assistante administrative pour les entreprises tech d'Atalante Beaulieu et ViaSilva",
 "Start-up, éditeurs de logiciels, entreprises de cybersécurité et de R&D de la technopole : je prends en charge votre administratif pour que vos fondateurs et vos ingénieurs restent sur le produit.",
 [("Pour qui", "Start-up, scale-up, éditeurs, cybersécurité, R&D"), ("Accès", "Métro B, stations Atalante et Cesson – ViaSilva, campus de Beaulieu"), ("Missions", "Facturation, notes de frais, suivi des financements, tableaux de bord"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>L'administratif d'une start-up, sans recruter</h2>
        <p>Autour du campus de Beaulieu et du quartier ViaSilva, la technopole rassemble des entreprises du numérique, de la cybersécurité et de la recherche, des jeunes pousses aux grands groupes. Dans une start-up, l'administratif retombe souvent sur un fondateur, le soir, entre deux sprints. C'est exactement ce que je peux reprendre.</p>
        <h2>Les sujets propres aux jeunes entreprises tech</h2>
        <ul>
          <li><b>Facturation des abonnements et des prestations</b> : émission, suivi des encaissements, relances.</li>
          <li><b>Notes de frais</b> de l'équipe : collecte, contrôle et préparation pour le comptable.</li>
          <li><b>Suivi des financements</b> : échéances des prêts, des aides et des subventions, pièces justificatives à fournir.</li>
          <li><b>Tableaux de bord pour les associés et les investisseurs</b> : chiffre d'affaires récurrent, trésorerie, dépenses.</li>
          <li><b>Organisation administrative</b> : dossier partagé, procédures simples, prise en main par l'équipe.</li>
        </ul>
        <h2>Pour les entreprises plus établies</h2>
        <p>Les PME et les filiales de la technopole font appel à moi pour un renfort sur la facturation au temps passé, le contrôle des factures fournisseurs ou la préparation des clôtures, en lien avec leur expert-comptable.</p>
        <h2>À distance, comme vos équipes</h2>
        <p>Je travaille avec vos outils en ligne, que l'équipe soit sur site, en télétravail ou répartie. Je me déplace à Beaulieu ou à ViaSilva pour le lancement et les points importants.</p>""",
 card("Formation Excel", "<p>Besoin d'un tableau de suivi propre pour vos associés ? Je le construis et je forme l'équipe à le faire vivre.</p><a class=\"more\" href=\"/formation-excel-cesson-sevigne\">Formation Excel à Cesson-Sévigné →</a>") + "\n        " + TARIF,
 [("Parler de votre besoin", "/contact"), ("Assistante administrative à Cesson-Sévigné", "/assistante-administrative-cesson-sevigne")])

P["assistante-administrative-champeaux-route-de-lorient"] = page("assistante-administrative-champeaux-route-de-lorient", "Champeaux et route de Lorient",
 "Rennes nord-ouest et ouest",
 "Assistante administrative à Atalante Champeaux et route de Lorient",
 "PME installées, agences régionales et entreprises de services de l'ouest et du nord-ouest rennais : je prends en charge vos tâches administratives récurrentes, au temps passé et sans engagement.",
 [("Pour qui", "PME installées, agences régionales, sociétés de services"), ("Secteurs", "Atalante Champeaux, route de Lorient, parc des Chevrons"), ("Missions", "Fournisseurs, facturation, trésorerie, archivage, reporting"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Des entreprises installées de longue date</h2>
        <p>Au nord-ouest de Rennes, le secteur d'Atalante Champeaux réunit des entreprises de technologie et de services, des centres d'affaires et des agences. À l'ouest, la route de Lorient concentre de grands immeubles de bureaux et des PME établies, et le parc des Chevrons accueille de nouvelles surfaces de bureaux sur une ancienne friche industrielle.</p>
        <p>Ces entreprises ont des process en place depuis des années. Leur besoin est souvent de remettre de l'ordre ou d'absorber une charge, pas de tout réorganiser.</p>
        <h2>Ce que je reprends le plus souvent</h2>
        <ul>
          <li><b>Rattrapage</b> : factures fournisseurs en attente, classement accumulé, relances jamais faites.</li>
          <li><b>Récurrent</b> : facturation mensuelle, suivi des encaissements, pointage bancaire.</li>
          <li><b>Coûts</b> : comparatif des contrats d'assurance, des prestataires et des frais bancaires.</li>
          <li><b>Archivage</b> : numérisation et tri avant un déménagement ou une réorganisation des bureaux.</li>
          <li><b>Reporting</b> : tableaux de bord pour la direction ou le siège national.</li>
        </ul>
        <h2>Pour les agences de groupes nationaux</h2>
        <p>Une agence régionale doit souvent remonter des chiffres et des pièces au siège dans des formats précis. Je prends en charge ces envois réguliers et je fais l'interface avec les services centraux.</p>""",
 TARIF, [("Demander un devis", "/contact"), ("Assistante administrative à Rennes", "/assistante-administrative-rennes")])

P["assistante-administrative-laval-gare"] = page("assistante-administrative-laval-gare", "Quartier de la gare de Laval",
 "Laval · Quartier d'affaires de la gare",
 "Assistante administrative dans le quartier de la gare de Laval",
 "Le quartier de la gare de Laval est devenu un pôle de bureaux, avec des sièges d'entreprises mayennaises, des agences bancaires et des services aux entreprises. Basée à Port-Brillet, à une vingtaine de minutes, j'y interviens facilement.",
 [("Pour qui", "Sièges mayennais, agences, banques, sociétés de services, coworking"), ("Accès", "Gare LGV de Laval, à une vingtaine de minutes de mon bureau"), ("Missions", "Facturation, relances, trésorerie, facturation électronique"), ("Tarif", "40 € HT de l'heure, sans engagement")],
 """        <h2>Un nouveau quartier de bureaux au cœur de Laval</h2>
        <p>Depuis l'arrivée de la ligne à grande vitesse, le quartier de la gare de Laval s'est transformé : immeubles de bureaux face au parvis, Maison des entreprises, espaces de coworking. Il réunit des sièges de groupes mayennais, des agences bancaires et immobilières, des agences de communication et des sociétés de services.</p>
        <h2>Ce que je fais pour ces entreprises</h2>
        <ul>
          <li><b>Pour les agences et les petites équipes</b> : facturation, relances, notes de frais, courriers et classement.</li>
          <li><b>Pour les PME et les sièges</b> : renfort ponctuel, suivi de trésorerie, tableaux de bord, préparation des clôtures.</li>
          <li><b>Pour toutes</b> : passage à la facturation électronique, obligatoire pour l'émission des factures des PME au 1er septembre 2027.</li>
        </ul>
        <h2>La proximité comme atout</h2>
        <p>Mon bureau est à Port-Brillet, à l'ouest de Laval. Je peux donc passer régulièrement dans vos locaux du quartier de la gare, pour récupérer des pièces, faire un point mensuel ou former vos équipes à Excel, avec des frais de déplacement limités.</p>
        <p>J'accompagne aussi les entreprises de la Technopole de Changé, des zones d'activités de Saint-Berthevin et du parc d'activités des Pavés à La Gravelle.</p>""",
 card("Aussi à Laval", "<p>Zones industrielles, centre-ville et cabinets libéraux.</p><a class=\"more\" href=\"/assistante-administrative-laval\">Assistante administrative à Laval →</a>") + "\n        " + TARIF,
 [("Demander un devis à Laval", "/contact"), ("Assistante administrative à Laval", "/assistante-administrative-laval")])

# Page qui regroupe les pôles
HUB = [("EuroRennes et quartier de la gare", "/assistante-administrative-eurorennes", "Rennes", "Sièges, cabinets de conseil et d'avocats, directions régionales"),
       ("La Courrouze", "/assistante-administrative-la-courrouze", "Saint-Jacques-de-la-Lande", "Grands comptes, sièges, centres d'affaires, métro B"),
       ("Atalante Beaulieu et ViaSilva", "/assistante-administrative-atalante", "Rennes et Cesson-Sévigné", "Start-up, numérique, cybersécurité, R&D"),
       ("Champeaux et route de Lorient", "/assistante-administrative-champeaux-route-de-lorient", "Rennes nord-ouest et ouest", "PME installées, agences régionales, grands plateaux"),
       ("Parc Edonia et Alphasis", "/assistante-administrative-saint-gregoire", "Saint-Grégoire", "Agences, réseaux bancaires, centres d'affaires"),
       ("Champs Blancs, Rigourdière", "/assistante-administrative-cesson-sevigne", "Cesson-Sévigné", "Sociétés de services, ingénierie, PME"),
       ("Quartier de la gare", "/assistante-administrative-laval-gare", "Laval", "Sièges mayennais, banques, coworking"),
       ("Laval Mayenne Technopole", "/assistante-administrative-change", "Changé", "Écoles d'ingénieurs, start-up, parc tertiaire")]
cards = "\n".join(f'      <a class="card citylink" href="{h}"><span class="ref">{c}</span><h3>{t}</h3><p>{d}</p></a>' for t, h, c, d in HUB)
P["poles-affaires"] = f'''<section class="view" id="v-poles-affaires" data-nav="rennes-metropole">
  <div class="wrap">
    <p class="crumb"><a href="/rennes-metropole">Villes</a> › Pôles d'affaires</p>
    <div class="sec-head" style="margin-top:12px">
      <span class="ref">Quartiers de bureaux</span>
      <h1>Assistante administrative dans les pôles d'affaires de Rennes et Laval</h1>
      <p class="lead">Chaque quartier de bureaux a ses entreprises et ses besoins : sièges et cabinets autour de la gare de Rennes, start-up à Atalante, grands comptes à La Courrouze, agences à Saint-Grégoire, sièges mayennais près de la gare de Laval. Choisissez le vôtre.</p>
    </div>
    <div class="grid3">
{cards}
    </div>
    <div class="not block">
      <h3>Votre entreprise est ailleurs ?</h3>
      <p>J'interviens sur site dans toute l'Ille-et-Vilaine et la Mayenne, et à distance partout en France.</p>
      <div class="cta-row"><a class="btn solid" href="/contact">Me contacter</a><a class="btn ghost" href="/rennes-metropole">Toutes les communes</a></div>
    </div>
  </div>
</section>
'''
for slug, h in P.items(): write(slug, h)
print(len(P), "pages")
