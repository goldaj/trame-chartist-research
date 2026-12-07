# H1-276 — GRAYTURN : le code Gray bat ses témoins binaires, pas CUT

Une classe de niveau parmi huit est codée sur trois bits. Le code Gray n'en change qu'un lors du passage à une classe voisine, contrairement au binaire naturel. GRAYTURN ajoute l'activité de ces bits, en version signée et non signée, sur quatre blocs de huit heures closes.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| GRAYTURN | 55,6853 % | 0,245630 | 161 |
| Binaire naturel | 55,6474 % | 0,245632 | 239 |
| Poids uniforme par passage | 55,6688 % | 0,245636 | 78 |

Écart −0,029 point vs CUT, IC95 % apparié [−0,092 ; +0,029]. 17 mois sur 59 devant CUT, poids équilibré modifié 0,367 %. Les écarts aux témoins ne sont pas établis. La petite baisse du Brier ne démontre aucun gain de direction.

1 test d'échelle, perturbation du futur, refus du trou, code plat, frontière de retenue binaire et saut ; 2 exécutions identiques sur les 43 800 origines de 2017–21. Protocole `8a501ec223ccba35adc096baf81312cca54cb4d3`. Code `research/s3r_exotic/grayturn_h1_276.py` ; `python -m research.s3r_exotic.grayturn_h1_276 --out exotic276`. [Métriques](metrics.json). Réserves intactes et pas d'ordre.
