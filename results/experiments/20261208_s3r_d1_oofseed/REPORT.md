# D1-634 OOFSEED : première bibliothèque hors pli reconstruite
**1 402 origines et quatre grammaires**, 46 plis internes de mars 2013 à décembre 2016, au moins 383 cibles de fit, 21 jours minimum entre dernière cible de fit et première cible évaluée.

| Grammaire interne | Exactitude équilibrée | Brier | Décisions différentes vs rangs |
|---|---:|---:|---:|
| Rangs des clôtures | 51,883 % | 0,249277 | 0 |
| Corps H6 | 48,626 % | 0,250452 | 539 |
| Corps/mèches H1 | 49,568 % | 0,250507 | 674 |
| Parts de volume H6 | 51,884 % | 0,249817 | 717 |
| Moyenne équipondérée | 51,662 % | 0,249843 | 253 |
| Prévalence seule | 50,000 % | 0,249893 | 667 |

Les rangs et le volume obtiennent presque la même exactitude mais ne font pas les mêmes prédictions. La moyenne ne bat aucun des deux. Scores descriptifs exclusivement **internes pré-2017**, incompatibles en date et protocole avec TWIN. Aucun modèle éligible pour MONITOR choisi, aucune validation extérieure. L'archive privée est régénérable : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/oofseed_d1.py OUT`. Deux exécutions identiques (0,55 et 0,35 s). [Protocole avant calcul](PROTOCOL.md) · [Code](../../../research/token_grammar/oofseed_d1.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
