# GRAM — De petits raidissements sont incertains si le token vise le taux avant arrondi

| Variation du 10 ans en hausse et pente 2–10 ans qui s’élargit | 2020 | 2021 avant le 6 décembre |
|---|---:|---:|
| Paires de séances dans l’année | 250 | 231 |
| Positif sur les taux publiés | 85 | 96 |
| Positif pour toutes les valeurs avant arrondi | 44 | 57 |
| Parmi les positifs publiés, incertains | 41 (48,2 %) | 39 (40,6 %) |
| États ambigus, tous signes publiés confondus | 84 | 66 |

Soit x et y les variations du 10 et du 2 ans en points de base. Avec l’hypothèse explicite de ±0,5 pb par observation, chaque variation est à ±1 pb et la pente à ±2 pb. Le signe positif conjoint est garanti si x−1>0 et x−y−2>0 ; il est impossible si x+1≤0 ou x−y+2≤0. Les maxima sont atteints ensemble (long au haut de l’intervalle, court au bas), ce qui justifie le troisième état « ambigu » entre les deux. Contrôle exhaustif de 441 paires synthétiques de variations.

Le taux officiel **publié** n’est pas ambigu : l’incertitude ne concerne que l’inférence sous l’hypothèse d’une valeur continue avant arrondi. Ce résultat suggère un alphabet à trois états pour une future qualification, et ne corrige pas rétroactivement [le test Treasury](../20261216_d1_treasury_bear_steepening_gate/REPORT.md). Rejeu `PYTHONPATH=. python check.py`, deux exports épinglés. Aucun score de marché.
