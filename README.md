# Site Excellya

Site statique d'Excellya (Anne Machon, assistante administrative indépendante, Rennes / Laval / à distance).

- `public/` : les pages servies par Cloudflare (Workers, fichiers statiques). Aucun build nécessaire.
- `wrangler.jsonc` : configuration Cloudflare.
- `outils/lieux.py` : contenu des pages villes et pôles d'affaires (missions, FAQ).
- `outils/seo_data.py` : titres, descriptions et FAQ de chaque page.
- `outils/varier_termes.py` : vocabulaire varié des titres (RAF, DAF, gestion financière externalisée…).
- `outils/appliquer_seo.py` : applique ces métadonnées, les données structurées schema.org, les FAQ et le plan du site. Relançable sans risque.
- `outils/mise_en_production.py` : à lancer une seule fois, quand excellya.fr pointe vers ce site, pour autoriser l'indexation.

Tant que le site est en test (adresse workers.dev), les pages portent `noindex` et `robots.txt` bloque les robots.
