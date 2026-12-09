# D1-769 · TRAINSEASONS

Pour savoir si remonter davantage en arrière aide par **diversité d’époques** plutôt que par nombre de jours, les trois premiers modèles de chaque ligne ont **exactement le même nombre de fermetures TRAIN par mois de l’année**. « Mix » répartit ce budget à parts égales entre 2013–14 et 2015–16. Correction moyenne de 32 tirages gelés, mêmes 1 826 jours de test BTC/USD, pas 32 jeux de test.

| Même MONITOR | Taille TRAIN égale | Ancien | Récent | Mix | TRAIN récent complet | TRAIN long complet |
|---|---:|---:|---:|---:|---:|---:|
| RETURNLOAD | 384 fermetures | 53,953 % | 54,334 % | **54,724 %** | 54,342 % | 54,724 % |
| RANGESWAP | 630 fermetures | 52,470 % | 52,598 % | **54,326 %** | 52,649 % | 53,614 % |

Primaire RETURNLOAD : mix contre récent apparié **+0,390 point**, IC 95 % par blocs mois [−0,343 ; +1,185]. RANGESWAP **+1,728 point**, IC [−0,418 ; +3,822]. Mélanger les époques améliore les scores ponctuels sans ajouter de jours, mais les intervalles sont compatibles avec un effet nul. Le mix RETURNLOAD ne valide pas non plus de gain contre TWIN (**54,521 %**, 29 décisions changées). Ce pilote ne généralise pas à un autre actif, régime ou horizon.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/trainseasons_d1_769.py). La duplication uniforme du TRAIN ne change pas la correction Ridge dans la fixture. Deux relectures identiques, agrégats et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/trainseasons_d1_769.py local_trainseasons
```
