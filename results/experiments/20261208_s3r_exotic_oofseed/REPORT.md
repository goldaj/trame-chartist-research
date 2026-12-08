# H1-719 OOFSEED : quatre grammaires, 34 320 prévisions internes chacune
47 plis mensuels de février 2013 à décembre 2016, au moins 9 491 cibles de fit, 21 heures minimum de la dernière cible d'entraînement à la première cible testée. Aucun ajustement ni étiquetage sur 2017–21 ou la réserve.

| Bras interne | Exactitude équilibrée | Brier | Différences de décision vs rangs |
|---|---:|---:|---:|
| Rangs | 55,035 % | 0,258351 | 0 |
| Corps H4 | 53,387 % | 0,259667 | 9 920 |
| Contextes corps/mèches H1 | 50,344 % | 0,251743 | 17 258 |
| Fractions de volumes H4 | 50,977 % | 0,261338 | 17 285 |
| Moyenne équipondérée | 53,711 % | 0,256473 | 9 489 |
| Prévalence de fit constante | 50,000 % | 0,261385 | 17 057 |

La moyenne de quatre affaiblit la direction par rapport aux rangs, tout en baissant le Brier. L'archive a les profils dissemblables nécessaires à un premier test de sélection sans recycler MONITOR. Ces valeurs sont descriptives sur TRAIN, pas de nouveau score H+1 ni de mesure comparable à CUT.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/oofseed_h1.py) · [Métriques et empreintes](metrics.json). Deux exécutions identiques (1,52 s et 1,47 s) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/oofseed_h1.py OUT`. Aucun prix ou vecteur de prédictions publié.
