# H1-1287 · Noyau gaussien approché sur les mêmes tokens M1

| Repères Nyström | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| 64 | 55,557 % | 55,604 % |
| 256 | 55,522 % | **55,573 %** |

Le modèle principal perd −0,141 point contre **CUT 55,714 %** (IC95 % par mois [−0,287 ; +0,011]), et ne dépasse pas le linéaire complet **55,631 %**. Étendre l’historique aide les deux tailles dans cette grille ; agrandir le dictionnaire ne l’améliore pas. À 256 repères en TRAIN long, durée 55,584 % et agrégat grossier 55,594 %, tous deux au-dessus du token enrichi. C’est une famille de décodeurs, pas une grammaire de plus.

34 667 TRAIN long et 43 800 origines horaires communes, 14 299 fermetures. Deux sorties identiques (27,8 et 24,2 s murales mono-fil). `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/m1_nystrom_landmarks_h1_1287.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/m1_nystrom_landmarks_h1_1287.py). Pas de promotion ni accès à la réserve.
