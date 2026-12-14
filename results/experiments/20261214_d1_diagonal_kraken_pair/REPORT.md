# BTC–ETH J+1 : le retour à l’accord ne produit pas de contenu supplémentaire

Sur les cinq blocs H4 clos avec quatre heures de garde, **aucune des 65 fermetures 2020/21** n’est changée en retirant l’exigence d’activité des deux flux. La lettre d’aire et l’opposé du dernier différentiel sont exactement identiques à chaque front testé, comme à [H+1](../20261214_h1_diagonal_kraken_pair/REPORT.md). Ce sont des contrôles de la grammaire sur cet échantillon, pas une preuve d’équivalence universelle.

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| TWIN | 56,696 % | 55,838 % | 55,838 % |
| Aire stricte / opposé du dernier différentiel / retour simple | 56,696 % | 55,838 % | 54,153 % |
| Somme des mouvements au même front | 56,460 % | 55,558 % | 55,044 % |

Fenêtres test : 366 jours (365 avec données) puis 364 jours (362 avec données) ; 33 puis 32 fermetures. TRAIN long n’entraîne aucun changement de décision via l’aire stricte. TRAIN 2020, 9 décisions réparées et 15 dégradées, borne basse −3,987 points. Aucun gain du couple BTC/ETH par cette règle. L’existence d’un témoin pratiquement identique empêche de créditer l’aire d’un éventuel gain dans un autre pilote sans vérifier sa contribution marginale.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ KRAKEN_ETH_60`. Inputs vérifiés et antérieurs à 2022, aucune réserve ni sortie par origine publiée.