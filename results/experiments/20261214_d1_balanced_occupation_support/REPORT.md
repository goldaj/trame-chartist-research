# Occupation équilibrée J+1 : aucun signe d’aire distinct des extrêmes

| Année | Fenêtres communes | Retour simple | Deux côtés | À temps égal | Aire non nulle | Différence vs extrêmes |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 365 / 366 | 212 | 80 | 28 | 5 | 0 |
| 2021 | 362 / 364 | 191 | 76 | 32 | 7 | 0 |

Les 60 fronts équilibrés couvrent au total 22 et 21 semaines distinctes selon l’année, mais **aucun** signe ne diffère du témoin à même front. Même diagnostic qu’à H+1 où les différences étaient déjà rares. Le critère de 30 origines sur huit semaines par année pour le résidu n’est pas satisfait : **aucun nouveau fit**. Cela n’exclut pas un usage de la frontière elle-même avec une autre lettre, qu’il faudrait geler séparément.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Seules les origines de TWIN sont lues ; inputs épinglés, pas de labels ou de réserve.