# H+1 : la lettre « mèche supérieure ou inférieure » ne compense pas la perte

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). **43 826 heures TRAIN**, **43 800 origines MONITOR**. Tous les bras ont les mêmes 5 858 frontières, donc âge et présence identiques ; aucun recours au témoin à cadence incorrecte.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs | Brier |
|---|---:|---:|---:|
| CUT | **55,714 %** | — | **0,245642** |
| Côté réel | 55,447 % | 1 275 / 1 348 | 0,245773 |
| Sans côté | 55,438 % | 1 270 / 1 347 | 0,245773 |
| Côté tiré à fréquence TRAIN | 55,424 % | 1 267 / 1 350 | 0,245774 |

Côté réel vs CUT : **−0,268 point**, IC mensuel 95 % **−0,516 à −0,036**. Face aux mêmes frontières sans côté : **+0,009 point**, IC **−0,028 à +0,044**. Face au côté tiré : +0,022 point, IC −0,016 à +0,060. Il n’y a pas d’élément pour retenir cette lettre ou l’ajout au repère. Ce comparatif ne mesure pas toutes les autres utilisations possibles de la frontière, et le tirage TRAIN n’égale pas exactement la fréquence sur MONITOR.

Copier le [parseur](../20261212_h1_peak_pair_order/check.py) comme `parent.py`, puis `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python chemin/check.py ARCHIVE_CUT_LOCALE`. Préfixes et labels bit à bit ; aucune donnée après 2021 ni prix ou prédiction individuelle publiés.
