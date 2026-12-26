# -*- coding: utf-8 -*-
# A lancer au moment où excellya.fr pointe vers ce site : autorise l'indexation (Google, Bing, moteurs IA).
import re, glob, os
PUB = os.path.join(os.path.dirname(__file__), '..', 'public')
for f in glob.glob(os.path.join(PUB, '*.html')):
    if f.endswith('404.html'): continue
    s = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(s.replace('<meta name="robots" content="noindex">\n', '').replace('<meta name="robots" content="noindex">', ''))
open(os.path.join(PUB, 'robots.txt'), 'w').write(
"""User-agent: *
Allow: /

# Moteurs de réponse et assistants IA : accès autorisé (GEO)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Sitemap: https://www.excellya.fr/sitemap.xml
""")
print("Indexation autorisée.")
