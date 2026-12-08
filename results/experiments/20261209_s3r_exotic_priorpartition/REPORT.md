# H1-724 PRIORPARTITION — corriger la fréquence des hausses n'est pas les classer dans le mois
Sur 34 320 heures hors pli avant 2017, la prévalence apprise (moyenne 41,19 %) est très en dessous de la fréquence de hausse observée (50,74 %). Le bras corps/mèches a une meilleure log-loss que les rangs (0,69663 vs 0,71122), mais une exactitude équilibrée bien inférieure (50,34 % vs 55,03 %).
| Bras | Gain Brier vs prévalence figée du pli | Alignement des moyennes mensuelles | Covariation au sein du mois | Coût carré |
|---|---:|---:|---:|---:|
| Corps/mèches | +0,009643 | +0,013582 | +0,000749 | −0,004688 |
| Rangs | +0,003034 | −0,000350 | +0,005404 | −0,002019 |
| Moyenne des quatre bras | +0,004912 | +0,003263 | +0,002228 | −0,000579 |
Le gain Brier corps/mèches vient essentiellement du premier terme, tandis que le terme intra-mois des rangs est supérieur dans chacune des 4 années. Ce découpage explique le **Brier**, pas une décomposition exacte de la log-loss ni une causalité de marché. L'alignement mensuel utilise les observations de chaque mois a posteriori et ne produit pas de prévision. Il suggère de distinguer la calibration de fond et le pouvoir de discriminer les heures, sans choisir un modèle sur les résultats déjà vus.
[Protocole avant analyse](PROTOCOL.md) · [Code](../../../research/token_grammar/priorpartition_h1.py) · [Métriques](metrics.json). Deux reproductions identiques (0,37 et 0,33 s). `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/priorpartition_h1.py OUT`. Aucun prix ou vecteur publié, pas d'accès à MONITOR dans ce cycle ni à la réserve.
