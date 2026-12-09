# D1-736 · INVERSIONFOREST — plus d’arbres, mêmes tokens

Le découpage et ses cinq champs restent ceux d’INVERSIONCHAIN. On change uniquement le décodeur : Ridge ou forêt ExtraTrees, profondeur 2 ou 6 et 64 ou 256 arbres. Les 64 premiers arbres du modèle long sont exactement ceux du bras court ; les deux graines sont moyennées. Les 1 826 jours MONITOR sont identiques dans tous les bras.

| Décodeur | TRAIN 2015–16 (705 jours) | TRAIN 2013–16 (1 433 jours) |
|---|---:|---:|
| TWIN | 54,521 % | 54,521 % |
| Ridge | 54,088 % | 53,945 % |
| Profondeur 2, 64 arbres | 54,267 % | 53,767 % |
| Profondeur 2, 256 arbres | 54,479 % | 53,733 % |
| Profondeur 6, 64 arbres | 50,970 % | 53,123 % |
| Profondeur 6, 256 arbres | 51,055 % | 52,547 % |

En TRAIN long, le bras profond à 256 arbres coûte **4,27 fois** le temps CPU d’ajustement des 64 premiers arbres et perd **0,576 point** contre eux (IC mensuel [−1,139 ; −0,008], descriptif). La comparaison principale préspécifiée contre Ridge long donne **−1,398 point** (IC [−2,813 ; +0,063]). Même le meilleur bras nominal reste sous TWIN. Allonger TRAIN aide les forêts profondes face à leurs versions courtes, mais pas assez pour approcher la référence ; davantage de capacité n’est pas, en soi, une solution pour ces cinq champs.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/inversionforest_d1_736.py), [agrégats](metrics.json), [chronométrage CPU du premier replay](timing_cpu_seconds.json). Deux répliques identiques des métriques et sorties privées ; temps CPU variable par construction. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/inversionforest_d1_736.py d1_736/a`. Pas d’ordre, pas de réserve 2022–26, pas de nouvelle grammaire dans le registre.
