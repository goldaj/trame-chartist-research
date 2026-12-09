# D1-720 GOLDLEXEME · Marquer le jour où l’or change la lecture
 
**53,027 %** en donnant un type distinct aux jours où BTC/USDT et BTC/PAXG changent de sens, contre **53,605 %** pour les signes USD seuls et **55,466 %** pour TWIN, sur les mêmes **334 jours**. Le gain contre la conversion continue de D1-719 (51,460 %) n’est pas établi : **+1,567 point, IC95 % par mois −2,144 à +5,210**. L’écart à TWIN est de **−2,439 points**, IC95 % **−4,822 à −0,372**. La divergence seule donne le même score que TWIN, avec deux corrections et deux dégradations ; elle n’améliore pas le Brier.
 
| Lecture | Exactitude équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 55,466 % | 0,250178 | — |
| Mot avec or | 53,027 % | 0,250452 | 6 / 14 |
| Signe USD seul | 53,605 % | 0,250305 | 9 / 15 |
| Amplitude BTC > 1 % | 53,920 % | 0,248744 | 19 / 24 |
| Or décalé de sept jours | 54,182 % | 0,250777 | 14 / 18 |
| Divergence seule | 55,466 % | 0,250217 | 2 / 2 |
| Ratio continu D1-719 | 51,460 % | 0,252273 | 25 / 38 |
 
**21 jours (6,29 %)** portent une divergence, 14 de hausse USD devenue baisse en or, 7 dans l’autre sens. Pas d’ajout de pouvoir prédictif établi et pas de décision de trading. Même BTC/USD cible, mêmes archives Binance vérifiées et mêmes origines que [D1-719](../20261209_s3r_d1_goldnumeraire/REPORT.md), aucune bougie nouvelle ou PAXG antérieur au listing ; hors échantillon apparié, repli TWIN. En global 54,046 % contre 54,521 %. Embargo 20 jours, minimum 90 jours historiques, aucune sélection sur MONITOR, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/goldlexeme_d1_720.py). Commande depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldlexeme_d1_720.py gold720/a`.
