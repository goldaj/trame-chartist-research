# D1-735 · INVERSIONCHAIN — plus de trajet, moins de déplacement net

La clause se ferme quand trois heures closes, pas nécessairement voisines, forment une chaîne : de la première à la troisième, le trajet fait de clôtures minute augmente strictement, alors que le déplacement net entre clôtures horaires diminue strictement. La dernière heure ferme immédiatement la clause ; les deux précédentes servent de témoins et ne sont pas redécoupées. Ce n'est pas demander un maximum absolu ni opposer deux pentes.

| Même MONITOR, 1 826 jours | Jours avec coupe | Fermeture moyenne | Direction J+1 équilibrée, TRAIN long |
|---|---:|---:|---:|
| TWIN | — | — | 54,521 % |
| Ordres opposés, trajet minute | 99,51 % | 10,91 h | 53,945 % |
| Ordres concordants, trajet minute | 99,89 % | 8,92 h | 53,843 % |
| Ordres opposés, plage H1 au lieu du trajet minute | 96,88 % | 12,54 h | 52,631 % |
| Trajet minute de la veille | 99,84 % | 9,68 h | 53,021 % |

Le trajet minute fait nominalement mieux que la plage H1, mais le bras principal reste **−0,576 point** sous TWIN (IC [−1,746 ; +0,711]). L'entraînement de 1 433 jours au lieu de 705 ne montre pas de gain : 53,945 % contre 54,088 %, soit **−0,144 point** (IC [−1,421 ; +1,142]). Sur ces dates, ni le découpage ni la profondeur n'améliorent le repère.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/inversionchain_d1_735.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/inversionchain_d1_735.py d1_735/a`. Or prévu sur support apparié après cotation, réserve 2022–26 fermée, aucun ordre.
