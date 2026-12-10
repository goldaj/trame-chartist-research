# GRAM · RYTHME-SÉPARATEUR

Une coupure attend que les fréquences de deux rythmes deviennent séparables par un taux simple (dénominateur au plus 5). Elle ferme **35 092** fois sur les 65 536 couples binaires, contre 30 912 pour le passage de 1/2 et 16 380 pour le seuil d’écart brut. Les premières frontières diffèrent dans 42 700 et 43 832 cas. Deux couples ayant les mêmes nombres finaux de pulsations ferment aux positions 7 et 8 selon la date de la deuxième pulsation. Le rationnel est cherché dans un intervalle ouvert : toucher une borne, y compris 1/2, ne suffit pas.

Rejouer : `node research/trame_parallel/gram_rhythm_separator.js`. Deux sorties identiques, aucun prix ou résultat de prévision. Contrairement à MEDIANT-SANDWICH, on ne demande pas que le cumul observé égale une médiante ; on demande seulement que deux rythmes deviennent séparables.
