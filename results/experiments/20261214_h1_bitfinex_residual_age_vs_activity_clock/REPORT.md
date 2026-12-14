# H1 · L’âge du reliquat n’est pas juste l’heure des transactions de son signe

À la milliseconde, sur les **238 fenêtres Bitfinex** vérifiées, le reliquat LIFO est plus ancien que le barycentre des transactions de même signe dans **67 cas** (18/26/23 par année), plus jeune dans **171**. Dix de ces 67 cas ne sont pourtant pas classés anciens par le milieu fixe de fenêtre. Avec des groupes artificiels d’une seconde, 66 cas anciens et 170 récents gardent leur signe ; **2** deviennent ambigus et aucun ne s’inverse. L’âge FIFO, suite terminale pondérée du signe conservé, est plus jeune que le barycentre dans les 238 cas et strictement plus jeune que toute solution LIFO dans 230.

Cette mesure ne dit pas que les mêmes ordres traversent réellement la fenêtre ; les deux conventions décrivent un déséquilibre d’exécution. Le témoin du même signe sépare l’activité habituelle de ce signe du reliquat construit, sans prouver aucune capacité de prédiction. Pas de cibles ni fit avant les minima du panneau, pas de réception mesurée.

`python run.py MANIFEST.json CACHE_DIR` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
