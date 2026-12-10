# H1-953 · BRAIDSQUARE
La grammaire coupe au premier préfixe qui se divise en deux lectures identiques non contiguës, sur le corps ternaire des bougies. Elle ferme **11 343 fois sur 43 800 origines** (25,9 %), entre les témoins de parité (24 789) et de fils fixes (1 671).

| Variante, entraînement long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| BRAIDSQUARE | 55,691 % |
| Histogramme et durée, mêmes fermetures | 55,682 % |
| Parité de l’histogramme | 55,703 % |
| Positions pair/impair | 55,715 % |
| Dix bougies fixes | 55,690 % |

66 directions modifiées ; IC primaire [−0,055 ; +0,012] point face à CUT. Le Brier est de 0,24564233 contre 0,24564200 (plus bas = meilleur). Pas d’amélioration établie, malgré des fermetures fréquentes. La tête encode des statistiques du préfixe, pas le demi-mot reconstruit lui-même : ne pas généraliser ce résultat à tous les décodeurs. Prochaine distinction pertinente : travailler avec l’état partiel du parseur sur chaque origine avant sa fermeture. [Qualification synthétique](../20261210_gram_braidsquare/REPORT.md).

Source Bitstamp épinglée, réserve fermée, deux répétitions identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/braidsquare_h1_953.py /tmp/braidsquare953`.
