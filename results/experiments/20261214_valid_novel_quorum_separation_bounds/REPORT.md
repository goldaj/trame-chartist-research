# VALID : identifier les masques trop étroits même avec un oracle

Plafonds en précision équilibrée **après coup** : on ne change le modèle qu’aux dates activables du quorum indiqué et on lui prête la capacité de ne garder que les bonnes bascules. Pas de restriction sur la fréquence des changements dans TRAME hors de ce contrefactuel.

| Horizon | Règle | Dates activables | Réparées / ajoutées en pratique | Plafond ou bornes (%) | 60 % à masque inchangé |
|---|---|---:|---:|---:|---|
| H+1 | at_least_1 | 1413 | 687 / 726 | 61.548 à 61.768 | Non exclu |
| H+1 | exactly_1 | 966 | 477 / 489 | 59.184 à 59.337 | Impossible |
| H+1 | at_least_2 | 447 | 210 / 237 | 56.178 à 56.245 | Impossible |
| H+1 | all_3 | 111 | 61 / 50 | 54.512 (exact) | Impossible |
| J+1 | at_least_1 | 236 | 104 / 132 | 83.795 à 85.052 | Non exclu |
| J+1 | exactly_1 | 109 | 47 / 62 | 68.473 à 69.041 | Non exclu |
| J+1 | at_least_2 | 127 | 57 / 70 | 71.161 à 71.850 | Non exclu |
| J+1 | all_3 | 25 | 9 / 16 | 58.258 à 58.367 | Impossible |

En particulier, l’unanimité H+1 est plafonnée exactement par les 37 baisses/autres et 24 hausses réparées ; J+1 n’a que 9 réparations, trop peu même pondérées en faveur de la classe rare. Il faut une autre couverture d’erreurs, pas seulement moins de fausses alertes dans le groupe unanime. [Protocole](PROTOCOL.md) · [Code](replay.cjs) · [quorum H+1](../20261214_h1_three_novel_family_quorum/REPORT.md) · [quorum J+1](../20261214_d1_three_novel_family_quorum/REPORT.md) · [détail par classe](../20261214_valid_h1_unanimity_month_jackknife/REPORT.md). Réserve fermée.
