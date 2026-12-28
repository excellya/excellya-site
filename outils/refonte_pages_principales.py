# -*- coding: utf-8 -*-
# Repositionnement RAF / DAF : réécriture des pages principales, en-tête, pied de page et liens.
import os, re, glob
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
def rd(n): return open(os.path.join(PUB, n), encoding='utf-8').read()
def wr(n, s): open(os.path.join(PUB, n), 'w', encoding='utf-8').write(s)
def set_main(n, main):
    s = rd(n); a = s.index('<main>') + 6; b = s.index('</main>')
    s = s[:a] + "\n" + main + "\n" + s[b:]
    s = re.sub(r'<div class="block seo-faq">.*?</div>\s*</div>\s*(?=</div>|<div class="cta-row)', '', s, flags=re.S)
    wr(n, s)
TARIF_TXT = "40 € HT de l'heure (48 € TTC), facturé au temps réel et ajusté au quart d'heure, sans engagement"

# ---------- ACCUEIL ----------
set_main("index.html", '''<section class="view photo" id="v-accueil">
<div class="panel">
  <div class="wrap hero">
    <div class="stack">
      <span class="ref">Rennes · Laval · Partout en France à distance</span>
      <h1>RAF et DAF externalisée à temps partagé</h1>
      <p class="lead">Je prends en charge la fonction administrative et financière de votre entreprise quelques heures par mois : trésorerie et prévisionnel, tableaux de bord, contrôle de gestion, poste clients, préparation des clôtures avec votre expert-comptable. Pour les PME, ETI, TPE et cabinets libéraux de Rennes, Cesson-Sévigné, Saint-Grégoire, Laval, et <b>partout en France à distance</b>.</p>
      <div class="cta-row">
        <a class="btn solid" href="/contact">Demander un devis gratuit</a>
        <a class="btn ghost" href="/prestations">Voir les missions</a>
      </div>
    </div>
    <div class="fiche" aria-label="Exemple de fiche de mission">
      <span class="tab">Fiche de mission · exemple</span>
      <dl>
        <dt>Client</dt><dd>PME de services, 25 salariés, Cesson-Sévigné</dd>
        <dt>Mission</dt><dd>Prévisionnel de trésorerie, tableau de bord mensuel, suivi du poste clients</dd>
        <dt>Rythme</dt><dd>2 jours par mois, dont un comité de direction</dd>
        <dt>Temps</dt><dd class="num">14 h</dd>
      </dl>
      <div class="total"><span class="ref">40 € HT/h · au ¼ d'heure</span><strong class="num">560 € HT</strong></div>
      <div style="margin-top:12px"><span class="stamp">Sans engagement</span></div>
    </div>
  </div>

  <div class="band block" style="margin-top:56px">
    <div class="wrap facts">
      <div><strong class="num">40 € HT/h</strong><span>Facturé au temps réel, ajusté au quart d'heure</span></div>
      <div><strong>Bac+4 DECF</strong><span>Diplôme d'études comptables et financières</span></div>
      <div><strong>0 engagement</strong><span>Un devis signé suffit, aucune durée minimale</span></div>
      <div><strong>Toute la France</strong><span>À distance partout, sur site en Ille-et-Vilaine et en Mayenne</span></div>
    </div>
  </div>

  <div class="wrap block">
    <div class="sec-head">
      <span class="ref">Pour qui</span>
      <h2>Une direction financière adaptée à votre taille</h2>
    </div>
    <div class="grid3">
      <article class="card audience">
        <h3>PME et ETI</h3>
        <p>Prévisionnel, budget, tableaux de bord, contrôle de gestion, clôtures : une RAF ou une DAF à temps partagé, sans recruter de cadre.</p>
        <a class="more" href="/entreprises">La RAF / DAF à temps partagé →</a>
      </article>
      <article class="card audience">
        <h3>TPE et indépendants</h3>
        <p>Savoir où vous en êtes chaque mois : trésorerie, marge, encaissements, et un prévisionnel pour décider.</p>
        <a class="more" href="/independants">Le pilotage financier des TPE →</a>
      </article>
      <article class="card audience">
        <h3>Cabinets libéraux</h3>
        <p>Avocats, architectes, consultants, professions de santé : rentabilité, honoraires, trésorerie et préparation de la déclaration.</p>
        <a class="more" href="/professions-liberales">La gestion financière des cabinets →</a>
      </article>
    </div>
  </div>

  <div class="wrap block">
    <div class="sec-head">
      <span class="ref">RAF ou DAF ?</span>
      <h2>Deux niveaux d'intervention, selon vos besoins</h2>
    </div>
    <div class="grid2">
      <div class="card"><h3>RAF externalisée</h3><p>La responsable administrative et financière organise et tient la gestion au quotidien.</p><ul><li>Facturation, poste clients, recouvrement amiable</li><li>Factures fournisseurs, contrats, frais</li><li>Suivi de trésorerie et rapprochements bancaires</li><li>Préparation des clôtures avec l'expert-comptable</li></ul></div>
      <div class="card"><h3>DAF à temps partagé</h3><p>La directrice administrative et financière ajoute le pilotage et l'aide à la décision.</p><ul><li>Prévisionnel de trésorerie et budget annuel</li><li>Tableaux de bord et indicateurs de direction</li><li>Contrôle de gestion : coûts, marges, écarts</li><li>Relation avec les banques et dossiers de financement</li></ul></div>
    </div>
  </div>

  <div class="wrap block">
    <div class="not" style="gap:16px">
      <span class="ref">À distance, partout en France</span>
      <h2>Où que soit votre entreprise, je peux vous accompagner</h2>
      <p>La grande majorité de mes missions se fait à distance, avec vos outils. Que vous soyez à Rennes, à Paris, à Lyon ou ailleurs, le fonctionnement est le même : accès à vos données, points réguliers en visio, tableaux de bord partagés.</p>
      <div class="grid3">
        <div class="card"><h3>Accès à vos outils</h3><p>Logiciel de facturation, banque en ligne, dossier partagé : je travaille avec ce que vous utilisez déjà.</p></div>
        <div class="card"><h3>Comités réguliers</h3><p>Un point mensuel avec la direction pour présenter les chiffres, le prévisionnel et les priorités.</p></div>
        <div class="card"><h3>Sur site si besoin</h3><p>En Ille-et-Vilaine et en Mayenne, je viens dans vos locaux pour les comités et les clôtures.</p></div>
      </div>
    </div>
  </div>

  <div class="wrap block secteur-rennais">
    <span class="ref">Secteur rennais et lavallois</span>
    <h2 style="margin:8px 0 20px">RAF et DAF externalisée à Rennes, Cesson-Sévigné, Saint-Grégoire et Laval</h2>
    <div class="grid3">
      <div class="card"><h3><a href="/raf-externalise-rennes">Rennes</a></h3><p>EuroRennes, Atalante, La Courrouze, route de Lorient, Écopôle Sud-Est.</p><ul><li><a href="/raf-externalise-eurorennes">EuroRennes</a></li><li><a href="/raf-externalise-la-courrouze">La Courrouze</a></li><li><a href="/facturation-electronique-rennes">Facturation électronique</a></li></ul></div>
      <div class="card"><h3><a href="/raf-externalise-cesson-sevigne">Cesson-Sévigné</a></h3><p>Atalante ViaSilva, Champs Blancs, Rigourdière, Bray, Peupliers.</p><ul><li><a href="/raf-externalise-atalante">Start-up d'Atalante et ViaSilva</a></li><li><a href="/facturation-electronique-cesson-sevigne">Facturation électronique</a></li></ul></div>
      <div class="card"><h3><a href="/raf-externalise-saint-gregoire">Saint-Grégoire</a></h3><p>Parc Edonia, Alphasis, Champ Daguet, Pontay, pôle santé.</p><ul><li><a href="/cabinet-liberal-saint-gregoire">Cabinets libéraux</a></li><li><a href="/poles-affaires">Tous les pôles d'affaires</a></li></ul></div>
    </div>
  </div>

  <div class="wrap block">
    <div class="grid2">
      <div class="stack">
        <span class="ref">Le principe</span>
        <h2>Une direction financière sans recrutement</h2>
        <p>Vous choisissez le périmètre, le nombre d'heures et le rythme : ponctuel pour un prévisionnel ou une clôture, mensuel pour un suivi complet. Pas de recrutement de cadre, pas de poste à équiper, pas de durée minimale.</p>
        <p>Je ne tiens pas la comptabilité, réservée aux experts-comptables : je travaille avec votre cabinet, je lui transmets des pièces complètes et je vous donne une vision claire de vos chiffres entre deux bilans.</p>
      </div>
      <div class="card">
        <span class="ref">Comment ça se passe</span>
        <ol style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:10px">
          <li><b>Premier échange</b> pour faire le point sur vos chiffres et vos priorités.</li>
          <li><b>Devis détaillé</b> avec le périmètre et le volume d'heures estimé.</li>
          <li><b>Mise en place</b> des accès, des premiers tableaux de bord et du calendrier.</li>
          <li><b>Suivi</b> régulier, facturé au temps réellement passé.</li>
        </ol>
      </div>
    </div>
  </div>
</div>
</section>''')

# ---------- PRESTATIONS ----------
set_main("prestations.html", f'''<section class="view photo" id="v-prestations">
<div class="panel">
  <div class="wrap">
    <div class="sec-head">
      <span class="ref">Missions & tarifs</span>
      <h1>RAF et DAF externalisée : missions et tarif</h1>
      <p class="lead">Ce sont les besoins de votre entreprise qui définissent la mission. Elle peut couvrir tout ou partie de la fonction administrative et financière, de façon ponctuelle ou régulière.</p>
    </div>
    <div class="grid3">
      <article class="card"><h3>Trésorerie</h3><ul><li>Prévisionnel de trésorerie à 12 mois</li><li>Suivi mensuel et rapprochements bancaires</li><li>Besoin en fonds de roulement</li><li>Suivi des emprunts et échéanciers</li></ul></article>
      <article class="card"><h3>Pilotage et contrôle de gestion</h3><ul><li>Budget annuel et suivi des écarts</li><li>Tableaux de bord de direction</li><li>Coûts de revient, marges, rentabilité par activité ou par projet</li><li>Reporting vers un siège, des associés ou des investisseurs</li></ul></article>
      <article class="card"><h3>Gestion administrative et financière</h3><ul><li>Facturation et poste clients</li><li>Recouvrement amiable des impayés</li><li>Factures fournisseurs, contrats, notes de frais</li><li>Revue des coûts : assurances, prestataires, frais bancaires</li></ul></article>
      <article class="card"><h3>Clôtures et expert-comptable</h3><p>Préparation du dossier de clôture, justification des comptes de tiers, interface avec votre cabinet et, le cas échéant, le commissaire aux comptes.</p></article>
      <article class="card"><h3>Banques et financements</h3><p>Prévisionnel et pièces pour un dossier de financement, suivi des aides et des subventions, relation avec les banques.</p></article>
      <article class="card"><h3>Projets et outils</h3><p>Passage à la <a href="/facturation-electronique">facturation électronique</a>, mise en place de procédures, construction de tableaux de bord et <a href="/formation-excel">formation Excel</a> des équipes.</p></article>
    </div>

    <div class="grid2 block">
      <div class="stack">
        <span class="ref">Tarif</span>
        <h2>40 € HT de l'heure, au temps réel</h2>
        <p>Je facture le temps réellement passé sur votre dossier, ajusté au quart d'heure, sur la base d'un devis. Des frais de déplacement s'ajoutent uniquement en cas d'intervention sur site.</p>
        <p class="ref">TVA 20 % en sus · soit 48 € TTC de l'heure</p>
      </div>
      <div class="card scroll">
        <table class="tarif">
          <thead><tr><th>Durée</th><th>HT</th><th>TTC</th></tr></thead>
          <tbody>
            <tr><td>1 heure</td><td>40 €</td><td>48 €</td></tr>
            <tr><td>Demi-journée (4 h)</td><td>160 €</td><td>192 €</td></tr>
            <tr><td>Journée (7 h)</td><td>280 €</td><td>336 €</td></tr>
            <tr><td>2 jours par mois (14 h)</td><td>560 €</td><td>672 €</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="not block">
      <h3>Ce que je ne fais pas</h3>
      <ul>
        <li>La tenue de la comptabilité : elle est réservée aux experts-comptables (ordonnance du 19 septembre 1945).</li>
        <li>Les bulletins de salaire et les déclarations fiscales et sociales.</li>
        <li>Le secrétariat et la permanence téléphonique.</li>
      </ul>
    </div>
  </div>
</div>
</section>''')

# ---------- PME ----------
set_main("entreprises.html", '''<section class="view" id="v-entreprises">
  <div class="wrap">
    <div class="sec-head">
      <span class="ref">PME · ETI · Sièges régionaux</span>
      <h1>RAF et DAF à temps partagé pour les PME et ETI</h1>
      <p class="lead">Votre entreprise a besoin d'un pilotage financier sérieux, sans justifier un directeur administratif et financier à temps plein. Je prends ce rôle quelques heures par mois, en lien avec la direction et l'expert-comptable.</p>
    </div>
    <div class="grid2">
      <article class="card"><h3>Piloter</h3><p>Budget annuel, prévisionnel de trésorerie, tableau de bord mensuel et analyse des écarts, présentés en comité de direction.</p></article>
      <article class="card"><h3>Contrôler</h3><p>Coûts de revient, marges par activité ou par projet, revue des contrats et des frais, pour savoir où l'entreprise gagne et perd de l'argent.</p></article>
      <article class="card"><h3>Organiser</h3><p>Facturation, poste clients, fournisseurs, procédures et outils : une gestion administrative et financière fiable, qui ne dépend plus d'une seule personne.</p></article>
      <article class="card"><h3>Sécuriser</h3><p>Préparation des clôtures et des audits, relation avec les banques, remplacement pendant une absence ou un recrutement.</p></article>
    </div>
    <div class="grid2 block">
      <div class="stack">
        <h2>Pourquoi une fonction financière à temps partagé</h2>
        <p>Un cadre financier à temps plein représente un coût important pour une PME, alors que le besoin réel est souvent de quelques jours par mois. Le temps partagé vous donne ce niveau d'expertise au juste volume, sans recrutement ni période d'essai.</p>
        <p>J'ai travaillé en PME (informatique, énergies renouvelables, commerce), en association et en cabinet comptable, et je suis diplômée du DECF (Bac+4) : je m'intègre vite à vos process et je parle le même langage que votre expert-comptable.</p>
      </div>
      <div class="fiche">
        <span class="tab">Pôles d'affaires desservis</span>
        <p style="margin-top:6px">EuroRennes, La Courrouze, Atalante Beaulieu et ViaSilva, Champeaux et route de Lorient, Parc Edonia à Saint-Grégoire, quartier de la gare de Laval, Technopole de Changé.</p>
        <a class="btn solid" href="/poles-affaires" style="margin-top:16px">Voir les pôles d'affaires</a>
      </div>
    </div>
  </div>
</section>''')

# ---------- TPE ----------
set_main("independants.html", '''<section class="view" id="v-independants">
  <div class="wrap">
    <div class="sec-head">
      <span class="ref">TPE · Indépendants · Artisans</span>
      <h1>Pilotage financier pour les TPE et les indépendants</h1>
      <p class="lead">Savoir chaque mois combien vous avez gagné, ce qui va rentrer et sortir de la banque, et si vous pouvez investir ou embaucher. Je vous apporte un suivi financier clair, quelques heures par mois.</p>
    </div>
    <div class="grid3">
      <article class="card"><h3>Trésorerie</h3><p>Un prévisionnel simple sur 12 mois, mis à jour chaque mois, pour anticiper les périodes creuses et les grosses échéances.</p></article>
      <article class="card"><h3>Marge et rentabilité</h3><p>Le chiffre d'affaires ne suffit pas : je calcule votre marge par chantier, par client ou par activité.</p></article>
      <article class="card"><h3>Encaissements</h3><p>Facturation à temps et relances suivies : l'argent qui vous est dû rentre plus vite.</p></article>
    </div>
    <div class="grid2 block">
      <div class="prose">
        <h2>Un appui pour les décisions importantes</h2>
        <p>Embaucher, acheter un véhicule ou un local, demander un prêt : je prépare le prévisionnel et les chiffres qui vous permettent de décider, et le dossier à présenter à votre banque.</p>
        <p>Je travaille avec votre expert-comptable, qui reste en charge de la comptabilité et des déclarations.</p>
      </div>
      <div class="not">
        <h3>Bon à savoir</h3>
        <p>Aucune durée minimale : un prévisionnel ponctuel est possible, comme un suivi mensuel. Le tarif est de 40 € HT de l'heure, au temps réel.</p>
      </div>
    </div>
    <div class="cta-row block" style="margin-top:32px"><a class="btn solid" href="/contact">Demander un devis</a></div>
  </div>
</section>''')

# ---------- LIBERAUX ----------
set_main("professions-liberales.html", '''<section class="view" id="v-professions-liberales">
  <div class="wrap">
    <div class="sec-head">
      <span class="ref">Cabinets libéraux</span>
      <h1>Gestion financière des cabinets libéraux</h1>
      <p class="lead">Avocats, architectes, experts, consultants, professions de santé : je suis la rentabilité et la trésorerie de votre cabinet, et je prépare les éléments pour votre comptable ou votre AGA.</p>
    </div>
    <div class="grid2">
      <article class="card"><h3>Rentabilité</h3><ul><li>Honoraires facturés et encaissés par dossier ou par client</li><li>Temps passés et taux horaire réel</li><li>Charges du cabinet et marge</li></ul></article>
      <article class="card"><h3>Trésorerie</h3><ul><li>Prévisionnel incluant les cotisations et l'impôt</li><li>Suivi des provisions et des impayés</li><li>Échéances des emprunts et des investissements</li></ul></article>
      <article class="card"><h3>Associés</h3><ul><li>Tableau de bord mensuel pour les associés</li><li>Répartition des charges communes</li><li>Budget du cabinet</li></ul></article>
      <article class="card"><h3>Clôture et déclaration</h3><ul><li>Pièces de l'année classées et pointées</li><li>Dossier pour le comptable ou l'AGA</li><li>Interface avec le cabinet comptable</li></ul></article>
    </div>
    <div class="not block">
      <h3>Confidentialité</h3>
      <p>Les données de votre cabinet sont traitées avec discrétion, sur mon propre matériel. Les modalités de confidentialité sont précisées au devis selon la nature de votre activité.</p>
    </div>
  </div>
</section>''')

# ---------- FAQ ----------
FAQ = [
 ("Qu'est-ce qu'une RAF ou une DAF externalisée ?", "C'est une responsable ou une directrice administrative et financière qui intervient quelques heures par mois dans votre entreprise, comme prestataire. Elle tient la fonction financière (trésorerie, tableaux de bord, contrôle de gestion, clôtures) sans que vous ayez à recruter un cadre à temps plein."),
 ("Quelle différence entre RAF et DAF ?", "La RAF organise et suit la gestion au quotidien : facturation, poste clients, fournisseurs, trésorerie, clôtures. La DAF ajoute le pilotage et l'aide à la décision : prévisionnel, budget, contrôle de gestion, relation avec les banques. Excellya propose les deux, selon vos besoins."),
 ("Combien coûte une RAF ou une DAF à temps partagé ?", f"Le tarif d'Excellya est de {TARIF_TXT}. Une PME prévoit souvent une à deux journées par mois."),
 ("Y a-t-il une durée minimale ou un engagement ?", "Non. Une mission ponctuelle (un prévisionnel, une clôture, un tableau de bord) est possible, comme un suivi mensuel."),
 ("Pouvez-vous tenir ma comptabilité ?", "Non. La tenue de la comptabilité est réservée aux experts-comptables (ordonnance du 19 septembre 1945). Anne Machon travaille avec votre cabinet : elle prépare les pièces, suit les chiffres entre deux bilans et fait l'interface."),
 ("Faites-vous du secrétariat ?", "Non. Excellya intervient sur la fonction administrative et financière : pilotage, trésorerie, contrôle de gestion, gestion du poste clients et des fournisseurs. Le secrétariat et la permanence téléphonique ne font pas partie des missions."),
 ("Travaillez-vous avec des entreprises situées ailleurs en France ?", "Oui. La plupart des missions se font à distance, avec vos outils et des points en visio. Votre entreprise peut être n'importe où en France."),
 ("Vous déplacez-vous dans les entreprises ?", "Oui, en Ille-et-Vilaine et en Mayenne (Rennes, Cesson-Sévigné, Saint-Grégoire, Vitré, Laval…), pour les comités de direction, les lancements ou les clôtures. Des frais de déplacement s'appliquent dans ce cas."),
 ("Quel est votre parcours ?", "Anne Machon est diplômée du DECF (Bac+4) et a exercé en cabinet comptable, en association et en PME (informatique, énergies renouvelables, commerce) avant de créer Excellya."),
]
items = "\n".join(f'    <details{" open" if i == 0 else ""}><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(FAQ))
set_main("faq.html", f'''<section class="view" id="v-faq">
  <div class="wrap">
    <div class="sec-head">
      <span class="ref">Questions fréquentes</span>
      <h1>Questions fréquentes sur la RAF et la DAF externalisée</h1>
    </div>
{items}
  </div>
</section>''')

# ---------- QUI SUIS-JE ----------
s = rd("qui-suis-je.html")
s = s.replace("J'accompagne toutes les structures dans leur gestion administrative, du secrétariat à la mission de RAF externalisée, en passant par la formation Excel appliquée à l'entreprise.",
              "J'interviens comme RAF et DAF externalisée à temps partagé : trésorerie, tableaux de bord, contrôle de gestion, préparation des clôtures, et formation Excel appliquée à l'entreprise.")
s = s.replace("trop de dirigeants font des doubles journées pour tenir leur administratif, et trop de PME ont des besoins non couverts sans atteindre le seuil d'embauche.",
              "trop de dirigeants pilotent leur entreprise sans chiffres fiables, et trop de PME ont besoin d'une fonction financière sans pouvoir recruter un cadre à temps plein.")
wr("qui-suis-je.html", s)

# ---------- COÛT ----------
s = rd("cout-raf-daf-externalise.html")
for a, b in [("Combien coûte une assistante administrative externalisée ?", "Combien coûte une RAF ou une DAF externalisée ?"),
             ("Pour savoir si c'est rentable pour vous, comparez avec le coût d'un salarié pour le même besoin.", "Pour savoir si c'est rentable pour vous, comparez avec le coût d'un cadre financier salarié pour le même besoin."),
             ('value="13.5"', 'value="25"'), ('num("sim-brut",13.5)', 'num("sim-brut",25)'), ('value="20" inputmode="numeric"', 'value="14" inputmode="numeric"'), ('num("sim-h",20)', 'num("sim-h",14)'),
             ('value="35" inputmode="numeric"', 'value="42" inputmode="numeric"'), ('num("sim-ch",35)', 'num("sim-ch",42)'),
             ("Salaire brut horaire d'un salarié", "Salaire brut horaire d'un cadre financier salarié"),
             ("Salarié, coût employeur", "RAF salariée, coût employeur"),
             ("À l'heure, un salarié coûte souvent moins cher.", "À l'heure, un cadre salarié peut coûter moins cher."),
             ("Excellya, au temps passé", "Excellya, RAF / DAF au temps passé")]:
    s = s.replace(a, b)
wr("cout-raf-daf-externalise.html", s)

# ---------- CABINET LIBÉRAL SAINT-GRÉGOIRE ----------
s = rd("cabinet-liberal-saint-gregoire.html")
s = re.sub(r'<h1>.*?</h1>', '<h1>Gestion financière des cabinets libéraux à Saint-Grégoire</h1>', s, count=1)
s = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">Médecins, kinés, dentistes, avocats, experts : je suis la rentabilité, la trésorerie et les charges de votre cabinet à Saint-Grégoire, et je prépare les éléments pour votre comptable ou votre AGA, en toute confidentialité.</p>', s, count=1, flags=re.S)
s = s.replace("<h2>Le temps administratif d'un cabinet</h2>", "<h2>Les chiffres d'un cabinet libéral</h2>")
s = re.sub(r"<p>Suivi des règlements, courriers des organismes.*?</p>", "<p>Un cabinet libéral peut avoir une bonne activité et une trésorerie tendue : cotisations, impôt, investissements et charges communes arrivent à des moments précis. Un prévisionnel et un tableau de bord simples évitent les mauvaises surprises.</p>", s, count=1, flags=re.S)
s = re.sub(r"<li><b>Organismes</b>.*?</li>", "<li><b>Trésorerie</b> : prévisionnel incluant les cotisations, l'impôt et les investissements.</li>", s, count=1, flags=re.S)
s = re.sub(r"<li><b>Classement</b>.*?</li>", "<li><b>Rentabilité</b> : honoraires, charges et marge, par associé si besoin.</li>", s, count=1, flags=re.S)
s = re.sub(r"<p>Je n'assure ni prise de rendez-vous.*?</p>", "<p>Je n'assure ni secrétariat, ni prise de rendez-vous, ni permanence téléphonique, et je ne remplis pas les déclarations fiscales, qui restent de votre ressort ou de celui de votre comptable.</p>", s, count=1, flags=re.S)
s = s.replace('<dt>Missions</dt><dd>Honoraires, organismes, classement, dossier AGA</dd>', '<dt>Missions</dt><dd>Rentabilité, trésorerie, honoraires, dossier AGA</dd>')
wr("cabinet-liberal-saint-gregoire.html", s)

# ---------- VILLES / PÔLES (pages de regroupement) ----------
s = rd("rennes-metropole.html")
s = s.replace("<h1>Assistante administrative à Rennes, Laval et partout en France</h1>", "<h1>RAF et DAF externalisée à Rennes, Laval et partout en France</h1>")
s = re.sub(r'<div class="block secteur-rennais".*?</div>\s*</div>\s*</div>\s*', '', s, count=1, flags=re.S)
wr("rennes-metropole.html", s)
s = rd("poles-affaires.html")
s = s.replace("<h1>Assistante administrative dans les pôles d'affaires de Rennes et Laval</h1>", "<h1>RAF et DAF externalisée dans les pôles d'affaires de Rennes et Laval</h1>")
wr("poles-affaires.html", s)

# ---------- TOUTES LES PAGES : liens, en-tête, pied de page ----------
MAP = {"assistante-administrative-" + k: "raf-externalise-" + k for k in ["rennes", "cesson-sevigne", "saint-gregoire", "bruz", "vitre", "chantepie", "laval", "change", "saint-berthevin", "la-gravelle", "eurorennes", "la-courrouze", "atalante", "champeaux-route-de-lorient", "laval-gare"]}
MAP.update({"secretaire-independante-rennes": "raf-externalise-rennes", "secretaire-independante-cesson-sevigne": "raf-externalise-cesson-sevigne", "secretaire-independante-saint-gregoire": "raf-externalise-saint-gregoire", "cout-assistante-externalisee": "cout-raf-daf-externalise"})
FOOT_PREST = '<h4>Prestations</h4>\n      <ul><li><a href="/prestations">Missions et tarif</a></li><li><a href="/entreprises">RAF / DAF pour PME</a></li><li><a href="/independants">Pilotage financier des TPE</a></li><li><a href="/professions-liberales">Cabinets libéraux</a></li><li><a href="/facturation-electronique">Facturation électronique</a></li><li><a href="/formation-excel">Formation Excel</a></li><li><a href="/raf-externalise-rennes">RAF externalisée Rennes</a></li><li><a href="/raf-externalise-laval">RAF externalisée Laval</a></li></ul>'
for f in glob.glob(os.path.join(PUB, "*.html")):
    s = open(f, encoding='utf-8').read()
    for a, b in MAP.items(): s = s.replace(f'href="/{a}"', f'href="/{b}"')
    s = s.replace("<small>Assistante administrative indépendante · Rennes, Laval et à distance</small>", "<small>RAF et DAF externalisée · Rennes, Laval et à distance</small>")
    s = re.sub(r'<h4>Prestations</h4>\s*<ul>.*?</ul>', FOOT_PREST, s, count=1, flags=re.S)
    s = s.replace('<li><a href="/cout-raf-daf-externalise">Combien ça coûte ?</a></li>', '<li><a href="/cout-raf-daf-externalise">Combien ça coûte ?</a></li>')
    open(f, 'w', encoding='utf-8').write(s)
print("ok")
