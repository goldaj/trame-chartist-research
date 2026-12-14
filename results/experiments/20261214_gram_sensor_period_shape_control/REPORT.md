# GRAM : c'est l'ordre des découpages, pas leur simple fréquence

Mêmes deux partitions chacune trois fois, deux lectures exactes et 117 649 chemins synthétiques. **ABABAB** et **AABBAB** certifient chacun **12 348/47 546 traversées (25,97 %)** ; **AAABBB** en certifie **11 662 (24,53 %)**, soit 686 de moins. Chacun a exactement les mêmes scores que son miroir A↔B, comme attendu au vu de la loi symétrique. L'alternance stricte obtient une entropie de 0,593 bit, contre 0,595 pour le calendrier mixte et 0,599 pour les trois premières suivies des trois dernières. Les différences de certification hors traversées sont séparées dans le JSON.

Le regroupement de trois fenêtres consécutives perd de l'information à fréquences égales, mais l'irrégulier égale l'alternance stricte sur les traversées : pas de propriété unique des positions paires/impaires. C'est un résultat de reconstruction, ne pas s'en servir pour rattraper rétroactivement les scores du marché. Aucun BTC. Rejouer `node run.js`.
