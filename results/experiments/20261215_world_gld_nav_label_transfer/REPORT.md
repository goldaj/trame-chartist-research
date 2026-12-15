# WORLD : les étiquettes NAV ne se substituent pas aux clôtures de GLD

La clôture sponsor à la centième près correspond à la série de marché sur 4 309 dates ; le NAV 10 h 30 est un marquage distinct. Les entrées sont toujours les quatre statistiques causales calculées à partir des clôtures de marché. Seules les **étiquettes d'apprentissage** changent. La cible de chaque test hors apprentissage est la direction de la prochaine clôture native, pas le NAV, et les dates test n'y sont pas conditionnées. Dates appariées, mêmes 3 772 et 4 025 exemples TRAIN, embargo de vingt séances.

| BA sur la cible native | 2020 (253) | 2021 (252) |
|---|---:|---:|
| Étiquettes natives | 50,132 % | 48,772 % |
| Étiquettes NAV 10 h 30 | 47,083 % | 48,816 % |
| Étiquettes NAV retardées | 46,702 % | 50,803 % |

Le signe de l'étiquette NAV d'origine diffère sur 1 101/3 772 et 1 161/4 025 cas d'apprentissage (29,19 % et 28,84 %). La version retardée diverge sur 48,91 % et 49,02 %. Elle change beaucoup de décisions et ne reproduit pas l'écart de direction 2021 ; son Brier se dégrade nettement aux deux dates (0,28807/0,26984 contre 0,25103/0,25093). Tous les intervalles appariés de différences de BA recouvrent zéro. On ne peut pas inférer d'un test NAV un gain sur la cible tradée GLD, ni déduire d'heure réelle de réception du classeur. Aucune réserve ni prix publiés. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <archive-sponsor> <clôtures-GLD-pré2022>`.