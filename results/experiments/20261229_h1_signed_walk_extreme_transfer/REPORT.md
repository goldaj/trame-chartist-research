# H+1 — Transfert des extrema de marche signée

**Conclusion : aucun gain robuste.** 20 évaluations (10 bras × 2 fenêtres), deux exécutions identiques (SHA-256 dbde4d53b92f4447fea5f31aef2fc10359d83000277632d78a36aab42aaba258). 16 archives SHA-256 vérifiées, 4 323 TRAIN, 4 416 origines intermédiaires non utilisées, 1 443 + 1 443 DEV, 376 contrôles de préfixe. Réserve fermée.

| Bras | Août–sept. BA % | Borne vs LAST pp | Nov.–déc. BA % | Borne vs LAST pp |
|---|---:|---:|---:|---:|
| LAST | 55.099 | 0.000 | 56.902 | 0.000 |
| COUNT8 | 55.381 | 0.000 | 56.764 | -0.349 |
| EXTREME-ORDER | 55.099 | 0.000 | 56.902 | 0.000 |
| EXTREME-REVERSE | 55.099 | 0.000 | 56.902 | 0.000 |
| EXTREME-AGE | 54.835 | -1.134 | 55.353 | -2.301 |
| EXTREME-AGE-REV | 55.099 | 0.000 | 56.902 | 0.000 |
| EXTREME-TIES | 54.883 | -0.855 | 57.253 | -0.561 |
| EXTREME-COUNT | 55.381 | 0.000 | 56.764 | -0.349 |
| EXTREME-PREV | 55.099 | 0.000 | 56.902 | 0.000 |
| ORDER-ROUTER | 55.099 | 0.000 | 56.902 | 0.000 |

Sur 256 mots synthétiques, 150 ont au moins un extremum répété, 88 changent ordre ou âge au renversement, 10 triplets légaux. Sur les fenêtres DEV, 237 / 258 codes d'ordre et 479 / 510 codes d'âge changent au renversement. Cela n'implique pas de changements prédictifs : ORDER, REVERSE, AGE-REV, PREV et ROUTER sont exactement LAST dans les deux fenêtres ; COUNT enrichi reproduit COUNT8. Le routeur est actif 879 / 860 fois mais ne change aucune décision. TIES atteint 57,253 % contre LAST 56,902 % en fin 2019 (33 réparations, 28 préjudices, borne −0,561 pp) mais 54,883 % contre 55,099 % dans l'autre fenêtre. AGE perd dans les deux. Aucun gain transporté, aucune promotion. L'ordre des extrema décrit des différences dans le token qui sont neutralisées par le classifieur. Ne pas confondre diversité syntaxique et diversité des décisions.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)
