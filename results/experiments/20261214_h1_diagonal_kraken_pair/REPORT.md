# BTC/ETH H+1 : l’aire de reconvergence est exactement redondante sur le lot

Sur cinq bougies communes BTC/USD et ETH/USD Kraken, avec garde d’une heure, **l’aire strictement signée donne exactement les mêmes tokens et décisions que l’opposé du dernier mouvement différentiel** sur les origines de test 2020 et 2021. Aucun front ne change en retirant l’exigence que les deux flux aient bougé, malgré 4 900 différences dans le test synthétique. Les petites différences de Brier entre strict et simple peuvent provenir de TRAIN, pas de fronts différents sur le test. Le mécanisme rare qui survivait en synthétique ne se manifeste pas ici.

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Aire stricte / opposé du dernier différentiel | 56,716 % | 53,779 % | 53,813 % |
| Somme des mouvements au même front | 56,726 % | 53,823 % | 53,712 % |
| Retour simple | 56,751 % | 53,779 % | 53,813 % |

Origines communes : 8 760 puis 8 759, dont 8 754 et 8 741 avec fenêtres Kraken, respectivement 939 et 839 fermetures. En 2021 TRAIN long, l’aire répare 19 cas et en abîme 22. La somme à même front gagne une réparation nette mais borne basse −0,071 point. Ni nouveau contenu ni gain confirmé ici. Ne généralise pas à d’autres assimilations de prix ou d’horloges.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ KRAKEN_ETH_60`. Inputs vérifiés, pas de réserve ni données par origine publiées.