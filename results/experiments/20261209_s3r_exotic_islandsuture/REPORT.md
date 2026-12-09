# H1-866 · ISLANDSUTURE

Deux groupes de bougies forment des îles de prix distinctes. Un corps raccorde ces îles sans sortir de leur enveloppe dans **1 640 heures sur 43 800 (3,7 %)**. Le trou représente **3,85 %** de l'enveloppe des quatre premières bougies en médiane. Le score horaire est **55,651 %, contre CUT 55,714 %** (−0,063 point ; IC 95 % par blocs mois [−0,122 ; −0,003] ; 247 changements). Pas d'amélioration.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Raccordement par le corps, M1 | 1 640 | 55,651 % |
| Raccordement par les mèches, M1 | 2 462 | 55,643 % |
| Pas d’obligation de chevauchement interne à chaque île | 3 270 | 55,700 % |
| Raccordement par le corps, M5 | 41 | 55,715 % |
| CUT | — | 55,714 % |

Il n'y a que 101 fermetures TRAIN long contre 53 en TRAIN court ; le changement de fréquence entre époques mérite une qualification avant toute généralisation. À cinq minutes, cinq barres sur une fenêtre de trente minutes laissent seulement deux opportunités, contre 26 à la minute ; la fréquence brute n'isole donc pas la granularité. Les intervalles des bougies ne prouvent pas qu'une transaction a eu lieu dans tout le raccordement.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/islandsuture_h1_866.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/islandsuture_h1_866.py local_islandsuture
```
