# H1-860 · RECORDRELAY

Un record de corps seul suivi d’un record de volume seul de sens opposé ferme le token dans **10 576 origines à la minute (24,1 %)** contre 3 184 à cinq minutes (7,3 %). Le score de direction ne change pratiquement pas : **55,713 % contre 55,714 % pour CUT** (−0,001 point, IC 95 % par blocs mois [−0,035 ; +0,031], 54 choix modifiés).

| Même MONITOR (43 800 origines) | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Record de volume opposé, M1 | 10 576 | 55,713 % |
| Record de volume de même sens, M1 | 12 260 | 55,709 % |
| Record de volume sans condition de sens, M1 | 20 652 | 55,696 % |
| Record de volume opposé, M5 | 3 184 | 55,678 % |
| CUT | — | 55,714 % |

Délai médian avant fermeture : 11 minutes en M1, 25 en M5. Les ensembles de fermetures ne sont pas les mêmes : ni le nombre de tokens ni le retard ne constituent un effet prédictif propre à la granularité. Ajouter 2013–14 à TRAIN fait passer de 2 566 à 4 810 fermetures pour la règle M1 (55,709 % à 55,713 %, nominal).

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/recordrelay_h1_860.py). Deux sorties identiques (agrégats et prédictions privées). Pas d'accès à la réserve 2022–26.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/recordrelay_h1_860.py local_recordrelay
```
