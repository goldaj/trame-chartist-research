# Transfert horaire des niveaux traversés, BTC et LTC

Protocole préalable [3252fc0](https://github.com/goldaj/trame-chartist-research/commit/3252fc078c5d52cf155fa5ea770d9be1820973b4). 1247 heures TRAIN août/septembre 2019, 1173 TEST novembre/décembre 2019 communes aux deux actifs. 376 origines supplémentaires exclues par le filtre continu volume positif (sur 66 bougies). Huit archives natives SHA-256, identité de paires, grille, cohérence OHLCV vérifiées. 14 ajustements ; deux exécutions identiques, fixtures PASS. NumPy bootstrap par blocs 24 h, un thread CPU. Aucun accès réserve.

| Actif | Bras | BA % | Nov. % | Déc. % | Borne basse Δ LAST pp | Changements | Réparations / dommages |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | LAST | 56.730 | 55.403 | 58.404 | 0.000 | 0 | 0/0 |
| BTC | MAG | 56.730 | 55.403 | 58.404 | 0.000 | 0 | 0/0 |
| BTC | CROSS | 56.730 | 55.403 | 58.404 | 0.000 | 0 | 0/0 |
| BTC | AGE | 53.617 | 52.099 | 55.533 | -4.308 | 94 | 30/64 |
| BTC | CROSS-AGE | 54.607 | 53.853 | 55.566 | -3.323 | 71 | 24/47 |
| BTC | LAG | 56.730 | 55.403 | 58.404 | 0.000 | 0 | 0/0 |
| BTC | DENSITY | 56.869 | 55.524 | 58.568 | -0.333 | 14 | 8/6 |
| LTC | LAST | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |
| LTC | MAG | 53.769 | 53.546 | 54.049 | -1.896 | 248 | 131/117 |
| LTC | CROSS | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |
| LTC | AGE | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |
| LTC | CROSS-AGE | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |
| LTC | LAG | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |
| LTC | DENSITY | 53.674 | 54.582 | 52.531 | 0.000 | 0 | 0/0 |

BTC : COUNT, LAG et MAG reproduisent exactement LAST 56,730 %. DENSITY 56,869 %, +0,139 point, 8 corrections et 6 détériorations ; borne −0,333, gain non établi. AGE 53,617 % et CROSS-AGE 54,607 %, sens négatif. LTC : les cinq grammaires de niveau et densité reproduisent exactement LAST 53,674 %, MAG 53,769 %, borne −1,896. L'information de franchissement ne change pas la décision du LTC avec ce modèle, et l'âge des niveaux dégrade le BTC. Aucun transfert utile depuis J+1. Aucun réglage supplémentaire sur ces dates. CUT non apparié, cohorte réutilisée exploratoire ; aucune promotion. 

Reproduction `python runner.py <BTC quatre mois> <LTC quatre mois>` ; SHA exacts dans metrics.json et code. Pas de prix ni de décisions unitaires publiés.
