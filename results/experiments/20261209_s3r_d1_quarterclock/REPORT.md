# D1-779 · QUARTERCLOCK

Pourquoi des quarts semblent-ils plus souvent « non visités » en 5 min ? Sur les mêmes 1 826 jours, **compter moins de clôtures** en conservant exactement les corps M1 fait passer de **130 à 873 jours** avec un token. Ensuite, remplacer ces corps par des corps M5 en fait disparaître 324. Dans cet essai, la hausse observée en passant de M1 à M5 tient surtout aux clôtures que l'on ne voit plus, pas à une plus grande couverture par les corps agrégés.

| Même MONITOR | Demi-heures fermées | Jours fermés | Direction équilibrée, TRAIN long |
|---|---:|---:|---:|
| A : corps, clôtures et décision M1 | 193 | 179 | **54,343 %** |
| B : émettre aux cinq minutes, entrée M1 inchangée | 137 | 130 | 54,351 % |
| C : mêmes corps M1, seulement les clôtures M5 prises en compte | 1 150 | 873 | 54,037 % |
| D : vrais corps et clôtures M5 | 613 | 549 | 54,309 % |
| TWIN | — | — | 54,521 % |

Le changement de grille modifie le statut d'un quart mais **ne prouve pas** que le marché l'a évité. Le candidat minute perd −0,178 point contre TWIN (IC 95 % par blocs mois [−0,646 ; +0,310], 19 choix modifiés). Aucun des quatre encodages ne bat le repère à TRAIN long. Les données M1 augmentent ici les possibilités d'émission face à B, mais retirent des faux quarts « invisibles » par rapport à C. C’est une distinction de représentation, pas une prédiction démontrée.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/quarterclock_d1_779.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/quarterclock_d1_779.py local_quarterclock
```
