# L’écho disjoint H+1 n’améliore pas CUT de façon stable

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Pont strict | 56,704 % | 53,744 % | 53,825 % |
| Net au même front | 56,819 % | 53,789 % | 53,462 % |
| Anagramme | 56,798 % | 53,665 % | 53,653 % |
| Dernière lettre du bigramme | 56,739 % | 53,779 % | 53,791 % |
| Fenêtre fixe | 56,676 % | 53,707 % | 53,756 % |

Comparaisons sur 8 760 puis 8 759 origines ; TRAIN 26 199 ou 8 751 fenêtres complètes. Parmi 8 732 fenêtres Kraken disponibles en 2021, l’écho ordonné ferme **6 508** fois contre **7 490** pour l’anagramme. Les 156 décisions différentes entre pont et net à même front en entraînement récent ne rendent pas le pont meilleur que CUT au-delà du bruit : **10 réparées, 9 ajoutées**, borne basse du delta **−0,058 point**. En TRAIN long, il corrige 22 cas et en abîme 28. Les signaux de segmentation peuvent être persistants alors que leur utilité prédictive reste instable.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Inputs vérifiés, pas de réserve ni de sortie par origine.