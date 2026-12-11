# H1-1313 · Le pivot possible ferme davantage, sans gain établi

**2 677** dates distinctes de fermeture en TRAIN, donc seuil de 40 atteint. MONITOR : **2 952/43 800 origines** ferment. Score primaire **55,663 %** contre **55,714 %** CUT, delta **−0,052 point**, IC95 % mensuel **[−0,130 ; +0,029]**. 322 décisions changent. Histogramme 55,657 %, durée 55,653 %, longueurs sans position 55,653 %, fenêtre fixe 55,656 %. Donner la position améliore très légèrement ces témoins, pas CUT ; la position n’est pas une preuve de pivot nécessaire.

Mêmes règles que D1-1211, sur 12 cours de clôture de quarts d’heure jusqu’à t−3 h. Le modèle reçoit des rapports, portes et positions normalisées, pas les niveaux de prix. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_unique_ordinal_pivot_h1_1313.py SORTIE`. Pas d’incrément canonique. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).